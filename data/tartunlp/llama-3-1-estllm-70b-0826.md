# tartuNLP/Llama-3.1-EstLLM-70B-0826

## Resumen

Llama-3.1-EstLLM-70B-0826 es un modelo de lenguaje de tipo causal (solo decodificador) desarrollado conjuntamente por los grupos de investigacion TartuNLP y TalTechNLP, financiado por el Ministerio de Educacion e Investigacion de Estonia dentro del programa "Estonian Language Technology Program 2018-2027". Se construye sobre meta-llama/Llama-3.1-70B mediante preentrenamiento continuado con aproximadamente 60B tokens adicionales, con el objetivo de reforzar las capacidades del modelo en estonio (et) y en voro (vro), manteniendo el ingles (en) como idioma de soporte.

El modelo es una version base, sin ajuste de instrucciones: no esta pensado para uso directo en chat, sino como punto de partida para fine-tuning en tareas concretas. Su relevancia actual radica en que demuestra que el preentrenamiento continuado sobre un modelo base de 70B puede mejorar de forma sustancial el rendimiento en una lengua de menor presencia digital como el estonio y en una lengua regional en peligro de desaparicion como el voro, superando en varias pruebas discriminatorias y generativas a modelos mas grandes o de proposito general.

La arquitectura subyacente es la de Llama 3.1 70B, un transformer denso de 70.553.706.496 parametros (segun metadatos del Hub), con licencia Llama 3.1 Community License Agreement. El repo pesa 141,1 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (hereda la arquitectura de meta-llama/Llama-3.1-70B) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K tokens, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas; se infiere compatibilidad con cuantizacion estandar de transformers/GGUF al estar en safetensors) |
| Idiomas soportados | Ingles (en), estonio (et), voro (vro) |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-70B y aplica un preentrenamiento continuado sobre aproximadamente 60B tokens. La model card no detalla la composicion exacta del corpus ni si hubo etapas de RLHF o DPO; al tratarse de un modelo base, no se espera alineamiento por instrucciones. No se mencionan innovaciones tecnicas adicionales mas alla del propio preentrenamiento continuado.

Se trata de un fine-tune sobre el checkpoint oficial de Llama 3.1 70B, por lo que hereda su arquitectura de transformer causal con atencion por grupos (GQA) y la tokenizacion original. La model card advierte explicitamente de que se trata de un modelo de completado de texto base que no ha sido ajustado para instrucciones, por lo que debe usarse como base para fine-tuning en tareas posteriores y no directamente como asistente conversacional.

## Capacidades

- Generacion de texto y completado de secuencias en estonio, voro e ingles.
- Razonamiento y conocimiento linguistico en estonio: la model card reporta mejoras en gramatica, inflexion, trivia, winogrande y xcopa en estonio respecto al modelo base.
- Rendimiento en voro: evaluaciones en belebele, sib200 y smugricopa muestran capacidad para tareas de comprension en voro.
- Traduccion generativa: traduccion estonio-ingles y estonio-voro (y viceversa) evaluada con BLEU en flores y smugri.
- Capacidad multilingue limitada al trio et/vro/en; no se documentan capacidades en otros idiomas.
- No se documenta soporte de tool calling, function calling, modo agente ni razonamiento multi-paso: al ser un modelo base sin ajuste de instrucciones, estas capacidades no estan garantizadas.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Fine-tuning para tareas linguisticas en estonio: el modelo sirve como base para ajustar clasificadores de texto, modelos de analisis gramatical o sistemas de correccion en estonio, aprovechando su rendimiento superior en pruebas como grammar-et (0,901) e inflection-et (0,9258).
- Traduccion automatica estonio-ingles en produccion: con un BLEU de 29,73 en flores en→et y 41,22 en et→en, puede integrarse en pipelines de traduccion de documentacion o contenido web, siempre que se fine-tune o se envuelva en un sistema de generacion controlado.
- Traduccion y preservacion del voro: con BLEU reportado en flores smugri et→vro y vro→et, puede emplearse en iniciativas de documentacion, subtitulado o materiales educativos en voro, un caso de uso con impacto en preservacion linguistica.
- Desarrollo de asistentes conversacionales en estonio: tras fine-tuning con datos de instrucciones, puede servir como nucleo de chatbots o asistentes virtuales para servicios publicos o empresas estonias.
- Generacion de contenido y resumen en estonio: el modelo puede ser fine-tuneado para redaccion, resumen o parafraseo en estonio, aprovechando su conocimiento gramatical y de dominio.
- Investigacion en tecnicas de preentrenamiento continuado: sirve como referencia reproducible para estudiar como el preentrenamiento continuado sobre lenguas de bajos recursos afecta al rendimiento multilingue.
- Evaluacion comparativa de modelos multilingues: los datos de la model card permiten usar este checkpoint como baseline en estudios sobre adaptacion linguistica de LLM de 70B.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor. Se presentan solo para las tareas en las que hay datos; el resto no esta disponible en la informacion proporcionada.

### Discriminativo en estonio (precision)

| Modelo | belebele-et | exam-et | grammar-et | inflection-et | trivia-et | winogrande-et | xcopa-et | GlobalPIQA-et |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-72B | 0,8944 | 0,706 | 0,8080 | 0,6177 | 0,3463 | 0,6570 | 0,6720 | 0,6000 |
| Llama-3.1-70B | 0,898 | 0,736 | 0,785 | 0,875 | 0,421 | 0,742 | 0,668 | 0,66 |
| **Llama-3.1-EstLLM-70B-0826** | 0,8042 | 0,717 | 0,901 | 0,9258 | 0,5000 | 0,8042 | 0,7740 | 0,80 |
| gemma-3-27b-pt | 0,8989 | 0,824 | 0,9140 | 0,8821 | 0,3900 | 0,7702 | 0,80 | 0,70 |
| EuroLLM-22B-2512 | 0,8133 | 0,678 | 0,9030 | 0,6186 | 0,4238 | 0,674 | 0,79 | 0,83 |

