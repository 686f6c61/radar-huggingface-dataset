# Thox-ai/ThoxQwen3.8-2B-Reason-GGUF

## Resumen

ThoxQwen3.8-2B-Reason es un modelo de razonamiento de 2B parametros desarrollado por THOX.ai (usuario Thox-ai en Hugging Face) mediante un ajuste fino con LoRA sobre el modelo base empero-ai/Qwen3.8-2B-Distill. El objetivo declarado es ofrecer razonamiento chain-of-thought y llamadas a herramientas nativas en dispositivos moviles y hardware de borde, con un consumo de memoria contenido y una longitud de respuesta reducida. Se distribuye principalmente en formato GGUF para su uso con llama.cpp y Ollama, e incluye variantes optimizadas por tamano para distintos dispositivos de la propia marca THOX.

La innovacion principal es el entrenamiento por autodestilacion: el LoRA se entreno sobre las respuestas correctas mas cortas que generaba el propio modelo base, lo que reduce el numero de tokens de razonamiento (mediana de 209 a 150 tokens en GSM8K) y fuerza un formato de respuesta en caja `\boxed{}` que facilita la evaluacion automatica. El modelo esta pensado para integrarse en el motor on-device de ThoxChat para iPhone y en placas ARM como la Allwinner A733, con seis tamanos de cuantizacion que van de 1,13 GB a 2,08 GB.

Con 1.942.653.248 parametros y licencia Apache-2.0, se posiciona como una opcion practica para inferencia local en movil y edge computing, donde modelos mayores no caben. Su ventana de contexto depende del despliegue: 8.192 tokens en la configuracion ThoxAir y 32.768 en ThoxMini, ThoxClip y ThoxKey. El modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.8-2B-Distill), ajuste fino con LoRA |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (ThoxAir) / 32.768 tokens (ThoxMini, ThoxClip, ThoxKey); automatico en iPhone |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de empero-ai/Qwen3.8-2B-Distill, un transformer decoder-only de aproximadamente 1,94 mil millones de parametros. Sobre esa base, THOX.ai aplico un ajuste fino con LoRA entrenado mediante autodestilacion: se seleccionaron las respuestas correctas mas cortas generadas por el propio modelo base y se uso ese conjunto para ensenar al modelo a razonar con menos tokens y a emitir la respuesta final en formato `\boxed{}`. Los datasets citados en la model card incluyen openai/gsm8k, EleutherAI/hendrycks_math, allenai/ai2_arc y NousResearch/hermes-function-calling-v1, lo que sugiere un entrenamiento orientado a matematicas, razonamiento cientifico y llamadas a funciones.

La innovacion tecnica destacable es la combinacion de compresion del razonamiento (reduccion de la mediana de tokens de 209 a 150 en GSM8K y de 239 a 210 en MATH) con un formato de respuesta estrictamente delimitado que mejora la evaluabilidad. El modelo tambien incorpora el uso de etiquetas think para el razonamiento interno, segun los tags de la model card. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset, y no se menciona el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento chain-of-thought con etiquetas think y respuesta final en formato `\boxed{}`.
- Razonamiento matematico (GSM8K, MATH niveles 1-4) y cientifico (ARC-Challenge).
- Llamadas a herramientas y funciones nativas (tool calling / function calling), con una tasa de llamada nativa del 100% en la evaluacion del autor.
- Capacidad de abstenerse de llamar a herramientas cuando no son relevantes (100% en la prueba del autor).
- Razonamiento multi-paso orientado a agentes.
- Optimizado para inferencia on-device en dispositivos moviles y placas ARM.
- No dispone de capacidades de vision, audio ni otros modalidades segun la informacion disponible.

## Casos de uso

- Asistente conversacional on-device en iPhone: el modelo corre en ThoxChat con la cuantizacion Q4_K_M y contexto automatico, permitiendo conversaciones multi-turno sin conexion a la nube y con una huella de memoria reducida.
- Resolucion de problemas matematicos en aplicaciones educativas: con un 80% en GSM8K y salida en `\boxed{}`, se puede integrar en apps de tutoria que necesiten verificar respuestas automaticamente.
- Agente de automatizacion con tool calling en edge: la tasa de llamada nativa del 100% permite construir asistentes que invoquen APIs o funciones locales en dispositivos con recursos limitados.
- Asistente de voz en hardware embebido: las placas ThoxAir y ThoxClip incluyen un modulo XIAO ESP32-S3 Sense para microfono, y el modelo puede gestionar la parte de razonamiento y respuesta en la placa Allwinner A733.
- Clasificacion y respuesta a preguntas cientificas en entornos sin conectividad: con un 87,3% en ARC-Challenge en Q8_0, es adecuado para aplicaciones de consulta tecnica offline.
- Prototipado rapido con Ollama: los tags preconfigurados (`thoxair`, `thoxmini`, `thoxclip`, `thoxkey`) permiten desplegar el modelo en minutos con un solo comando, ideal para pruebas de concepto.
- Filtrado y enrutamiento de consultas en pipelines locales: su capacidad de decidir cuando no llamar a una herramienta (100%) lo hace util como primer nivel de un sistema de agentes.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con Q8_0 en llama.cpp, mismo conjunto de items y semillas, con el system prompt "You are a helpful assistant." y sin instrucciones de razonamiento.

