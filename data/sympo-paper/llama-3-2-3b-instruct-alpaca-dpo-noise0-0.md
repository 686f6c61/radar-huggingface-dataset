# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.0

## Resumen

`Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.0` es un ajuste fino (fine-tune) del modelo instructivo Llama 3.2 de 3.000 millones de parametros de Meta, publicado por el grupo de investigacion `sympo-paper` como parte del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se obtiene por optimizacion directa de preferencias (DPO) con un valor de beta de 0,1 sobre datos de comparacion de Alpaca anotados por GPT-4, partiendo de un checkpoint intermedio ya ajustado con SFT (`Llama-3.2-3B-Instruct-Alpaca-SFT`).

Su relevancia no reside en el rendimiento bruto, sino en su valor metodologico: es la version de referencia sin ruido de etiqueta (`noise0.0`) de un conjunto de experimentos sobre funciones de perdida simetricas para RLHF/DPO con preferencias ruidosas. Sirve como linea base reproducible para comparar frente a variantes con ruido inyectado y frente a otras funciones de perdida, y para validar la implementacion del codigo asociado (SymPO).

Se trata de un transformer decoder-only de 3.212.749.824 parametros en precision bfloat16, con el tokenizador y la plantilla de chat originales de Llama 3, empaquetado en formato safetensors y compatible con la libreria `transformers` y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.2 3B Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones de terceros no documentadas) |
| Idiomas soportados | no disponible (heredados de Llama 3.2, no declarados en la ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint de partida | sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT |
| Metodo de ajuste | DPO (beta = 0,1) |
| Ruido de etiqueta | ninguno (noise0.0) |
| Dataset | Alpaca comparison data de GPT-4-LLM (`comparison_data_v2.json`), con 2.000 prompts reservados como test |
| Epocas | 1 |
| Learning rate | 5e-6 |
| Warmup steps | 150 |
| Optimizador | AdamW |
| Batch size | 64 |
| Longitud maxima / max prompt | 512 / 256 |
| Precision de entrenamiento | bfloat16 |
| Semilla | 0 |
| Tamano del repositorio | 6,4 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only con normalizacion RMSNorm, atencion por grupos (GQA) y activaciones SwiGLU, sin mezcla de expertos. El checkpoint no se entrena desde cero: parte de `Llama-3.2-3B-Instruct-Alpaca-SFT`, que a su vez deriva del modelo instructivo oficial de Meta tras un ajuste supervisado sobre instrucciones Alpaca. Sobre ese punto de partida se aplica una unica epoca de DPO con beta 0,1, learning rate 5e-6, 150 pasos de warmup, AdamW, batch size 64 y precision bfloat16, con longitudes maximas de 512 tokens para la secuencia completa y 256 para el prompt.

Los datos de preferencia proceden del conjunto de comparacion de GPT-4-LLM (`comparison_data_v2.json`): para cada instruccion Alpaca se dispone de respuestas de tres modelos puntuadas por GPT-4, y se construye el par de preferencia tomando la respuesta mejor y la peor puntuadas, descartando los empates. Se reservan 2.000 prompts como particion de test mediante el script `train/make_alpaca_split.py` del repositorio. La innovacion tecnica del trabajo no esta en el modelo en si, sino en el marco de perdidas simetricas para optimizacion de politicas con preferencias ruidosas; esta ficha concreta corresponde al ajuste con ruido cero, es decir, la linea base limpia del estudio.

## Capacidades

- Generacion de texto conversacional en formato chat, usando la plantilla de Llama 3 que conserva el tokenizador.
- Razonamiento y respuesta a instrucciones generales, heredados del ajuste SFT sobre Alpaca y del modelo instructivo original.
- Generacion de codigo y matematicas basicas, en la medida en que lo soporta la base Llama 3.2 3B Instruct.
- Capacidad multilingue heredada de Llama 3.2, aunque no declarada explicitamente en la ficha.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- No se documenta soporte de vision ni de audio: es un modelo exclusivamente de texto.
- Uso previsto como checkpoint de investigacion para evaluar preferencias ruidosas, no como asistente de produccion.

## Casos de uso

- Linea base en experimentos de RLHF con ruido: el modelo permite medir la degradacion de la recompensa y de la calidad de generacion cuando se comparan variantes entrenadas con ruido inyectado frente a este ajuste limpio.
- Validacion de funciones de perdida simetricas: sirve para reproducir los resultados del articulo SymPO ejecutando `python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.0` y comparar curvas de entrenamiento y evaluacion.
- Estudio de la calibracion de DPO a pequena escala: con 3B parametros y una sola epoca sobre pares Alpaca, es un banco de pruebas economico para analizar el efecto de beta, el learning rate y el numero de pasos.
- Evaluacion de la calidad del conjunto GPT-4-LLM: al estar entrenado sobre los pares mejor/peor puntuados por GPT-4, permite estudiar cuanto sesgo de anotador automatico se transfiere al modelo.
- Investigacion academica reproducible: semilla fija (0), hiperparametros completos y scripts publicados facilitan la replicacion en entornos academicos con una sola GPU.
- Generacion de texto de proposito general en entornos de laboratorio: puede usarse para prototipos de chat en castellano o ingles con la plantilla de Llama 3, siempre que se acepten las limitaciones de un ajuste academico de 3B.
- Analisis de robustez frente a empates: los empates se descartan en la construccion de pares, lo que permite estudiar el efecto de esa decision sobre el comportamiento final del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 6,4 GB solo para pesos, mas la cache KV; en la practica se recomienda un minimo de 8 GB y 12-16 GB para contextos largos o batch mayor que 1.
- En cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas para bfloat16: NVIDIA A100, H100, L40S o RTX 4090 (24 GB). Cabe en GPUs de consumo como RTX 3090, RTX 4080 o RTX 4070 Ti en bfloat16 o fp16 con margen ajustado.
- En cuantizacion 4 bits puede ejecutarse en GPUs de 8 GB, como RTX 3060 Ti o RTX 4060, y en Apple Silicon con memoria unificada de 16 GB o mas.
- Opciones de despliegue: `transformers` (soporte oficial declarado), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y previsiblemente llama.cpp, Ollama o vLLM tras convertir los pesos a GGUF o al formato esperado por cada motor, aunque no hay conversiones oficiales publicadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.0 | 3,21B | no disponible | DPO (beta 0,1) sobre SFT Alpaca | Llama 3.2 Community License | Hugging Face, repo publico |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | no disponible en esta ficha | RLHF oficial de Meta | Llama 3.2 Community License | Hugging Face, modelo oficial |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | no disponible | SFT sobre Alpaca | Llama 3.2 Community License | Hugging Face, repo del mismo autor |
| Mistral-7B-Instruct | 7,24B | no disponible en esta ficha | SFT + DPO | Apache 2.0 | Hugging Face |

La comparativa mas directa es con el checkpoint SFT del que parte y con el modelo instructivo original de Meta: este ajuste anade una etapa de DPO con datos de comparacion de GPT-4, por lo que su interes esta en el efecto medible de esa etapa, no en una mejora de capacidades frente a la version oficial. Frente a Mistral-7B-Instruct, el modelo de Meta es mas pequeno (3,2B frente a 7,2B) y su licencia es mas restrictiva (Llama 3.2 Community License frente a Apache 2.0). No hay datos de benchmarks publicados para establecer comparaciones cuantitativas de rendimiento.

## Limitaciones y advertencias

- Es un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no ha pasado por una evaluacion de calidad independiente.
- El ajuste DPO se realiza sobre pares generados y puntuados por GPT-4, por lo que hereda los sesgos y errores de ese anotador automatico.
- La longitud maxima de entrenamiento es de 512 tokens (256 para el prompt), muy inferior al contexto nativo de Llama 3.2; el comportamiento mas alla de esa ventana no esta validado.
- Riesgo de alucinacion propio de un modelo de 3B ajustado con datos sinteticos y una sola epoca de DPO.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial, obligaciones de atribucion y sujecion a la Acceptable Use Policy; no es una licencia permisiva tipo Apache o MIT.
- No se declaran idiomas soportados en la ficha; el soporte multilingue es el heredado de Llama 3.2 y no esta verificado tras el ajuste.
- No hay cuantizaciones oficiales, plantillas de prompt adicionales ni guias de despliegue en produccion.
- El nombre del repositorio incluye `noise0.0`, lo que indica que forma parte de una familia de experimentos; mezclar checkpoints de distintas condiciones de ruido en produccion no esta recomendado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.0
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo base oficial: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
