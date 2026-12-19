# Walkowicz/kairos-pi-2.0-low

## Resumen

Kairos PI 2.0 Low es un modelo de clasificación de texto y toma de decisiones de tipo "System-1" (no autorregresivo) desarrollado por el usuario Walkowicz y publicado en Hugging Face. Se trata de un fine-tune de `dmis-lab/UltraBERT-150M`, un encoder de 153,1 millones de parámetros, orientado a tareas de enrutamiento multiopción (hasta 255 opciones en una sola pasada), verificación binaria, puntuación continua y abstención activa cuando la confianza es insuficiente.

El modelo está pensado para ser bilingüe inglés y portugués de Brasil, con un currículo de entrenamiento en cuatro fases sin destilación y un corpus de aproximadamente 18 000 ejemplos con anclaje 50/50 entre ambos idiomas. Su propuesta diferencial es ofrecer decisiones calibradas (ECE de 0,0385) y una tasa de abstención del 100 % en los casos de prueba diseñados para forzar el rechazo, todo ello con una latencia de 93,68 ms en CPU (percentil 50) usando ONNX INT8 selectivo de 223 MB.

Es relevante porque cubre un nicho poco habitual: modelos pequeños, rápidos y calibrados para enrutamiento y clasificación en producción, sin generación autoregresiva, lo que reduce coste y riesgo de alucinación en comparación con LLM generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer no autorregresivo (fine-tune de dmis-lab/UltraBERT-150M) |
| Parametros totales | 153.110.791 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (ONNX) e INT8 selectivo (ONNX) |
| Idiomas soportados | Inglés (EN) y portugués de Brasil (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX FP32, ONNX INT8 selectivo |

## Arquitectura y entrenamiento

El modelo parte de `dmis-lab/UltraBERT-150M` y se presenta como un encoder de decisión no autorregresivo de tipo "System-1": en lugar de generar texto token a token, emite directamente una decisión (índice de opción, verificación binaria o puntuación continua) en una sola pasada. El autor describe un currículo de entrenamiento en cuatro fases, sin destilación, sobre un corpus de aproximadamente 18 000 ejemplos con anclaje equilibrado 50/50 entre inglés y portugués de Brasil.

La calibración se realizó mediante optimización L-BFGS sobre la log-verosimilitud negativa (NLL), y la model card reporta auditoría de aislamiento sin fuga de datos ("zero leakage"). El modelo incluye un mecanismo de abstención activa que permite rechazar la decisión cuando la confianza no alcanza el umbral, y se distribuye también en variantes ONNX (FP32 e INT8 selectivo) para despliegue en CPU.

## Capacidades

- Clasificación de texto y enrutamiento multiopción de hasta 255 opciones en una sola pasada.
- Verificación binaria (etiqueta `noul` en la model card) para confirmar o descartar hipótesis.
- Puntuación continua para ranking o scoring.
- Abstención activa: devuelve una decisión de rechazo cuando la confianza es baja.
- Calibración de probabilidades (ECE de 0,0385 según la model card).
- Bilingüe inglés y portugués de Brasil.
- Inferencia no autorregresiva de baja latencia en CPU (93,68 ms p50 en INT8 selectivo).
- No es un modelo generativo: no produce texto libre, ni código, ni razonamiento multi-paso, ni visión, ni audio.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: clasificar cada mensaje entrante en una de hasta 255 categorías (departamento, intención, prioridad) en una sola pasada, con abstención cuando el mensaje es ambiguo para escalar a un humano.
- Moderación y verificación binaria de contenido: usar la verificación binaria para aceptar o rechazar publicaciones según políticas, con la ventaja de que el modelo puede abstenerse en casos límite en lugar de forzar una etiqueta.
- Clasificación de tickets y correos en soporte técnico: asignar etiquetas y prioridad en pipelines de alta concurrencia, aprovechando la latencia de CPU y el tamaño reducido (223 MB en INT8) para despliegue en servidores sin GPU.
- Filtrado previo en pipelines RAG: decidir si una consulta del usuario debe recuperarse de la base documental o responderse con una plantilla fija, usando la puntuación continua como umbral.
- Detección de intención en asistentes de voz o chatbots en portugués de Brasil: el soporte bilingüe EN/PT-BR permite atender mercados hispanohablantes de Brasil sin un modelo separado por idioma.
- Enrutamiento de modelos ("model router") en una plataforma de IA: decidir qué modelo grande debe atender cada petición según la tarea, con coste mínimo y sin generación.
- Clasificación de documentos en back-office: categorizar facturas, contratos o formularios en lotes grandes en CPU, donde un LLM generativo sería demasiado caro y lento.

## Benchmarks y rendimiento

Los datos que aparecen en la model card (sin detalle de metodología completa en la información disponible) son:

| Metrica | Valor |
|---|---|
| Holdout bloqueado (1.200 ejemplos) | 84,36 % accuracy / 89,08 % F1 |
| Holdout en INT8 CPU | 84,87 % |
| Holdout en PT-BR | 82,74 % |
| Abstención en casos de prueba | 100 % (33/33 twins) |
| ECE (calibración) | 0,0385 |
| Invarianza de orden | 100 % |
| Latencia CPU p50 (INT8 selectivo) | 93,68 ms |
| Tamano ONNX INT8 selectivo | 223,00 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo y no aplica a esas evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por el tamaño de pesos (153,1 M de parámetros), en FP32 ocupa aproximadamente 613 MB y en INT8 selectivo 223 MB.
- GPU recomendadas: no disponible; el modelo está optimizado para CPU (ONNX INT8 selectivo).
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: `transformers` (safetensors), ONNX Runtime (FP32 e INT8 selectivo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación.
- Latencia y throughput: 93,68 ms p50 en CPU con INT8 selectivo según la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos PI 2.0 Low | 153,1 M | No disponible | Clasificación / enrutamiento / abstención | Apache 2.0 | Hugging Face |
| dmis-lab/UltraBERT-150M (base) | 150 M aprox. | No disponible | Clasificación de texto | No disponible en la información | Hugging Face |
| Encoders BERT-base multilingües (p. ej. BERT-base) | 110 M aprox. | 512 tokens | Clasificación de texto | Apache 2.0 / MIT según variante | Hugging Face |

No se dispone de comparativas publicadas con modelos equivalentes de enrutamiento con abstención calibrada en la información proporcionada; la comparación con UltraBERT-150M es directa porque es el modelo base del que deriva este fine-tune.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto, código ni razonamiento; solo emite decisiones, etiquetas o puntuaciones.
- Solo soporta inglés y portugués de Brasil; no hay soporte declarado para castellano ni otros idiomas.
- La longitud de contexto no está especificada en la información disponible, lo que impide planificar entradas largas con seguridad.
- El modelo puede abstenerse con frecuencia si el umbral de confianza se configura de forma conservadora; en producción hay que calibrar ese umbral según la aplicación.
- Los benchmarks reportados (84,36 % / 89,08 % F1) proceden de un holdout propio del autor y no de evaluaciones independientes; conviene validar en el dominio concreto antes de desplegar.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las obligaciones de la licencia del modelo base (`dmis-lab/UltraBERT-150M`), cuyo detalle no está en la información disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un modelo muy reciente y poco validado por la comunidad.
- La model card incluye avisos de calibración y abstención que deben verificarse en el caso de uso real, ya que la calibración puede degradarse con datos fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-pi-2.0-low
- Benchmark del autor: https://huggingface.co/Walkowicz/kairos-pi-2.0-low/blob/main/BENCHMARK.md
- Dataset card del autor: https://huggingface.co/Walkowicz/kairos-pi-2.0-low/blob/main/DATASET_CARD.md
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M

Los resultados de búsqueda web devueltos no contienen enlaces relevantes al modelo (corresponden a personas homónimas sin relación con el proyecto).
