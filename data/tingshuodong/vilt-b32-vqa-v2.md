# TingshuoDong/vilt-b32-vqa-v2

## Resumen

ViLT B32 VQA v2 es un modelo de respuesta visual a preguntas (VQA) en inglés desarrollado por TingshuoDong dentro del proyecto Multimodal VQA y VQA Studio. Se basa en el backbone ViLT-B/32 y añade un clasificador de vocabulario fijo con las 3000 respuestas más frecuentes del conjunto VQA v2, de modo que la tarea se resuelve como clasificación cerrada sobre un conjunto normalizado de respuestas.

El modelo está pensado como alternativa local y de investigación frente a propuestas más grandes como BEiT-3 (74,22 en el protocolo oficial). Sobre las 214.354 preguntas de validación pública de VQA v2 obtiene una puntuación oficial de 68,42, con una precisión "hard" interna de 0,6126 y una puntuación VQA interna de 0,7101 sobre 209.608 muestras cubiertas por el vocabulario.

Su relevancia es limitada pero clara: ocupa 0,5 GB, se ejecuta como un clasificador multimodal ligero y su código de proyecto es MIT, aunque los términos del backbone ViLT y de la licencia Apache se documentan por separado. El autor recomienda BEiT-3 como modelo principal y restringe este checkpoint a investigación y demostración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViLT-B/32 (transformer multimodal sin región de objetos, clasificador lineal Top-3000 sobre respuestas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada imagen + pregunta; ventana de texto del backbone no documentada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other (código del proyecto MIT; términos del backbone ViLT y aviso Apache-2.0 documentados por separado) |
| Formato de pesos | checkpoint PyTorch (`best.pt`) con assets de backbone y processor de ViLT |

## Arquitectura y entrenamiento

El modelo parte de ViLT-B/32, un transformer multimodal que proyecta los patches de imagen como tokens de entrada junto con los tokens de texto, evitando el uso de un detector de regiones como en enfoques anteriores. Sobre el backbone se aplica una cabeza clasificadora de vocabulario fijo restringida a las 3000 respuestas más frecuentes de VQA v2, lo que convierte la generación abierta en clasificación sobre un conjunto normalizado de etiquetas.

El checkpoint publicado corresponde a la época 5, seleccionada como mejor peso; el entrenamiento se detuvo en la época 7. El export de inferencia deriva de la versión v0.3.0 del repositorio `multimodal-vqa` y no incluye el estado completo de optimizador o reanudación. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; el autor lo encuadra explícitamente como un resultado de validación local bajo protocolo oficial, no como envío al conjunto de test oculto.

## Capacidades

- Respuesta visual a preguntas en inglés sobre una imagen, devolviendo una respuesta perteneciente a un vocabulario normalizado de 3000 etiquetas.
- Clasificación multimodal imagen-texto mediante el pipeline `visual-question-answering`.
- Inferencia local con pesos ligeros (0,5 GB de repositorio) y código de proyecto propio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés.
- Capacidades especiales: modo "thinking", visión como generador, audio o texto libre: no disponibles; solo VQA de vocabulario cerrado.

## Casos de uso

- Evaluación comparativa de modelos VQA: usar el checkpoint como baseline reproducible en laboratorio, comparando los 68,42 puntos sobre validación pública de VQA v2 frente a modelos mayores como BEiT-3 (74,22).
- Demostraciones de investigación en visión y lenguaje: alimentar una interfaz web o notebook del proyecto VQA Studio para mostrar el flujo pregunta-imagen-respuesta sin dependencias de modelos de gran tamaño.
- Prototipado de clasificación de atributos de imagen: aprovechar el vocabulario cerrado de 3000 respuestas para rutinas de etiquetado rápido (color, material, número, actividad) en conjuntos de datos propios en inglés.
- Generación de conjuntos de datos sintéticos anotados: usar las respuestas del modelo como etiquetas preliminares sobre imágenes nuevas en inglés, con revisión humana posterior, dado su bajo coste de ejecución.
- Filtrado de imágenes por criterios descriptivos: combinar una pregunta plantilla con la predicción cerrada para descartar o etiquetar imágenes en pipelines de curación de datos.
- Pruebas de regresión en CI del propio proyecto: el repositorio incluye flujos de integración continua; el modelo sirve para validar que los cambios en código de inferencia no alteran las predicciones sobre muestras fijas.
- Análisis de errores y cobertura de vocabulario: comparar las 214.354 preguntas de validación con las 209.608 muestras cubiertas por el vocabulario para medir la pérdida atribuible a respuestas fuera de la lista.

## Benchmarks y rendimiento

| Evaluación | Valor |
|---|---|
| Puntuación oficial VQA v2 en validación pública | 68,42 |
| Preguntas totales de validación | 214.354 |
| Precisión "hard" (interna) | 0,6126 |
| Puntuación VQA interna | 0,7101 |
| Muestras internas cubiertas por el vocabulario | 209.608 |
| Referencia BEiT-3 (recomendada por el autor) | 74,22 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales; los únicos datos son los de VQA v2 indicados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con un repositorio de 0,5 GB, el checkpoint cabe holgadamente en GPUs de consumo; una estimación conservadora sitúa la inferencia en fp32 en torno a 1-2 GB de VRAM, sin datos confirmados por el autor.
- GPUs recomendadas: no especificadas; cualquier GPU NVIDIA con al menos 4 GB debería ser suficiente. Se espera que funcione en RTX 3060, RTX 4060, RTX 4090 o superiores, además de A100 y H100 para despliegue por lotes.
- GPU de consumo: sí, cabe en cualquier GPU de consumo moderna, y probablemente también en CPU para inferencia de demostración, aunque no hay cifras publicadas.
- Opciones de despliegue: inferencia con el código del repositorio `multimodal-vqa` (versión v0.3.0) cargando `best.pt` junto con los assets de backbone y processor de ViLT; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VQA v2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViLT B32 VQA v2 (este) | no disponible | no disponible | 68,42 | other (código MIT, upstream Apache-2.0/ViLT) | Hugging Face, 0,5 GB |
| BEiT-3 (recomendado por el autor) | no disponible | no disponible | 74,22 | no disponible en la información | referenciado por el autor |
| Otros modelos VQA | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa disponible es la del propio autor: BEiT-3 supera a este checkpoint con 74,22 frente a 68,42 en el protocolo oficial de validación pública.

## Limitaciones y advertencias

- Sesgos y alucinaciones: al ser un clasificador de vocabulario cerrado, no inventa respuestas fuera de las 3000 etiquetas, pero puede seleccionar respuestas incorrectas o sesgadas del vocabulario; el autor lo restringe a investigación y demostración y lo desaconseja para decisiones críticas de seguridad.
- Idioma: solo inglés; las preguntas en castellano u otros idiomas no están soportadas.
- Cobertura de respuestas: las respuestas fuera de las 3000 etiquetas no pueden generarse, lo que penaliza especialmente las preguntas "hard" (precisión interna de 0,6126).
- Licencia: la etiqueta es "other"; el código es MIT, pero el backbone ViLT, el processor y la licencia Apache-2.0 tienen términos independientes que deben cumplirse. No se documenta permisividad comercial explícita para el conjunto completo.
- Origen de los resultados: 68,42 procede de validación local bajo protocolo oficial, no de un envío al test oculto de VQA v2; no es directamente comparable con resultados publicados en competición.
- Checkpoint no reanudable: el export de inferencia no incluye estado de optimizador ni reanudación, por lo que no sirve para continuar entrenamiento sin el checkpoint completo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de validación independiente ni soporte activo documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TingshuoDong/vilt-b32-vqa-v2
- Repositorio del proyecto: https://github.com/dongtingshuo/multimodal-vqa
- Model card detallada: https://github.com/dongtingshuo/multimodal-vqa/blob/main/MODEL_CARD.md
- Release v0.3.0: https://github.com/dongtingshuo/multimodal-vqa/releases/tag/v0.3.0
- Flujo de integración continua: https://github.com/dongtingshuo/multimodal-vqa/actions/workflows/ci.yml
- Flujo de validación de documentación: https://github.com/dongtingshuo/multimodal-vqa/actions/workflows/docs.yml
- Paper de ViLT: no disponible en la información proporcionada
- Demos: no disponibles
