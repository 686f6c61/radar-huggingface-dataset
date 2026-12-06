# sag-uniroma2/FrameLLaMA-3.1-8B-Instruct-FN17-Multilingual-Matched

## Resumen

FrameLLaMA-3.1-8B-Instruct-FN17-Multilingual-Matched es un ajuste fino de meta-llama/Llama-3.1-8B-Instruct desarrollado por el grupo sag-uniroma2 (Universidad de Roma Tor Vergata), en el marco del trabajo FrameLLaMA-Multilingual, aceptado como Findings de EACL 2027. El modelo adapta Llama 3.1 8B Instruct al razonamiento semantico de marcos (frame semantics) de FrameNet 1.7 en tres idiomas: ingles, italiano y urdu, mediante un adaptador LoRA fusionado con el modelo base.

El problema que aborda es el estudio de como el idioma de los datos de entrenamiento con semantica de marcos afecta al razonamiento semantico cross-lingue. Esta variante "Multilingual-Matched" se entrena con un volumen de datos (275,9K instancias) y configuracion identicos a las variantes solo en italiano y solo en urdu, lo que permite aislar si la mejora proviene de la mezcla de idiomas y no simplemente de disponer de mas datos. El modelo se evalua en inferencia de lenguaje natural (NLI) y respuesta a preguntas en los tres idiomas.

Arquitectonicamente es un transformer decoder-only de 8.030.261.248 parametros (8B) con la ventana de contexto de Llama 3.1 (hasta 128K tokens en el modelo base, aunque los ejemplos de la model card usan max_model_len=4096). Su relevancia actual radica en ser un recurso especializado y reproducible para investigacion en semantica lexica multilingue y en NLI, con licencia Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste LoRA fusionado |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; la model card usa max_model_len=4096 en los ejemplos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, it, ur |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only de 8B parametros. Sobre el se aplica un adaptador LoRA de rango 8, alpha 8 y dropout 0.1, restringido a las proyecciones de self-attention, que posteriormente se fusiona con el modelo base para dar un checkpoint unico de pesos completos.

El entrenamiento usa el fichero multilingual_matched.json del dataset sag-uniroma2/FrameLLaMA-Multilingual-Instructions, con 275,9K instancias repartidas en partes aproximadamente iguales entre ingles, italiano y urdu. Cada instancia contiene los campos Instruction, Question, Answer y Task Family, y cubre 1.221 marcos de FrameNet 1.7 y 40 familias de tareas (definiciones de marco, elementos de marco, unidades lexicas, ejemplos anotados y relaciones entre marcos), con preguntas abiertas, de si/no y de eleccion multiple. Los textos en italiano y urdu son traducciones automaticas en las que los nombres de FrameNet (por ejemplo, Killing, Victim) se mantienen sin traducir. La configuracion de entrenamiento esta publicada en configs/adaptation/ del repositorio GitHub.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.1 8B Instruct.
- Razonamiento semantico de marcos: identificacion de marcos de FrameNet, elementos de marco, unidades lexicas y relaciones entre marcos.
- Inferencia de lenguaje natural (NLI) en ingles, italiano y urdu con etiquetas E (entailment), C (contradiction) y N (neutral).
- Respuesta a preguntas sobre definiciones y anotaciones de FrameNet en los tres idiomas.
- Capacidades multilingues restringidas a en, it y ur para la tarea especializada; el modelo base conserva el multilingueismo general de Llama 3.1.
- Uso con prompt plano (sin chat template) segun la model card; no se documenta tool calling ni modo thinking especifico.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del repositorio.

## Casos de uso

- Evaluacion de NLI multilingue en investigacion: el modelo permite medir precision en XNLI y MultiNLI traducido en ingles, italiano y urdu con prompts de cero y tres ejemplos, sirviendo como baseline reproducible en estudios de razonamiento semantico cross-lingue.
- Anotacion semantica asistida: dado un texto, el modelo puede responder preguntas sobre que marco de FrameNet activa una palabra o construccion, util para preanotar corpus en proyectos de semantica lexica.
- Extraccion de elementos de marco: en pipelines de procesamiento de lenguaje natural, el modelo puede identificar roles como Agent, Patient o Victim en oraciones, apoyando tareas de analisis de eventos.
- Sistemas de pregunta-respuesta sobre FrameNet: integrado en una interfaz de consulta, responde preguntas sobre definiciones de marcos, unidades lexicas y relaciones entre marcos en los tres idiomas soportados.
- Investigacion comparativa de estrategias de adaptacion: al ser una variante "matched" en tamano y configuracion, permite comparar el efecto de la mezcla de idiomas frente a entrenamientos mono-idioma en igualdad de condiciones.
- Prototipado de razonamiento semantico multilingue: como modelo de 8B con licencia Llama 3.1, puede desplegarse en entornos de investigacion con vLLM para experimentar con prompts de NLI y QA sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados de la Tabla 2 del paper (decodificacion greedy, vLLM) en precision de NLI. Los valores mejores que el modelo base estan en negrita en la model card; aqui se reproducen tal cual.

