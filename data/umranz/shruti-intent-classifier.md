# Umranz/shruti-intent-classifier

## Resumen

Shruti-intent-classifier es un modelo de clasificación de texto de dominio muy específico, desarrollado por el usuario Umranz y publicado en Hugging Face. Su función es binaria: determinar si la entrada de un usuario en un sistema conversacional pretende activar la generación de imágenes (`IMAGE_GENERATION`) o si, por el contrario, es una interacción textual estándar (`TEXT_CHAT`), incluyendo consultas, comentarios, mensajes afectivos o peticiones explícitas de no generar imágenes. No es un modelo generativo, sino un enrutador de intenciones pensado para integrarse como componente previo en pipelines multimodales.

Técnicamente se construye a partir de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, un transformer encoder de tipo BERT, al que se le añade una cabeza lineal de clasificación y se ajusta para la tarea. Cuenta con 117.654.530 parámetros totales y está optimizado para inferencia en CPU mediante ONNX Runtime (opset 18), con una latencia P50 declarada de aproximadamente 12 ms en 2 hilos. Es relevante ahora porque aborda un problema recurrente en asistentes conversacionales con capacidades de imagen: distinguir cuándo el usuario pide una generación real frente a cuándo comparte una foto propia, hace una consulta técnica de fotografía o lanza una negación compuesta.

El modelo declara soporte nativo para inglés y hindi romanizado (Hinglish), con tolerancia a abreviaturas coloquiales y errores tipográficos. Su licencia es MIT y se distribuye tanto en formato safetensors como ONNX, lo que facilita su despliegue en entornos de servidor compartido o ZeroGPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cabeza lineal de clasificación; base `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` |
| Parámetros totales | 117.654.530 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de uso trunca a 128 tokens |
| Tipos de cuantización | No disponible (se distribuye ONNX y safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) e hindi romanizado / Hinglish (`hi`) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de un encoder BERT multilingüe ligero (MiniLM-L12) preentrenado por sentence-transformers, sobre el que se añade una cabeza de clasificación lineal para dos clases. La tarea es de clasificación de secuencias, no de generación: el modelo produce logits que se convierten en probabilidades mediante softmax y se umbralizan para decidir la intención. La model card menciona un endurecimiento con hard negatives contrastivos, es decir, ejemplos negativos deliberadamente difíciles (fotografías propias del usuario, preguntas técnicas sobre cámaras, cumplidos, negaciones compuestas) para reducir falsos positivos hacia la clase `IMAGE_GENERATION`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card sí indica que se evaluó sobre un conjunto de validación balanceado de 828 muestras y que se realizó una evaluación por slices adversariales, lo que sugiere un diseño de datos orientado a cubrir casos límite. La innovación principal no está en la arquitectura, sino en el enfoque de enrutamiento determinista y en la optimización para latencia baja en CPU mediante exportación a ONNX.

## Capacidades

- Clasificación binaria de intención: `TEXT_CHAT` (clase 0) frente a `IMAGE_GENERATION` (clase 1).
- Distinción entre peticiones de generación de imagen y mensajes conversacionales estándar.
- Detección de negaciones y prohibiciones explícitas de generación («no pictures please», «photo mat bhejna»).
- Reconocimiento de peticiones afectivas o de compañía que implican una acción visual («send me a selfie»).
- Manejo de especificaciones de vestimenta y escena en la petición («in a red saree»).
- Soporte de code-switching inglés-hindi romanizado, incluyendo abreviaturas coloquiales y errores tipográficos.
- Inferencia de baja latencia en CPU mediante ONNX Runtime.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito; es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutamiento previo en asistentes multimodales: antes de invocar un modelo de difusión, el clasificador decide si la entrada del usuario debe ir al generador de imágenes o al motor conversacional, evitando llamadas innecesarias y costosas a GPU.
- Moderación de falsos positivos en chatbots con capacidad de imagen: cuando el usuario comparte una fotografía propia o comenta una foto, el modelo lo clasifica como `TEXT_CHAT` y evita que el sistema genere una imagen no solicitada.
- Atención al cliente con respuestas visuales: en un asistente que puede enviar imágenes de producto, el clasificador detecta peticiones del tipo «enséñame el modelo en rojo» y las deriva al pipeline de generación o recuperación de imágenes.
- Sistemas de acompañamiento conversacional en inglés e Hinglish: el modelo reconoce peticiones afectivas como «apni cute photo bhejo na» y las enruta correctamente, manteniendo la coherencia del diálogo en contextos informales.
- Filtrado de consultas técnicas de fotografía: en foros o asistentes de fotografía, clasifica preguntas sobre lentes, exposición o cámaras como `TEXT_CHAT`, evitando activaciones erróneas del generador.
- Despliegue en infraestructura CPU-only: gracias a su latencia de ~12 ms P50 en ONNX Runtime con 2 hilos, puede ejecutarse en un backend FastAPI o Flask sin GPU, actuando como primera capa de decisión de bajo coste.
- Preprocesado en pipelines de agentes: como paso determinista antes de un agente multimodal, reduce la ambigüedad de la intención y permite aplicar umbrales de tres vías (`IMAGE_GENERATION`, `AMBIGUOUS`, `TEXT_CHAT`) para solicitar aclaración al usuario.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre un holdout balanceado de 828 muestras:

