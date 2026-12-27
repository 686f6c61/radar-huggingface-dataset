# Xylolabs/Qwen3-VL-4B-Instruct-tt-model

## Resumen
`Xylolabs/Qwen3-VL-4B-Instruct-tt-model` es un paquete de despliegue ("bundle") de Xylolabs que permite ejecutar el modelo multimodal `Qwen/Qwen3-VL-4B-Instruct` de Alibaba Qwen sobre hardware Tenstorrent Blackhole `P150`, usando los runtime `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`. No es un fine-tune de pesos, sino infraestructura de inferencia: un servidor HTTP compatible con la API de OpenAI, con scripts de instalación y gestión de pesos mediante `tt-model-manager`.

El interés radica en su formato de cuantización: los pesos se empaquetan en `bfp4-packed/` (4,14 GB), un esquema de bloque de coma flotante de 4 bits optimizado para los núcleos Tensix de Tenstorrent. El modelo base Qwen3-VL-4B-Instruct pertenece a la familia Qwen3 vision-language, con 4 000 millones de parámetros y licencia Apache-2.0.

El bundle está orientado a servir únicamente texto en esta versión (las entradas de imagen y audio no se enrutan por el endpoint HTTP), con servicio mono-usuario y una longitud de contexto efectiva por defecto de 4 224 tokens, aunque el modelo base soporta contexto mucho mayor. Se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-VL-4B-Instruct); inferencia sobre núcleos Tensix de Tenstorrent Blackhole mediante `ttnn` |
| Parametros totales | 4 000 millones (4B), según el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4 224 tokens por defecto en el bundle (servicio); longitud nativa del modelo base no indicada en la información disponible |
| Tipos de cuantizacion | `bfp4-packed` (float de bloque de 4 bits, 4,14 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream Apache-2.0) |
| Formato de pesos | `bfp4-packed/` alojado en `Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix`, revisión `4d2644895fe2` |
| Hardware objetivo | 1 chip Tenstorrent Blackhole P150 (32 GB GDDR6); perfiles multichip p300 y p300x2 |
| Runtime | `ttnn==0.83.0`, `tensix-runner`, `tensix-kernels`, SFPI 7.96.0 |
| Endpoint | Servidor HTTP compatible con OpenAI |
| Tamaño del paquete de pesos | 4,14 GB |
| Fecha de publicación | 2026-12-20 (última actualización 2026-12-27) |

## Arquitectura y entrenamiento
El modelo base, `Qwen/Qwen3-VL-4B-Instruct`, es un transformer decoder-only de tipo vision-language perteneciente a la generación Qwen3, con 4 000 millones de parámetros y ajuste por instrucciones. En este bundle los pesos no se modifican: se transforman a un formato de cuantización de bloque de 4 bits (`bfp4-packed`) y se cargan en el chip Blackhole para ejecutivo a través de `ttnn==0.83.0`.

La innovación técnica del paquete no está en el entrenamiento, sino en la ejecución: kernels personalizados en `tensix-kernels` y un runtime (`tensix-runner`) que exponen un servidor HTTP compatible con OpenAI, gestionado por `tt-model-manager` (orden `tt-model pull`, `serve`, `check`, `stop`). El pipeline de inferencia no usa MTP (decodificación especulativa multi-token), según la ficha de rendimiento. Los kernels TT-NN se compilan por longitud de prompt en la primera ejecución y se cachean en `.tt-cache`. No hay información sobre el dataset, número de tokens de entrenamiento ni si el modelo base usó RLHF o DPO en la información proporcionada.

## Capacidades
- Generación de texto en el endpoint HTTP en esta configuración del bundle.
- Soporte de tool calling / function calling: existen comandos de verificación (`tt-model check --tools`) y la changelog de 2026-12-27 indica que se conservan las etiquetas de tool en las respuestas.
- Capacidades del modelo base Qwen3-VL-4B-Instruct: razonamiento, código, matemáticas y visión (el bundle no enruta imagen ni audio por HTTP).
- Multilingüe según el modelo base (idiomas exactos no disponibles en la información).
- Orientado a un único usuario simultáneo (`max_num_seqs: 1`).
- No dispone de modo thinking activado por configuración específica indicada; el model base pertenece a la familia Qwen3 que suele usar etiquetas think, pero la ficha del bundle no lo confirma.

