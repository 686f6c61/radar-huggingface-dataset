# Sankettt24/adaption_multilingual_scam_detect

## Resumen

`adaption_multilingual_scam_detect` es un adaptador LoRA entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`, publicado por el usuario Sankettt24 y generado con la plataforma AutoScientist de Adaption Labs. Su proposito declarado es la deteccion de estafas en contextos multilingues, segun se deduce del nombre del repositorio y del dataset de entrenamiento empleado, aunque la model card no detalla la tarea exacta ni el formato de salida esperado.

El adaptador se distribuye en formato PEFT/safetensors con pesos en FP32, ocupa aproximadamente 0,2 GB y esta pensado para cargarse sobre el modelo base Qwen3.5-4B de 4.000 millones de parametros. Los idiomas declarados son ingles (en) e hindi (hi), lo que lo orienta a un caso de uso muy concreto y de nicho.

Su relevancia es limitada: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con una tasa de victoria frente al modelo base del 36% en el dominio general, es decir, por debajo del modelo base. Es util como ejemplo de pipeline de fine-tuning LoRA automatizado, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 4B; rango r=32, alpha=64) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; pesos guardados en FP32. El base puede cuantizarse con las opciones de Qwen3.5-4B |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer decoder-only de 4.000 millones de parametros. El fine-tuning se realizo con SFT en formato chat usando LoRA con rango 32, alpha 64, dropout 0,05 y modulos entrenables `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. Se entrenaron 2 epocas con batch size 8, learning rate 3e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y `max_grad_norm` 1, sin entrenar sobre los tokens de entrada (`train_on_inputs: false`).

El entrenamiento se hizo en precision mixta BF16, manteniendo los pesos entrenables LoRA como master weights en FP32 y guardando el adaptador directamente en FP32 sin cuantizacion. Los datos consisten en 19.616 filas con una distribucion de dominios muy sesgada hacia tecnologia (41%), gobernanza (10%), lenguaje (9%), corporate-business (7%), escritura-edicion-comunicacion (5%), codigo (4%), ciencia (4%), legal (4%), academico-educacion (3%), medicina (3%), matematicas (2%), cultura (2%), carrera-entorno laboral (2%) y RRHH (2%). No se especifica el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en formato chat, heredada del modelo base Qwen3.5-4B.
- Deteccion de estafas multilingue (ingles e hindi) segun el nombre y el dataset de entrenamiento, aunque la model card no documenta la tarea exacta ni el esquema de etiquetas.
- Soporte de conversaciones multi-turno en formato de mensajes (`role`/`content`).
- Capacidades del modelo base potencialmente preservadas: razonamiento, codigo, matematicas y tool calling, no verificadas en el adaptador.
- No se documentan capacidades de vision, audio, modo thinking ni agentes.

## Casos de uso

- Clasificacion de mensajes sospechosos en ingles e hindi: el adaptador puede recibir un mensaje de usuario y devolver una etiqueta o texto indicando si es estafa, aprovechando el fine-tuning sobre el dataset de deteccion de estafas.
- Filtrado previo en bandejas de entrada o chats de soporte: integrado en un pipeline que pase cada mensaje entrante por el modelo antes de enrutarlo a un agente humano o a un bot.
- Moderacion de comentarios en comunidades con publico angloparlante e hindiparlante, usando el adaptador como clasificador auxiliar.
- Analisis de conversaciones de televenta o marketing para marcar patrones de fraude, siempre con revision humana dado el bajo rendimiento reportado.
- Prototipado de pipelines de fine-tuning LoRA con AutoScientist: sirve como referencia reproducible de hiperparametros y formato de datos para experimentos similares.
- Investigacion academica sobre deteccion de estafas multilingue: punto de partida para comparar con clasificadores dedicados o modelos base sin adaptar.

## Benchmarks y rendimiento

La unica metrica publicada es la tasa de victoria frente al modelo base en el dominio general:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 36% |

El resultado indica que el adaptador pierde frente al modelo base en el 64% de las comparaciones en el dominio general. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 0,2 GB en disco; la VRAM depende casi por completo del modelo base Qwen3.5-4B.
- Inferencia del base en BF16: aproximadamente 8-10 GB de VRAM, mas overhead de activaciones y KV cache.
- Inferencia del base cuantizado a 8 bits: en torno a 4-5 GB; a 4 bits: en torno a 2,5-3,5 GB (estimaciones orientativas, no publicadas por el autor).
- Cabe en GPU de consumo como RTX 3090, RTX 4090 o RTX 4080 en BF16; en GPUs de 8 GB solo con cuantizacion.
- GPU de datacenter recomendadas: A100 40/80 GB, H100, L40S para servir el base sin cuantizar.
- Opciones de despliegue: transformers + peft (como en el ejemplo de la model card), fusionando el adaptador con `merge_and_unload()`; vLLM y TGI requieren convertir o fusionar el adaptador previamente; llama.cpp/Ollama solo si se fusiona y convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_multilingual_scam_detect (este) | Base 4B + LoRA r=32 | No disponible | 36% win rate vs. base en general | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Referencia (el adaptador pierde frente a el) | Segun Qwen3.5-4B | Hugging Face |
| Clasificadores dedicados de spam/scam (p. ej. modelos BERT multilingues) | 100-600M | 512 tokens tipicos | No disponible | Variables | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas especificas.

## Limitaciones y advertencias

- Tasa de victoria del 36% frente al modelo base en el dominio general: el adaptador empeora el rendimiento general del base.
- Sin benchmarks publicados ni metrica de precision/recall especifica para la tarea de deteccion de estafas.
- Solo cubre ingles e hindi; no hay soporte declarado para castellano ni otros idiomas.
- Licencia "other" sin texto de licencia en la model card: es necesario consultar los terminos del repositorio antes de cualquier uso comercial.
- Distribucion de datos de entrenamiento muy sesgada hacia tecnologia (41%), lo que puede introducir sesgos de dominio.
- Riesgo de alucinacion heredado del modelo base Qwen3.5-4B, agravado por un fine-tuning corto (2 epocas, 19.616 filas).
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni mantenimiento demostrado.
- El adaptador se guarda en FP32, lo que aumenta el tamano frente a versiones cuantizadas.
- No se documenta el esquema de entrada/salida esperado para la tarea de deteccion de estafas.

## Enlaces

- Hugging Face: https://huggingface.co/Sankettt24/adaption_multilingual_scam_detect
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai
