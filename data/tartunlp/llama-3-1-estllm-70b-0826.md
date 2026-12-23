# tartuNLP/Llama-3.1-EstLLM-70B-0826

## Resumen

Llama-3.1-EstLLM-70B-0826 es un modelo de lenguaje causal de 70.553.706.496 parametros desarrollado por los grupos de investigacion TartuNLP y TalTechNLP (Estonia), financiado por el Ministerio de Educacion e Investigacion de Estonia dentro del programa "Estonian Language Technology Program 2018-2027". Se obtiene mediante preentrenamiento continuado del modelo base meta-llama/Llama-3.1-70B sobre aproximadamente 60.000 millones de tokens adicionales, con el objetivo de reforzar el rendimiento en estonio y en voro (una lengua minoritaria ugrofinesa estrechamente emparentada con el estonio).

El modelo es un modelo base de completado de texto, sin ajuste por instrucciones, disenado para ser reentrenado en tareas posteriores (fine-tuning) en lugar de usarse directamente como asistente conversacional. Su relevancia radica en que demuestra que un preentrenamiento continuado especifico de dominio linguistico sobre un LLM grande mejora sustancialmente tareas discriminativas y generativas en lenguas de bajos recursos: supera al Llama-3.1-70B original en gramatica estonia (0,901 frente a 0,785), flexion (0,9258 frente a 0,875), trivia (0,5000 frente a 0,421), winogrande-et (0,8042 frente a 0,742) y GlobalPIQA-et (0,80 frente a 0,66), asi como en traduccion flores en→et (29,73 BLEU frente a 24) y et→en (41,22 frente a 39,6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), familia Llama 3.1 |
| Parametros totales | 70.553.706.496 (70,55 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama-3.1-70B soporta 128.000 tokens, pero no se confirma explicitamente para este modelo) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en safetensors en precision completa; la cuantizacion depende de la herramienta de despliegue) |
| Idiomas soportados | Estonio (et), voro (vro) y ingles (en) |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer causal decoder-only de Llama-3.1-70B, con 70.553.706.496 parametros densos. El proceso de entrenamiento consiste en un preentrenamiento continuado (continued pre-training) sobre aproximadamente 60.000 millones de tokens adicionales, partiendo de los pesos de meta-llama/Llama-3.1-70B. No se detalla en la informacion disponible la composicion exacta del dataset de preentrenamiento continuado, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones; de hecho, la model card indica explicitamente que se trata de un modelo base sin instruction tuning.

La innovacion principal es el enfoque de adaptacion linguistica: en lugar de entrenar un modelo desde cero para estonio y voro, se parte de un LLM multilingue de gran escala y se especializa con datos de estas dos lenguas. Los resultados publicados muestran mejoras notables en tareas morfologicas y gramaticales del estonio (idioma con morfologia aglutinante compleja) y en voro, una lengua de bajos recursos con muy pocos datos disponibles. El modelo tambien se evalua en tareas de traduccion generativa entre estonio, voro e ingles.

## Capacidades

- Generacion de texto autoregresiva en estonio, voro e ingles.
- Capacidades discriminativas evaluadas mediante logits: comprension lectora (belebele), gramatica (grammar-et), flexion morfologica (inflection-et), conocimiento (trivia-et), razonamiento (winogrande, xcopa, GlobalPIQA) y examenes academicos (exam-et).
- Traduccion generativa entre estonio e ingles y entre estonio y voro (evaluada en flores).
- Capacidad de completado de texto para fine-tuning posterior en tareas downstream.
- No dispone de instruction tuning ni de modo conversacional por defecto.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a los tres idiomas indicados (et, vro, en).

## Casos de uso

- Traduccion automatica estonio-ingles y estonio-voro: el modelo obtiene 29,73 BLEU en flores en→et y 41,22 BLEU en et→en, por encima del Llama-3.1-70B base (24 y 39,6 respectivamente), lo que lo hace adecuado como motor de traduccion o como base para fine-tuning en dominios especificos.
- Generacion de texto en estonio para aplicaciones editoriales o de contenidos: al haber sido preentrenado continuadamente con 60.000 millones de tokens en estonio, produce texto mas natural y gramaticalmente correcto que el modelo base original en este idioma.
- Procesamiento de lengua voro para preservacion linguistica: es uno de los pocos modelos de 70B con competencia demostrada en voro (0,928 en sib200, 0,820 en smugricopa mc), util para digitalizacion, traduccion y documentacion de esta lengua minoritaria.
- Fine-tuning para tareas de clasificacion y extraccion de informacion en estonio: las tareas discriminativas evaluadas (gramatica, flexion, trivia, comprension lectora) muestran que el modelo es una buena base para ajustar clasificadores o sistemas de extraccion mediante logits.
- Sistemas de correccion gramatical y morfologica en estonio: el rendimiento en grammar-et (0,901) e inflection-et (0,9258) lo hace adecuado como base para herramientas de revision linguistica.
- Investigacion en adaptacion linguistica de LLM: sirve como referencia metodologica para estudiar como el preentrenamiento continuado afecta a lenguas de bajos recursos sin degradar demasiado el rendimiento en ingles (MMLU-Redux 0,78 frente a 0,795 del base).
- Generacion de preguntas y respuestas o sistemas de evaluacion academica en estonio: el resultado en exam-et (0,717) permite usarlo como base para sistemas de evaluacion o tutoria en contexto educativo estonio.

## Benchmarks y rendimiento

Resultados discriminativos en estonio (exactitud):

| Modelo | belebele-et | exam-et | grammar-et | inflection-et | trivia-et | winogrande-et | xcopa-et | GlobalPIQA-et |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-72B | 0,8944 | 0,706 | 0,8080 | 0,6177 | 0,3463 | 0,6570 | 0,6720 | 0,6000 |
| Llama-3.1-70B | 0,898 | 0,736 | 0,785 | 0,875 | 0,421 | 0,742 | 0,668 | 0,66 |
| **Llama-3.1-EstLLM-70B-0826** | 0,8042 | 0,717 | 0,901 | 0,9258 | 0,5000 | 0,8042 | 0,7740 | 0,80 |
| gemma-3-27b-pt | 0,8989 | 0,824 | 0,9140 | 0,8821 | 0,3900 | 0,7702 | 0,80 | 0,70 |
| EuroLLM-22B-2512 | 0,8133 | 0,678 | 0,9030 | 0,6186 | 0,4238 | 0,674 | 0,79 | 0,83 |
| gemma-3-12b-pt | 0,8722 | 0,758 | 0,8510 | 0,7905 | 0,3275 | 0,69 | 0,7720 | 0,73 |

Resultados discriminativos en voro:

| Modelo | belebele (acc) | sib200 (acc) | smugricopa mc (acc) |
|---|---|---|---|
| Qwen2.5-72B | 0,606 | 0,864 | 0,588 |
| Llama-3.1-70B | 0,740 | 0,864 | 0,742 |
| **Llama-3.1-EstLLM-70B-0826** | 0,764 | 0,928 | 0,820 |
| Apertus-70B-2509 | 0,654 | 0,856 | 0,646 |
| gemma-3-27b-pt | 0,756 | 0,864 | 0,680 |
| EuroLLM-22B-2512 | 0,622 | 0,856 | 0,674 |

Resultados discriminativos en ingles:

| Modelo | belebele-en | MMLU-Redux | winogrande |
|---|---|---|---|
| Qwen2.5-72B | 0,9589 | 0,868 | 0,7822 |
| Llama-3.1-70B | 0,95 | 0,795 | 0,837 |
| **Llama-3.1-EstLLM-70B-0826** | 0,9278 | 0,78 | 0,7987 |
| gemma-3-27b-pt | 0,9411 | 0,797 | 0,7845 |

Resultados generativos de traduccion estonio-ingles (BLEU en flores):

| Modelo | en→et | et→en |
|---|---|---|
| Qwen2.5-72B | 8,5776 | 23,82 |
| Llama-3.1-70B | 24 | 39,6 |
| **Llama-3.1-EstLLM-70B-0826** | 29,73 | 41,22 |
| gemma-3-27b-pt | 15,98 | 25,87 |
| EuroLLM-22B-2512 | 19,89 | 22,33 |
| EuroLLM-9B | 29,0 | 41,177 |

Los resultados de traduccion estonio-voro se muestran parcialmente en la informacion disponible (la tabla aparece truncada), por lo que no se reproducen completos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 141 GB de pesos, por lo que se necesitan al menos 2 GPU de 80 GB (A100/H100) o configuraciones equivalentes con sharding.
- En cuantizacion de 8 bits: aproximadamente 70-75 GB de VRAM, viable en una unica GPU de 80 GB (A100/H100) o en dos RTX 4090 de 24 GB con offloading.
- En cuantizacion de 4 bits: aproximadamente 35-40 GB de VRAM, viable en dos RTX 4090 (48 GB combinados) o en una RTX A6000 de 48 GB.
- No cabe en una unica GPU de consumo (RTX 4090 de 24 GB) en precision completa ni en 8 bits; en 4 bits requiere al menos dos GPU o tecnicas de offloading a CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible), y en general cualquier runtime compatible con arquitectura Llama (vLLM, llama.cpp con GGUF, Ollama) si se convierten los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estonio (grammar/inflection) | Voro (sib200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Llama-3.1-EstLLM-70B-0826** | 70,55 B | No disponible | 0,901 / 0,9258 | 0,928 | Llama 3.1 Community | Hugging Face |
| Llama-3.1-70B (base) | 70 B | 128.000 tokens | 0,785 / 0,875 | 0,864 | Llama 3.1 Community | Hugging Face |
| Qwen2.5-72B | 72 B | No disponible | 0,8080 / 0,6177 | 0,864 | Apache 2.0 (Qwen) | Hugging Face |
| EuroLLM-22B-2512 | 22 B | No disponible | 0,9030 / 0,6186 | 0,856 | No disponible | Hugging Face |
| gemma-3-27b-pt | 27 B | No disponible | 0,9140 / 0,8821 | 0,864 | Gemma Terms | Hugging Face |

El modelo supera al Llama-3.1-70B original en la mayoria de tareas estonias y de voro, a costa de una ligera perdida en ingles (MMLU-Redux 0,78 frente a 0,795). Frente a modelos mas pequenos como EuroLLM-22B o gemma-3-27b, ofrece mejor rendimiento en voro y en flexion estonia, aunque gemma-3-27b-pt obtiene mejores resultados en exam-et y grammar-et.

## Limitaciones y advertencias

- Es un modelo base sin instruction tuning: no debe usarse directamente como chatbot ni para seguir instrucciones; requiere fine-tuning o tecnicas de prompting especificas.
- No se dispone de datos sobre sesgos; al estar entrenado con datos web, es probable que herede sesgos presentes en el corpus original de Llama-3.1 y en los datos adicionales de estonio y voro.
- Riesgo de alucinacion: como todo LLM generativo, puede producir contenido factualmente incorrecto, especialmente en tareas de conocimiento (trivia-et 0,5000, el mejor de la comparativa pero aun lejos de la fiabilidad total).
- La licencia Llama 3.1 Community License Agreement impone restricciones para uso comercial (requiere cumplir la politica de uso aceptable y, para empresas con mas de 700 millones de usuarios mensuales, solicitar licencia adicional a Meta).
- El rendimiento en ingles es ligeramente inferior al del modelo base original (MMLU-Redux 0,78 frente a 0,795; belebele-en 0,9278 frente a 0,95), por lo que no es la mejor opcion si el ingles es el idioma principal.
- La longitud de contexto no se documenta explicitamente para este modelo; conviene verificar si mantiene los 128.000 tokens del Llama-3.1-70B base.
- La cobertura linguistica se limita a estonio, voro e ingles; no se garantiza un buen rendimiento en otras lenguas.
- El tamano del repositorio (141,1 GB) y los 70,55 B de parametros implican requisitos de hardware elevados para inferencia en precision completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-0826
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B
- Organizacion TartuNLP: https://huggingface.co/tartuNLP
- Organizacion TalTechNLP: https://huggingface.co/TalTechNLP
- Articulo arXiv referenciado en los tags: arxiv:2603.02041 (no se dispone de URL directa en la informacion proporcionada)
