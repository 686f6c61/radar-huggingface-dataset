# SkootrAI/Qwen4-35B-A3B-Octane-4.0

## Resumen

Qwen4-35B-A3B-Octane-4.0 es una cuantización no oficial del modelo MoE Qwen/Qwen4-35B-A3B, producida por Skootr Refinery y empaquetada en el formato de pesos `.2sw` para el motor de inferencia 2stroke. Reduce el checkpoint original de 113,65 GB en BF16 a 38,44 GB (35,80 GiB) mediante una combinación de cuantización variable de expertos MoE (~4,0 bpw), capas de atención en Q8_0 e INT6 para la tabla PLE de embeddings n-grama.

El modelo mantiene arquitectura MoE con 256 expertos y top-8 activos, e incorpora torre de visión en BF16 y un borrador especulativo MTP de una capa. Es relevante porque permite ejecutar un modelo de 35B con activación de ~3B en GPUs de 32-96 GB (o incluso en memoria unificada de 64-128 GB), con cifras de fidelidad frente a BF16 del 96,17 % medias y throughput decodificado de hasta 533,7 tok/s agregados en RTX PRO 6000 Blackwell.

Es una build multimodal (image-text-to-text) con licencia Apache 2.0, sin afiliación con Alibaba Cloud ni el equipo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), con Linear Attention, Hyper-Connections y tabla PLE n-grama |
| Parametros totales | 35B (según nombre del modelo; cifra exacta no disponible en la ficha) |
| Parametros activos | ~3B (A3B en el nombre; cifra exacta no disponible) |
| Longitud de contexto | No disponible (se prueban prefills hasta 32.768 tokens con QSA) |
| Tipos de cuantizacion | Expertos MoE ~4,0 bpw variable (Octane 4.0), atención/shared experts/head Q8_0, embeddings Q8_0, PLE INT6, visión BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.2sw` (exclusivo de 2stroke; no es GGUF, Safetensors ni MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B base: un transformer MoE con 256 expertos y top-8 activos, capas de atención lineal combinadas con atención estándar, Hyper-Connections y una tabla de Per-Layer Embedding (PLE) n-grama. La build añade una torre de visión en BF16 y un borrador especulativo MTP (Multi-Token Prediction) de una capa para decodificación especulativa.

La cuantización Octane 4.0 aplica precisión variable (~4,0 bpw) sobre los expertos MoE y mantiene Q8_0 en las partes sensibles (atención, expertos compartidos, cabeza de salida, embeddings). No se proporciona información detallada sobre los datos de entrenamiento del modelo base (tokens, composición, fases RLHF/DPO) en la información disponible; esta ficha se limita a describir la build cuantizada.

La fidelidad frente a la referencia BF16 se evalúa con QuantMark sobre 70 prompts y 72.743 tokens puntuados, con una macro fidelidad del 96,17 % (KL medio 0,03903) y una tasa de acuerdo top-1 del 91,52 %.

## Capacidades

- Generación de texto y razonamiento (estado de razonamiento activado por defecto en las pruebas de rendimiento).
- Procesamiento de imagen y texto (pipeline image-text-to-text, con torre de visión incluida en BF16).
- Generación de código (dominio Code evaluado en QuantMark con fidelidad del 97,16 %).
- Capacidad agéntica: dominio Agentic evaluado con fidelidad del 97,35 %, orientado a flujos multi-paso.
- Sesiones multiturno: dominio Multi-turn Sessions evaluado (fidelidad del 87,47 %, el más degradado de los evaluados).
- Multilingüe: dominio evaluado (fidelidad del 95,66 %); lista de idiomas no disponible.
- Decodificación especulativa nativa mediante borrador MTP de una capa.
- Atención dispersa QSA en prefills largos (evaluado hasta 32.768 tokens).
- Compatibilidad con clientes OpenAI a través del servidor `2stroke serve` (endpoint `http://127.0.0.1:8080/v1`, `model: qwen4-35b-a3b`).

## Casos de uso