| Setting | Model | XNLI-EN | XNLI-UR | MT-MNLI-IT | MT-MNLI-UR | Avg. |
|---|---|---:|---:|---:|---:|---:|
| Zero-shot | Base | 0.62 | 0.50 | 0.57 | 0.43 | 0.53 |
| Zero-shot | Este modelo | 0.68 | 0.52 | 0.60 | 0.45 | 0.56 |
| Three-shot | Base | 0.69 | 0.58 | 0.65 | 0.48 | 0.60 |
| Three-shot | Este modelo | 0.75 | 0.58 | 0.66 | 0.48 | 0.62 |

Segun la model card, es el unico modelo de tamano equiparable que no empeora ningun conjunto de test respecto al modelo base, ni en zero-shot ni en three-shot. Los conjuntos de test son XNLI ingles y urdu (5.010 pares cada uno) y MultiNLI traducido automaticamente a italiano y urdu (25.000 pares cada uno).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB solo para los pesos (8B parametros), mas overhead de contexto y cache KV; en la practica se recomienda 20-24 GB.
- En cuantizacion de 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits: aproximadamente 4-5 GB, aunque no se documentan cuantizaciones oficiales para este modelo.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de produccion o lotes grandes; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) y GPUs de 16 GB con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en fp16 con contexto limitado y en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: vLLM (usado en el paper con max_model_len=4096), transformers, text-generation-inference y endpoints compatibles segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, se compara con el modelo base y con las variantes mono-idioma del mismo estudio (sin datos numericos de estas ultimas en la informacion disponible).

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| FrameLLaMA-3.1-8B-Instruct-FN17-Multilingual-Matched | 8,03B | 128K (base) | llama3.1 | Ajuste LoRA fusionado, 275,9K instancias en en/it/ur |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | llama3.1 | Modelo base sin ajuste de semantica de marcos |
| Variantes Italian-only y Urdu-only de FrameLLaMA-Multilingual | 8,03B | 128K (base) | llama3.1 | Mismo tamano y configuracion de datos; resultados no disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de investigacion especializado en semantica de marcos y NLI; su rendimiento en tareas generales puede degradarse respecto al Llama 3.1 base.
- Los textos en italiano y urdu son traducciones automaticas, lo que puede introducir artefactos y sesgos de traduccion en el entrenamiento.
- Capacidades multilingues especializadas limitadas a en, it y ur; el resto de idiomas depende del modelo base.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en preguntas abiertas sobre marcos o relaciones que no aparezcan en los datos.
- Uso con prompt plano sin chat template segun la model card; usar el chat template puede alterar el comportamiento esperado en NLI.
- Licencia Llama 3.1 Community License: uso comercial sujeto a los terminos de dicha licencia, incluidos requisitos de atribucion ("Built with Llama") y restricciones de la politica de uso aceptable.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks fuera de NLI; no se han publicado datos de latencia o throughput.
- Solo 102 descargas y 0 likes en el momento de la consulta; ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sag-uniroma2/FrameLLaMA-3.1-8B-Instruct-FN17-Multilingual-Matched
- Repositorio GitHub: https://github.com/crux82/FrameLLaMA-Multilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/sag-uniroma2/FrameLLaMA-Multilingual-Instructions
- Paper (Findings of EACL 2027): *Multilingual Frame-Semantic Adaptation for Cross-Lingual Semantic Reasoning*, Shahid Iqbal Rai, Roberto Basili, Danilo Croce
- Trabajo previo (ACL 2026, solo ingles): https://aclanthology.org/2026.acl-short.55/
- Codigo del trabajo previo: https://github.com/crux82/FrameLLaMA
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- vLLM: https://github.com/vllm-project/vllm
