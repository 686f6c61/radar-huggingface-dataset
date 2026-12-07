# WattsIshaan/OLMo-60m-192B-adamw-cosine-lr3e-3

## Resumen

OLMo-60m-192B-adamw-cosine-lr3e-3 es un checkpoint de investigacion de un modelo de lenguaje de 60 millones de parametros, publicado por Ishaan Watts (WattsIshaan) en colaboracion con Catherine Li, Sachin Goyal, Jacob Mitchell Springer y Aditi Raghunathan. Se trata de una variante del modelo OLMo de 60M entrenada desde cero sobre 192.000 millones de tokens del corpus DCLM, empleando el optimizador AdamW con un schedule de learning rate coseno y un pico de 3e-3.

El checkpoint forma parte del material experimental del paper "Sharpness-Aware Pretraining Mitigates Catastrophic Forgetting" (ICML 2026), cuyo objetivo es estudiar como distintas configuraciones de preentrenamiento afectan al olvido catastrofico posterior. Por tanto, no es un modelo pensado para uso en produccion, sino una pieza de un estudio empirico sobre dinamica de entrenamiento.

Su relevancia es fundamentalmente metodologica: sirve como linea base (baseline) reproducible para comparar contra variantes entrenadas con tecnicas de sharpness-aware minimization. El tamano reducido (60M parametros) permite experimentar con presupuestos de computo modestos sobre un volumen de datos comparativamente grande (192B tokens), lo que lo hace util para estudiar fenomenos de escalado y regularizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo); detalles especificos no disponibles |
| Parametros totales | 60 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos presumiblemente en precision completa) |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo de 1,6 GB, presumiblemente safetensors o binarios PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia OLMo (transformer decoder-only), aunque la model card no detalla el numero de capas, dimensiones ocultas ni cabezas de atencion. El entrenamiento se realizo sobre 192.000 millones de tokens del dataset DCLM, un corpus web filtrado de alta calidad desarrollado por el Allen Institute for AI.

La innovacion metodologica del trabajo no reside en el modelo en si, sino en la configuracion del entrenamiento: se emplea AdamW con un schedule de learning rate coseno y un pico de 3e-3. Este checkpoint actua como baseline frente a variantes entrenadas con sharpness-aware pretraining, cuyo objetivo es reducir el olvido catastrofico en fases posteriores de ajuste. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineamiento; se trata de un modelo unicamente preentrenado.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 60M parametros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el corpus DCLM es predominantemente ingles.
- No dispone de modo thinking, vision ni audio.
- Uso previsto: investigacion sobre dinamica de entrenamiento y olvido catastrofico, no uso como asistente general.

## Casos de uso

- Linea base en experimentos de olvido catastrofico: sirve como referencia para medir la degradacion de rendimiento al hacer fine-tuning sobre tareas downstream, comparandolo con variantes entrenadas con sharpness-aware minimization.
- Estudios de escalado de datos: con 192B tokens sobre 60M parametros, permite analizar regimenes de sobrentrenamiento extrema y su efecto en la generalizacion.
- Reproducibilidad de resultados: al estar publicado el checkpoint con licencia CC-BY-4.0, otros grupos pueden replicar los experimentos del paper sin reentrenar.
- Investigacion sobre schedules de learning rate: la configuracion coseno con pico 3e-3 puede compararse contra schedules alternativos en estudios controlados.
- Experimentos de destilacion: un modelo pequeno preentrenado en muchos tokens puede actuar como alumno en pipelines de destilacion desde modelos mayores.
- Docencia y formacion: su tamano permite ejecutar experimentos de fine-tuning en hardware modesto dentro de cursos de aprendizaje profundo.
- Analisis de corpus DCLM: permite estudiar que tipo de conocimiento adquiere un modelo pequeno expuesto a un volumen masivo de datos web filtrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe la configuracion de entrenamiento y referencia el paper asociado; no incluye cifras de MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 240 MB solo para pesos; en FP16, unos 120 MB. El repo ocupa 1,6 GB, probablemente por incluir estados del optimizador o multiples checkpoints.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien CPU.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos integrados.
- Opciones de despliegue: al ser un checkpoint de investigacion sin pipeline declarado, lo habitual seria cargarlo con PyTorch/Hugging Face Transformers; no se confirma compatibilidad con vLLM, llama.cpp u Ollama al no publicarse pesos en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Proposito |
|---|---|---|---|---|---|
| OLMo-60m-192B-adamw-cosine-lr3e-3 | 60M | no disponible | 192B tokens DCLM, AdamW | CC-BY-4.0 | Baseline de investigacion |
| OLMo-1B (Allen AI) | 1B | 2048 | ~3T tokens | Apache 2.0 | Modelo abierto de proposito general |
| Pythia-70M (EleutherAI) | 70M | 2048 | 300B tokens The Pile | Apache 2.0 | Suite de investigacion sobre entrenamiento |
| GPT-2 small | 124M | 1024 | WebText | MIT | Referencia historica |

La comparativa con OLMo-1B y Pythia-70M es la mas directa por tamano y proposito (investigacion sobre entrenamiento), aunque las cifras exactas de rendimiento de este checkpoint no estan publicadas.

## Limitaciones y advertencias

- No es un modelo para produccion: es un checkpoint de investigacion sin evaluaciones publicadas de calidad, seguridad ni alineamiento.
- Tamano muy reducido (60M parametros): capacidad limitada de razonamiento, conocimiento factual y coherencia en generaciones largas.
- Riesgo elevado de alucinacion y de generar texto incoherente en tareas complejas.
- Idiomas: no documentados; el corpus DCLM es mayoritariamente ingles, por lo que el rendimiento en castellano sera previsiblemente pobre.
- Sin fine-tuning ni RLHF: no sigue instrucciones de forma fiable.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo carece de garantias de calidad para tal fin.
- El nombre del checkpoint sugiere que existen otras variantes del mismo estudio; conviene consultar el paper para interpretar correctamente los resultados.
- No se especifica la longitud de contexto soportada, lo que impide planificar usos con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/WattsIshaan/OLMo-60m-192B-adamw-cosine-lr3e-3
- Paper: https://arxiv.org/abs/2605.02105
- Dataset DCLM (referencia del corpus): no disponible enlace directo en la informacion proporcionada
- Repositorio OLMo (Allen AI): no disponible enlace directo en la informacion proporcionada