## Casos de uso
- Evaluación de hardware Tenstorrent Blackhole: puesto en marcha rápida con `tt-model pull` y `tt-model serve` para medir throughput (98-126 tokens/s según perfil) y TTFT (88-103 ms) en un entorno real con peticiones batch 1.
- Asistentes locales de bajo consumo: el bundle cabe en un único chip P150 (75-205 W según perfil) y ofrece un servidor compatible con OpenAI para prototipos de chat en entornos con restricciones de consumo energético.
- Pruebas de cuantización bfp4: comparar la calidad y latencia de Qwen3-VL-4B en `bfp4-packed` frente a otros backends (GGUF, safetensors) para validar pérdida de precisión en tareas de texto.
- Integración en pipelines de agentes de código: el soporte de tool calling y los comandos `check --tools` permiten verificar herramientas antes de conectar el endpoint a frameworks de agentes compatibles con la API de OpenAI.
- Prototipado de chatbots mono-usuario: la configuración `max_num_seqs: 1` y 4 224 tokens de contexto encajan en demos interactivas de escritorio o entornos de desarrollo donde no se requiere concurrencia.
- Investigación en inferencia sobre aceleradores no-GPU: el proyecto sirve como referencia para portar modelos Qwen3 a núcleos Tensix y medir la brecha de rendimiento frente a GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Sí se publican métricas de rendimiento del bundle:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | Consumo (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 97,3 | 5 264,8 | 98,00 | 75,3 | 0,765 | 1 chip bfp4-packed (d4096: 81,92) |
| p300 | 512 | 128 | 1 | 102,8 | 4 980,5 | 109,39 | 118,7 | 0,960 | 2 chips bfp4-packed (d4096: 95,80) |
| p300x2 | 512 | 128 | 1 | 88,4 | 5 789,3 | 125,93 | 204,7 | 1,403 | 4 chips bfp4-packed (d4096: 113,82) |

Medido sobre Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decodificación sin MTP, `ttnn 0.83.0`, telemetría hwmon a 4 Hz). La columna `d4096` corresponde a una longitud de secuencia de 4 096 tokens.

## Requisitos de hardware
- VRAM / memoria del acelerador: 4,14 GB de pesos `bfp4-packed` sobre 32 GB GDDR6 del chip Blackhole P150; no es VRAM de GPU convencional.
- GPU: no aplicable; requiere un chip Tenstorrent Blackhole (perfiles p150, p300 o p300x2 según el número de chips disponibles).
- Sistema operativo: Linux x86_64.
- Controlador: TT-KMD >= 2.11.
- Herramientas: `tt-model-manager` (repositorio Tenstorrent), SFPI 7.96.0 (provisto por `install.sh` en el venv del bundle), `ttnn==0.83.0`.
- Despliegue: servidor HTTP compatible con OpenAI mediante `tt-model serve … --port 20000`; no se indica soporte para vLLM, llama.cpp, Ollama o TGI nativos en la información disponible (vLLM aparece solo como etiqueta del modelo).
- Latencia y throughput: TTFT de 88-103 ms y 98-126 tokens/s de generación según perfil y número de chips, con consumo de 75-205 W.
- Compilación inicial: los kernels TT-NN se compilan por longitud de prompt en la primera ejecución (afecta al tiempo de arranque, no a la latencia en régimen).

## Comparativa con modelos similares

En la información disponible no se ofrecen modelos comparables con la misma combinación de hardware (acelerador Tenstorrent) y formato (`bfp4-packed`). Como referencia del modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-tt-model (este) | 4B | 4 224 efectivo en el bundle | Apache-2.0 | Paquete Xylolabs, requiere Blackhole P150 |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | 4B | No indicado en la información | Apache-2.0 | Hugging Face |
| Otros modelos de 4B de la familia Qwen3 | No disponible | No disponible | No disponible | No disponible |

Rendimiento comparativo frente a versiones GPU o CPU no disponible en los materiales consultados.

## Limitaciones y advertencias
- Servicio solo de texto en este bundle: las entradas de imagen y audio no se enrutan por el endpoint HTTP, pese a que el modelo base sea vision-language.
- Servicio mono-usuario (`max_num_seqs: 1`) con contexto por defecto de 4 224 tokens; no apto para cargas concurrentes ni aplicaciones con ventanas de contexto muy largas sin modificar el bundle.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que provoca arranques lentos y consumo de disco adicional.
- Requiere hardware específico (Linux x86_64, chip Tenstorrent Blackhole P150, TT-KMD >= 2.11); no es reproducible sobre GPU, CPU o Apple Silicon.
- Riesgo de alucinación y sesgos inherentes al modelo base Qwen3-VL-4B-Instruct; no se documentan estudios de sesgo en la información disponible.
- Idiomas soportados no documentados en la ficha del bundle.
- Licencia Apache-2.0 compatible con uso comercial, pero los pesos mantienen la licencia upstream; verificar siempre los términos del modelo base en `Qwen/Qwen3-VL-4B-Instruct`.
- Proyecto comunitario independiente no afiliado a Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- Número de descargas y likes en cero en el momento de la consulta: ecosistema muy joven y con poca validación comunitaria; el repositorio se actualizó el 2026-12-27 (corrección de errores en peticiones inválidas y conservación de etiquetas de tool en respuestas).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-tt-model
- Pesos `bfp4-packed`: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
