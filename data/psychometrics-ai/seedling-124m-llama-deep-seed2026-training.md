# psychometrics-ai/seedling-124m-llama-deep-seed2026-training

## Resumen

`seedling-124m-llama-deep-seed2026-training` es un repositorio de estado de entrenamiento (training checkpoint) publicado por `psychometrics-ai` el 27 de diciembre de 2026. No es un modelo listo para inferencia: contiene los ficheros necesarios para reanudar el entrenamiento del modelo `seedling-124m-llama-deep-seed2026` exactamente desde el paso 76.293, incluyendo pesos, estado del optimizador AdamW, posicion del data loader y estado del generador de numeros aleatorios.

El modelo asociado pertenece a la familia Seedling, un conjunto de modelos pequenos de caracter didactico y de investigacion en psicometria de LLMs, con arquitectura tipo Llama, aproximadamente 124 millones de parametros y entrenamiento sobre un flujo de 40.000 millones de tokens derivado de FineWeb-mix. El repositorio de entrenamiento es relevante para quien quiera reproducir el pipeline completo (tokenizacion, curriculum de entrenamiento, evaluaciones periodicas, analisis de atencion y verificacion de conversiones de checkpoint) con trazabilidad total de semillas y versiones de dataset.

La licencia es MIT y el contenido esta en ingles. El repositorio ocupa 1,5 GB, lo que concuerda con pesos en precision de entrenamiento mas dos estados de AdamW (tres copias de los parametros en total).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tipo Llama (transformer decoder-only); detalles finos no disponibles |
| Parametros totales | 124 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el repositorio contiene estado de entrenamiento en PyTorch (`latest.pt`), no pesos cuantizados |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura tipo Llama (transformer decoder-only denso) con 124 millones de parametros. El repositorio de estado de entrenamiento registra el paso 76.293 como punto final del run. El entrenamiento se realizo sobre un flujo de tokens de 40.000 millones construido a partir de `fineweb-mix` mediante el script `tokenization.py`, que lee versiones fijadas (pinned) de los datasets para reconstruir exactamente el mismo flujo. El manifiesto de datos y el orden de documentos son compartidos por toda la familia Seedling y se documentan en el repositorio `psychometrics-ai/seedling-124m-gpt2-training`.

El run se lanzo con configuracion `--size small --schedule dense` y semillas `--init-seed 2026 --data-seed 1974 --train-seed 1974 --sample-seed 1974`, lo que permite reproducibilidad bit a bit del proceso si se dispone del mismo hardware y versiones de software. El repositorio incluye registro exhaustivo: `run/run.json` (configuracion, semillas y calendario de checkpoints), `run/metrics.jsonl` (perdida de entrenamiento, learning rate, norma del gradiente y throughput por paso), `run/evals.jsonl` (perdida de validacion cada 250 pasos, con perdida por posicion y muestras de texto), `run/attention/` (resumenes de atencion cada 250 pasos) y `run/verification/` (comprobacion de conversion de cada checkpoint). No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles, con modelo de 124 millones de parametros entrenado sobre 40.000 millones de tokens de FineWeb-mix.
- Reproduccion exacta del entrenamiento: reanudacion desde `latest.pt` con estado completo de AdamW, data loader y RNG.
- Analisis de dinamica de entrenamiento: curvas de perdida, learning rate, norma de gradiente y throughput por paso disponibles en `metrics.jsonl`.
- Analisis interpretativo: resumenes de atencion registrados cada 250 pasos en `run/attention/`.
- Evaluacion de validacion periodica (cada 250 pasos) con perdida por posicion y muestras cualitativas de texto.
- Verificacion de conversiones de checkpoint en `run/verification/`.
- Capacidad de inferencia: no aplica directamente a este repositorio; debe cargarse el repositorio del modelo (`seedling-124m-llama-deep-seed2026`).

## Casos de uso

