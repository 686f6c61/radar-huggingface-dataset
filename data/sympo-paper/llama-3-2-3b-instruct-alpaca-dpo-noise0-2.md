# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.2

## Resumen

Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.2 es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct desarrollado por el grupo de investigacion sympo-paper. Se trata de un modelo de generacion de texto de 3.212.749.824 parametros orientado a conversacion, entrenado con DPO (Direct Preference Optimization) sobre datos de comparacion de Alpaca en los que se invirtio aleatoriamente el 20 % de las etiquetas de preferencia, con el objetivo de evaluar la robustez de funciones de perdida simetricas frente a ruido en las preferencias.

El modelo forma parte del trabajo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026) y se inicializa desde el checkpoint sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT, que a su vez deriva del modelo instruct de Llama 3.2 de 3B. Su relevancia es principalmente metodologica: sirve como referencia reproducible para estudiar como afecta el ruido de etiquetas en el entrenamiento con preferencias y como mitigarlo con perdidas simetricas.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only con atencion por grupos), con una ventana de contexto de 128.000 tokens segun la especificacion del modelo base. El repositorio ocupa 6,4 GB en formato safetensors y se distribuye bajo la Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con GQA en el modelo base |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible en la ficha; compatible con cuantizacion estandar de llama.cpp/GGUF por ser arquitectura Llama |
| Idiomas soportados | no disponible en la model card (el modelo base Llama 3.2 soporta 8 idiomas oficiales) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (repo de 6,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde el checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT. Sobre esa base se aplica DPO con beta = 0,1 durante 1 epoca, con tasa de aprendizaje 5e-6, 150 pasos de warmup, optimizador AdamW, tamano de batch 64, longitud maxima de 512 tokens y longitud maxima de prompt de 256 tokens, en precision bfloat16 y con semilla 0.

Los datos de entrenamiento son los datos de comparacion de Alpaca de GPT-4-LLM (comparison_data_v2.json): respuestas de tres modelos a cada instruccion de Alpaca puntuadas por GPT-4, formando pares de preferencia con la respuesta mejor y peor puntuadas (descartando empates), con 2.000 prompts reservados como conjunto de test. La innovacion del experimento es la introduccion de ruido: en el 20 % de los pares de entrenamiento se intercambian chosen y rejected de forma independiente con probabilidad 0,2 (semilla 0). El objetivo es validar empiricamente el uso de perdidas simetricas para optimizacion de politicas con preferencias ruidosas, tal como se describe en el articulo asociado.

## Capacidades

- Generacion de texto conversacional en formato chat, manteniendo la plantilla de chat de Llama 3 con la que fue entrenado.
- Razonamiento basico e instrucciones de proposito general heredadas del modelo Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas a nivel de modelo de 3B, sin garantias especificas documentadas en la model card.
- Soporte multilingue heredado del modelo base (la model card no detalla idiomas concretos).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito en la informacion disponible.
- No se documentan capacidades de vision ni audio (el modelo base Llama 3.2 3B Instruct es solo texto; las variantes con vision son las 11B y 90B).

## Casos de uso

- Investigacion sobre aprendizaje con preferencias ruidosas: el modelo sirve como checkpoint de referencia para reproducir experimentos de DPO con ruido de etiquetas y comparar perdidas simetricas frente a DPO estandar en el codigo de SymPO.
- Evaluacion de robustez de metodos de alineacion: permite medir como degrada la calidad de las respuestas cuando el 20 % de las preferencias de entrenamiento estan invertidas, usando el split de test de 2.000 prompts reservado.
- Generacion de texto conversacional ligera: al derivar de Llama 3.2 3B Instruct, puede usarse para asistentes de chat de bajo coste en entornos con recursos limitados, siempre que se acepte la licencia Llama 3.2.
- Fine-tuning posterior como punto de partida: el checkpoint puede servir como inicializacion para experimentos propios de DPO o SFT en dominios concretos, aprovechando que ya ha pasado por SFT y DPO sobre Alpaca.
- Docencia y formacion: util para explicar de forma practica el efecto del ruido en las etiquetas de preferencia y las diferencias entre funciones de perdida en DPO.
- Comparativas controladas de hiperparametros: al fijar semilla, datos y configuracion (beta 0,1, 1 epoca, lr 5e-6), es un baseline reproducible para comparar variantes de optimizacion de politicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB de VRAM para contexto moderado.
- En cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits (GGUF Q4): aproximadamente 2-2,5 GB de pesos.
- GPU recomendadas: cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090; en entornos de servidor, A100, H100 o L40S para mayor throughput y contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16/FP16 con contexto corto, y en tarjetas de 4-6 GB usando cuantizacion de 4 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag tgi), endpoints compatibles, y llama.cpp/Ollama/vLLM por compatibilidad con la arquitectura Llama (no documentado explicitamente en la ficha).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.2 | 3,21B | 128.000 (base) | DPO con 20 % de ruido en preferencias | Llama 3.2 Community | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 | SFT + RLHF de Meta | Llama 3.2 Community | Hugging Face (oficial) |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | 128.000 (base) | SFT sobre Alpaca | Llama 3.2 Community | Hugging Face (sympo-paper) |
| Un DPO estandar sin ruido sobre el mismo SFT | 3,21B | 128.000 (base) | DPO con etiquetas limpias | Llama 3.2 Community | No disponible como checkpoint en la informacion proporcionada |

La comparativa directa mas relevante es con el modelo base Llama-3.2-3B-Instruct y con el checkpoint SFT del que parte: el modelo aqui descrito anade una etapa de DPO con ruido controlado, por lo que su interes es experimental y no de mejora de rendimiento general.

## Limitaciones y advertencias

- El entrenamiento introduce ruido deliberado en el 20 % de los pares de preferencia, lo que puede degradar la calidad de las respuestas respecto al modelo base o a un DPO limpio; no esta pensado como modelo de produccion.
- Riesgo de alucinacion propio de un modelo de 3B parametros, sin datos especificos de evaluacion en la ficha.
- La model card no documenta idiomas soportados ni evaluaciones de sesgo; se heredan las limitaciones conocidas de Llama 3.2 3B Instruct.
- Restricciones de licencia: uso sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; existen obligaciones de atribucion y restricciones para empresas con mas de 700 millones de usuarios mensuales segun la licencia de Llama 3.2.
- El modelo se distribuye sin garantias y con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documenta soporte de tool calling, agentes ni contexto extendido mas alla del heredado del modelo base; el entrenamiento se realizo con longitud maxima de 512 tokens, por lo que el comportamiento en contextos muy largos no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos de comparacion de Alpaca (GPT-4-LLM): https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
