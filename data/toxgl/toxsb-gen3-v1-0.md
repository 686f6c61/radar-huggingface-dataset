# ToxGl/ToxSB-Gen3-v1.0

## Resumen
ToxSB-Gen3-v1.0 es un modelo multimodal de tipo image-text-to-text desarrollado por ToxGl, especializado en frontend, interfaz web y vision aplicada a UI. Se presenta como el miembro multimodal de la familia ToxSB v1.0, un conjunto de modelos open-weights de entre 5,34B y 9,08B de parametros, derivado del modelo base Qwen/Qwen3.5-4B mediante ajuste fino y publicado con licencia Apache 2.0.

Segun los metadatos del Hub, el checkpoint contiene 7.947.272.944 parametros (en adelante, aproximadamente 7,95B), ocupa 15,9 GB en el repositorio y combina pesos en safetensors con codigo personalizado que requiere `trust_remote_code=True`. Su propuesta de valor es mejorar tareas de generacion de interfaces a partir de capturas de pantalla, auditoria de accesibilidad y calidad frontend, manteniendo a la vez el rendimiento del modelo base en vision general y benchmarks de codigo.

Su relevancia actual radica en que ofrece una alternativa compacta (ejecutable en GPUs de consumo desde 6 GB de VRAM mediante cuantizacion nativa) para pipelines de prototipado de UI y agentes de desarrollo, aunque con limitaciones importantes de ecosistema: no existe soporte para GGUF, llama.cpp ni Ollama y el despliegue depende de su propio motor `toxsb` o de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen/Qwen3.5-4B (detalle interno no disponible) |
| Parametros totales | 7.947.272.944 (~7,95B) |
| Parametros activos | No es MoE (no aplica; no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, INT8 (W8A16 nativo), INT4 mixto (INT4/INT8 g64), INT4 g32, INT4 g64, NF4 (GPU legacy sm < 8.0); vision cuantizable en INT8 |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (codigo personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y anade capacidades multimodales de imagen a texto, orientadas especificamente a UI y frontend. El pipeline declarado en el Hub es `image-text-to-text` y el checkpoint incluye `custom_code`, lo que implica que la implementacion del modelo debe cargarse con `trust_remote_code=True` en `AutoModelForImageTextToText`. Los metadatos no proporcionan detalles sobre el numero de capas, dimensiones de atencion, mecanismo de fusion de vision ni si la arquitectura del backbone emplea atencion estandar o alguna variante hibrida.

No se publica informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el ajuste se orienta a tareas de frontend y vision de UI y que se preservan los benchmarks generales del modelo base. El autor afirma que las metricas se midieron en BF16 puro bajo harnesses y presupuestos de tokens identicos al modelo base, con logs publicados en el repositorio de GitHub `ToxGL/toxsb/benchmarks`. No se describen innovaciones tecnicas especificas mas alla de un motor propio de inferencia con cuantizacion nativa automatica por VRAM (`--quant auto`) y soporte de modo de pensamiento (`enable_thinking=True` en la plantilla de chat).

## Capacidades
- Generacion de texto y conversacion multimodal imagen-texto (pipeline `image-text-to-text`).
- Generacion de codigo frontend: HTML semantico, CSS y Tailwind, orientado a componentes accesibles y responsivos.
- Interpretacion de capturas de pantalla para reconstruir interfaces (`Screenshot-to-UI`).
- Auditoria de calidad frontend y accesibilidad WCAG (segun su evaluacion con Playwright).
- Razonamiento paso a paso mediante modo de pensamiento activable en la plantilla de chat (`enable_thinking`).
- Capacidades generales de vision (VQA) mantenidas respecto al modelo base.
- Idiomas: ingles y ruso (no se declara espanol).
- Integracion con harnesses de agentes de codigo: la CLI `toxsb config` soporta hermes, opencode, cline, roo, continue y aider.
- Servidor local compatible con OpenAI (`toxsb serve gen3`) con streaming HTTP SSE.
- Tool calling / function calling: no se confirma explicitamente en la informacion disponible.

## Casos de uso
- Generacion de interfaces a partir de capturas: el modelo puede recibir una imagen de una pantalla y generar el HTML/CSS equivalente, una tarea en la que el autor reporta 23/24 aciertos frente a 14/24 del base.
- Prototipado rapido de componentes UI: solicitar secciones como tablas de precios o formularios accesibles con navegacion por teclado, dado su entrenamiento especifico en Tailwind y HTML semantico.
- Auditoria de accesibilidad en pipelines de desarrollo: analizar capturas o el DOM renderizado para detectar incumplimientos WCAG, aprovechando la evaluacion reportada con Playwright.
- Agentes de codigo asistido en IDE: integrarlo como backend OpenAI-compatible en herramienta como aider, cline o continue para tareas de frontend dentro de un flujo de edicion local.
- Revision visual de regresiones en CI: procesar capturas de despliegue para detectar problemas de layout o accesibilidad antes de publicar, aunque requerira infraestructura GPU propia.
- Asistencia en entornos con GPU de consumo: con cuantizacion INT4 cabe en GPUs de 6-8 GB (3060, 4050 Laptop, 3070, 4060 8G), lo que permite ejecutar el modelo en estaciones de trabajo personales para tareas de desarrollo frontend.
- Generacion de codigo general con guardrails de HumanEval+/McEval-C: el autor reporta 141/164 y 31/50, por lo que puede usarse como asistente de codigo multilingue (ingles/ruso) en tareas moderadas.

## Benchmarks y rendimiento
Resultados publicados por el autor, medidos en BF16 puro con harnesses y presupuestos de tokens identicos al modelo base:

| Benchmark | Qwen3.5-4B (base) | ToxSB Gen 3 v1.0 | Delta / notas |
|---|---:|---:|---|
| Screenshot-to-UI (24) | 14/24 (58,3%) | 23/24 (95,8%) | +9 / -0 (p = 0,0039) |
| Frontend Anti-Slop (auditoria Playwright) | 51,0% | 62,5% | +16 / -5 (p = 0,0266) |
| WCAG Accessibility (auditoria DOM Playwright) | 36,5% | 51,0% | +20 / -6 (p = 0,0094) |
| General Vision 40 (guardia VQA) | 40/40 (100,0%) | 40/40 (100,0%) | Vision general preservada |
| HumanEval+ (guardia 4096t) | 136/164 | 141/164 (86,0%) | Precision de generacion previa preservada |
| McEval-C (guardia 4096t) | 22/50 | 31/50 (62,0%) | Precision de generacion previa preservada |

Throughput de referencia en una RTX 3080 10GB (Windows nativo, SSE HTTP en vivo), medido sobre el modelo hermano Gen 4; el autor indica que Gen 3 rinde igual o mas rapido con 0,6-2,3 GB menos de VRAM:

| Clase de VRAM | Modo `--quant auto` | Huella de pesos Gen 3 | Velocidad de referencia |
|---|---|---:|---|
| 6 GB | int4 (INT4 g64 + INT8 lm_head) | ~5,7 GB (~5,1 GB con `--quant-vision`) | 86,5-97,8+ tok/s |
| 8 GB | int4_g32 | ~6,1 GB | ~80-90+ tok/s |
| 10-12 GB | int4_mixed | ~6,7 GB | 70,3-75,2+ tok/s |
| 16 GB | int8 (W8A16 + BF16 lm_head y vision) | ~9,3 GB | ~55-75+ tok/s |
| 24+ GB | bf16 | ~15,9 GB | Throughput CUDA-Graph nativo |

No se han publicado resultados de otros benchmarks habituales (MMLU, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia segun cuantizacion nativa: ~5,7 GB en INT4 (g64), ~6,1 GB en INT4 g32, ~6,7 GB en INT4 mixto, ~9,3 GB en INT8 y ~15,9 GB en BF16.
- GPU recomendadas por perfil: 6 GB (RTX 3060, RTX 4050 Laptop), 8 GB (RTX 3070, RTX 4060 8G), 10-12 GB (RTX 3080 10G, RTX 3060 12G, RTX 4070 12G), 16 GB (RTX 4060 Ti 16G, RTX 4080, RTX 5080), 24+ GB (RTX 3090, RTX 4090, RTX 5090, A100).
- Cabe en GPU de consumo: si, desde una RTX 3060 o RTX 4050 Laptop con 6 GB usando `--quant auto` (INT4); en GPUs legacy `sm < 8.0` (RTX 20xx) se requiere `pip install 'toxsb[legacy-gpu]'` para habilitar NF4 (~5,7 GB).
- Opciones de despliegue: servidor local propio `toxsb serve gen3` (compatible con OpenAI) o `transformers` con `AutoModelForImageTextToText` y `trust_remote_code=True`. No hay soporte para GGUF, llama.cpp, Ollama ni TGI segun la model card.
- Plataformas verificadas: NVIDIA CUDA en Windows nativo (sin WSL) y Linux; AMD ROCm y Apple Silicon MPS marcados como experimentales.
- Latencia y throughput: 86,5-97,8+ tok/s en 6 GB com INT4 y ~55-75+ tok/s en 16 GB con INT8, medidos en una RTX 3080 10GB sobre Gen 4 (Gen 3 igual o mas rapido). No se dan datos de latencia de vision.

## Comparativa con modelos similares
No se dispone de comparativas publicadas frente a otros modelos especializados en screenshot-to-UI. Como referencia directa, el propio autor compara con el modelo base:

| Modelo | Parametros | Contexto | Screenshot-to-UI | HumanEval+ (4096t) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | 14/24 (58,3%) | 136/164 | Apache 2.0 | Hugging Face |
| ToxSB Gen 3 v1.0 | 7,95B | no disponible | 23/24 (95,8%) | 141/164 (86,0%) | Apache 2.0 | Hugging Face |

Otras alternativas de la misma categoria (modelos multimodales compactos para UI/frontend) no se especifican en la informacion disponible.

## Limitaciones y advertencias
- Techo de conocimiento general: el autor indica que el conocimiento no relacionado con codigo sigue cerca de Qwen/Qwen3.5-4B, por lo que es un modelo especializado y no un generalista mejorado.
- No hay compatibilidad con GGUF, llama.cpp ni Ollama; el despliegue debe hacerse con `toxsb serve` o `transformers` con `trust_remote_code=True`, lo que limita la portabilidad y anade dependencia de codigo de terceros.
- Solo se declaran ingles y ruso; no se garantiza un buen rendimiento en espanol.
- Soporte experimental en AMD ROCm y Apple Silicon MPS; verificado unicamente en NVIDIA CUDA (Windows nativo y Linux).
- Riesgo de alucinacion: no se documenta, pero al ser un modelo ajustado sobre un backbone de 4B para tareas especificas debe validarse en produccion, especialmente en generacion de codigo y auditorias de accesibilidad.
- Restricciones de nombre: la denominacion `ToxSB` esta reservada a las versiones oficiales de ToxGL; derivados y merges deben usar otro nombre y solo indicar "based on ToxSB".
- Los benchmarks publicados son mediciones del propio autor, con conjuntos pequenos (24 y 40 tareas, 164 y 50 ejemplos de codigo), por lo que las conclusiones deben tomarse con cautela estadistica.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion (`LICENSE`, `NOTICE`) y acreditar el modelo base Qwen/Qwen3.5-4B.
- El tamano de repo (15,9 GB) y el requisito de codigo personalizado implican descargas pesadas y un entorno de ejecucion mas delicado que checkpoints estandar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen3-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de inferencia y evaluacion: https://github.com/ToxGL/toxsb
- Logs de benchmarks: https://github.com/ToxGL/toxsb/tree/main/benchmarks
- Familia de modelos ToxSB: https://huggingface.co/ToxGl