| Métrica | Valor |
|---|---|
| Accuracy | 100,00 % |
| Macro F1 | 1,0000 |
| Precision ponderada | 1,0000 |
| Recall ponderado | 1,0000 |
| Pérdida de evaluación | 0,0033 |

Evaluación por slices adversariales:

| Slice | Clase esperada | Accuracy |
|---|---|---|
| Comandos directos de generación (EN) | `IMAGE_GENERATION` | 100,0 % (9/9) |
| Especificaciones de vestimenta y escena | `IMAGE_GENERATION` | 60,0 % (6/10) |
| Peticiones afectivas y de compañía | `IMAGE_GENERATION` | 100,0 % (6/6) |
| Hinglish y dialectos regionales | `IMAGE_GENERATION` | 100,0 % (8/8) |
| Abreviaturas coloquiales y erratas | `IMAGE_GENERATION` | 100,0 % (7/7) |
| Trampa: negaciones y prohibiciones | `TEXT_CHAT` | 86,7 % (13/15) |
| Trampa: usuario comparte medios propios | `TEXT_CHAT` | 87,5 % (7/8) |
| Trampa: preguntas técnicas de fotografía | `TEXT_CHAT` | 83,3 % (5/6) |
| Trampa: cumplidos sin generación | `TEXT_CHAT` | 90,0 % (9/10) |
| Conversación casual | `TEXT_CHAT` | 83,3 % (5/6) |

Latencia y throughput declarados (200 iteraciones, frase única):

| Runtime | Execution provider | P50 | P95 | P99 | Throughput |
|---|---|---|---|---|---|
| ONNX Runtime | CPU (2 hilos) | 12,16 ms | 13,86 ms | 26,96 ms | 79,3 req/s |
| PyTorch nativo | CPU | 30,02 ms | 38,40 ms | 44,22 ms | 33,9 req/s |
| PyTorch nativo | Tesla T4 GPU | 7,71 ms | 9,07 ms | 11,24 ms | 125,6 req/s |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es ligero (117,6 M parámetros); en fp32 ocupa aproximadamente 470 MB de pesos, y en fp16 alrededor de 235 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: Tesla T4 es suficiente para alcanzar ~7,7 ms P50; también funciona en RTX 4090, A100 o H100, aunque el cuello de botella no será el cómputo. Para CPU-only, basta con 2 hilos para lograr ~12 ms P50 con ONNX Runtime.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: ONNX Runtime (recomendado para CPU), PyTorch nativo, integración en FastAPI o Flask, y exportación a otros runtimes compatibles con ONNX. No se mencionan despliegues con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador BERT de este tamaño.
- Latencia y throughput: ~12,16 ms P50 y 79,3 req/s en ONNX Runtime CPU con 2 hilos; ~7,71 ms P50 y 125,6 req/s en Tesla T4 con PyTorch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Umranz/shruti-intent-classifier | 117,6 M | No disponible (truncado a 128 en ejemplo) | Clasificación binaria de intención EN/Hinglish | MIT | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 tokens | Embeddings multilingües | Apache 2.0 | Hugging Face |
| Modelos de enrutamiento tipo intent classifier genéricos (p. ej. variantes BERT base) | 110-340 M | 512 tokens típicamente | Clasificación de intención multi-clase | Variable | Hugging Face |

La comparativa directa con alternativas específicas de enrutamiento multimodal no está disponible en la información proporcionada. Frente a su modelo base, la diferencia clave es la cabeza de clasificación supervisada y el ajuste con hard negatives; frente a clasificadores BERT genéricos, la especialización en el par `TEXT_CHAT`/`IMAGE_GENERATION` y el soporte de Hinglish.

## Limitaciones y advertencias

- El accuracy del 100 % en el holdout de 828 muestras debe interpretarse con cautela: puede reflejar solapamiento con el conjunto de entrenamiento o un conjunto de evaluación poco diverso. Los slices adversariales muestran precisiones reales de entre 60 % y 90 % en casos difíciles.
- El slice de especificaciones de vestimenta y escena obtiene solo un 60 % de accuracy, lo que indica debilidad en peticiones con múltiples cláusulas visuales.
- Las trampas de negaciones (86,7 %), medios propios del usuario (87,5 %), preguntas técnicas (83,3 %) y cumplidos (90 %) siguen produciendo falsos positivos y falsos negativos en producción.
- El soporte lingüístico declarado se limita a inglés e hindi romanizado; no hay evidencia de cobertura de otras lenguas, incluido el castellano.
- No se detallan sesgos conocidos, pero al ser un modelo entrenado sobre datos conversacionales informales puede heredar sesgos de género, culturales o de registro presentes en el corpus.
- La licencia MIT permite uso comercial, pero el modelo base tiene licencia Apache 2.0; conviene verificar la compatibilidad y atribución en despliegues comerciales.
- Es un clasificador determinista: no genera texto, no razona y no debe usarse como sustituto de un LLM. Su umbral de decisión (0,75 / 0,45) es una recomendación del autor y debe calibrarse con datos propios.
- El repositorio ocupa 18,4 GB, lo que sugiere la presencia de artefactos adicionales (gráficas, posiblemente checkpoints); conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Hugging Face: https://huggingface.co/Umranz/shruti-intent-classifier
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
