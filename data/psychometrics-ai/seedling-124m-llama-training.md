# psychometrics-ai/seedling-124m-llama-training

## Resumen

El repositorio `psychometrics-ai/seedling-124m-llama-training` no contiene un modelo listo para inferencia, sino el estado de entrenamiento necesario para reanudar el entrenamiento del modelo `seedling-124m-llama` desde el punto en el que se detuvo. Lo publica la organizacion `psychometrics-ai` y se enmarca en el proyecto Seedling, orientado a la ensenanza y el analisis psicometrico del aprendizaje de modelos de lenguaje de escala pequena (124 millones de parametros, segun el nombre).

El paquete incluye el fichero `latest.pt` (estado final en el paso 76.293 con pesos del modelo, estado del optimizador AdamW, posicion del data loader y estado del generador aleatorio) junto con registros de configuracion, metricas de entrenamiento, evaluaciones de validacion cada 250 pasos, resumenes de atencion y verificaciones de conversion de cada checkpoint. Su relevancia radica en la reproducibilidad: el autor publica el manifiesto de datos y permite reconstruir exactamente el flujo de tokens con el que se entreno el modelo.

La arquitectura y el tamano se deducen del nombre del proyecto (variante llama de 124M), pero la model card no detalla hiperparametros, datos concretos ni resultados de rendimiento. Para usar el modelo en inferencia, el autor remite al repositorio `psychometrics-ai/seedling-124m-llama`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre indica variante llama; la model card no especifica detalles) |
| Parametros totales | 124 millones (segun el nombre del repositorio) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye como checkpoint PyTorch `.pt`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) mas ficheros JSON/JSONL de configuracion y logs |

## Arquitectura y entrenamiento

El autor publica unicamente el estado de entrenamiento, no una descripcion arquitectonica completa. El identificador indica una implementacion tipo LLaMA de 124 millones de parametros, entrenada durante 76.293 pasos con el optimizador AdamW. El flujo de datos se construye a partir de una mezcla denominada `fineweb-mix` con un objetivo de 40.000 millones de tokens (`--tokens 40e9`), segun el comando de tokenizacion documentado, y el manifiesto de datos y el orden de los documentos son compartidos con el resto de modelos Seedling (publicados en el repositorio `seedling-124m-gpt2-training`). La model card no indica si hubo fases de ajuste fino con RLHF o DPO, ni describe innovaciones tecnicas como decodificacion especulativa o atencion lineal.

El repositorio tambien incluye instrumentacion exhaustiva del entrenamiento: `run/metrics.jsonl` registra perdida de entrenamiento, tasa de aprendizaje, norma del gradiente y throughput en cada paso; `run/evals.jsonl` guarda la perdida de validacion cada 250 pasos con perdida por posicion y muestras de texto; `run/attention/` contiene resumenes de atencion cada 250 pasos y `run/verification/` la comprobacion de conversion de cada checkpoint. El codigo de entrenamiento y del modelo esta en el repositorio de GitHub del autor, en la ruta `part2-how-llms-learn/seedling/llama`.

## Capacidades

- Reanudacion exacta del entrenamiento: el checkpoint permite continuar desde el paso 76.293 con estado completo de AdamW y del data loader.
- Reproduccion del flujo de tokens: el script `tokenization.py` reconstruye el flujo de datos a partir de versiones fijadas de los datasets.
- Analisis del entrenamiento: las metricas y evaluaciones por paso permiten estudiar dinamica de aprendizaje, gradientes, atencion y perdida por posicion.
- No se documentan capacidades de inferencia (generacion de texto, codigo, matematicas, tool calling, agentes, vision o audio) en esta model card.

## Casos de uso

