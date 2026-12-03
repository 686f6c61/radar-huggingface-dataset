# tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126

## Resumen

Llama-3.1-EstLLM-70B-Instruct-1126 es un modelo de lenguaje causal de 70.553.706.496 parametros, desarrollado conjuntamente por los grupos de investigacion TartuNLP y TalTechNLP, especializado en estonio e ingles. Parte del modelo base meta-llama/Llama-3.1-70B, sobre el que se aplico un preentrenamiento continuo de aproximadamente 60.000 millones de tokens que dio lugar a tartuNLP/Llama-3.1-EstLLM-70B-0826, y posteriormente un ajuste supervisado (SFT) y optimizacion por preferencias directas (DPO) para obtener la variante Instruct.

El modelo resuelve el problema de la baja competencia en estonio de los LLM genericos: adapta un transformer denso de escala 70B al estonio manteniendo un rendimiento solido en ingles. Es relevante porque demuestra que el preentrenamiento continuo sobre un idioma de bajos recursos, seguido de alineamiento, puede superar a modelos mucho mayores en tareas especificas del idioma, como la adherencia a instrucciones en estonio.

La ficha se basa en la informacion publicada en Hugging Face; los datos no presentes en esa fuente se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Llama 3.1) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | estonio (et), ingles (en) |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 70B parametros que parte de meta-llama/Llama-3.1-70B. Sobre esa base se realizo un preentrenamiento continuo con aproximadamente 60.000 millones de tokens, del que resulto el checkpoint intermedio tartuNLP/Llama-3.1-EstLLM-70B-0826. A continuacion se aplicaron dos fases de alineamiento: ajuste supervisado (SFT) sobre datos de instrucciones y optimizacion por preferencias directas (DPO). La model card no detalla la composicion exacta del corpus de preentrenamiento continuo ni el volumen de datos de SFT/DPO.

No se documentan innovaciones arquitectonicas propias (atencion lineal, decodificacion especulativa, mezcla de expertos); se trata de una adaptacion linguistica de la arquitectura Llama 3.1. El desarrollo esta financiado por el Ministerio de Educacion e Investigacion de Estonia en el marco del programa "Estonian Language Technology Program 2018-2027".

## Capacidades

- Generacion de texto conversacional en estonio e ingles con formato de chat (chat template de Llama 3.1).
- Seguimiento de instrucciones verificables, evaluado con IFEval en ambos idiomas.
- Razonamiento y respuesta a preguntas de opcion multiple en estonio (gramatica, inflexion, Winogrande-et).
- Capacidad multilingue limitada a estonio e ingles; no se declaran otros idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en estonio: el modelo gestiona conversaciones multi-turno con formato de chat nativo y alta adherencia a instrucciones (0,7916 en IFEval-et), adecuado para asistentes de servicio publico o e-commerce en Estonia.
- Generacion de contenido editorial en estonio: redaccion de textos, resumenes y adaptaciones con calidad linguistica superior a los modelos genericos, gracias al preentrenamiento continuo de 60.000 millones de tokens en el idioma.
- Procesamiento de documentacion administrativa estonia: clasificacion, extraccion y reescritura de textos oficiales donde la correccion gramatical y de inflexion es critica.
- Traduccion asistida estonio-ingles: el modelo maneja ambos idiomas de forma nativa, util para borradores y postedicion en flujos de traduccion profesional.
- Evaluacion y anotacion linguistica: generacion de respuestas de referencia y datos sinteticos para entrenar o validar modelos mas pequenos en estonio.
- Investigacion en NLP de bajos recursos: linea base de 70B para estudiar el efecto del preentrenamiento continuo y del alineamiento SFT+DPO en idiomas con pocos datos.
- Asistentes educativos en estonio: tutoria y explicacion de conceptos con instrucciones verificables, apropiado para entornos donde se exige seguir formatos concretos.

## Benchmarks y rendimiento

Resultados publicados en la model card (precision estricta a nivel de instruccion en IFEval; exact match en opcion multiple). La evaluacion generativa se realiza con temperatura 0 y la misma plantilla de prompt para todos los modelos.

