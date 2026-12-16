# qualcomm/Cosmos-Reason2-2B

## Resumen

Cosmos-Reason2-2B es un modelo de lenguaje y vision (VLM) orientado a razonamiento fisico, desarrollado originalmente por NVIDIA y distribuido en este repositorio por Qualcomm en una version pre-exportada y optimizada para dispositivos con chips Snapdragon. El modelo esta construido sobre Qwen3-VL y esta disenado para "physical AI": comprender imagenes y video y razonar sobre espacio, tiempo y fisica.

Este repositorio concreto no contiene los pesos en formato estandar de PyTorch para servidor, sino artefactos pre-exportados para el runtime GenieX de Qualcomm (incluido un GGUF Q4_K_M de terceros) y la libreria Qualcomm AI Hub Models para compilar y perfilar el modelo en hardware Qualcomm. Su relevancia radica en que permite ejecutar un VLM de razonamiento de 2.000 millones de parametros en movil, con velocidades de entre 12 y 49 tokens por segundo segun la longitud de contexto en un Snapdragon 8 Elite Gen 5.

La ficha se centra en la informacion disponible en la model card y en los resultados de busqueda proporcionados; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basado en Qwen3-VL, con Grouped Query Attention (GQA) y activacion SwiGLU |
| Parametros totales | 2B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 4096 tokens en los benchmarks publicados (512 y 4096 evaluados) |
| Tipos de cuantizacion | q4_k_m (GGUF) en los artefactos pre-exportados; exportacion personalizada via Qualcomm AI Hub Models |
| Idiomas soportados | Ingles |
| Licencia | Other (NVIDIA Open Model License para la implementacion original) |
| Formato de pesos | Artefactos pre-exportados para GenieX / llama.cpp (GGUF Q4_K_M); exportacion via Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

El modelo es un transformer vision-lenguaje derivado de Qwen3-VL, con Grouped Query Attention (GQA) y activacion SwiGLU, tal como se indica en la model card. Esta pensado para entrada multimodal (imagen y video) y para razonar sobre relaciones espaciales, temporales y fisicas, lo que la model card denomina "physical AI" o "embodied reasoning".

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la arquitectura base y del pipeline de exportacion/optimizacion de Qualcomm (compilacion y perfilado con Qualcomm AI Hub Workbench y despliegue con el runtime GenieX). La referencia academica citada es el paper Cosmos-Reason1 (arXiv:2503.15558), que describe la linea de modelos de razonamiento fisico de NVIDIA.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y video.
- Razonamiento sobre espacio, tiempo y fisica (physical AI / embodied reasoning).
- Comprension de video, segun la descripcion del modelo original de NVIDIA.
- Generacion de texto en ingles.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo thinking, audio ni agentes multi-paso.

## Casos de uso

- Inspeccion visual en movil: el modelo puede analizar imagenes capturadas por la camara de un telefono Snapdragon y responder preguntas sobre objetos, posiciones y relaciones espaciales, aprovechando su naturaleza VLM y su despliegue on-device.
- Analisis de video en tiempo real en dispositivos edge: con contextos de hasta 4096 tokens y velocidades de 12 a 49 tokens/s en Snapdragon 8 Elite Gen 5, es adecuado para tareas de comprension de escenas en robotica ligera o wearables.
- Asistencia en robotica y sistemas embebidos: el enfoque en razonamiento fisico (espacio, tiempo, fisica) lo hace util para interpretar el entorno en plataformas con recursos limitados.
- Prototipado de aplicaciones de IA generativa en Android: al estar empaquetado para GenieX y llama.cpp (GGUF Q4_K_M), permite integrar un VLM en apps Android sin infraestructura de servidor.
- Evaluacion de modelos en hardware Qualcomm: la libreria Qualcomm AI Hub Models permite compilar, perfilar y medir el rendimiento en chipsets concretos, util para equipos que validan despliegues on-device.
- Filtrado y descripcion de contenido visual en el dispositivo: generacion de descripciones o respuestas sobre imagenes sin enviar datos a la nube, lo que reduce latencia y mejora la privacidad.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento (Response Rate, tokens por segundo) en Snapdragon 8 Elite Gen 5 For Galaxy Mobile con runtime GENIEX_LLAMACPP y precision q4_k_m:

| Contexto | Response Rate (tokens/s) |
|---|---|
| 512 | 44,23 |
| 512 | 42,13 |
| 512 | 49,37 |
| 4096 | 12,79 |
| 4096 | 27,27 |
| 4096 | 26,38 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2B parametros en Q4_K_M el peso ronda los 1,5-2 GB, pero no se confirma en la informacion.
- GPU recomendadas: el repositorio esta orientado a chipsets Qualcomm Snapdragon (probado en Snapdragon 8 Elite Gen 5 For Galaxy Mobile); no se documentan GPU de servidor (A100, H100, RTX 4090).
- Cabe en consumer GPU: no disponible; el foco es movil/edge, no GPU de escritorio.
- Opciones de despliegue: runtime GenieX (via GenieX quickstart), llama.cpp (formato GGUF Q4_K_M), y exportacion personalizada con Qualcomm AI Hub Models.
- Latencia y throughput: 44-49 tokens/s con contexto de 512 y 12-27 tokens/s con contexto de 4096 en Snapdragon 8 Elite Gen 5 (runtime GENIEX_LLAMACPP, q4_k_m).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos-Reason2-2B (Qualcomm) | 2B | Hasta 4096 (evaluado) | VLM de razonamiento fisico, on-device | Other (NVIDIA Open Model License) | Hugging Face (pre-exportado Qualcomm) |
| Cosmos-Reason2-2B (NVIDIA) | 2B | no disponible | VLM de razonamiento fisico | NVIDIA Open Model License | Hugging Face (nvidia/Cosmos-Reason2-2B) |
| Qwen3-VL (base) | no disponible | no disponible | VLM generalista | no disponible | no disponible |

La comparativa se limita a la implementacion original de NVIDIA y al modelo base Qwen3-VL citado en la model card; no se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como VLM de 2B, cabe esperar errores en tareas de percepcion fina, pero no hay datos publicados.
- Limitaciones de contexto o idioma: solo ingles; contexto evaluado hasta 4096 tokens, con caida notable de throughput al pasar de 512 a 4096.
- Restricciones de licencia: la licencia es "other" (NVIDIA Open Model License). La model card prohibe explicitamente usos como acceso a servicios esenciales, administracion de justicia, reconocimiento de emociones, sistemas biometricos, educacion, gestion laboral, scoring social, fuerzas de seguridad, infraestructura critica, control migratorio, policia predictiva, identificacion biometrica remota en espacios publicos, sistemas de recomendacion en redes sociales, scraping de imagenes faciales y manipulacion subliminal.
- Caveats para produccion: el repositorio esta optimizado para hardware Qualcomm y no para servidores GPU; el artefacto GGUF Q4_K_M enlazado pertenece a un repositorio de terceros (apolo13x), no al autor original; la version de SDK de Qualcomm no aparece en la tabla de descargas; la fecha de creacion del repositorio (2026-12-16) es posterior a la fecha actual, lo que conviene verificar antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Cosmos-Reason2-2B
- Implementacion original de NVIDIA: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Paper Cosmos-Reason1: https://arxiv.org/abs/2503.15558
- Libreria Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/cosmos_reason2_2b
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/cosmos_reason2_2b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- GenieX quickstart: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- GGUF Q4_K_M (terceros): https://huggingface.co/apolo13x/Cosmos-Reason2-2B-GGUF/resolve/main/Cosmos-Reason2-2B-Q4_K_M.gguf
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
- Comunidad AI Hub Slack: https://aihub.qualcomm.com/community/slack
- Contacto: ai-hub-support@qti.qualcomm.com
