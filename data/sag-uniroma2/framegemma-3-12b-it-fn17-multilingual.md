# sag-uniroma2/FrameGemma-3-12b-it-FN17-Multilingual

## Resumen

FrameGemma-3-12b-it-FN17-Multilingual es un ajuste fino de google/gemma-3-12b-it desarrollado por el grupo sag-uniroma2 (Universidad de Roma Tor Vergata) dentro del estudio FrameLLaMA-Multilingual, publicado como Findings of EACL 2027. El modelo adapta un modelo multimodal gemma3 de 12B parametros con LoRA sobre los datos de instrucciones derivados de FrameNet 1.7 en ingles, italiano y urdu, con el objetivo de mejorar el razonamiento semantico entre lenguas.

La motivacion del trabajo es estudiar como el idioma de los datos de entrenamiento con semantica de marcos afecta al razonamiento semantico cross-lingual. El modelo se evalua en inferencia de lenguaje natural (XNLI y MultiNLI traducido) y en respuesta a preguntas (SQuAD), mostrando mejoras pequenas en NLI (por ejemplo, 0,79 frente a 0,75 en XNLI-EN zero-shot) y un descenso en QA respecto al modelo base.

Es relevante para investigadores que trabajan en semantica de marcos, adaptacion multilingue de modelos grandes y evaluacion de transferencia cross-lingual, asi como para equipos que necesiten un modelo ajustado para NLI multilingue en ingles, italiano y urdu. El checkpoint es un adaptador LoRA fusionado con el modelo base, publicado en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma3), adaptado mediante LoRA sobre las proyecciones de self-attention del modelo de lenguaje; torre de vision congelada |
| Parametros totales | 12B (modelo base google/gemma-3-12b-it); el recuento exacto del checkpoint no esta verificado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de evaluacion con vLLM (contexto nativo del base no detallado en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, it, ur (segun la model card y los tags) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-12b-it, un modelo multimodal gemma3 de 12B parametros. La adaptacion consiste en un LoRA de rango 8, alpha 8 y dropout 0,1 aplicado a las proyecciones de self-attention del modelo de lenguaje, con la torre de vision congelada. El adaptador se fusiona en el modelo base para producir el checkpoint final. Se utiliza la plantilla de chat de Gemma-3.

El entrenamiento usa el fichero `train_multilingual.json` del dataset sag-uniroma2/FrameLLaMA-Multilingual-Instructions, con 827,7K instancias (828K en total), distribuidas en 276K por idioma (ingles, italiano y urdu). Cada instancia contiene los campos `Instruction`, `Question`, `Answer` y `Task Family`, y cubre 1.221 marcos de FrameNet y 40 familias de tareas (definiciones de marcos, elementos de marco, unidades lexicas, ejemplos anotados y relaciones entre marcos), con preguntas abiertas, de si/no y de opcion multiple. Los textos en italiano y urdu son traducciones automaticas en las que los nombres de FrameNet (por ejemplo `Killing`, `Victim`) se mantienen sin traducir. La configuracion de entrenamiento esta disponible en `configs/adaptation/` del repositorio GitHub. No se detalla en la informacion si hubo RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Gemma-3.
- Razonamiento semantico basado en marcos (frame semantics) sobre FrameNet 1.7.
- Inferencia de lenguaje natural (NLI) en ingles, italiano y urdu: entailment, contradiction y neutral.
- Respuesta a preguntas extractiva (QA) en los tres idiomas.
- Soporte de preguntas abiertas, de si/no y de opcion multiple.
- Capacidad multimodal heredada del modelo base gemma3 (aunque la torre de vision se congela y el entrenamiento es textual); no se detalla su rendimiento tras el ajuste.
- Capacidades multilingues en en, it y ur, con nombres de FrameNet conservados en los tres idiomas.
- No se documenta soporte de tool calling, agentes, modo thinking, vision especifica tras el ajuste ni capacidades de audio en la informacion disponible.

## Casos de uso

- Investigacion en semantica de marcos: usar el modelo para responder preguntas sobre definiciones, elementos y relaciones entre marcos de FrameNet en los tres idiomas, aprovechando los 1.221 marcos cubiertos en el entrenamiento.
- Evaluacion de NLI multilingue: integrar el modelo como linea base o comparativa en estudios de inferencia natural en ingles, italiano y urdu, con la plantilla de prompt documentada y decodificacion determinista (temperatura 0,0, max_tokens 2).
- Estudio de transferencia cross-lingual: analizar como el idioma de los datos de entrenamiento afecta al rendimiento en otras lenguas, comparando las cifras reportadas con el modelo base.
- Sistemas de clasificacion semantica: adaptar el prompt para tareas de entailment, contradiction y neutral en pipelines de analisis de textos en ingles, italiano y urdu.
- Didactica y anotacion linguistica: generar explicaciones sobre marcos y unidades lexicas de FrameNet en contexto conversacional con la plantilla de chat de Gemma-3.
- Aplicaciones de busqueda semantica: usar el conocimiento de marcos y roles semanticos para enriquecer la recuperacion o clasificacion de menciones en corpus multilingues de los tres idiomas.
- Recomendacion de uso en QA: solo si el equipo acepta el descenso documentado respecto al modelo base; en caso contrario, usar el base para tareas de QA y reservar este modelo para NLI.

## Benchmarks y rendimiento

NLI (precision) en XNLI ingles y urdu y MultiNLI traducido a italiano, segun las tablas 4, 7 y 8 del articulo. La columna Avg. es la media de los tres conjuntos de test.

| Ajuste | Modelo | XNLI-EN | XNLI-UR | MT-MNLI-IT | Avg. |
|---|---|---:|---:|---:|---:|
| Zero-shot | Base | 0.75 | 0.52 | 0.66 | 0.64 |
| Zero-shot | Este modelo | 0.79 | 0.56 | 0.67 | 0.67 |
| Three-shot | Base | 0.80 | 0.56 | 0.71 | 0.69 |
| Three-shot | Este modelo | 0.81 | 0.58 | 0.71 | 0.70 |

Media sobre los cuatro conjuntos de test (incluyendo MT-MNLI-UR, tabla 3):

| Ajuste | Base | Este modelo |
|---|---:|---:|
| Zero-shot | 0.59 | 0.61 |
| Three-shot | 0.63 | 0.64 |

Respuesta a preguntas en SQuAD (Exact Match / F1):

| Modelo | Ingles | Italiano | Urdu |
|---|---|---|---|
| Base | 0.66 / 0.83 | 0.55 / 0.75 | 0.40 / 0.65 |
| Este modelo | 0.61 / 0.81 | 0.39 / 0.67 | 0.35 / 0.62 |

## Requisitos de hardware

- VRAM estimada para inferencia: el tamano del repo es de 24,4 GB, lo que corresponde a pesos en safetensors de aproximadamente 24 GB; con cuantizacion no disponible en la informacion para estimar reducciones.
- GPU recomendadas: no documentadas explicitamente; por el tamano del checkpoint, se requiere memoria suficiente para los pesos completos (orden de 24 GB o mas) o cuantizacion, no detallada.
- Cabe en GPU de consumo: no disponible sin datos de cuantizacion; en FP16 requeriria memoria superior a la de GPU de consumo tipicas.
- Opciones de despliegue: vLLM (documentado en la model card con `max_model_len=4096`), transformers y text-generation-inference (segun los tags).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLI XNLI-EN zero-shot | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| google/gemma-3-12b-it (base) | 12B | no disponible en la informacion | 0.75 | gemma | Hugging Face |
| sag-uniroma2/FrameGemma-3-12b-it-FN17-Multilingual | 12B | 4096 (config. de evaluacion) | 0.79 | gemma | Hugging Face |
| Variante 4B del estudio FrameLLaMA-Multilingual | 4B | no disponible | no disponible en la informacion | no disponible | mencionada en la model card, sin enlace |

## Limitaciones y advertencias

- La adaptacion multilingue mejora ligeramente el NLI para Gemma-3-12B, pero empeora el QA en los tres idiomas (por ejemplo, italiano 0,39/0,67 frente a 0,55/0,75 del base). Evaluar en la tarea objetivo antes de sustituir al base.
- El estudio senala que los resultados dependen del modelo y que no se realizo un control de igual tamano para Gemma.
- Los textos en italiano y urdu del dataset son traducciones automaticas; los nombres de FrameNet se mantienen sin traducir, lo que puede introducir artefactos linguisticos.
- El contexto usado en la evaluacion es de 4096 tokens; entradas mas largas pueden degradar el rendimiento.
- Riesgo de alucinacion inherente a modelos generativos de 12B; en tareas factuales sobre marcos conviene verificar contra FrameNet.
- Sesgos subyacentes del modelo base gemma-3-12b-it no evaluados en el estudio.
- Licencia Gemma Terms of Use: hay que revisar las condiciones de uso comercial y redistribucion derivadas de Gemma 3.
- El checkpoint es un adaptador LoRA fusionado; no se publica informacion de cuantizaciones oficiales.
- El repositorio GitHub, el paper de EACL 2027 y el dataset deben revisarse para detalles de configuracion y reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sag-uniroma2/FrameGemma-3-12b-it-FN17-Multilingual
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/sag-uniroma2/FrameLLaMA-Multilingual-Instructions
- Repositorio GitHub: https://github.com/crux82/FrameLLaMA-Multilingual
- Articulo previo (ACL 2026, solo ingles): https://aclanthology.org/2026.acl-short.55/
- Codigo del trabajo previo: https://github.com/crux82/FrameLLaMA
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Proyecto vLLM: https://github.com/vllm-project/vllm