- Investigacion educativa sobre entrenamiento de LLM: permite inspeccionar perdida, tasa de aprendizaje y norma del gradiente paso a paso para explicar empiricamente como aprende una red de 124M de parametros.
- Reentrenamiento o continuacion de un run interrumpido: cargar `latest.pt` en `runs/small/` y ejecutar `python training.py --size small --resume` para prolongar el entrenamiento sin perder el estado del optimizador ni la posicion del data loader.
- Estudios de reproducibilidad: al fijar versiones de los datasets y el manifiesto de documentos, otros grupos pueden regenerar el mismo flujo de tokens y contrastar resultados.
- Analisis psicometrico del aprendizaje: los resumenes de atencion y las evaluaciones cada 250 pasos permiten medir la evolucion de representaciones internas y detectar fenomenos como la formacion de cabezas de atencion o grokking.
- Comparacion entre arquitecturas: el proyecto Seedling incluye una variante GPT-2 del mismo tamano (`seedling-124m-gpt2-training`) que comparte flujo de datos, lo que permite aislar el efecto de la arquitectura en igualdad de condiciones.
- Auditoria de checkpoints: `run/verification/` documenta la conversion de cada checkpoint, util para validar integridad de pesos antes de reanudar o distribuir el modelo.
- Ensenanza universitaria o cursos de IA: el codigo y los registros completos sirven de laboratorio para practicas de entrenamiento con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que los registros `run/evals.jsonl` contienen perdida de validacion cada 250 pasos, pero no se aportan valores concretos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la model card. En terminos generales, un modelo de 124M de parametros en precision FP32 ocupa aproximadamente 0,5 GB en pesos y, con estado del optimizador AdamW en FP32, del orden de 1,5 GB (coherente con el tamano del repositorio de 1,5 GB); esta cifra es una estimacion derivada del nombre del modelo y del tamano del repositorio, no un dato publicado.
- GPU recomendadas: no especificadas. Dado el tamano, cualquier GPU consumer con mas de 4 GB de VRAM seria suficiente para reanudar el entrenamiento o inferir en FP32; no se documentan configuraciones concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: si, previsiblemente, segun la estimacion anterior.
- Opciones de despliegue: el repositorio esta disenado para entrenamiento con PyTorch (`torch.load` + scripts propios). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Los registros de `metrics.jsonl` incluyen throughput real del entrenamiento, pero no se publican valores en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-llama-training | 124M | No disponible | fineweb-mix, 40e9 tokens previstos | MIT | Checkpoint de entrenamiento en HF |
| seedling-124m-llama | 124M | No disponible | Compartido con la serie Seedling | MIT (segun la serie) | Repositorio de modelo en HF |
| seedling-124m-gpt2-training | 124M | No disponible | Mismo manifiesto de datos | MIT (segun la serie) | Checkpoint de entrenamiento en HF |

La comparativa se limita a las variantes de la propia serie Seedling porque la model card no cita alternativas externas. No se dispone de datos de rendimiento que permitan comparar con otros modelos de 124M.

## Limitaciones y advertencias

- Este repositorio no es un modelo listo para uso directo: son datos de entrenamiento (pesos + optimizador + estado del data loader). Para inferencia hay que cargar `psychometrics-ai/seedling-124m-llama`.
- Al cargar `latest.pt` con `weights_only=False` se ejecuta deserializacion arbitraria de Python: util solo con ficheros provenientes de fuentes de confianza.
- Licencia MIT: no se documentan restricciones de uso comercial, pero la ausencia de informacion sobre datos, sesgos o evaluaciones en seguridad impide garantizar un uso responsable sin un analisis propio.
- Sesgos conocidos y riesgo de alucinacion: no disponibles; no hay evaluaciones publicadas en la model card.
- Idiomas soportados y longitud de contexto: no disponibles.
- El modelo tiene un objetivo didactico y de investigacion; los registros de evaluacion muestran perdida de validacion, pero no existe evidencia publica de calidad en tareas aplicadas.
- No se especifica el numero de pasos finales del entrenamiento ni si el proceso se completo segun el plan de 40.000 millones de tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-training
- Modelo asociado: https://huggingface.co/psychometrics-ai/seedling-124m-llama
- Manifiesto de datos compartido: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo del modelo y entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama
