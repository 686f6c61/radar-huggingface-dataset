# ytu-ce-cosmos/CulTURLU-Gemma3-4B

## Resumen

CulTURLU-Gemma3-4B es un ajuste fino (fine-tuning) del modelo google/gemma-3-4b-it desarrollado por el grupo ytu-ce-cosmos (Universidad Tecnica de Yildiz, Turquia), orientado a reforzar el conocimiento de la cultura turca manteniendo las capacidades generales del modelo base. Forma parte del trabajo "CulTURLU: Learning Turkish Culture, Keeping General Skills" (arXiv:2612.25428) de Kesgin y Amasyali.

El modelo parte de la arquitectura Gemma 3 de 4B parametros (4.300.079.472 parametros totales) y aplica un pipeline de entrenamiento en tres fases: preentrenamiento continuado mas SFT con datos ponderados hacia la cultura turca (~17B tokens), destilacion on-policy en matematicas desde Gemma 3 12B (19 rondas) y una fusion esferica SLERP con el modelo base original (t = 0.5). El resultado es un modelo de 4B con licencia Gemma que mejora de forma notable en evaluaciones de cultura turca (CulTURLU-Bench: 0.528 -> 0.653) sin degradar de forma apreciable tareas generales como MMLU, GSM8K o ARC.

Su relevancia radica en que demuestra que es posible especializar un modelo pequeno en un dominio cultural concreto sin sacrificar competencias generales, y con un tamano que permite ejecucion en hardware local. El modelo esta etiquetado como image-text-to-text en el Hub (heredado del modelo base multimodal), aunque la model card lo describe y ejemplifica como modelo de generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), ajuste fino del modelo base google/gemma-3-4b-it |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Gemma 3 (version instruct de 4B) y se entrena mediante una receta de tres etapas descrita en la model card: (1) CPT + SFT con datos ponderados hacia la cultura turca, aproximadamente 17B tokens, usando el corpus CulTURLU-Corpus (datos culturales turcos verificados y anclados en fuentes) mezclado con datos generales en turco e ingles; (2) destilacion on-policy en matematicas a partir de Gemma 3 12B durante 19 rondas; y (3) fusion esferica SLERP con el modelo base gemma-3-4b-it con parametro t = 0.5.

La innovacion principal es la metodologia de preservacion de capacidades: en lugar de un fine-tuning puro sobre datos culturales (que suele degradar tareas generales), combinan datos culturales ponderados, destilacion desde un modelo mayor para matematicas y una fusion final con el modelo original para recuperar el rendimiento general. Los datos de entrenamiento provienen de textos web y salidas de modelos Gemini generadas automaticamente, segun advierte el propio autor.

## Capacidades

- Generacion de texto conversacional en turco e ingles con soporte de plantilla de chat (`apply_chat_template`).
- Conocimiento reforzado de cultura turca: historia, personajes publicos, tradiciones, geografia y patrimonio cultural (evaluado con CulTURLU-Bench).
- Razonamiento y conocimiento general en turco e ingles (TurkishMMLU, MMLU-TR, HellaSwag, ARC).
- Razonamiento matematico (GSM8K y GSM8K-TR), reforzado mediante destilacion desde Gemma 3 12B.
- Seguimiento de instrucciones (58 de 60 items en la evaluacion del autor).
- Capacidad multimodal potencial heredada del modelo base (etiqueta image-text-to-text en el Hub), aunque la model card no documenta ni ejemplifica el uso de vision.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Tutoria y asistencia educativa en cultura turca: el modelo responde preguntas sobre historia, literatura, tradiciones y personajes turcos con conocimiento reforzado (0.653 en CulTURLU-Bench frente a 0.528 del base), adecuado para aplicaciones educativas en turco.
- Atencion al cliente en turco: conversaciones multi-turno con plantilla de chat y buen seguimiento de instrucciones (58/60), desplegable en hardware local por su tamano de 4B.
- Generacion de contenido editorial en turco: redaccion de articulos, fichas y material divulgativo sobre temas culturales turcos, con mezcla de datos generales que evita respuestas excesivamente sesgadas al dominio.
- Asistente de resolucion de problemas matematicos en turco: GSM8K-TR de 0.498, util para herramientas de apoyo escolar en turco donde el modelo base rinde 0.510.
- Clasificacion y respuesta a preguntas de opcion multiple en turco: el modelo se evaluo con log-probabilidades de la letra de respuesta, por lo que es directamente aplicable a pipelines de QA academico y tests estandarizados.
- Prototipado rapido en entornos con GPU de consumo: al ser un modelo de 4B en safetensors, se puede cargar con transformers en bfloat16 y device_map="auto" para demos y pruebas de concepto.
- Investigacion en adaptacion cultural de LLM: sirve como referencia reproducible (receta CPT+SFT, destilacion on-policy y fusion SLERP) para estudios sobre especializacion de dominio sin perdida de capacidades generales.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismos scripts y conjuntos de prueba para todos los modelos; CulTURLU-Bench con plantilla de chat y log-probabilidades de la letra de respuesta, 5-shot con cinco ejemplos de un conjunto de desarrollo separado; resto con lm-evaluation-harness y token de inicio de secuencia; ARC y HellaSwag con accuracy normalizada por longitud):

