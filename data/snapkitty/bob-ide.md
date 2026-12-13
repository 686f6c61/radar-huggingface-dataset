# Snapkitty/bob-ide

## Resumen

BOB IDE no es un modelo de lenguaje, sino un entorno de desarrollo integrado (IDE) completo publicado en Hugging Face bajo el identificador `Snapkitty/bob-ide`. Lo desarrolla el usuario Snapkitty y se presenta como un "entorno de desarrollo soberano" que combina terminal real, editor de código, navegador de ficheros, gestor de artefactos y un asistente de IA. El repositorio ocupa 0,7 GB y contiene principalmente código fuente (React, TypeScript, Fortran, Haskell) junto con artefactos y esquemas, no pesos de un modelo entrenado.

El sistema se apoya en el proyecto `sov-kernel-monster` como núcleo y en una arquitectura frontend/backend: React 18 con TypeScript y Monaco Editor en el cliente, y un servidor Fastify con WebSocket en el servidor. La parte de IA no es un modelo propio, sino una integración con proveedores externos: IBM Granite como backend principal, OpenRouter (Claude, GPT-4, Llama) y WebLLM con Llama 3.2 1B ejecutándose en el navegador.

Su relevancia es limitada en el ámbito de modelos fundacionales: no aporta pesos, benchmarks ni arquitectura de red neuronal. Resulta relevante, en cambio, como ejemplo de entorno de agentes que orquesta herramientas (shell, grep, curl, edición de ficheros) alrededor de modelos de terceros, con un esquema de atestación inmutable WORM basado en Blake3 y Ed25519.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es una aplicacion web (frontend React 18 + TypeScript, backend Fastify/Node.js) que integra modelos externos |
| Parametros totales | no disponible (no contiene pesos de modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del proveedor de inferencia: IBM Granite, OpenRouter o WebLLM) |
| Tipos de cuantizacion | no disponible (WebLLM usa Llama 3.2 1B cuantizado en el navegador, sin detallar el esquema) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (el repositorio contiene codigo fuente, artefactos Fortran/Haskell y esquemas TypeScript) |

## Arquitectura y entrenamiento

No existe entrenamiento de un modelo en este repositorio. La "arquitectura" descrita es la de una aplicación: un frontend con React 18, TypeScript, Monaco Editor, Zustand y Vite, que se comunica con un backend Fastify que expone endpoints REST (`/api/terminal/create`, `/api/execute`, `/api/file/write`, `/api/grep`, `/api/curl`, `/api/bash`) y un canal WebSocket para terminal en tiempo real. La ejecución de comandos se realiza mediante `child_process` de Node.js, con aislamiento de directorio de trabajo y un tiempo máximo de 30 segundos por comando.

El repositorio incluye un monorepo de artefactos con 14 módulos Fortran (`bob_*.f90`) bajo `quantum-core`, un kernel de pruebas en Haskell con 8 módulos (`theorem-3`), una orquestación de 11 etapas (`QuantumPiper`) y componentes de la fase 3 (Isabelle, IBM Granite, WebGPU, terminal). La cadena WORM de atestación usa Blake3 y Ed25519 para sellar artefactos de forma inmutable. No se documentan datos de entrenamiento, tokens, RLHF ni DPO porque no aplica.

## Capacidades

- Terminal real con acceso a shell (bash, zsh, sh), historial persistente, variables de entorno y comandos rápidos (`ls`, `pwd`, `uname`, `whoami`).
- Ejecución de scripts de shell y de JavaScript desde el editor mediante atajos (`Ctrl+K` / `Cmd+K`).
- Edición de código multilingüe con Monaco Editor: resaltado de sintaxis para TypeScript, JavaScript, Bash, Python y otros.
- Lectura y escritura de ficheros del sistema a través de la API REST (`GET /api/file/...`, `POST /api/file/write`).
- Búsqueda con grep recursivo sobre directorios (`POST /api/grep`) y peticiones HTTP con curl (`POST /api/curl`).
- Asistente de IA integrado mediante IBM Granite, OpenRouter (Claude, GPT-4, Llama) y WebLLM con Llama 3.2 1B en el navegador, sin necesidad de clave en este último caso.
- Gestión de artefactos sellados con cadena WORM (Blake3 + Ed25519) para atestación inmutable.
- Visualización opcional de "Vortex lattice" mediante un motor cuántico.
- No se documentan tool calling nativo, modo thinking, visión ni audio propios; esas capacidades dependerían del proveedor de inferencia externo.

