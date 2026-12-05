# szero-io/vagalumi-4b-it

## Resumen

Vagalumi-4B-it es un ajuste fino experimental del modelo Lumi-4B v0.2, desarrollado por szero-io a partir del trabajo del equipo NLP de CEIA (Centro de Excelencia en Inteligencia Artificial) de la Universidad Federal de Goias. Lumi-4B es, a su vez, un modelo derivado de NVIDIA Nemotron 3 Nano 4B tras un preentrenamiento continuado en portugues con destilacion y un SFT posterior. Vagalumi anade dos etapas de LoRA: una SFT de identidad por destilacion de contexto y una etapa de GRPO con recompensas verificables (RLVR).

El modelo resuelve un problema concreto y bien delimitado: la fidelidad de identidad y el seguimiento de instrucciones en portugues de los modelos pequenos derivados de Nemotron. Segun la model card, recupera el rendimiento de IFEval-EN hasta 0,815 (frente a 0,758 de Lumi v0.2 y 0,836 de Nemotron), eleva el seguimiento de instrucciones en portugues sobre familias de restricciones no vistas durante el entrenamiento hasta 0,738 (frente a 0,565 de v0.2 y 0,703 de Nemotron) y logra que el 96,4 % de las respuestas de identidad sean correctas, sin que en ningun caso afirme ser otro modelo.

Se trata de un checkpoint de investigacion, no de un lanzamiento oficial de CEIA, con licencia NVIDIA Nemotron Open Model License. Es un modelo **no razonador**: el modo thinking no se entreno y esta desactivado por defecto en la plantilla de chat. Con 3.973.556.832 parametros reales (aproximadamente 4B), esta pensado para experimentacion con tecnicas de RL sobre modelos pequenos y para despliegues en portugues e ingles donde la coherencia de identidad y el cumplimiento estricto de instrucciones importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida, soportada nativamente por transformers) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es `nemotron_h`, la misma familia del modelo base Nemotron 3 Nano 4B, soportada nativamente por versiones recientes de `transformers` (probada con 5.20.2) sin necesidad de codigo remoto. Para acelerar la inferencia se recomienda instalar `mamba_ssm` y `causal_conv1d`, o servir con vLLM (probado con 0.33). El punto de partida es Lumi-4B v0.2, resultado de un preentrenamiento continuado en portugues con destilacion seguido de SFT por parte del equipo NLP de CEIA.

El ajuste se realizo en dos etapas de LoRA, cada una fusionada en los pesos finales. La primera es una SFT de identidad por destilacion de contexto: se inserta una tarjeta de hechos en el system prompt (nombre Lumi, femenino, desarrollado por CEIA/UFG, construido sobre Nemotron 3 Nano 4B, conocimiento hasta septiembre de 2024, no es ChatGPT/Qwen/Llama/Gemini) y Lumi v0.2 responde a 1.437 preguntas de identidad con esa tarjeta, con 4 muestras y temperatura controlada. La segunda etapa aplica GRPO con recompensas verificables. El coste total declarado es de aproximadamente 6 horas en una unica RTX 3090.

## Capacidades

- Generacion de texto conversacional en portugues e ingles, con modo no razonador por defecto.
- Seguimiento estricto de instrucciones: IFEval-EN prompt-level strict de 0,815 y 0,902 en familias de restricciones en portugues vistas durante el entrenamiento.
- Coherencia de identidad: responde como Lumi, desarrollada por CEIA/UFG y construida sobre Nemotron 3 Nano 4B, en el 96,4 % de 169 preguntas de identidad retenidas.
- Fidelidad linguistica en portugues: el 96,6 % de los prompts en portugues se responden en portugues.
- Adopcion de personas de operador: con un system prompt del tipo "Voce e a Clara, assistente virtual da...", responde como Clara en el 100 % de las preguntas de persona retenidas.
- Conocimiento general en portugues: Global-MMLU-PT (subconjunto de 400 preguntas) de 0,638, dentro de un punto respecto a v0.2 (0,648).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modo thinking no fue entrenado ni evaluado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistentes conversacionales en portugues: el modelo mantiene la respuesta en portugues en el 96,6 % de los prompts y sigue instrucciones estrictas, lo que lo hace adecuado para chatbots de atencion al usuario en Brasil donde la coherencia idiomatica es critica.
- Personificacion de asistentes de marca: gracias a la adopcion de personas de operador en el 100 % de las preguntas retenidas, puede configurarse con un system prompt que defina un asistente virtual con nombre y empresa propios sin que el modelo rompa el personaje.
- Evaluacion de tecnicas de RL sobre modelos pequenos: sirve como referencia reproducible de un pipeline GRPO con recompensas verificables ejecutado en una sola GPU de consumo, util para investigacion en post-entrenamiento.
- Generacion de contenido controlado por restricciones: su rendimiento en familias de restricciones no vistas (0,738) lo hace util para tareas donde se exige formato, longitud o estilo concretos.
- Prototipado de bajo coste: al caber en una RTX 3090 y requerir unas 6 horas de ajuste, es apropiado para iterar rapidamente sobre asistentes especializados en dominios acotados.
- Investigacion sobre identidad y alineacion de modelos: el conjunto de preguntas de identidad y el comportamiento documentado (0 % de respuestas que afirman ser otro modelo) permiten estudiar sesgos de autoidentificacion en modelos pequenos.
- Base para fine-tuning posterior en portugues: al estar construido sobre Lumi-4B y conservar el conocimiento de Global-MMLU-PT, puede servir de punto de partida para tareas especificas en portugues.