| Test | Base (Qwen3.8-2B-Distill) | ThoxQwen3.8-2B-Reason |
|---|---|---|
| GSM8K accuracy | 68,7% | 80,0% |
| MATH (niveles 1-4) accuracy | 66,7% | 74,0% |
| ARC-Challenge accuracy | 65,3% | 87,3% |
| GSM8K respuestas en `\boxed{}` | 10,7% | 100,0% |
| MATH respuestas en `\boxed{}` | 84,0% | 98,7% |
| ARC-Challenge respuestas en `\boxed{}` | 0,0% | 100,0% |
| Tool use: tasa de llamada nativa | 11,6% | 100,0% |
| Tool use: exact match vs. gold | 2,7% | 56,2% |
| Sin llamada cuando las herramientas son irrelevantes | 100,0% | 100,0% |
| GSM8K mediana de tokens | 209 | 150 |
| MATH mediana de tokens | 239 | 210 |

Rendimiento por tamano de cuantizacion (misma evaluacion, 150 items por test, muestreo activo, diferencias de ±4 puntos son ruido):

| Tamano | Fichero | GSM8K | MATH L1-4 | ARC-C | Tool calls (nativa / exacta) |
|---|---|---|---|---|---|
| Q3_K_M | 1,13 GB | 70,0% | 66,7% | 82,7% | 100% / 56,2% |
| IQ4_XS | 1,23 GB | 76,7% | 75,3% | 84,0% | 100% / 58,9% |
| Q4_K_M | 1,31 GB | 81,3% | 68,7% | 86,0% | 100% / 56,8% |
| Q5_K_M | 1,45 GB | 73,3% | 71,3% | 87,3% | 100% / 56,8% |
| Q6_K | 1,61 GB | 80,0% | 71,3% | 85,3% | 100% / 56,8% |
| Q8_0 | 2,08 GB | 80,0% | 74,0% | 87,3% | 100% / 56,2% |

El autor advierte que parte de la mejora en exactitud proviene del formato en caja, que facilita la correccion automatica, especialmente en ARC.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 1,13 GB (Q3_K_M) y 2,08 GB (Q8_0) solo para los pesos. El pico de RAM medido con el modelo completamente cargado (sin mmap) es de 1.635 MB para Q4_K_M con contexto de 8.192 y de 2.662 MB para Q8_0 con contexto de 32.768.
- GPU recomendadas: no se especifican en la informacion disponible. El modelo esta disenado principalmente para CPU ARM (Allwinner A733 octa-core a 2,0 GHz con NPU de 3 TOPS) y para iPhone.
- Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores. Tambien cabe en Raspberry Pi y placas similares con 4 GB o mas de RAM.
- Opciones de despliegue: llama.cpp, Ollama (version 0.17.1 o superior), y el motor on-device de ThoxChat para iOS. No se mencionan vLLM ni TGI.
- Latencia y throughput: no se han medido en las placas THOX; el autor indica que el uso de RAM deberia trasladarse con precision a las placas ARM, pero la velocidad no, y que la velocidad en placa no ha sido medida. Las mediciones se realizaron en CPU y GPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxQwen3.8-2B-Reason | 1,94B | 8.192-32.768 | 80,0% | Apache-2.0 | GGUF en HF, Ollama |
| Qwen3.8-2B-Distill (base) | 1,94B | no disponible | 68,7% | no disponible | HF |
| Alternativas de ~2B con razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base. El autor no ofrece comparaciones con modelos de otros desarrolladores.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion inherente a modelos de 2B, especialmente en tareas de razonamiento abierto no cubiertas por los benchmarks.
- Parte de la mejora en exactitud puede deberse al formato `\boxed{}`, que facilita la correccion automatica y podria inflar la comparacion con el modelo base.
- Los tests de evaluacion tienen 150 items y muestreo activo, por lo que diferencias de ±4 puntos entre cuantizaciones son ruido estadistico.
- El pico de RAM y las puntuaciones se midieron en CPU y GPU de escritorio, no en las placas ARM objetivo; la velocidad en placa no ha sido medida.
- Las etiquetas de razonamiento think pueden consumir tokens adicionales si no se controla la longitud de la respuesta.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (empero-ai/Qwen3.8-2B-Distill) podria tener condiciones adicionales no detalladas en la informacion disponible.
- El modelo esta optimizado para el ecosistema THOX (ThoxChat, dispositivos ThoxAir, ThoxMini, ThoxClip, ThoxKey); su uso fuera de ese ecosistema requiere configuracion manual de llama.cpp u Ollama.
- No se han publicado datos sobre sesgos conocidos ni sobre el proceso de alineacion (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen3.8-2B-Reason-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Hendrycks MATH: https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Dataset AI2 ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset Hermes function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Ollama: https://ollama.com
