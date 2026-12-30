# psychometrics-ai/seedling-124m-llama-deep-seed2015-training

## Resumen

seedling-124m-llama-deep-seed2015-training es un repositorio de estado de entrenamiento (checkpoint para reanudar) del modelo seedling-124m-llama-deep-seed2015, desarrollado por psychometrics-ai dentro del proyecto abierto ai-psychometrics (GitHub: mistr3ated/ai-psychometrics). No es un modelo listo para inferencia: contiene el estado final del entrenamiento en el paso 76.293, incluyendo pesos del modelo, estado del optimizador AdamW, posición del data-loader y estado del generador aleatorio, además de los ficheros de configuración, métricas y evaluaciones de la ejecución.

Por el nombre y la estructura del repositorio, se trata de un transformer de 124 millones de parámetros con esquema Llama, entrenado con una mezcla FineWeb de aproximadamente 40.000 millones de tokens (40e9) según el script de tokenización incluido. El interés radica en su valor como ejemplo reproducible de entrenamiento de LLM desde cero con registro exhaustivo: pérdidas, learning rate, norma de gradiente, throughput, evaluaciones cada 250 pasos, resúmenes de atención y verificaciones de conversión de cada checkpoint.

El modelo base asociado se publica por separado en psychometrics-ai/seedling-124m-llama-deep-seed2015 y es el que debe cargarse para uso real. Este repositorio solo tiene sentido si se quiere continuar el entrenamiento exactamente desde el punto en que se detuvo. Licencia MIT, idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (según el identificador "llama-deep"); detalles internos no disponibles |
| Parametros totales | 124 millones (según el identificador del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene `latest.pt` en PyTorch, no cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

Arquitectura transformer de tipo Llama ("llama-deep" en el identificador) con 124 millones de parámetros totales. El repositorio no documenta número de capas, dimensión oculta, cabeceras de atención ni activación, por lo que esos datos figuran como no disponibles. El entrenamiento se realizó con el optimizador AdamW y el estado completo se guarda en `latest.pt`, lo que permite reanudar de forma determinista (se conservan la posición del data-loader y la semilla del generador aleatorio).

Datos de entrenamiento: el script de tokenización referencia la fuente `fineweb-mix` con un presupuesto de 40e9 tokens (40.000 millones). El orden de documentos y el manifiesto de datos son compartidos por todos los modelos Seedling y se publican en psychometrics-ai/seedling-124m-gpt2-training. La configuración fija semillas de inicialización, datos, entrenamiento y muestreo (`--init-seed 2015 --data-seed 1974 --train-seed 1974 --sample-seed 1974`). El entrenamiento llegó al paso 76.293 con registro continuo de pérdida, learning rate, norma de gradiente y throughput, evaluaciones de validación cada 250 pasos (pérdida global, pérdida por posición y muestras de texto), resúmenes de atención y una comprobación de conversión de cada checkpoint. No se documenta RLHF, DPO ni ajuste de instrucciones.

## Capacidades

- Modelo de lenguaje base orientado a generación de texto (pipeline `text-generation`); no es un modelo de chat ajustado por instrucciones.
- Inferencia autoregresiva estándar; capacidades concretas de razonamiento, código o matemáticas no documentadas.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Multilingüe: limitado al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales (modo think, visión, audio): no disponibles.
- Valor añadido del repositorio: reanudación determinista del entrenamiento y trazabilidad completa del proceso (métricas por paso, evaluación por posición, análisis de atención).

## Casos de uso

- Reproducción de investigación en mecánica interpretable: el repositorio incluye resúmenes de atención cada 250 pasos y la pérdida por posición, lo que permite analizar cómo emergen patrones de atención y cambios de representación durante el entrenamiento sin repetir el coste de cómputo.
- Estudio psicométrico de modelos: el proyecto (ai-psychometrics) está orientado a medir propiedades psicológicas del comportamiento de LLMs a lo largo del entrenamiento; el checkpoint y sus métricas facilitan análisis de evolución de capacidades por paso.
- Continuación del entrenamiento hasta convergencia: con `latest.pt` y el comando `training.py --resume` se puede extender el run más allá del paso 76.293 conservando exactamente el estado del optimizador, el data-loader y las semillas.
- Aprendizaje y docencia sobre entrenamiento de LLM: el pipeline completo (tokenización determinista con versiones fijadas de datasets, entrenamiento, evaluación cada 250 pasos, verificación de conversión) sirve como referencia reproducible y económica (modelo de 124 M de parámetros).
- Ablaciones controladas de datos o hiperparámetros: al reanudar desde un estado idéntico se pueden comparar cambios de learning rate, schedule o mezcla de datos con una línea base exacta.
- Auditoría de reproducibilidad: el manifiesto de datos compartido y la configuración con semillas explícitas permiten reconstruir el flujo de tokens (`python tokenization.py --source fineweb-mix --tokens 40e9`) para verificar los datos exactos usados.
- Desarrollo de checkpoints derivados: como base para continuar el preentrenamiento y producir versiones especializadas (p. ej. fine-tuning posterior) partiendo de un estado verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio solo documenta métricas de entrenamiento (pérdida de validación cada 250 pasos, pérdida por posición, norma de gradiente y throughput), sin valores numéricos concretos en la model card.

## Requisitos de hardware

- Inferencia del modelo base (124 M de parámetros): en precisión completa requiere aproximadamente 0,5 GB de pesos; en fp16/bf16 unos 0,25 GB, más margen para activaciones y KV-cache, en torno a 0,5–1 GB en total para contextos habituales. Estimaciones orientativas, no publicadas por el autor.
- Continuación del entrenamiento: requiere además el estado de AdamW (del mismo orden que los pesos, el otro factor de dos) y los estados de activaciones y gradientes; con el tamaño del repositorio (1,5 GB) es esperable una VRAM del orden de 2–6 GB con batch pequeño, aunque no hay cifras oficiales disponibles.
- GPU: cabe ampliamente en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) y en cualquier A100/H100/L40S; para entrenamiento es suficiente una única GPU de gama media.
- Despliegue: el repositorio es un estado de entrenamiento en PyTorch, no un paquete de inferencia; para servir el modelo habría que usar el repositorio del modelo base (formato transformers). No hay versiones GGUF ni soporte documentado para Ollama o llama.cpp en este repositorio; vLLM y TGI son posibles con el modelo base si su arquitectura es estándar, aunque no está verificado.
- Latencia y throughput: no publicados. El fichero `run/metrics.jsonl` registra throughput por paso durante el entrenamiento, pero los valores no aparecen en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| seedling-124m-llama-deep-seed2015 (modelo base) | 124 M | No disponible | Transformer estilo Llama preentrenado | MIT | Hugging Face (psychometrics-ai) | No disponible |
| seedling-124m-gpt2 (variante de la misma serie) | 124 M | No disponible | Transformer estilo GPT-2 preentrenado | MIT (según la serie) | Hugging Face (psychometrics-ai) | No disponible |
| GPT-2 124 M (referencia de escala) | 124 M | 1024 tokens | Transformer GPT-2 | MIT | Hugging Face (openai-community) | No disponible en la información proporcionada para esta comparativa |

