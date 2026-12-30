# Xylolabs/Cosmos3-Nano-tt-model

## Resumen

Cosmos3-Nano-tt-model es un paquete de despliegue, publicado por Xylolabs, que permite ejecutar el modelo base nvidia/Cosmos3-Nano sobre hardware Tenstorrent Blackhole, en concreto sobre un chip P150 y en configuraciones de hasta cuatro chips (p300 y p300x2). No se trata de pesos nuevos en sentido estricto, sino de un bundle con scripts, manifiesto y pesos ya cuantizados en formato bfp8 empaquetado: los pesos reales se descargan desde el repositorio hermano Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix (carpeta `text-bfp8-packed/`, 9,88 GB). El paquete se integra con tt-model-manager y expone un servidor HTTP compatible con la API de OpenAI gestionado por tensix-runner y tensix-kernels sobre ttnn 0.83.0. La relevancia de esta ficha radica en que documenta la única vía conocida para llevar Cosmos3-Nano a aceleradores Blackhole sin GPU de NVIDIA, con métricas de rendimiento publicadas por el autor para distintos perfiles de chip. La arquitectura, el número de parámetros y el contexto nativo del modelo base no se detallan en la información proporcionada; el servidor limita la longitud de modelo a 4.224 tokens por solicitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un bundle de despliegue sobre el modelo base nvidia/Cosmos3-Nano) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (límite del servidor: `max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 empaquetado (`text-bfp8-packed`) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 para los pesos (heredada de nvidia/Cosmos3-Nano); Apache-2.0 para scripts y manifiesto del bundle |
| Formato de pesos | bfp8 empaquetado, distribuido en tensix-runner / tensix-kernels sobre ttnn 0.83.0 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo base Cosmos3-Nano. El paquete de Xylolabs es una capa de despliegue: los pesos originales se han convertido a bfp8 y empaquetado para los bloques Tensix de Blackhole, y se ejecutan mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`. El bundle incluye `install.sh`, que aprovisiona SFPI 7.96.0 en el entorno virtual si es necesario, y las versiones de los kernels quedan fijadas por commit en ese script. El servidor es de solicitud única (`max_num_seqs = 1`) y la primera ejecución compila los kernels TT-NN por longitud de prompt en la caché `.tt-cache`. También se menciona que el modelo soporta tool calling y que las llamadas a herramientas conservan los tipos de los argumentos, así como que el streaming mantiene las listas y oculta las cadenas de parada. No se refieren datos sobre número de tokens de entrenamiento, composición del corpus, RLHF ni DPO.

## Capacidades

- Generación de texto en un servidor HTTP compatible con la API de OpenAI.
- Tool calling y function calling, con conservación de tipos en los argumentos según el changelog del 30 de diciembre de 2026.
- Streaming de respuestas con listas preservadas y cadenas de parada suprimidas.
- Modo de razonamiento paso a paso si el modelo base lo expone; la información proporcionada no detalla si emplea etiquetas think.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión, audio o matemáticas: no disponibles en la información proporcionada.
- Verificación integrada con `tt-model check` y `tt-model check --tools`.

## Casos de uso

- Servidor local de chat y generación de texto en una QuietBox 2: se despliega con `tt-model serve` y se consume desde clientes compatibles con OpenAI; es adecuado porque todo el pipeline reside en hardware Tenstorrent Blackhole sin dependencia de CUDA.
- Flujos de tool calling en agentes: el paquete expone las llamadas a herramientas con tipos preservados y se puede validar con `tt-model check --tools`, encajando en pipelines de automatización que invocan funciones desde el modelo.
- Evaluación comparativa hardware versus software: el perfil de rendimiento publica TTFT, tokens por segundo y vatios para p150, p300 y p300x2, lo que permite elegir la configuración de chips según presupuesto energético y latencia.
- Prototipado de latencia baja con contexto medio: con un límite de 4.224 tokens y `max_num_seqs = 1`, encaja en cargas de trabajo de una sola solicitud que priman la determinación de la latencia inicial (TTFT entre 72,9 y 146,6 ms según chips).
- Integración en CI/CD de placas Tenstorrent: la primera ejecución compila los kernels por longitud de prompt, de modo que se pueden precalentar los kernels y validar el estado del servidor en una etapa previa.
- Investigación de cuantización bfp8 sobre Tensix: el bundle sirve de referencia para estudiar la divergencia KL y la precisión de respuestas mencionadas en el repositorio de pesos, comparando comportamiento de cuantización en hardware específico.
- Migración de cargas desde GPU a Blackhole: el equivalencias de TTFT y throughput permiten decidir qué perfiles de chips sustituyen a un servidor GPU para modelos del tamaño de Cosmos3-Nano.

## Benchmarks y rendimiento

Los únicos datos de rendimiento proporcionados son mediciones de servicio del bundle, realizadas en una QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con ISL = 512 y OSL = 128:

| Perfil | Chips | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Vatios | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 1 | 146,6 | 3.492,8 | 51,16 | 80,1 | 1,483 | Text bfp8 empaquetado; dice d4096: 44,94 |
| p300 | 2 | 1 | 104,1 | 4.918,8 | 83,99 | 154,5 | 1,727 | Text bfp8 empaquetado; dice d4096: 74,93 |
| p300x2 | 4 | 1 | 72,9 | 7.020,4 | 97,80 | 249,6 | 2,435 | Text bfp8 empaquetado; dice d4096: 87,86 |

No se publican en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K. Para medidas de divergencia KL y precisión de respuestas, el README remite al repositorio Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix.

## Requisitos de hardware

- Hardware obligatorio: una o varias tarjetas Blackhole (perfiles p150, p300 o p300x2), con Linux x86_64 y TT-KMD igual o superior a 2.11.
- Los pesos ocupan 9,88 GB en bfp8 empaquetado, por lo que el chip o la configuración de chips ha de tener al menos esa capacidad de memoria y espacio para las cachés TT-NN.
- Configuraciones recomendadas: p150 para despliegue de un chip con 51,16 tok/s de generación; p300 para 83,99 tok/s y hasta 4.918,8 tok/s de procesado de prompt; p300x2 para 97,80 tok/s con TTFT de 72,9 ms.
- No es un modelo ejecutable en GPU de consumo: la vía de despliegue es Tenstorrent Blackhole; no se lista soporte para RTX 4090, A100 ni H100.
- Despliegue gestionado con tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`); el servidor utiliza ttnn 0.83.0 y expone API compatible con OpenAI, no vLLM ni llama.cpp directamente, aunque las etiquetas del repositorio mencionan vllm.
- La primera ejecución compila kernels por longitud de prompt en `.tt-cache`; conviene precargar las longitudes que se vayan a usar.
- Consumo energético medido: 80,1 W en p150, 154,5 W en p300 y 249,6 W en p300x2, con eficiencia de 1,483, 1,727 y 2,435 J/token respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-tt-model | no disponible | 4.224 tokens (servidor) | Blackhole p150/p300/p300x2 | Hasta 97,80 tok/s de generación en p300x2 | openmdw-1.1 (pesos), Apache-2.0 (bundle) | Hugging Face, bundle tt-model |
| nvidia/Cosmos3-Nano | no disponible | no disponible | GPU NVIDIA | no disponible | openmdw-1.1 | Hugging Face |
| Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix | no disponible | no disponible | Blackhole (pesos bfp8) | Repositorio de pesos; incluye KL y precisión de respuestas | no disponible en la información | Hugging Face |

No se dispone en la información proporcionada de alternativas de la misma categoría con datos comparables de parámetros, contexto o benchmarks. Las diferencias verificables entre estos repositorios son el soporte de hardware y el rol de cada paquete: nvidia/Cosmos3-Nano es el modelo base, Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix contiene los pesos ya convertidos y Xylolabs/Cosmos3-Nano-tt-model es el bundle de ejecución con servidor HTTP.

## Limitaciones y advertencias

- Sesgo conocido: no disponible en la información proporcionada.
- Riesgo de alucinación: no se publica información al respecto; al tratarse de un modelo de texto generativo se recomienda evaluar precisión en el dominio de uso.
- Contexto limitado a 4.224 tokens en el servidor y `max_num_seqs = 1`; no apto para cargas concurrentes sin cola externa.
- Idiomas soportados no disponibles; no se garantiza calidad multilingüe fuera del idioma principal del modelo base.
- Licencia de pesos openmdw-1.1, heredada de nvidia/Cosmos3-Nano; revise `LICENSE-MODEL` antes de uso comercial. Los scripts del bundle son Apache-2.0.
- Hardware altamente específico: Blackhole P150 o superior, Linux x86_64 y TT-KMD 2.11 o superior; no hay ruta documentada para GPU de consumo.
- La primera petición con una longitud de prompt nueva provoca compilación de kernels TT-NN, con latencia añadida.
- Los pesos se descargan por separado desde Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix (commit 71c04192441a); hay que asegurar la disponibilidad de ese repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- Las funcionalidades de tool calling y streaming requirieron una actualización del bundle el 30 de diciembre de 2026; utilice la versión más reciente.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Cosmos3-Nano-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Guía de ejecución del autores: https://modelzoo.xylolabs.com/m/cosmos3-nano-tt-model/
- Gestor de modelos: https://github.com/tenstorrent/tt-model-manager
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repositorio BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
