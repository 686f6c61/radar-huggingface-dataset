# Uzhi-AI/Uzhi-OCR-Luma-3.1

## Resumen

Uzhi-OCR Luma 3.1 es un modelo de vision-lenguaje (VLM) ultracompacto especializado en el parseo de documentos, desarrollado por Uzhi AI (优智科技). Con 0,85 mil millones de parametros y un peso de 1,7 GB en BF16, realiza el parseo completo de paginas de documento en una sola pasada: orden de lectura, texto, tablas en HTML, formulas en LaTeX, graficos y estructura de maquetacion, sin necesidad de detectores de layout externos, etapas de recorte ni adaptadores LoRA.

El modelo se construye sobre la arquitectura abierta Apache-2.0 OvisOCR3 (clase `Qwen3_5ForConditionalGeneration`) y se distribuye bajo licencia Apache-2.0, lo que lo hace atractivo para integracion comercial sin fricciones. Su principal reclamo tecnico es la portabilidad de pesos: el mismo checkpoint corre de forma nativa tanto en GPUs NVIDIA CUDA (mediante vLLM) como en NPUs Huawei Ascend 910B (mediante vllm-ascend), sin parches personalizados ni conversion de pesos.

Es relevante ahora porque cubre el caso de uso de digitalizacion documental masiva (PDF a Markdown estructurado) con un modelo lo bastante pequeno para desplegarse en hardware modesto, incluyendo aceleradores no-NVIDIA, y con una ventana de contexto de 28.672 tokens que permite procesar paginas densas en una unica pasada. Existe un modelo hermano de dos etapas, Uzhi-OCR Prism 3.1 (1,2B), para quien prefiera ese enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (clase `Qwen3_5ForConditionalGeneration`, base OvisOCR3) |
| Parametros totales | 852.985.920 (0,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 28.672 tokens (`--max-model-len 28672`) |
| Tipos de cuantizacion | BF16 nativo; el repo distribuye safetensors BF16 (no se listan otras cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, `model.safetensors` de 1.706.030.496 bytes) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de vision-lenguaje de tipo transformer construida sobre OvisOCR3, una base abierta Apache-2.0 de la clase `Qwen3_5ForConditionalGeneration`. El pipeline es `image-text-to-text`: la imagen de la pagina se codifica y el modelo genera directamente la representacion estructurada del documento (Markdown con tablas HTML y formulas LaTeX) en una unica pasada autoregresiva, sin etapas intermedias de deteccion de layout ni recorte de regiones.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente indica que el modelo se desarrollo sobre OvisOCR3 y que no se incluyeron muestras de OmniDocBench en los datos de entrenamiento de Uzhi AI, lo que sugiere una evaluacion con ese benchmark sin contaminacion de datos. Como innovacion destacable, el mismo conjunto de pesos funciona sin conversion en CUDA (vLLM) y en Ascend 910B (vllm-ascend v0.23.0+), con soporte de prefix caching para acelerar peticiones repetidas.

## Capacidades

- Parseo de documentos de pagina completa en una sola pasada (single-pass), sin detectores de layout externos.
- Extraccion de texto respetando el orden de lectura.
- Conversion de tablas a HTML estructurado.
- Reconocimiento de formulas matematicas y su salida en LaTeX.
- Interpretacion de graficos y estructura de maquetacion del documento.
- Generacion de Markdown estructurado a partir de PDFs e imagenes.
- Pipeline conversacional de imagen-texto a texto (`image-text-to-text`, `conversational`).
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): vision de documentos; no se documenta modo thinking ni audio.

## Casos de uso

- Digitalizacion masiva de PDF a Markdown: el modelo convierte paginas completas en Markdown estructurado en una sola pasada, adecuado para ingerir corpus documentales en pipelines de RAG o bases de conocimiento.
- Extraccion de tablas financieras o tecnicas: al generar tablas en HTML, se pueden parsear directamente a estructuras de datos para analitica sin post-procesado de layout.
- Conversion de articulos cientificos con formulas: la salida en LaTeX permite reutilizar ecuaciones en publicaciones, wikis o repositorios tecnicos.
- Procesamiento en infraestructura no-NVIDIA: al correr nativamente en Ascend 910B sin conversion de pesos, encaja en despliegues con NPUs Huawei donde otros modelos requieren portado manual.
- Servicio de OCR como API interna: con vLLM y prefix caching, se puede exponer un endpoint de parseo documental de baja huella (1,7 GB de pesos) para equipos de desarrollo.
- Digitalizacion de documentos bilingues ingles-chino: util para organizaciones que manejan documentacion en ambos idiomas con una sola instancia del modelo.
- Automatizacion de ingesta documental en flujos CI/CD: el CLI `uzhi-ocr-luma parse` permite integrar el parseo en scripts y pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones oficiales se publicaran una vez verificadas de forma independiente y listadas por los mantenedores del benchmark (OmniDocBench).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB solo para pesos en BF16; con overhead de KV cache y contexto de 28.672 tokens, el consumo real es mayor y no se especifica en la informacion disponible.
- GPU recomendadas: NVIDIA CUDA mediante vLLM; NPU Huawei Ascend 910B mediante vllm-ascend v0.23.0+.
- Cabe en GPU de consumo: por tamano de pesos (1,7 GB) es plausible en GPUs consumer con suficiente VRAM para el contexto completo, aunque no se confirma oficialmente en la informacion disponible.
- Opciones de despliegue: vLLM (CUDA) y vllm-ascend (Ascend), con `--dtype bfloat16 --max-model-len 28672 --enable-prefix-caching`; CLI `uzhi-ocr-luma` con `--vllm-url`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Configuracion de decodificacion recomendada: `temperature=0.0`, `max_tokens=8192`, prompts integrados en `prompts/` (por defecto `prompts/document_markdown.txt`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-OCR Luma 3.1 | 0,85B | 28.672 | Parseo single-pass | Apache-2.0 | HF, ModelScope, GitHub |
| Uzhi-OCR Prism 3.1 | 1,2B | no disponible | Parseo en dos etapas | no disponible | HF |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el modelo hermano Uzhi-OCR Prism 3.1 (1,2B, enfoque de dos etapas). No se dispone de datos de rendimiento para comparar con otros modelos de OCR documental.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir texto o estructuras no presentes en la imagen, especialmente en documentos de baja calidad.
- Sin benchmarks publicados ni verificados de forma independiente; el rendimiento real no esta cuantificado oficialmente.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso, por lo que no debe asumirse su uso como agente.
- La ventana de contexto de 28.672 tokens limita el tamano de pagina o documento procesable en una sola pasada.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar las condiciones de la arquitectura base OvisOCR3 y de los datos de entrenamiento antes de un despliegue en produccion.
- El despliegue en Ascend requiere vllm-ascend v0.23.0 o superior; versiones anteriores no estan soportadas segun la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.1
- GitHub: https://github.com/Uzhi-AI/Uzhi-OCR-Luma-3.1
- ModelScope: https://modelscope.cn/models/Uzhi-AI/Uzhi-OCR-Luma-3.1
- Modelo hermano Uzhi-OCR Prism 3.1: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Prism-3.1
