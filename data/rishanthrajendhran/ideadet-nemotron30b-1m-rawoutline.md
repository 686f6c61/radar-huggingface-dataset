# rishanthrajendhran/ideadet-nemotron30b-1m-rawoutline

## Resumen

IdeaLens-NoParaphrase es un modelo de deteccion de texto generado por IA que opera sobre esquemas (outlines) de documentos en lugar del texto completo. Se trata de un ajuste fino con LoRA (rango 64) del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` sobre los esquemas extraidos de un millon de documentos web en ingles del dataset WildOutlines. El modelo devuelve P(human), la probabilidad de que las ideas subyacentes del documento hayan sido escritas por una persona.

La particularidad de esta variante es que constituye una ablacion del modelo IdeaLens: se entrena sobre los esquemas tal y como se extraen, sin el paso de parafraseo que elimina la redaccion original del documento. Esto permite comparar el efecto de dicho paso sobre el rendimiento del detector, aunque sus resultados no se reportan en el paper asociado.

El modelo es relevante porque aborda la deteccion de procedencia de ideas en lugar de la deteccion estilistica superficial, lo que lo hace potencialmente mas robusto frente a reescrituras. Con 32.900 millones de parametros totales, arquitectura hibrida Nemotron-H y licencia OpenMDW-1.1, esta pensado para investigadores que evaluan tecnicas de procedencia de contenido en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida, transformer con capas Mamba; el modelo base fusiona la puerta Mamba y las proyecciones x en un unico `in_proj`) |
| Parametros totales | 32.913.266.240 |
| Parametros activos | no disponible (el nombre del modelo base sugiere 30B totales y 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en bfloat16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en la model card) |
| Formato de pesos | safetensors (modelo fusionado, 68,9 GB de repo); adaptador LoRA en el layout del servicio Tinker dentro de `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, una arquitectura hibrida Nemotron-H que combina capas de atencion con capas Mamba. Un detalle tecnico relevante es que en transformers el modelo base fusiona la puerta Mamba y las proyecciones x en una sola matriz `in_proj` y almacena los 128 expertos enrutados de cada capa como un unico tensor 3D. Esta disposicion impide que PEFT adjunte correctamente la mayor parte del adaptador, por lo que es necesario usar el script `load_adapter.py` proporcionado o la funcion `weights.build_hf_model` de `tinker-cookbook` para fusionar el adaptador en pesos completos.

El entrenamiento consiste en un ajuste fino LoRA de rango 64 sobre los esquemas extraidos de 1M documentos web en ingles (campo `outline` del dataset WildOutlines). Los esquemas se generan con un LLM extractor (Gemini 3.7 Flash en el paper) que produce lineas con formato `[Role] content`, usando un vocabulario de roles por formato y seis ejemplos resueltos. A diferencia de IdeaLens, esta variante no aplica el paso de parafraseo a los datos de entrenamiento. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

La inferencia compara las probabilidades del siguiente token para `human` (id 50755) y `ai` (id 2464) tras un prefijo de sistema y un sufijo de turno de asistente con etiquetas think vacias.

## Capacidades

- Clasificacion binaria de procedencia de ideas: devuelve P(human) a partir de un esquema con roles.
- Extraccion de esquemas mediante el paquete `idealens` (clasificacion de formato, extraccion con vocabulario de roles y ejemplos resueltos).
- Clasificacion de formato documental entre ocho categorias distintas.
- Umbrales calibrados a distintos niveles de falsos positivos: esquema global, por formato y por topico.
- Procesamiento por lotes de documentos en formato JSONL mediante la CLI `idealens run`.
- Integracion con vLLM para el scoring de esquemas.
- Soporte de multiples proveedores LLM para la extraccion (Gemini, Vertex, OpenAI, Anthropic, OpenRouter y servidores locales compatibles).
- No se documentan capacidades de generacion general, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; el modelo esta especializado en la tarea de deteccion.

## Casos de uso