| Benchmark | EstLLM-70B-Instruct-1126 | Llama-3.1-70B-Instruct | Llama-3.3-70B-Instruct | Qwen2.5-72B-Instruct |
|---|---|---|---|---|
| IFEval-et | 0,7916 | 0,6836 | 0,7705 | 0,7407 |
| IFEval-en | 0,9184 | 0,8904 | 0,9281 | 0,8843 |

El modelo obtiene el mejor resultado en IFEval-et de toda la tabla publicada, incluidos modelos mucho mayores como Llama-3.1-405B-Instruct (0,7159), DeepSeek-V3.2 (0,7221) o Mistral-Large-3-675B-Instruct-2512 (0,7097). En IFEval-en queda en segunda posicion, solo por detras de Llama-3.3-70B-Instruct. Los resultados de los benchmarks de opcion multiple en estonio (Grammar-et, Inflection-et, Winogrande-et) aparecen truncados en la informacion disponible, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM para inferencia en precision completa: mas de 140 GB (segun la propia model card), lo que exige multiples GPU.
- GPU recomendadas: 2x A100 80GB o 2x H100 80GB en fp16/bf16 con device_map="auto"; configuraciones de 4 GPU para mayor holgura.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer individual en precision nativa; requeriria cuantizacion agresiva no documentada por el autor.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (etiqueta tgi) y endpoints compatibles; vLLM, llama.cpp u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval-et | IFEval-en | Licencia |
|---|---|---|---|---|---|
| EstLLM-70B-Instruct-1126 | 70,55B | no disponible | 0,7916 | 0,9184 | Llama 3.1 Community |
| Llama-3.1-70B-Instruct | 70B | 128K (familia Llama 3.1) | 0,6836 | 0,8904 | Llama 3.1 Community |
| Llama-3.3-70B-Instruct | 70B | 128K (familia Llama 3.3) | 0,7705 | 0,9281 | Llama 3.3 Community |
| Qwen2.5-72B-Instruct | 72B | 128K (familia Qwen2.5) | 0,7407 | 0,8843 | Apache 2.0 |

Frente a su base directa (Llama-3.1-70B-Instruct) gana 0,108 puntos en IFEval-et y 0,028 en IFEval-en. Frente a Llama-3.3-70B-Instruct, gana en estonio (0,021) y pierde ligeramente en ingles (0,010). La ventaja de licencia la tiene Qwen2.5-72B-Instruct (Apache 2.0 frente a Llama 3.1 Community).

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion proporcionada; al derivar de Llama 3.1 y entrenarse con datos estonios e ingleses, puede heredar sesgos de ambos corpus.
- Alucinacion: no se publican tasas ni evaluaciones de factualidad; el riesgo es el habitual en modelos generativos de 70B.
- Cobertura idiomatica restringida a estonio e ingles; el rendimiento en otros idiomas no esta garantizado ni evaluado.
- Longitud de contexto: no confirmada en la model card; no asumir los 128K de Llama 3.1 sin verificacion.
- Licencia Llama 3.1 Community: impone restricciones para uso comercial (clausulas de escala de usuarios, atribucion y politicas de uso aceptable); revisar antes de desplegar en produccion.
- Sin datos publicados sobre cuantizacion, tool calling ni despliegue en vLLM/llama.cpp; el soporte practico fuera de transformers/TGI no esta verificado.
- Modelo de 70B con requisito de mas de 140 GB de VRAM en precision nativa: coste de inferencia elevado y no apto para hardware consumer.
- La evaluacion usa una plantilla de prompt unica para todos los modelos, por lo que los resultados no representan necesariamente el mejor rendimiento posible de cada uno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126
- Modelo base intermedio: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-0826
- Modelo original Llama 3.1 70B: https://huggingface.co/meta-llama/Llama-3.1-70B
- Dataset IFEval-et: https://huggingface.co/datasets/tartuNLP/ifeval_et
- Dataset IFEval-en: https://huggingface.co/datasets/tartuNLP/ifeval_en
- Dataset Grammar-et: https://huggingface.co/datasets/TalTechNLP/grammar_et
- Organizacion TartuNLP: https://huggingface.co/tartuNLP
- Organizacion TalTechNLP: https://huggingface.co/TalTechNLP
- Paper asociado (arXiv:2603.02041): https://arxiv.org/abs/2603.02041