- **Asistente multimodal en escritorio:** al combinar torre de visión en BF16 con el peso total de 38,44 GB y offload de la tabla PLE a RAM del sistema, puede ejecutarse en equipos con 64 GB de memoria unificada (Apple M1 Ultra arroja 73,5 tok/s en decodificación individual) para tareas de descripción de imágenes, OCR asistido y diálogo multiturno.
- **Atención al cliente con contexto largo:** la arquitectura soporta prefills de hasta 32.768 tokens con QSA sin degradación de throughput (pp16384 = 19.523 tok/s y pp32768 = 19.416 tok/s en RTX PRO 6000 Blackwell), adecuado para hilos largos de conversación.
- **Generación de código en pipelines CI/CD:** la fidelidad de cuantización en el dominio Code (97,16 %) y la compatibilidad con endpoints OpenAI permiten integrarlo en herramientas de revisión, generación de tests o resúmenes de PRs junto con clientes estándar.
- **Agente de automatización multi-paso:** el dominio Agentic puntúa 97,35 % de fidelidad frente a BF16; con soporte de tool calling (heredado del modelo base Qwen4) se puede usar en flujos con invocación de herramientas.
- **Análisis de documentos técnicos (syslogs, legales, científicos):** los holdout canaries puntúan 98,28 % (syslogs), 97,11 % (científico), 96,41 % (legal) y 96,28 % (literario), lo que respalda tareas de resumen y extracción en dominios largos y especializados.
- **Servicio de inferencia en GPU de gama profesional:** con 17,86 GiB en GPU para pesos de texto activos y 15,50 GiB opcionalmente offloadables a RAM, encaja en tarjetas de 32 GB (Radeon AI PRO R9700: 125,3 tok/s) y 96 GB (RTX PRO 6000 Blackwell: 229,8 tok/s y hasta 533,7 tok/s agregados en batch 8).
- **Despliegue embebido en hardware unificado (DGX Spark, Strix Halo):** el modelo con PLE en RAM y offload a disco está pensado para escenarios con memoria unificada de 128 GB; DGX Spark rinde 65,9 tok/s en decodificación individual y 223,4 tok/s agregados con batch 8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica en su lugar métricas de fidelidad de cuantización (QuantMark) frente al modelo BF16:

| Dominio | Fidelidad vs BF16 | KL medio | Tokens puntuados |
|---|---:|---:|---:|
| Prose | 98,37 % | 0,01644 | 5.706 |
| Reasoning | 98,16 % | 0,01862 | 4.248 |
| Agentic | 97,35 % | 0,02690 | 3.235 |
| Code | 97,16 % | 0,02884 | 2.359 |
| Multilingual | 95,66 % | 0,04440 | 4.449 |
| Multi-turn Sessions | 87,47 % | 0,13385 | 5.562 |
| Canaries (syslogs / científico / legal / literario) | 98,28 / 97,11 / 96,41 / 96,28 % | 0,01736 - 0,03792 | 47.184 |
| Global (macro) | 96,17 % | 0,03903 | 72.743 |

Métricas de throughput en 2stroke (`temperature=0`, KV cache `turbo4` 4-bit, prefijo sin cachear):

| Hardware | Prefill (512 / 2048 / 4096) | Decode 1s plain | Decode 1s con spec | Decode 4s / 8s (agregado) |
|---|---:|---:|---:|---:|
| AMD Radeon AI PRO R9700 (32 GB) | 4.649 / 7.794 / 8.245 | 125,3 | 162,4-172,0 | 286,4 / 319,7 |
| AMD Strix Halo iGPU (128 GB unif.) | 1.172 / 1.501 / 1.558 | 51,4 | 62,6-77,5 | 131,3 / 154,1 |
| Apple M1 Ultra (64 GB unif.) | 731 / 912 / 801 | 73,5 | 95,2-98,8 | 145,4 / 173,3 |
| NVIDIA DGX Spark GB10 (128 GB unif.) | 3.596 / 4.805 / 5.210 | 65,9 | 80,8-96,0 | 160,6 / 223,4 |
| NVIDIA RTX PRO 6000 Blackwell (96 GB) | 10.724 / 18.748 / 19.428 | 229,8 | 253,8-327,0 | 467,6 / 533,7 |

