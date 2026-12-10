# Pan1122111/isom5160-web-request-classifier

## Resumen

El modelo `isom5160-web-request-classifier` es un clasificador binario de texto construido mediante fine-tuning de `prajjwal1/bert-tiny` sobre el conjunto de datos `YangYang-Research/web-attack-detection`. Su tarea es etiquetar fragmentos de peticiones HTTP o lineas de log como benignas (clase 0) o como payload malicioso (clase 1). Lo firma el usuario de Hugging Face Pan1122111 y se presenta explicitamente como un prototipo docente asistido por IA, no como un sistema listo para produccion.

La relevancia del modelo es acotada: sirve como ejemplo reproducible de un pipeline de clasificacion de seguridad con un transformer muy pequeno (4,38 millones de parametros), entrenado sobre 12.288 ejemplos balanceados y evaluado en dos muestras locales de 2.048 ejemplos cada una. No es un modelo de proposito general ni compite con clasificadores de seguridad comerciales; su interes esta en la metodologia y en el bajo coste de inferencia.

Al estar basado en `bert-tiny`, la arquitectura es un transformer encoder con atencion bidireccional de reducidas dimensiones, contexto limitado a 128 tokens y sin capacidades generativas. La model card no declara licencia, idiomas soportados ni resultados en el benchmark del curso, por lo que buena parte de las especificaciones habituales quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), fine-tuning de `prajjwal1/bert-tiny` |
| Parametros totales | 4.386.178 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (truncado indicado por el autor) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision original; cuantizacion no documentada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `prajjwal1/bert-tiny`, un encoder BERT de dos capas y dimension oculta reducida (hidden size 128, 2 cabezas de atencion), sobre el que se anade una cabeza de clasificacion binaria. El fine-tuning se realizo con learning rate 0,0002, batch de 64, longitud maxima de 128 tokens y seleccion de la epoca 4 como punto de parada. El conjunto de entrenamiento consta de 12.288 ejemplos balanceados extraidos de `YangYang-Research/web-attack-detection`, con eliminacion de coincidencias exactas de texto y de etiquetas contradictorias entre particiones para evitar fuga de datos.

No se documenta el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF, DPO o aumentacion de datos. Tampoco se describe ninguna innovacion arquitectonica: es un fine-tuning estandar de clasificacion sobre un encoder preentrenado de tamano minimo.

## Capacidades

- Clasificacion binaria de texto: asigna la etiqueta Benign (0) o Payload (1) a fragmentos de peticion HTTP o lineas de log.
- Deteccion de patrones de ataque en cadenas cortas: el entrenamiento sobre `web-attack-detection` sugiere sensibilidad a payloads de inyeccion, XSS y similares, aunque la model card no detalla las clases de ataque cubiertas.
- Inferencia de muy bajo coste: 4,38 millones de parametros permiten ejecucion en CPU o en GPUs de gama baja.
- Integracion con `text-embeddings-inference` y endpoints compatibles, segun los tags del repositorio.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el dataset de origen condiciona el dominio linguistico y no se declara cobertura.

## Casos de uso

- Filtrado previo en un WAF experimental: el clasificador puede puntuar cada peticion entrante y marcar las que superen un umbral de probabilidad para revision humana, aprovechando su baja latencia en CPU. Adecuado solo en entornos de laboratorio o staging.
- Etiquetado asistido de logs: procesar lineas de log historicas para generar un primer etiquetado benigno/malicioso que luego un analista revise, reduciendo el trabajo manual en tareas de triaje.
- Generacion de datasets de seguridad: usar las predicciones como señal debil para preetiquetar grandes volumenes de trafico capturado y construir conjuntos de entrenamiento para modelos mayores.
- Docencia y demostracion de pipelines NLP: sirve como ejemplo completo de fine-tuning, evaluacion y despliegue con transformers para cursos de machine learning aplicado a seguridad.
- Pruebas de integracion en pipelines de CI: validar que un servicio de clasificacion responde correctamente con `text-embeddings-inference` antes de sustituirlo por un modelo mayor.
- Baseline de comparacion: establecer un punto de referencia de accuracy (94,58% en validacion local) frente al que medir clasificadores mas grandes en la misma tarea.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy de validacion | 94,58% | 2.048 ejemplos balanceados |
| Accuracy en development-test | 95,41% | 2.048 ejemplos balanceados separados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos en la informacion disponible. El autor indica que el benchmark del curso es independiente y no se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,38 M de parametros, ~17 MB de pesos); en la practica cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en todas, con uso de memoria despreciable.
- Opciones de despliegue: transformers con pipeline de `text-classification`, `text-embeddings-inference` (segun tags), endpoints compatibles; vLLM, llama.cpp u Ollama no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia de milisegundos en CPU y throughput alto en batch, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Pan1122111/isom5160-web-request-classifier` | 4,38 M | 128 tokens | Clasificacion binaria benigno/payload | No disponible | Hugging Face |
| `prajjwal1/bert-tiny` (base) | ~4,4 M | 512 tokens | Modelo base preentrenado | Apache 2.0 (segun el modelo original) | Hugging Face |
| `distilbert-base-uncased` | 66 M | 512 tokens | Modelo base / clasificacion | Apache 2.0 | Hugging Face |

La comparacion con `distilbert-base-uncased` es orientativa por tamano y categoria de encoder; no se dispone de resultados de este clasificador frente a alternativas especificas de deteccion de ataques web en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo docente: el autor indica explicitamente que es un prototipo de ensenanza asistido por IA y que no se recomienda bloquear trafico en vivo con el.
- Rendimiento no medido en produccion: las cifras de accuracy provienen de muestras locales balanceadas; el trafico real suele estar fuertemente desbalanceado y puede degradar el rendimiento.
- Contexto corto: el truncado a 128 tokens puede perder informacion en peticiones largas, lo que el propio autor advierte.
- Sesgo de dataset: entrenado sobre un unico conjunto (`YangYang-Research/web-attack-detection`), lo que limita la generalizacion a otros formatos de log, idiomas o tipos de ataque no representados.
- Riesgo de falsos positivos y negativos: no se documentan matrices de confusion ni metricas por clase; la accuracy global en datos balanceados no refleja el comportamiento en clases desbalanceadas.
- Licencia no declarada: la ausencia de licencia impide determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier uso productivo.
- Idiomas no declarados: no hay garantia de funcionamiento fuera del idioma o formato del dataset de entrenamiento.
- Sin soporte de explicabilidad: no se documentan tecnicas de interpretacion de predicciones, lo que dificulta auditar decisiones en un contexto de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pan1122111/isom5160-web-request-classifier
- Modelo base: https://huggingface.co/prajjwal1/bert-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
