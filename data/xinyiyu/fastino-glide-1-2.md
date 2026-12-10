# XinyiYu/Fastino-GLiDE-1.2

## Resumen

GLiDE V1.2 es un modelo de decisión desarrollado por Fastino Labs, diseñado específicamente para clasificación, enrutamiento y puntuación probabilística sobre estados multimodales (texto, JSON e imágenes). A diferencia de los modelos generativos convencionales, GLiDE no produce texto libre: dado un estado y una o varias preguntas tipadas (`choice`, `noul` o `score`), devuelve una distribución de probabilidad sobre todas las opciones posibles mediante una cabeza de lectura de 255 vías, en un único paso hacia delante por pregunta.

El modelo se construye sobre una arquitectura híbrida derivada de la familia Qwen 3.5 (tag `qwen3_5` en el Hub), con aproximadamente 26.085 millones de parámetros totales y un codificador visual separado de 0,92 GB. Incorpora capas de atención lineal (compatibles con `flash-linear-attention`) que permiten manejar contextos de hasta 40.000 tokens por pregunta, lo que lo hace adecuado para tareas de decisión sobre documentos largos o conversaciones extensas.

Su relevancia actual radica en que ocupa el primer puesto del Decision Index 0.4.1 (según la model card, con una puntuación de 71,5 sobre 229 modelos evaluados), lo que lo posiciona como referencia en la categoría emergente de "modelos de decisión" frente a LLMs generativos usados para clasificación. La licencia es `fastino-community`, de tipo `other`, con acceso a pesos sujeto a token de lectura sobre la organización `fastino`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención lineal (base Qwen 3.5) + codificador visual + cabeza de decisión de 255 vías |
| Parametros totales | 26.085.330.160 (aprox. 26,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 40.000 tokens por prompt de pregunta (estado + pregunta + opciones + tokens de imagen) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (tipo `other`; enlace a LICENSE en el repo `fastino/GLiDE`) |
| Formato de pesos | safetensors (bf16); 52,2 GB en disco (51,2 GB LM + 0,92 GB vision + 2,6 MB readout) |

## Arquitectura y entrenamiento

GLiDE V1.2 se apoya en una arquitectura transformer híbrida etiquetada como `qwen3_5`, que combina capas de atención estándar con capas de atención lineal. La model card recomienda instalar `flash-linear-attention==0.5.2` para obtener kernels rápidos en las capas lineales; sin ese paquete, transformers cae en una implementación PyTorch mucho más lenta que no forma parte de la validación oficial. El modelo incorpora además un codificador visual de 0,92 GB que permite procesar imágenes junto con el estado textual o JSON, y una cabeza de lectura ("readout") de 2,6 MB que produce la distribución de 255 vías sobre las opciones.

El entrenamiento se orienta a la tarea de decisión: el modelo lee un estado y una pregunta tipada y emite probabilidades para cada opción, sin generar tokens. Todas las preguntas de una petición (y de peticiones concurrentes) se puntúan juntas en micro-lotes, lo que reduce el coste por decisión. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible en los materiales proporcionados.

## Capacidades

- Decisiones tipadas: `choice` (una entre hasta 255 opciones con nombre), `noul` (sí/no, devuelve P(yes)) y `score` (niveles ordenados).
- Salida probabilística para cada opción de cada pregunta, leída de una cabeza de 255 vías; no hay generación de texto libre.
- Un único paso hacia delante por pregunta, con puntuación conjunta en micro-lotes de todas las preguntas de una petición y de peticiones concurrentes.
- Entrada multimodal: acepta cadenas de texto, cualquier valor JSON o listas de partes de texto e imagen.
- Contextos largos: hasta 40.000 tokens por prompt de pregunta, incluyendo estado, pregunta, opciones y tokens de imagen.
- Interfaces de uso: API Python (`glide.Glide`) y servidor HTTP compatible con el formato System One (`POST /v1/systemone`).
- Integración con el API alojado de Fastino (`POST https://api.fastino.ai/v1/systemone`, modelo `fastino/GLiDE`).
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el texto del ticket y metadatos (por ejemplo, nivel de cliente) y devuelve la intención (`refund`, `cancel`, `track`, `other`), la urgencia (`noul`) y la prioridad (`score`) en una sola llamada, como muestra el ejemplo de la model card.
- Enrutamiento de peticiones en pipelines de agentes: dada una consulta y un conjunto de herramientas o destinos, GLiDE puntúa cada opción y permite seleccionar la ruta con mayor probabilidad sin invocar un LLM generativo.
- Moderación y triaje de contenido: usar `noul` para decidir si un contenido requiere revisión humana y `score` para graduar la severidad, con contexto de hasta 40k tokens para hilos completos.
- Decisión sobre documentos largos: con 40.000 tokens por pregunta, puede evaluar contratos, informes o expedientes completos y emitir decisiones tipadas (por ejemplo, aprobar/rechazar con niveles).
- Análisis de capturas o documentos escaneados: el codificador visual permite incluir imágenes junto al estado textual para decidir sobre formularios, facturas o pantallas.
- Puntuación por lotes de candidatos: en pipelines de ranking (por ejemplo, respuestas de un LLM o ítems de un catálogo), GLiDE asigna probabilidades a cada opción en micro-lotes concurrentes.
- Clasificación multi-etiqueta en backoffice: combinar varias preguntas `choice` y `noul` en una misma petición para etiquetar un registro con categoría, sentimiento y necesidad de escalado.

## Benchmarks y rendimiento

La model card reporta el ranking del Decision Index 0.4.1 (22 de octubre de 2026):

| Rank | Modelo | Full score |
|---|---|---|
| #1 | Fastino GLiDE V1.2 | 71,5 |
| #2 | Jeffan-31b-1710 | 69,8 |
| #3 | baselabs mammoth-1 (27B) | 68,4 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada: 52,2 GB tras la carga en bf16; pico de 60,2 GB para una pregunta de 39k tokens.
- GPU recomendadas: una GPU con 80 GB o más. Probado en NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), NVIDIA B200 (180 GB) y NVIDIA H100 80GB HBM3.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, etc.); se requiere hardware de clase servidor o profesional.
- Tiempo de carga: 30 a 60 s desde almacenamiento en red; los pesos se copian a la GPU tensor a tensor, manteniendo bajo el uso de memoria host.
- Despliegue: paquete Python `glide` incluido en el repositorio, más servidor HTTP compatible con System One (`POST /v1/systemone`); también disponible vía API alojada de Fastino. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias validadas: Python 3.12, `torch==2.14.0`, `transformers==5.17.0`; `flash-linear-attention==0.5.2` opcional pero recomendado (sin él, el rendimiento cae drásticamente y no está validado).
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index 0.4.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fastino GLiDE V1.2 | 26,1 B | 40k tokens/pregunta | 71,5 (#1) | fastino-community | Pesos en HF (acceso con token) + API |
| Jeffan-31b-1710 | no disponible | no disponible | 69,8 (#2) | no disponible | no disponible |
| baselabs mammoth-1 (27B) | 27 B | no disponible | 68,4 (#3) | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no genera texto: solo emite probabilidades sobre opciones predefinidas; no sirve para tareas generativas abiertas.
- La licencia `fastino-community` es de tipo `other`; es imprescindible revisar el archivo LICENSE del repositorio `fastino/GLiDE` antes de cualquier uso comercial.
- El acceso a los pesos requiere un token con permiso de lectura sobre la organización `fastino`, lo que condiciona la reproducibilidad y el despliegue autónomo.
- Requiere hardware de clase servidor (≥80 GB de VRAM); no es viable en GPU de consumo.
- El rendimiento depende de `flash-linear-attention`; sin él, la implementación de respaldo es mucho más lenta y no está validada.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación o calibración de las probabilidades; conviene validar la calibración en el dominio de aplicación.
- El ranking del Decision Index procede de la propia model card y debe interpretarse con cautela hasta disponer de evaluaciones independientes.
- Los datos de benchmarks estándar y de entrenamiento (tokens, composición, RLHF/DPO) no están disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XinyiYu/Fastino-GLiDE-1.2
- Repositorio referenciado por el autor: https://huggingface.co/fastino/GLiDE
- Licencia: https://huggingface.co/fastino/GLiDE/blob/main/LICENSE
- Sitio de Fastino: https://fastino.ai
- Documentación del API de inferencia: https://docs.fastino.ai/inference/systemone
- Quickstart del API: https://docs.fastino.ai/quickstart
- Obtención de API key: https://agent.fastino.ai
- Decision Index 0.4.1: https://huggingface.co/spaces/multimodalart/jev-decision-index