## Requisitos de hardware

- VRAM: 17,86 GiB para los pesos de texto activos en GPU; la tabla PLE de 15,50 GiB se puede colocar en VRAM, RAM o disco según el gestor de 2stroke. Checkpoint total en disco: 38,44 GB (35,80 GiB).
- GPU verificadas por el autor: AMD Radeon AI PRO R9700 (32 GB), AMD Strix Halo iGPU (128 GB unificada), Apple M1 Ultra (64 GB unificada), NVIDIA DGX Spark GB10 (128 GB unificada) y NVIDIA RTX PRO 6000 Blackwell (96 GB).
- Cabe en GPU de consumo (32 GB, como la R9700) si la tabla PLE se offloadea a RAM; en GPUs de 24 GB no hay datos publicados que confirmen que quepa con el PLE en VRAM.
- Despliegue: exclusivamente mediante el motor 2stroke (`2stroke pull`, `2stroke chat`, `2stroke serve`); expone API compatible con OpenAI en `/v1` y una interfaz web en `http://127.0.0.1:8080/`. No es compatible con llama.cpp, Ollama, vLLM ni TGI (formatos no soportados).
- Latencia/throughput: ver tabla de benchmarks (por ejemplo, 229,8 tok/s en decodificación individual en RTX PRO 6000 Blackwell y 533,7 tok/s agregados a batch 8; 73,5 tok/s en Apple M1 Ultra).
- Verificación de integridad: `2stroke models verify Qwen4-35B-A3B-Octane-4.0` o `sha256sum Qwen4-35B-A3B-Octane-4.0.2sw` (hash publicado: `07d6f2990465836c025498be3ed9eabe3273cb42f72048535393aa5fccc990d4`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 referencia) | 35B MoE / ~3B activos | No disponible | Safetensors/BF16 | Apache 2.0 | 113,65 GB en disco; referencia de fidelidad 100 % |
| Qwen4-35B-A3B-Octane-4.0 | 35B MoE / ~3B activos | No disponible | `.2sw` (2stroke) | Apache 2.0 | 96,17 % fidelidad vs BF16; 38,44 GB; 17,86 GiB en GPU |
| Alternativas GGUF Q4/Q8 de Qwen4-35B-A3B | Mismos parámetros | No disponible | GGUF | Apache 2.0 | No disponible (sin datos publicados en la información disponible) |

## Limitaciones y advertencias

- La cuantización reduce la calidad: la fidelidad global frente a BF16 es del 96,17 %, pero el dominio Multi-turn Sessions cae al 87,47 % (KL medio 0,13385), lo que puede degradar conversaciones largas.
- Restricción fuerte de motor: el archivo `.2sw` solo funciona en 2stroke. No se puede cargar en llama.cpp, Ollama, vLLM, TGI ni MLX. Supone dependencia de un ecosistema de inferencia poco extendido.
- Licencia Apache 2.0, por lo que el uso comercial está permitido, pero la build no está afiliada ni respaldada por Alibaba Cloud ni por el equipo de Qwen; no debe presentarse como versión oficial del modelo.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta ficha.
- Idiomas soportados no disponibles; la fidelidad en el dominio Multilingual es la segunda más baja (95,66 %), por lo que conviene validar en producción por idioma.
- La longitud de contexto exacta del modelo base no se indica en la ficha; los benchmarks solo demuestran prefills hasta 32.768 tokens con QSA.
- El throughput de decodificación especulativa depende de la tasa de aceptación del borrador y varía por tarea.
- La tabla PLE (15,50 GiB) se offloadea a RAM/disco si no cabe en VRAM; olvidar configurarlo puede provocar caídas de rendimiento o errores de memoria.
- Sin resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados, lo que dificulta comparar de forma directa con otras builds.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SkootrAI/Qwen4-35B-A3B-Octane-4.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio 2stroke: https://github.com/SkootrAI/2stroke
- Script de instalación de 2stroke: https://skootr.ai/2stroke.sh
- Skootr: https://skootr.ai