### Discriminativo en voro (precision)

| Modelo | belebele | sib200 | smugricopa mc |
|---|---|---|---|
| Qwen2.5-72B | 0,606 | 0,864 | 0,588 |
| Llama-3.1-70B | 0,740 | 0,864 | 0,742 |
| **Llama-3.1-EstLLM-70B-0826** | 0,764 | 0,928 | 0,820 |
| Apertus-70B-2509 | 0,654 | 0,856 | 0,646 |
| gemma-3-27b-pt | 0,756 | 0,864 | 0,680 |

### Discriminativo en ingles

| Modelo | belebele-en | MMLU-Redux | winogrande |
|---|---|---|---|
| Qwen2.5-72B | 0,9589 | 0,868 | 0,7822 |
| Llama-3.1-70B | 0,95 | 0,795 | 0,837 |
| **Llama-3.1-EstLLM-70B-0826** | 0,9278 | 0,78 | 0,7987 |
| gemma-3-27b-pt | 0,9411 | 0,797 | 0,7845 |

### Traduccion estonio-ingles (BLEU, flores)

| Modelo | en→et | et→en |
|---|---|---|
| Qwen2.5-72B | 8,5776 | 23,82 |
| Llama-3.1-70B | 24 | 39,6 |
| **Llama-3.1-EstLLM-70B-0826** | 29,73 | 41,22 |
| gemma-3-27b-pt | 15,98 | 25,87 |
| EuroLLM-22B-2512 | 19,89 | 22,33 |

### Traduccion estonio-voro (BLEU, flores smugri)

| Modelo | et→vro | vro→et |
|---|---|---|
| Qwen2.5-72B | 15,517 | 25,118 |
| Llama-3.1-70B | no disponible | no disponible |

## Requisitos de hardware

- Inferencia en precision completa (bf16): el modelo tiene 70.553.706.496 parametros, lo que requiere aproximadamente 141 GB de VRAM solo para los pesos, mas memoria para el contexto y el estado de atencion. Esto implica GPU de clase A100 80GB (par de ellas o mas), H100 80GB o configuraciones multi-GPU.
- Cuantizacion en 8 bits: reduce los pesos a aproximadamente 70 GB, lo que permite inferencia en un solo H100/A100 de 80GB o en configuraciones duales de RTX 4090 24GB. No obstante, no se documentan cuantizaciones publicadas para este checkpoint concreto, por lo que la disponibilidad de GGUF/AWQ/GPTQ es no disponible.
- Cuantizacion en 4 bits (si se generase): aproximadamente 35-40 GB, lo que requeriria al menos dos RTX 4090 24GB o una GPU de 48GB (A6000, L40S). No confirmado en la informacion disponible.
- No cabe en una unica GPU de consumo (RTX 3090/4090 24GB) ni siquiera en 4 bits sin tecnicas de offloading.
- Opciones de despliegue: la model card indica compatibilidad con transformers, safetensors y text-generation-inference (TGI), con endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni otros servidores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Llama-3.1-EstLLM-70B-0826** | 70,55B | no disponible | Mejor en grammar-et, inflection-et, trivia-et, winogrande-et, xcopa-et, GlobalPIQA-et y en voro (belebele, sib200, smugricopa) | Llama 3.1 Community License | Hugging Face (tartuNLP) |
| meta-llama/Llama-3.1-70B | 70B | 128K (modelo base) | Mejor en belebele-et, exam-et y en MMLU-Redux/belebele-en; peor en voro | Llama 3.1 Community License | Hugging Face (meta-llama) |
| Qwen2.5-72B | 72B | no disponible | Mejor en MMLU-Redux-en y belebele-en; peor en voro y traduccion et-en | Apache 2.0 (modelo base) | Hugging Face (Qwen) |
| google/gemma-3-27b-pt | 27B | no disponible | Mejor en exam-et y grammar-et; peor en traduccion y en varias tareas de voro | Gemma Terms of Use | Hugging Face (google) |

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no debe usarse directamente como asistente conversacional; la model card advierte explicitamente de que requiere fine-tuning para tareas posteriores.
- Sesgos conocidos: no se documentan; al heredar de Llama 3.1 70B, es previsible que arrastre los sesgos del modelo base, pero no hay datos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta, aunque es inherente a los modelos de lenguaje generativos y al no estar alineado por instrucciones.
- Contexto: la model card no especifica la longitud de contexto de este checkpoint; aunque Llama 3.1 soporta 128K, no se confirma que se mantenga tras el preentrenamiento continuado.
- Cobertura de idiomas limitada a et, vro y en; el rendimiento en otros idiomas (incluido el castellano) no esta documentado.
- Licencia: Llama 3.1 Community License Agreement, con restricciones de uso comercial que deben revisarse antes de desplegar en produccion; no es una licencia permisiva como Apache 2.0 o MIT.
- El modelo no tiene cuantizaciones publicadas documentadas y el repo pesa 141,1 GB, lo que complica su despliegue en infraestructura modesta.
- Los enlaces a paper y demo no estan disponibles en la informacion proporcionada (solo se referencia el ID arXiv 2603.02041 en los tags del Hub).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-0826
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B
- Grupo TartuNLP: https://huggingface.co/tartuNLP
- Grupo TalTechNLP: https://huggingface.co/TalTechNLP
- Paper (referencia en tags del Hub, ID arXiv): arxiv:2603.02041 (no se proporciona URL directa en la informacion disponible)