La comparación cuantitativa no es posible con la información disponible: ni este repositorio ni las referencias incluidas publican resultados de benchmarks. La diferencia principal entre este repositorio y un modelo comparable es que contiene el estado de entrenamiento completo (optimizador, data-loader, semillas) y artefactos de trazabilidad, no un modelo listo para inferencia.

## Limitaciones y advertencias

- Este repositorio no contiene un modelo listo para usar: según la model card, hay que cargar el repositorio del modelo (seedling-124m-llama-deep-seed2015) para hacer inferencia; `latest.pt` es un estado de entrenamiento.
- `latest.pt` requiere `torch.load(path, weights_only=False)`, lo que implica riesgo de ejecución de código si el fichero no es de confianza; usar solo desde el repositorio oficial y verificar integridad.
- Idioma limitado al inglés; no hay soporte multilingüe documentado.
- Al ser un modelo base de 124 M sin ajuste de instrucciones, no cabe esperar seguimiento fiable de instrucciones ni tool calling; el riesgo de alucinación y de texto incoherente es inherente a un modelo de esta escala.
- Sesgos: entrenado sobre `fineweb-mix`, que hereda sesgos de contenido web; no se documentan análisis de sesgo ni mitigaciones. La prospección específica de sesgos no está disponible.
- Contexto máximo no documentado: no debe asumirse una ventana larga.
- Sin datos de benchmarks públicos, no hay evidencia publicada de rendimiento en tareas estándar.
- Licencia MIT: permite uso comercial con atribución y aviso de licencia; no hay restricciones documentadas adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy reducidos.
- Para continuar el entrenamiento se depende de versiones fijadas de datasets y del código del repositorio GitHub del proyecto; la reproducibilidad requiere esas versiones exactas.

## Enlaces

- Repositorio del estado de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2015-training
- Modelo base asociado: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2015
- Manifiesto de datos y orden de documentos compartido: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Código del modelo (GitHub): https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama-deep/seedling-124m-llama-deep-seed2015
- Repositorio principal del proyecto: https://github.com/mistr3ated/ai-psychometrics