- Reproduccion de experimentos de entrenamiento: cargar `latest.pt` y ejecutar `training.py` con `--resume` para continuar el entrenamiento desde el paso 76.293 manteniendo exactamente la misma trayectoria de datos, semillas y estado del optimizador.
- Estudio de dinamica de aprendizaje en modelos pequenos: usar `metrics.jsonl` y `evals.jsonl` para analizar la relacion entre perdida de entrenamiento, perdida de validacion por posicion y norma del gradiente a lo largo de 76.293 pasos, un material util para investigacion en psicometria de LLMs.
- Investigacion de interpretabilidad: los resumenes de atencion en `run/attention/` (cada 250 pasos) permiten estudiar la evolucion de patrones de atencion durante el entrenamiento sin tener que reproducir el run completo.
- Docencia y formacion tecnica: el pipeline completo (tokenizacion con versiones fijadas, curriculum denso, evaluaciones periodicas, verificacion de checkpoints) sirve como ejemplo reproducible de buenas practicas de entrenamiento de modelos pequenos.
- Auditoria y trazabilidad de datasets: el manifiesto de datos y el flujo de tokens compartido por la familia Seedling permiten verificar exactamente que datos vio el modelo en cada paso, algo relevante para estudios de contaminacion o sesgo.
- Linea base para comparativas de familias de modelos: al mantenerse constante el flujo de datos y el calendario de evaluacion entre los distintos modelos Seedling, este run sirve como punto de referencia controlado frente a variantes (por ejemplo, la version GPT-2 de la misma familia).
- Reanudacion tras interrupciones en entornos de investigacion: el formato de checkpoint con estado de data loader y RNG evita divergencias frente al run original cuando se reanuda en otra sesion de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio registra perdida de entrenamiento y validacion (esta ultima cada 250 pasos, con desglose por posicion), pero no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de referencia equivalentes.

## Requisitos de hardware

- El repositorio contiene aproximadamente 1,5 GB de datos, compatible con pesos en precision de entrenamiento (fp32 o bf16) mas dos estados de AdamW. La inferencia requiere cargar el repositorio del modelo `seedling-124m-llama-deep-seed2026`, no este.
- Para inferencia de un modelo de 124 millones en bf16 se estima alrededor de 0,25 GB de VRAM solo para pesos, mas KV cache segun la longitud de contexto y el tamano de batch (estimacion orientativa; no se publican cifras de latencia o throughput).
- Cabe sin problema en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para pruebas puntuales, siempre que se use el repositorio del modelo en un formato adecuado.
- Para reanudar el entrenamiento se necesita la GPU original u otra con VRAM suficiente para pesos, gradientes, estados de AdamW y activaciones; este dato no esta disponible en la model card.
- Opciones de despliegue: el repositorio de entrenamiento usa PyTorch y `torch.load`. Para servir el modelo se puede usar cualquier framework de transformers (vLLM, TGI, llama.cpp u Ollama), siempre que exista una exportacion a GGUF o safetensors del repositorio del modelo; no se documenta ninguna en esta ficha.
- Latencia y throughput: no disponibles. `metrics.jsonl` incluye throughput del entrenamiento, pero no del servicio de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `seedling-124m-llama-deep-seed2026` (repositorio de entrenamiento) | 124 M | no disponible | MIT | Hugging Face (estado de entrenamiento) |
| `seedling-124m-gpt2` | 124 M | no disponible | MIT | Hugging Face (estado de entrenamiento) |
| GPT-2 small | 124 M | 1024 tokens | MIT | Libreria transformers |
| Llama 3.2 1B | 1.200 M | 128 K tokens | Llama 3.2 Community License | Hugging Face |

Nota: solo el primer modelo corresponde a la informacion proporcionada; las demas filas son referencias genericas de la misma categoria y sus datos no provienen de la model card.

## Limitaciones y advertencias

- Este repositorio no contiene un modelo desplegable: es un estado de entrenamiento. Para inferencia hay que usar el repositorio `psychometrics-ai/seedling-124m-llama-deep-seed2026`.
- Los ficheros estan en formato PyTorch (`latest.pt`), lo que exige `torch.load(..., weights_only=False)` y presenta implicaciones de seguridad si la fuente no es confiable.
- No se han publicado datos de benchmarks, contexto, tokenizer ni composicion detallada del dataset en la informacion disponible.
- El entrenamiento se realizo en ingles y sobre FineWeb-mix; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion esperable en un modelo de 124 millones parametros; la informacion proporcionada no cuantifica tasas de alucinacion.
- Sesgos: no disponibles. Las curvas de entrenamiento y muestras de evaluacion en `evals.jsonl` podrian mostrar sesgos emergentes, pero no se documentan analisis específicos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente o poco difundido.
- Si se reanuda el entrenamiento, la reproducibilidad exacta depende de las versiones fijadas de los datasets y del entorno de ejecucion; no se ha verificado en esta ficha.

## Enlaces

- Repositorio de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2026-training
- Repositorio del modelo: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2026
- Repositorio de referencia de la familia Seedling (manifiesto de datos): https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo del proyecto: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama-deep/seedling-124m-llama-deep-seed2026
