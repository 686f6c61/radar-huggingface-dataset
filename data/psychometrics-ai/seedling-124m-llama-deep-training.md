# psychometrics-ai/seedling-124m-llama-deep-training

## Resumen

`seedling-124m-llama-deep-training` es un repositorio de estado de entrenamiento del modelo seedling-124m-llama-deep, desarrollado por psychometrics-ai. No contiene pesos destinados a inferencia, sino el punto de control necesario para reanudar el entrenamiento exactamente donde se detuvo (paso 76.293), con pesos, estado del optimizador AdamW, posición del cargador de datos y estado del generador aleatorio.

El modelo base es un transformer tipo LLaMA de 124 millones de parámetros, entrenado sobre un flujo de tokens FineWeb-mix de aproximadamente 40.000 millones de tokens según el comando de tokenización indicado en la model card. Los ficheros incluyen registros completos de pérdida de entrenamiento, validación cada 250 pasos, resúmenes de atención y verificaciones de conversión de cada checkpoint, lo que lo hace útil para investigación sobre dinámica de entrenamiento y reproducibilidad.

Su relevancia es fundamentalmente metodológica: permite estudiar la evolución del entrenamiento de un modelo de 124M a lo largo de 76.293 pasos con datos y métricas auditables, algo poco común en repositorios pequeños de este tipo. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (según nombre del modelo) |
| Parametros totales | 124 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer denominada "llama-deep" dentro del repositorio seedling de psychometrics-ai, con 124 millones de parámetros. El entrenamiento alcanzó el paso 76.293 sobre un flujo de tokens construido con el comando `python tokenization.py --source fineweb-mix --tokens 40e9`, es decir, aproximadamente 40.000 millones de tokens de FineWeb-mix con versiones de dataset fijadas para permitir la reconstrucción exacta del flujo.

El estado guardado en `latest.pt` incluye pesos del modelo, estado del optimizador AdamW, posición del data-loader y estado del generador de números aleatorios, lo que permite una reanudación determinista mediante `python training.py --size small --resume`. El repositorio complementario `seedling-124m-gpt2-training` contiene el manifiesto de datos y el orden de documentos compartido por todos los modelos Seedling. No se indica en la información disponible si hubo fases posteriores de ajuste fino, RLHF o DPO.

## Capacidades

- Este repositorio es un estado de entrenamiento, no un paquete de inferencia: para usar el modelo debe cargarse el repositorio del modelo base (`psychometrics-ai/seedling-124m-llama-deep`).
- Permite reanudar el entrenamiento de forma determinista desde el paso 76.293 con el estado completo de AdamW, data-loader y RNG.
- Registro de métricas de entrenamiento por paso: pérdida, tasa de aprendizaje, norma del gradiente y rendimiento (throughput).
- Evaluación de validación cada 250 pasos con pérdida por posición y muestras de texto.
- Resúmenes de atención cada 250 pasos, útiles para analizar patrones de atención durante el entrenamiento.
- Verificación de conversión de cada checkpoint.
- Reconstrucción reproducible del flujo de tokens mediante tokenización de FineWeb-mix con 40.000 millones de tokens.
- Capacidades de generación, razonamiento, codigo o tool calling: no disponibles para este repositorio (dependen del modelo base al que referencia).

## Casos de uso

- Investigación sobre dinámica de entrenamiento: analizar las series de pérdida, norma de gradiente y tasa de aprendizaje registradas en `run/metrics.jsonl` para estudiar estabilidad, fases de convergencia y efectos de la programación de LR en un modelo de 124M entrenado 76.293 pasos.
- Reproducibilidad de experimentos: reanudar exactamente el entrenamiento con `python training.py --size small --resume` a partir de `latest.pt`, garantizando continuidad de AdamW y del orden de datos.
- Auditoría de datos de entrenamiento: reconstruir el flujo de tokens fijando versiones del dataset FineWeb-mix con el comando de tokenización y verificar el manifiesto compartido con otros modelos Seedling.
- Estudio de patrones de atención: los resúmenes de atención cada 250 pasos permiten analizar la formación de cabezas de atención a lo largo del entrenamiento en modelos pequeños.
- Validación de pipelines de conversión: usar `run/verification/` para comprobar el proceso de reformateo o conversión de checkpoints y detectar regresiones.
- Comparación entre arquitecturas Seedling: al compartir manifiesto de datos y orden de documentos con `seedling-124m-gpt2-training`, se pueden comparar arquitecturas tipo LLaMA frente a tipo GPT-2 bajo condiciones de datos idénticas.
- Base para experimentos de ajuste posterior: partir del estado final del entrenamiento para probar ajuste supervisado o variantes de inferencia, siempre cargando el repositorio del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base (124M de parámetros): aproximadamente 250 MB en pesos FP16/BF16 y alrededor de 500 MB en FP32, sin cuantizar; con cuantización a 8 o 4 bits las cifras serían menores, aunque no se especifican formatos de cuantización en la información disponible.
- El fichero `latest.pt` incluye además el estado de AdamW (dos momentos por parámetro), por lo que el consumo de memoria durante el entrenamiento es aproximadamente tres o cuatro veces el de los pesos solos, más las activaciones.
- GPU recomendadas: no disponibles en la información. Por tamaño, cualquier GPU de consumo moderna con varios GB de VRAM cubriría la inferencia del modelo base.
- Capacidad de ejecución en GPU de consumo: si, por el tamaño de 124M de parámetros, aunque esto se refiere al modelo base y no al fichero de entrenamiento.
- Opciones de despliegue para el modelo base: no indicadas en la información disponible. Para el entrenamiento, el repositorio usa PyTorch con `torch.load` y el script `training.py`.
- Latencia y throughput: no disponibles de forma detallada; el repositorio registra el throughput por paso en `run/metrics.jsonl`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-llama-deep-training (estado de entrenamiento) | 124M | no disponible | sin benchmarks publicados | MIT | Hugging Face |
| seedling-124m-llama-deep (modelo base) | 124M | no disponible | sin benchmarks publicados | MIT | Hugging Face |
| seedling-124m-gpt2-training | 124M | no disponible | sin benchmarks publicados | no indicada en la informacion | Hugging Face |
| GPT-2 small | 124M | 1024 tokens | benchmarks publicados por OpenAI | MIT | Varios repositorios |

La comparación se limita a modelos de la misma familia Seedling y a GPT-2 small por coincidir en tamaño de 124M; no se dispone de datos comparativos de rendimiento para los modelos Seedling.

## Limitaciones y advertencias

- Este repositorio no sirve para inferencia: la model card indica explícitamente que debe cargarse el repositorio del modelo base para usar el modelo.
- `latest.pt` es un fichero PyTorch que se carga con `torch.load(path, weights_only=False)`, lo que conlleva riesgos de seguridad al deserializar objetos arbitrarios; debe verificarse la procedencia del fichero antes de cargarlo.
- Tamaño del repositorio: 1,5 GB, sensiblemente mayor que los pesos de un modelo de 124M por incluir estado de AdamW, registros y resúmenes de atención.
- No se indica la longitud de contexto del modelo base ni los idiomas soportados en la información disponible.
- Sin métricas de benchmarks ni evaluación de calidad de generación publicadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso validado por la comunidad.
- La licencia MIT del repositorio aplica al estado de entrenamiento; conviene revisar también las condiciones de uso del modelo base y de los datasets FineWeb-mix empleados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-training
- Modelo base: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep
- Repositorio con manifiesto de datos compartido: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Código del modelo (directorio llama-deep): https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama-deep
