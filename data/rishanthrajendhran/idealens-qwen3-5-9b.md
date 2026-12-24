# rishanthrajendhran/IdeaLens-Qwen3.5-9B

## Resumen

IdeaLens-Qwen3.5-9B es un detector de procedencia de ideas: clasifica si las ideas contenidas en un documento pertenecen a una persona o proceden de una IA, con independencia de quien haya redactado la prosa. Lo desarrolla Rishanth Rajendhran (con coautoria academica en el articulo asociado) y forma parte de la familia de detectores IdeaLens, entrenados sobre el corpus WildOutlines. El modelo parte de Qwen/Qwen3.5-9B (7.936.692.736 parametros) y le anade una cabeza de clasificacion de secuencia para la tarea `text-classification`.

Su relevancia radica en el cambio de enfoque frente a los detectores clasicos de texto generado: en lugar de analizar el estilo superficial de las palabras, evalua la procedencia de las ideas a partir de un esquema etiquetado por roles (una linea `[Role] content` por elemento). La salida es una probabilidad P(human) y un veredicto binario de IA segun un umbral calibrado a una tasa de falsos positivos del 1 % (corte global 0.05185). El modelo se distribuye con licencia MIT y pesos en safetensors, con un tamano de repositorio de 15,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-9B (`qwen3_5_text`) con cabeza de clasificacion de secuencia |
| Parametros totales | 7.936.692.736 (7,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en bf16; el autor indica ~16 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (modelo base Qwen/Qwen3.5-9B bajo Apache 2.0) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo reutiliza el modelo de lenguaje de Qwen3.5-9B, un transformer de 7,9 B de parametros, y lo adapta mediante ajuste fino supervisado con una cabeza de clasificacion de secuencia. La entrada no es el texto crudo del documento, sino un esquema etiquetado por roles generado por un extractor: una linea `[Role] content` por elemento del esquema, que el modelo lee completo para emitir una unica probabilidad P(human).

El entrenamiento se realizo sobre el split `train` del dataset WildOutlines. Los umbrales de decision se ajustaron sobre el split `calibration` (80.000 documentos humanos) a tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 % y 5 %, con un corte global por tasa y cortes adicionales por formato. El pipeline de extraccion de esquemas emplea Gemini 3.7 Flash como extractor de referencia (el usado para ajustar los umbrales), con soporte para otros proveedores o servidores locales. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion binaria de procedencia de ideas: devuelve P(human) y un veredicto de IA segun umbral calibrado.
- Deteccion a nivel de idea, no de estilo: un documento cuyas ideas son de una persona se cuenta como humano aunque la prosa la haya escrito una IA.
- Trabajo sobre esquemas etiquetados por roles (formato `[Role] content`), no sobre texto libre.
- Clasificacion de documentos en ocho formatos distintos mediante el paquete `idealens`.
- Umbrales calibrados por tasa de falsos positivos (0,1 % a 5 %) y por formato.
- Capacidad de recalibracion sobre dominios propios con `idealens calibrate`.
- Integracion con `transformers` y con el paquete `idealens` (PyPI) para ejecucion end-to-end.
- Soporte de extraccion mediante multiples proveedores (Gemini, Vertex, OpenAI, Anthropic, OpenRouter o servidor local).
- No dispone de capacidades generativas, de vision, audio ni de tool calling; es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido academico: detectar si un trabajo o ensayo contiene ideas generadas por IA aunque la redaccion sea humana, usando el esquema por roles y el umbral al 1 % de falsos positivos.
- Revision editorial y control de calidad: comprobar la procedencia de las ideas en articulos largos antes de publicar, con la ventaja de que el analisis se hace sobre el esquema y no sobre el estilo.
- Auditoria de trabajos de estudiantes: aplicar el detector sobre esquemas extraidos de ensayos para reducir falsos positivos frente a los detectores de prosa.
- Investigacion sobre procedencia de contenido: usar los umbrales calibrados por formato para estudios comparativos de deteccion de ideas de IA en corpus web en ingles.
- Pipelines de evaluacion de datos: integrar el modelo en procesos que clasifican documentos JSONL (`idealens run docs.jsonl -o scores.jsonl`) para etiquetar grandes volumenes.
- Calibracion en dominios especificos: recalibrar los cortes sobre documentos humanos propios con `idealens calibrate` para entornos distintos del texto web en ingles.
- Analisis forense de documentos: obtener P(human) y el veredicto de IA junto con el esquema puntuado (`outlines[0].render()`) como evidencia auditable de la decision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente documenta el corte global por defecto (0.05185 a una tasa de falsos positivos del 1 %) y la existencia de umbrales calibrados a 0,1 %, 0,5 %, 1 %, 2 % y 5 % sobre 80.000 documentos humanos del split `calibration` de WildOutlines.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB en bf16 segun el autor; una unica GPU es suficiente.
- GPU recomendadas: no se especifican modelos concretos; por el peso en bf16 encaja en A100 40 GB, H100, L40S o A6000.
- GPU de consumo: no cabe en tarjetas de 8-12 GB en bf16; se requeriria cuantizacion, no documentada para este modelo.
- Opciones de despliegue: `transformers` (libreria declarada) y el paquete `idealens` con extra `hf` (`pip install "idealens[hf]"`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-Qwen3.5-9B | 7,9 B | Deteccion de ideas (esquema por roles) | No disponible | MIT | Hugging Face |
| IdeaLens | No disponible | Deteccion de ideas, modelo principal | No disponible | No disponible | Hugging Face |
| ProseLens | No disponible | Deteccion de prosa generada por IA | No disponible | No disponible | Hugging Face |

Los dos modelos comparables pertenecen a la misma familia del autor y se entrenaron con el mismo corpus (WildOutlines). No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Los umbrales calibrados no son transferibles entre modelos: un corte ajustado para este modelo no sirve para las puntuaciones de otro.
- Para documentos alejados del texto web en ingles conviene recalibrar con `idealens calibrate` sobre documentos humanos del dominio propio.
- La extraccion de esquemas depende de un LLM externo (Gemini 3.7 Flash por defecto); cambios en el extractor pueden afectar a las puntuaciones.
- El umbral global al 1 % de falsos positivos implica un compromiso explicito entre sensibilidad y falsos positivos; los cortes por formato pueden diferir.
- El modelo base Qwen3.5-9B esta bajo Apache 2.0 y el modelo ajustado bajo MIT; las obligaciones de ambas licencias deben respetarse en uso comercial.
- Riesgo de alucinacion no aplicable como tal (es un clasificador), pero si existe riesgo de clasificacion erronea por sesgos del corpus de entrenamiento, no cuantificados en la informacion disponible.
- El numero de descargas (20) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/IdeaLens-Qwen3.5-9B
- Modelo principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Modelo ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Articulo arXiv: https://arxiv.org/abs/2610.06778
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia MIT: https://opensource.org/license/mit
