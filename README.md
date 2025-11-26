This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://nextjs.org/docs/app/api-reference/cli/create-next-app).

## Getting Started

First, run the development server:

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
# or
bun dev
```

Open [http://localhost:3000](http://localhost:3000) with your browser to see the result.

You can start editing the page by modifying `app/page.tsx`. The page auto-updates as you edit the file.

This project uses [`next/font`](https://nextjs.org/docs/app/building-your-application/optimizing/fonts) to automatically optimize and load [Geist](https://vercel.com/font), a new font family for Vercel.

## Learn More

To learn more about Next.js, take a look at the following resources:

- [Next.js Documentation](https://nextjs.org/docs) - learn about Next.js features and API.
- [Learn Next.js](https://nextjs.org/learn) - an interactive Next.js tutorial.

You can check out [the Next.js GitHub repository](https://github.com/vercel/next.js) - your feedback and contributions are welcome!

## Deploy on Vercel

The easiest way to deploy your Next.js app is to use the [Vercel Platform](https://vercel.com/new?utm_medium=default-template&filter=next.js&utm_source=create-next-app&utm_campaign=create-next-app-readme) from the creators of Next.js.

Check out our [Next.js deployment documentation](https://nextjs.org/docs/app/building-your-application/deploying) for more details.

## AWS EC2 Deployment (Level 1)

This section explains how to deploy the application to an AWS EC2 instance.

### 1. Launch an EC2 Instance

-   Log in to your AWS Management Console.
-   Navigate to the EC2 dashboard and launch a new instance.
-   Choose an Amazon Machine Image (AMI), for example, "Ubuntu Server 22.04 LTS".
-   Choose an instance type (e.g., `t2.micro` for the free tier).
-   Configure the instance details, storage, and security groups.
    -   In the security group, add a rule to allow inbound traffic on port 3000 (the port our app will run on).
-   Launch the instance and download the key pair.

### 2. Connect to the EC2 Instance

-   Use SSH to connect to your instance:
    ```bash
    ssh -i /path/to/your-key.pem ubuntu@<your-instance-public-ip>
    ```

### 3. Install Dependencies

-   Update the package list:
    ```bash
    sudo apt update
    ```
-   Install Node.js and npm:
    ```bash
    curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
    sudo apt-get install -y nodejs
    ```
-   Install Git:
    ```bash
    sudo apt-get install -y git
    ```

### 4. Deploy the Application

-   Clone your GitHub repository:
    ```bash
    git clone <your-github-repo-url>
    ```
-   Navigate to the project directory:
    ```bash
    cd caravan-app
    ```
-   Install the project dependencies:
    ```bash
    npm install
    ```
-   Build the application:
    ```bash
    npm run build
    ```
-   Start the application:
    ```bash
    npm start
    ```

### 5. Access the Application

-   Open your browser and navigate to `http://<your-instance-public-ip>:3000`.

This completes the Level 1 deployment. For higher levels, you would need to configure a web server like Nginx, set up a domain, and implement CI/CD.