## Casos de uso

- Entorno de desarrollo asistido por IA en local: un desarrollador levanta el backend en el puerto 3000 y el frontend en el 5173, y usa el asistente para generar o revisar código mientras ejecuta comandos en la misma interfaz. Es adecuado porque unifica edición, terminal y chat en una sola aplicación.
- Automatización de tareas de shell desde una interfaz web: mediante `POST /api/bash` o `POST /api/execute` se pueden lanzar scripts de mantenimiento, con límite de 30 segundos por comando, lo que encaja en tareas acotadas como listar directorios o comprobar estado del sistema.
- Búsqueda de patrones en bases de código grandes: el endpoint `/api/grep` con búsqueda recursiva permite localizar definiciones de funciones en repositorios de más de 1000 ficheros con latencias declaradas inferiores a 500 ms.
- Consulta de APIs externas desde el propio IDE: el endpoint `/api/curl` permite probar servicios HTTP con cabeceras y cuerpo personalizados sin salir del entorno, útil para depuración de integraciones.
- Auditoría y sellado de artefactos: el gestor de artefactos con cadena WORM (Blake3 + Ed25519) sirve para registrar de forma inmutable resultados de compilación o pruebas, un requisito habitual en entornos regulados.
- Experimentación con modelos en el navegador: la integración con WebLLM y Llama 3.2 1B permite probar inferencia local sin claves de API, útil para demos o entornos con restricciones de red.
- Prototipado de agentes que combinan razonamiento y ejecución: al conectar un modelo externo con terminal y sistema de ficheros, se pueden construir flujos de varios pasos donde el modelo propone comandos y el entorno los ejecuta bajo aislamiento de directorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la informacion disponible. La model card incluye únicamente métricas de rendimiento de la aplicación:

| Operacion | Latencia declarada |
|---|---|
| Respuesta de terminal | < 100 ms |
| Operaciones de fichero | < 50 ms |
| Busqueda con grep (1000+ ficheros) | < 500 ms |
| Arranque del editor | < 2 s |
| Respuesta de chat | Variable segun proveedor |

## Requisitos de hardware

- VRAM para inferencia: no aplica al repositorio en sí; el consumo depende del proveedor. Con WebLLM y Llama 3.2 1B en el navegador se requiere una GPU compatible con WebGPU y del orden de 1-2 GB de memoria gráfica, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponibles. Para el backend y el frontend basta con CPU; para WebLLM se necesita un navegador con soporte WebGPU (Chrome o Edge recientes).
- Cabe en GPU de consumo: sí, en el caso de la inferencia en navegador con Llama 3.2 1B; para modelos mayores vía OpenRouter o IBM Granite el cómputo es remoto.
- Opciones de despliegue: ejecución local con Node.js (`npm run dev` en frontend y backend), servidor Fastify en el puerto 3000 y frontend Vite en el 5173. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: las métricas de la aplicación se recogen en la tabla anterior; no hay datos de tokens por segundo porque la inferencia es externa.

## Comparativa con modelos similares

No disponible. BOB IDE no es un modelo de lenguaje y no existen alternativas directamente comparables en términos de parámetros, contexto o benchmarks. Como referencia cualitativa de entornos con terminal y agente integrado podrían citarse asistentes de código comerciales, pero no se dispone de datos verificables en la información proporcionada para establecer una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo entrenado: carece de pesos, tokenizador y benchmarks; no debe evaluarse como un LLM.
- La calidad de las respuestas del asistente depende por completo de IBM Granite, OpenRouter o WebLLM; el repositorio no controla sesgos ni alucinaciones de esos modelos.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso en red puede requerir la publicación del código modificado, lo que condiciona su adopción en productos comerciales cerrados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No se declaran idiomas soportados ni pipeline de Hugging Face, lo que limita la integración con herramientas estándar del ecosistema.
- La ejecución de comandos de shell desde una interfaz web introduce riesgo de seguridad; la model card menciona aislamiento de directorio y timeout de 30 segundos, pero no se detallan auditorías independientes.
- El límite de 30 segundos por comando impide tareas de larga duración.
- No hay información sobre mantenimiento, hoja de ruta ni soporte del autor más allá de la fecha de actualización del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/bob-ide
- Repositorio GitHub del IDE: https://github.com/SNAPKITTYWEST/bob-ide
- Núcleo sov-kernel-monster: https://github.com/SNAPKITTYWEST/sov-kernel-monster