| Benchmark | gemma-3-4b-it | CulTURLU-Gemma3-4B |
|---|---:|---:|
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0.528 | **0.653** |
| TurkishMMLU (5-shot) | 0.432 | **0.446** |
| MMLU-TR (4-shot) | 0.475 | **0.482** |
| Seguimiento de instrucciones (items superados / 60) | 55 | **58** |
| GSM8K (5-shot) | **0.759** | 0.750 |
| GSM8K-TR (5-shot) | **0.510** | 0.498 |
| ARC-Challenge (25-shot) | **0.608** | 0.590 |
| ARC-TR (25-shot) | **0.494** | 0.468 |
| HellaSwag (10-shot) | 0.756 | **0.764** |
| HellaSwag-TR (10-shot) | 0.492 | **0.520** |

El patron muestra mejoras claras en cultura turca, MMLU-TR, seguimiento de instrucciones y HellaSwag (en y tr), con ligeras perdidas en GSM8K, GSM8K-TR y ARC (en y tr).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano (4.300.079.472 parametros), en bfloat16 los pesos ocupan aproximadamente 8,6 GB (coincide con el tamano del repo), por lo que se necesita algo mas de 8,6 GB de VRAM para cargar el modelo completo en bfloat16.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encaja en GPUs de consumo con 12-16 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: si, en bfloat16 cabe en GPUs con al menos ~9-10 GB de VRAM; con cuantizacion (no documentada por el autor) cabria en GPUs de 8 GB o menos.
- Opciones de despliegue: transformers (ejemplo oficial en la model card con `AutoTokenizer`, `AutoModelForCausalLM`, `torch_dtype="bfloat16"` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CulTURLU-Gemma3-4B | 4,3B | no disponible | CulTURLU-Bench 0.653; MMLU-TR 0.482; GSM8K 0.750 | Gemma Terms of Use | Hugging Face (ytu-ce-cosmos) |
| google/gemma-3-4b-it (modelo base) | 4,3B | no disponible | CulTURLU-Bench 0.528; MMLU-TR 0.475; GSM8K 0.759 | Gemma Terms of Use | Hugging Face (google) |
| Gemma 3 12B (referencia de destilacion) | ~12B | no disponible | no disponible en la informacion proporcionada | Gemma Terms of Use | Hugging Face (google) |

La comparativa directa con el modelo base es la mas significativa: CulTURLU-Gemma3-4B gana en cultura turca (+0.125 en CulTURLU-Bench), TurkishMMLU, MMLU-TR y seguimiento de instrucciones, y pierde ligeramente en GSM8K y ARC. No se dispone de datos de otros modelos comparables de 4B especializados en turco en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede producir hechos incorrectos; se recomienda verificar la informacion importante.
- La evaluacion se realizo principalmente con pruebas de opcion multiple, por lo que el rendimiento en generacion abierta no esta caracterizado en detalle.
- El modelo se entreno con datos generados automaticamente a partir de textos web y salidas de modelos Gemini, por lo que puede contener errores, informacion incorrecta y sesgos.
- Idiomas soportados limitados a turco e ingles; no se documenta rendimiento en otros idiomas.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones especificas; es necesario revisar ai.google.dev/gemma/terms antes de desplegar en produccion.
- Aunque el Hub etiqueta el modelo como image-text-to-text, la model card no documenta ni ejemplifica capacidades de vision; no debe asumirse soporte multimodal sin verificacion.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso; no es adecuado para pipelines de agentes sin validacion previa.
- No hay informacion publicada sobre cuantizaciones oficiales ni sobre despliegue en llama.cpp, Ollama o vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-4B
- Dataset de entrenamiento (CulTURLU-Corpus): https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Corpus
- Benchmark de cultura turca (CulTURLU-Bench): https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Bench
- Articulo: arXiv:2612.25428 (CulTURLU: Learning Turkish Culture, Keeping General Skills, Kesgin y Amasyali, 2026)
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Imagen de portada: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-4B/resolve/main/culturlu-cover-v1-1024.jpg