- Deteccion de contenido generado por IA en publicaciones web: el modelo puntua el esquema de un articulo y devuelve P(human), permitiendo filtrar contenido sintetico en pipelines editoriales con umbrales calibrados al 1 % de falsos positivos.
- Auditoria de procedencia en corpus academicos: dado un conjunto de resumenes o secciones, se extraen sus esquemas y se clasifican para estimar la proporcion de material generado por IA antes de su revision.
- Moderacion de plataformas de contenido: integrado en un servicio que recibe texto de usuarios, extrae el esquema y aplica el umbral por formato correspondiente para marcar articulos sospechosos.
- Investigacion sobre deteccion de IA: sirve como ablacion de IdeaLens para medir la contribucion del paso de parafraseo en el entrenamiento, comparando ambos modelos sobre el mismo conjunto de esquemas.
- Calibracion sobre datos propios: el paquete `idealens` permite recalibrar los umbrales sobre un corpus especifico de una organizacion y desplegar el detector con vLLM en infraestructura interna.
- Verificacion de encargos editoriales: un editor puede puntuar el esquema de un manuscrito recibido y contrastar la senal con su propio juicio antes de aceptar el trabajo, usando el modo `--dry-run` para estimar el coste de las llamadas al extractor.
- Analisis forense de documentos: combinado con el extractor, permite reconstruir la estructura de roles de un documento y evaluar si sus ideas siguen patrones atribuibles a generacion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este modelo no se reporta en el paper y que se publica unicamente para comparacion con IdeaLens.

## Requisitos de hardware

- VRAM para inferencia: los pesos en bfloat16 ocupan 59 GiB de memoria de GPU, a los que se anade el coste de cada entrada.
- Descarga del modelo fusionado: 66 GB (repositorio de 68,9 GB); el adaptador LoRA alternativo ocupa 3 GB.
- GPU recomendadas: no se especifican en la informacion disponible; por el volumen de pesos, se requiere al menos una GPU con 80 GB (A100, H100) o configuracion multi-GPU con `device_map="auto"`.
- GPU de consumo: no cabe en GPU de consumo convencionales en bfloat16; no se documentan variantes cuantizadas que lo permitan.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, vLLM (usado por el paquete `idealens`) y el script `load_adapter.py` para fusionar el adaptador sobre el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-NoParaphrase | 32,9B | no disponible | Deteccion de procedencia sobre esquemas, sin parafraseo | OpenMDW-1.1 | Hugging Face |
| IdeaLens | no disponible en la informacion | no disponible | Deteccion de procedencia sobre esquemas, con parafraseo | no disponible | Referenciado en el paper y en el paquete `idealens` |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B (aproximado por el nombre) | no disponible | Modelo base de proposito general | no disponible | Hugging Face (NVIDIA) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se garantiza su comportamiento en otros idiomas.
- Devuelve una probabilidad calibrada sobre un corpus concreto; los umbrales deben recalibrarse si se aplica a dominios distintos de los datos de entrenamiento.
- Requiere un paso previo de extraccion de esquema con un LLM externo, lo que introduce dependencia de un proveedor, coste por llamada y una fuente adicional de error.
- El paso de extraccion debe usar el mismo prompt, vocabulario de roles y ejemplos resueltos con los que se entreno el modelo; desviarse de ellos degrada la calibracion.
- No debe cargarse `adapter/` con `peft.PeftModel`: el adaptador se omite silenciosamente y el modelo puntua de forma cercana al base.
- Riesgo de alucinacion y de falsos positivos o negativos en la clasificacion; no se documentan tasas de error fuera de los umbrales calibrados.
- No se reportan sesgos conocidos en la informacion disponible.
- La licencia OpenMDW-1.1 debe revisarse antes de un uso comercial; la model card la etiqueta como `other`.
- El modelo no se evalua en el paper asociado, por lo que carece de validacion publicada independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-nemotron30b-1m-rawoutline
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Demo web: http://ideadetector.ai/
- Paper referenciado (arXiv): 2610.06778
