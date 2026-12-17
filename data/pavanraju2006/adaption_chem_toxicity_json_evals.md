# PavanRaju2006/adaption_chem_toxicity_json_evals

## Resumen

`adaption_chem_toxicity_json_evals` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`, publicado por el usuario PavanRaju2006 y generado con la plataforma AutoScientist de Adaption Labs. Su objetivo es especializar un modelo generalista de 4.000 millones de parametros en evaluaciones de toxicidad quimica con salida en formato JSON, un dominio muy concreto dentro del ambito cientifico.

El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen3.5-4B y aplicar los pesos LoRA (r=64, alpha=128) entrenados sobre 2.631 filas de datos adaptados, todas ellas del dominio cientifico. El repositorio ocupa 0,4 GB y los pesos del adaptador se guardan en FP32 a partir de los pesos maestros, sin cuantizacion.

Su relevancia es limitada y experimental: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, y el propio autor reporta una tasa de victoria del 24 % frente al modelo base en el conjunto de evaluacion del dominio cientifico, lo que sugiere que la especializacion no mejora de forma consistente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA con r=64, alpha=128 sobre un base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador en FP32; el modelo base admite las cuantizaciones soportadas por Qwen3.5-4B |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer causal de 4.000 millones de parametros. El entrenamiento se realizo con SFT en precision mixta BF16, manteniendo los pesos entrenables LoRA como pesos maestros FP32 y guardando el adaptador directamente en FP32 sin cuantizacion. Los modulos entrenables son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, las proyecciones de atencion y de la MLP.

Los hiperparametros reportados incluyen `lora_r=64`, `lora_alpha=128`, `lora_dropout=0.05`, `learning_rate=0.0002`, `n_epochs=3`, `batch_size=max`, `warmup_ratio=0.08`, `weight_decay=0.01`, `max_grad_norm=1`, `lr_scheduler_type=cosine` con `scheduler_num_cycles=0.5`, `min_lr_ratio=0.1` y `train_on_inputs=false`. El formato de datos es de chat. El conjunto de entrenamiento consta de 2.631 filas adaptadas, con una distribucion de dominio del 100 % en ciencia. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto en ingles con el modelo base Qwen3.5-4B.
- Especializacion en evaluaciones de toxicidad quimica con salida estructurada en JSON.
- Razonamiento y conocimiento cientifico heredados del modelo base.
- Soporte de conversaciones multi-turno en formato chat (el adaptador se entreno con `data_format: chat`).
- Capacidades de tool calling, agentes, vision o audio: no documentadas en la informacion disponible; dependen del modelo base y no se verifican en la model card.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Evaluacion automatizada de toxicidad quimica: el adaptador genera respuestas JSON sobre compuestos y su toxicidad, util en pipelines de cribado donde se necesita salida parseable por maquinas.
- Anotacion de datasets cientificos: puede emplearse para preetiquetar registros de toxicidad quimica antes de revision humana, aprovechando el formato JSON estructurado.
- Integracion en flujos de evaluacion con AutoScientist/Adaption: el adaptador se genero en esa plataforma y puede reutilizarse en experimentos similares de adaptacion de dominio.
- Prototipado de asistentes de laboratorio: como base para un asistente que consulte fichas de seguridad quimica y devuelva resultados estructurados.
- Investigacion sobre LoRA y SFT: sirve como referencia reproducible de un adaptador entrenado con hiperparametros concretos (r=64, alpha=128) sobre Qwen3.5-4B.
- Filtrado de contenido en bases de datos quimicas: el modelo puede clasificar entradas y emitir un JSON con la evaluacion de toxicidad para alimentar un indice de busqueda.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| science | 24 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es la tasa de victoria del 24 % frente al modelo base en el dominio cientifico, inferior al 50 %, lo que indica que el adaptador no supera de forma consistente al modelo original en la evaluacion reportada.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-4B. En FP16/BF16, aproximadamente 8-9 GB solo para pesos; en cuantizacion de 4 bits, del orden de 2,5-3 GB. El adaptador LoRA en FP32 anade una cantidad reducida (el repositorio completo ocupa 0,4 GB).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) sobrada para el modelo base en BF16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits (RTX 3060 12 GB, RTX 4070, RTX 4090) y en 12-16 GB en BF16.
- Opciones de despliegue: transformers + peft (con `merge_and_unload()` para fusionar el adaptador), vLLM, TGI y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF. La model card solo documenta el flujo con transformers y peft.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_chem_toxicity_json_evals | Adaptador LoRA sobre base de 4B | No disponible | Win rate 24 % vs. base en ciencia | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Referencia base | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA de dominio cientifico | Variable | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la informacion proporcionada solo incluye el modelo base y el propio adaptador.

## Limitaciones y advertencias

- El win rate del 24 % frente al modelo base en el dominio cientifico indica que el adaptador no mejora al modelo original en la evaluacion reportada; puede degradar el rendimiento general.
- Entrenado exclusivamente con datos en ingles y de dominio cientifico (100 % ciencia); no se espera buen rendimiento fuera de ese dominio ni en otros idiomas.
- Riesgo de alucinacion en evaluaciones de toxicidad quimica: no debe usarse como unica fuente para decisiones de seguridad sin validacion humana.
- Licencia "other": no se detallan los terminos; es necesario revisar las condiciones antes de cualquier uso comercial.
- El adaptador depende del modelo base Qwen3.5-4B; su licencia y restricciones se heredan parcialmente.
- Repositorio sin descargas ni likes y con fecha de creacion reciente (diciembre de 2026): no hay evidencia de uso en produccion ni de validacion independiente.
- No se documentan capacidades de tool calling, agentes ni contexto maximo; no deben asumirse sin verificar el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/PavanRaju2006/adaption_chem_toxicity_json_evals
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption: https://adaptionlabs.ai
