# psychometrics-ai/seedling-124m-gpt2-seed2012-training

## Resumen

seedling-124m-gpt2-seed2012-training es el repositorio de estado de entrenamiento (checkpoint completo) del modelo seedling-124m-gpt2-seed2012, un GPT-2 de 124 millones de parametros desarrollado por psychometrics-ai dentro de la serie Seedling. No contiene pesos listos para inferencia: almacena el estado necesario para reanudar el entrenamiento en el paso 76.293, incluyendo pesos del modelo, estado del optimizador AdamW, posicion del data-loader y estado del generador de numeros aleatorios.

El proyecto forma parte de un material didactico sobre psicometria de modelos de lenguaje (repositorio ai-psychometrics, seccion "how LLMs learn"), por lo que su interes no es el rendimiento en tareas, sino la reproducibilidad: configuracion completa, semillas, metricas por paso, evaluaciones de validacion cada 250 pasos y resumenes de atencion. El modelo subyacente se entreno sobre un flujo de tokens de 40.000 millones procedentes de una mezcla FineWeb.

Es relevante ahora porque permite auditar el proceso de entrenamiento de un transformer pequeno con trazabilidad total (semillas de inicio, datos y entrenamiento fijadas) y reanudarlo de forma exacta, algo poco habitual en repositorios publicos. La licencia es MIT y el tamano del repositorio es de 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only) |
| Parametros totales | 124 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye checkpoint PyTorch en `latest.pt`) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 de 124 millones de parametros, con tamano 124M y planificador de entrenamiento "dense" segun la configuracion del run. El checkpoint corresponde al paso 76.293 e incluye, ademas de los pesos, el estado completo de AdamW, la posicion del data-loader y el estado aleatorio, lo que permite una reanudacion bit a bit determinista.

Los datos de entrenamiento provienen de una mezcla FineWeb (identificador `fineweb-mix`) con un flujo de 40.000 millones de tokens, reconstruible mediante el script `tokenization.py`, que lee versiones fijadas del dataset. El run registra las semillas de inicio (2012), de datos (1974), de entrenamiento (1974) y de muestreo (1974). Se documentan metricas por paso (perdida, tasa de aprendizaje, norma del gradiente y throughput) en `run/metrics.jsonl`, evaluaciones de validacion cada 250 pasos en `run/evals.jsonl` y resumenes de atencion en `run/attention/`. No hay informacion sobre RLHF, DPO ni otras etapas de alineacion.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de la arquitectura GPT-2.
- Reproduccion y reanudacion del entrenamiento desde el paso 76.293 con estado completo (pesos, optimizador, data-loader, RNG).
- Trazabilidad del proceso: configuracion del run, semillas y calendario de checkpoints en `run/run.json`.
- Analisis de dinamica de entrenamiento: perdida, tasa de aprendizaje, norma del gradiente y throughput por paso.
- Analisis de atencion: resumenes de atencion cada 250 pasos.
- Evaluacion de validacion con perdida por posicion y muestras de texto cada 250 pasos.
- Verificacion de conversion de cada checkpoint en `run/verification/`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: usar `metrics.jsonl` y `evals.jsonl` para estudiar la evolucion de la perdida, la norma del gradiente y la tasa de aprendizaje a lo largo de 76.293 pasos en un modelo de 124M.
- Reproducibilidad experimental: reconstruir el flujo de tokens con `tokenization.py` (versiones fijadas del dataset) y reanudar con las semillas documentadas para verificar resultados identicos.
- Estudio de tecnicas de reanudacion: validar que un checkpoint con estado de AdamW y data-loader permite continuar el entrenamiento sin discontinuidades en la perdida.
- Analisis de atencion: emplear los resumenes de `run/attention/` para examinar patrones de atencion durante el entrenamiento de un GPT-2 pequeno.
- Material docente: ilustrar el ciclo completo de entrenamiento de un LLM (tokenizacion, configuracion, evaluacion periodica, verificacion de checkpoints) en cursos de psicometria de IA.
- Comparacion de semillas: el mismo esquema con semillas distintas (por ejemplo, `--init-seed 2012` frente a otras) permite medir la varianza de entrenamiento en modelos de 124M.
- Validacion de pipelines de conversion: los ficheros de `run/verification/` sirven para testear herramientas de conversion de checkpoints PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta metricas de entrenamiento y validacion (perdida, tasa de aprendizaje, norma del gradiente, throughput), sin valores numericos concretos en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada; por tamano (124M en precision completa, aproximadamente 0,5 GB solo de pesos) es compatible con GPUs de consumo, aunque el repositorio no esta pensado para inferencia.
- VRAM para reanudar el entrenamiento: no disponible; debe considerarse el estado de AdamW (dos momentos por parametro) ademas de los pesos, lo que multiplica la memoria respecto a la inferencia.
- GPU recomendadas: no disponible.
- Opciones de despliegue: el modelo debe cargarse desde el repositorio del modelo (`psychometrics-ai/seedling-124m-gpt2-seed2012`), no desde este; para reanudar se usa el codigo de `github.com/mistr3ated/ai-psychometrics` (`training.py --resume`).
- Latencia y throughput: no disponible (el throughput por paso se registra en `run/metrics.jsonl`, pero no se aportan cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| seedling-124m-gpt2-seed2012-training (este repositorio) | 124M | no disponible | MIT | Checkpoint de entrenamiento en Hugging Face |
| seedling-124m-gpt2-seed2012 (modelo) | 124M | no disponible | MIT | Repositorio de modelo en Hugging Face |
| seedling-124m-gpt2-training (manifiesto de datos) | no disponible | no disponible | MIT | Repositorio de datos en Hugging Face |
| GPT-2 124M (OpenAI) | 124M | 1024 tokens (referencia habitual, no confirmada en la informacion) | MIT | Pesos publicos |

La comparativa con otros modelos de la misma categoria (por ejemplo, GPT-2 124M de OpenAI) no se puede completar con datos de rendimiento porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Este repositorio no es un modelo listo para usar: segun la model card, para usar el modelo hay que cargar el repositorio `seedling-124m-gpt2-seed2012`.
- `latest.pt` requiere `torch.load(path, weights_only=False)`, lo que implica ejecutar codigo arbitrario al cargar el fichero; debe hacerse en un entorno de confianza.
- Solo soporta ingles (`en`).
- No hay informacion sobre longitud de contexto, cuantizacion ni benchmarks; cualquier evaluacion de calidad queda pendiente.
- No se documenta alineacion (RLHF/DPO) ni filtros de seguridad, por lo que son esperables sesgos y alucinaciones propios de un modelo base entrenado sobre datos web (FineWeb).
- La reanudacion exacta depende de reconstruir el flujo de tokens con versiones fijadas del dataset mediante `tokenization.py`; cambios en las dependencias o en el entorno pueden romper la reproducibilidad.
- La licencia MIT permite uso comercial, pero el modelo subyacente y los datos (FineWeb) tienen sus propias condiciones que deben revisarse por separado.

## Enlaces

- Repositorio de estado de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2012-training
- Repositorio del modelo: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2012
- Manifiesto de datos y orden de documentos: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo de entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/gpt2/seedling-124m-gpt2-seed2012
