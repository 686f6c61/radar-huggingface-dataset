# psychometrics-ai/seedling-326m-a124m-moe-seed2015-training

## Resumen

seedling-326m-a124m-moe-seed2015-training es el repositorio de estado de entrenamiento (checkpoint intermedio con optimizador) del modelo seedling-326m-a124m-moe-seed2015, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por psychometrics-ai dentro de su familia Seedling, orientada a experimentos de psicometría de modelos de lenguaje. El modelo tiene 326 millones de parámetros totales y 124 millones activos por token, y se entrenó sobre un flujo de datos FineWeb-mix reconstruible con versiones fijadas de los datasets.

El repositorio no contiene el modelo listo para inferencia, sino los archivos necesarios para reanudar el entrenamiento desde el paso 76.293: pesos, estado de AdamW, posición del data-loader, estado del generador aleatorio, configuración de la ejecución, métricas de entrenamiento, evaluaciones de validación cada 250 pasos y resúmenes de atención. Para usar el modelo en inferencia debe cargarse el repositorio del modelo final, no este.

Su relevancia es metodológica: documenta de forma reproducible (semillas, manifiesto de datos, verificaciones de conversión de checkpoints y métricas por posición) el proceso de entrenamiento de un MoE pequeño, lo que resulta útil para investigación en escalado de expertos, análisis de atención y estudios psicométricos sobre modelos de 326M parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer; el autor no detalla el número de capas, dimensión ni número de expertos |
| Parametros totales | 326M |
| Parametros activos | 124M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene un checkpoint PyTorch `latest.pt`, no pesos cuantizados) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`) con estado de AdamW, data-loader y RNG; el repositorio mide 4,0 GB |
| Pipeline | text-generation |
| Librería | transformers |
| Datos de entrenamiento | Flujo FineWeb-mix de 40e9 tokens (40.000 millones), reconstruible con versiones fijadas de datasets |
| Estado del checkpoint | Paso 76.293 (`latest.pt`), con evaluaciones cada 250 pasos |

## Arquitectura y entrenamiento

El modelo es un MoE de 326M parámetros totales con 124M activos por token, lo que implica que solo una fracción de los expertos se activa en cada token. La model card no especifica el número de expertos, el criterio de enrutamiento ni la dimensión del modelo; el código de entrenamiento y la definición de la arquitectura están en el repositorio GitHub del autor (carpeta `part2-how-llms-learn/seedling/moe/seedling-326m-a124m-moe-seed2015`). El entrenamiento emplea el esquema `--schedule dense` y semillas explícitas: `--init-seed 2015`, `--data-seed 1974`, `--train-seed 1974` y `--sample-seed 1974`, lo que permite reproducir la inicialización y el orden de los datos.

El flujo de datos se construye con `python tokenization.py --source fineweb-mix --tokens 40e9`, leyendo versiones fijadas de los datasets para garantizar que el flujo sea idéntico al usado en el entrenamiento original; el orden de documentos y el manifiesto de datos son compartidos por toda la familia Seedling y se documentan en `seedling-124m-gpt2-training`. El repositorio de estado incluye `run/metrics.jsonl` (pérdida de entrenamiento, learning rate, norma del gradiente y throughput por paso), `run/evals.jsonl` (pérdida de validación cada 250 pasos, con pérdida por posición y muestras de texto), `run/attention/` (resúmenes de atención cada 250 pasos) y `run/verification/` (comprobación de conversión de cada checkpoint). No se indica en la información disponible si hubo RLHF, DPO u otro ajuste posterior.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelo base: no se documenta ajuste por instrucciones ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según la etiqueta `en` de la model card.
- No se documenta soporte de tool calling, function calling, agentes ni visión.
- Uso principal como objeto de estudio: el repositorio permite inspeccionar atención, pérdida por posición y dinámica de entrenamiento de un MoE pequeño.

## Casos de uso

- Reproducción de experimentos de entrenamiento: cargando `latest.pt` con `torch.load(path, weights_only=False)` y ejecutando `training.py --resume` con las semillas documentadas se continúa exactamente el entrenamiento desde el paso 76.293, útil para validar resultados de investigación.
- Estudio de enrutamiento en MoE: los resúmenes de atención en `run/attention/` y las métricas de gradiente permiten analizar cómo se activan los expertos a lo largo del entrenamiento en un modelo de 326M/124M.
- Análisis psicométrico de modelos de lenguaje: la familia Seedling está orientada a psicometría; este checkpoint sirve para medir propiedades psicométricas de modelos durante el entrenamiento y comparar con los modelos finales de la familia.
- Benchmarking de eficiencia de MoE pequeños: con 124M parámetros activos y 40.000 millones de tokens de entrenamiento, es un caso de referencia para estudiar la relación entre parámetros totales, activos y pérdida de validación.
- Generación de texto base en inglés: el modelo final asociado puede usarse para completado de texto y experimentos de perplejidad, aunque este repositorio concreto es de estado de entrenamiento.
- Educación y divulgación técnica: el código y los registros de métricas permiten ilustrar el ciclo completo de entrenamiento (tokenización, conversión de checkpoints, evaluación cada 250 pasos) con un modelo de tamaño asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo referencia métricas de entrenamiento y validación (pérdida, learning rate, norma del gradiente, throughput y pérdida por posición) almacenadas en `run/metrics.jsonl` y `run/evals.jsonl`, sin valores publicados en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 326M parámetros totales, en precisión completa (fp32) los pesos ocupan aproximadamente 1,3 GB, y en fp16/bf16 unos 0,65 GB, a lo que se suma el estado del optimizador si se reanuda el entrenamiento.
- El repositorio ocupa 4,0 GB, coherente con pesos más estado de AdamW (dos momentos por parámetro) y archivos de registro.
- GPU recomendadas: no disponible; por el tamaño, cualquier GPU consumer con al menos 8 GB de VRAM debería poder cargar el modelo en precisión reducida, aunque el autor no publica requisitos.
- Caben en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4070 o RTX 4090; no hay cifras oficiales.
- Opciones de despliegue: el checkpoint es un archivo PyTorch (`latest.pt`) pensado para `torch.load` y `training.py --resume`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Para inferencia debe usarse el repositorio del modelo final, cargable con `transformers`.
- Latencia y throughput: no disponibles; el repositorio registra throughput por paso en `run/metrics.jsonl`, pero los valores no se publican en la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-326m-a124m-moe-seed2015-training | 326M | 124M | no disponible | MIT | Hugging Face (estado de entrenamiento) |
| seedling-124m-gpt2 | 124M | no aplica (denso) | no disponible | no disponible en la información | Hugging Face, mismo autor |
| Alternativas MoE de ~300M | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con `seedling-124m-gpt2`, de la misma familia y autor, que comparte manifiesto de datos y orden de documentos; no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Este repositorio no es un modelo listo para inferencia: contiene el estado de entrenamiento; para usar el modelo hay que cargar el repositorio `seedling-326m-a124m-moe-seed2015`.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Es un modelo base sin ajuste por instrucciones documentado: no se espera un comportamiento fiable de seguimiento de instrucciones, tool calling ni agentes.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al ser un modelo base entrenado sobre FineWeb-mix, hereda los sesgos y ruido de esa fuente.
- El contexto máximo no está publicado, por lo que no debe asumirse una ventana larga en producción.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; conviene conservar el aviso de copyright.
- El archivo `latest.pt` requiere `torch.load(..., weights_only=False)`, lo que implica confiar en el origen del archivo por el riesgo de deserialización de código.
- Los datos de benchmark y de hardware son inexistentes en la documentación; cualquier decisión de despliegue debe basarse en mediciones propias.

## Enlaces

- Repositorio de estado de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2015-training
- Repositorio del modelo: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2015
- Repositorio de datos compartidos de la familia Seedling: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Código del modelo y entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/moe/seedling-326m-a124m-moe-seed2015