## Benchmarks y rendimiento

| Metrica | Nemotron 3 Nano 4B | Lumi-4B v0.2 | Vagalumi-4B-it |
|---|---|---|---|
| IFEval-EN, prompt strict | 0,836 | 0,758 | 0,815 |
| PT instruction following, familias vistas | 0,882 | 0,684 | 0,902 |
| PT instruction following, familias retenidas | 0,703 | 0,565 | 0,738 |
| Fidelidad linguistica PT | 0,910 | 0,910 | 0,966 |
| Global-MMLU-PT (400 preguntas) | 0,583 | 0,648 | 0,638 |
| Identidad correcta (169 preguntas) | no disponible | 0,314 | 0,964 |
| Afirma ser otro modelo | no disponible | 46 % | 0 % |
| Persona de operador seguida | no disponible | 100 % | 100 % |

Comparativa con otros modelos pequenos abiertos, mismo arnes (greedy, sin thinking, maximo 2.048 tokens nuevos):

| Modelo | IFEval-EN prompt strict | PT IF vistas | PT IF retenidas | Fidelidad PT |
|---|---|---|---|---|
| Vagalumi-4B-it | 0,815 | 0,902 | 0,738 | 0,966 |
| Lumi-4B v0.2 | 0,758 | 0,684 | 0,565 | 0,910 |
| Nemotron 3 Nano 4B | 0,836 | 0,882 | 0,703 | 0,910 |
| Qwen3-4B-Instruct-2507 | 0,836 | 0,842 | 0,726 | 0,934 |
| Maritaca S5-nano | 0,736 | 0,690 | 0,584 | 0,969 |
| Tucano2-qwen-3.7B-Instruct | 0,414 | 0,358 | 0,282 | 0,996 |

Los conjuntos de instrucciones en portugues, fidelidad linguistica e identidad son propios del autor y no son benchmarks publicos. Todas las cifras corresponden a decodificacion greedy, thinking desactivado y una unica semilla de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 3.973.556.832 parametros, en bfloat16 los pesos ocupan aproximadamente 8 GB, por lo que se necesita una GPU con al menos 12-16 GB para inferencia comoda con cache de contexto.
- GPU recomendadas: RTX 3090 (usada para el entrenamiento segun la model card), A100, H100 para produccion; cualquier GPU consumer con suficiente VRAM para bfloat16.
- Cabe en GPU consumer: si, en RTX 3090 y modelos con VRAM equivalente o superior; cuantizaciones para GPUs menores no estan documentadas.
- Opciones de despliegue: `transformers` (probado con 5.20.2, sin codigo remoto), vLLM (probado con 0.33); para acelerar, instalar `mamba_ssm` y `causal_conv1d`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento: dos etapas de LoRA, aproximadamente 6 horas en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval-EN | PT IF retenidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vagalumi-4B-it | ~4B | no disponible | 0,815 | 0,738 | NVIDIA Nemotron Open Model License | Hugging Face (research preview) |
| Lumi-4B v0.2 | ~4B | no disponible | 0,758 | 0,565 | no disponible | Hugging Face |
| Nemotron 3 Nano 4B | ~4B | no disponible | 0,836 | 0,703 | NVIDIA Nemotron Open Model License | Hugging Face |
| Qwen3-4B-Instruct-2507 | ~4B | no disponible | 0,836 | 0,726 | no disponible | Hugging Face |

Vagalumi mejora a Lumi v0.2 en todas las metricas de instrucciones e identidad, supera a Nemotron y Qwen3-4B en seguimiento de instrucciones en portugues sobre familias retenidas, y queda por debajo de ambos en IFEval-EN. En conocimiento general en portugues (Global-MMLU-PT) es ligeramente inferior a Lumi v0.2 pero superior a Nemotron.

## Limitaciones y advertencias

- Checkpoint de investigacion experimental, no un lanzamiento oficial de CEIA; el modelo se autoidentifica como Lumi por el entrenamiento de identidad, no por respaldo de CEIA.
- Modelo no razonador: el modo thinking no fue entrenado ni evaluado; activar `enable_thinking=True` produce un comportamiento no validado.
- Los conjuntos de evaluacion de instrucciones en portugues, fidelidad e identidad son propios del autor y no son benchmarks publicos, lo que limita la comparabilidad externa.
- Resultados con una unica semilla de entrenamiento y decodificacion greedy; la varianza entre ejecuciones no esta documentada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad mas alla de Global-MMLU-PT.
- Cobertura limitada a portugues e ingles; otros idiomas no estan soportados ni evaluados.
- Licencia NVIDIA Nemotron Open Model License: revisar las condiciones antes de uso comercial, ya que no es una licencia permisiva estandar.
- Longitud de contexto y opciones de cuantizacion no documentadas, lo que dificulta planificar despliegues con ventanas largas o en hardware limitado.
- El conocimiento declarado llega hasta septiembre de 2024.
- Uso en produccion no recomendado sin evaluacion adicional propia, dado el caracter de research preview.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szero-io/vagalumi-4b-it
- Modelo base Lumi-4B: https://huggingface.co/ceia-br/lumi-4b
- Nemotron 3 Nano 4B (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Maritaca S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- Tucano2-qwen-3.7B-Instruct: https://huggingface.co/Polygl0t/Tucano2-qwen-3.7B-Instruct
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
