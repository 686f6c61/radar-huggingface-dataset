# Turnitout/ai-vs-human-text-detector-desklib

## Resumen

El modelo `Turnitout/ai-vs-human-text-detector-desklib` es una exportación cuantizada a ONNX INT8 del detector de texto generado por IA `desklib/ai-text-detector-v1.01`, empaquetada específicamente para su ejecución en el navegador mediante la librería Transformers.js. Lo publica el usuario Turnitout como componente del Space `Turnitout/ai-vs-human-text-detector`, una demostración de detección de texto IA frente a texto humano que corre íntegramente en el cliente, sin necesidad de servidor.

El modelo resuelve una tarea de clasificación binaria de texto (text-classification): dada una porción de texto en inglés, estima la probabilidad de que haya sido generada por un modelo de lenguaje. La arquitectura subyacente es DeBERTa-v2, según los tags del repositorio, y el autor ha reformulado la salida como dos logits `[0, z]` de modo que la función softmax sobre esa pareja equivale matemáticamente a una sigmoide sobre `z`, lo que simplifica la integración con la API de clasificación de Transformers.js.

Es relevante por su enfoque de despliegue: al ser un artefacto ONNX cuantizado a INT8 y con un tamaño de repositorio de 0,6 GB, permite inferencia local en el navegador para tareas de verificación de contenido, moderación editorial o herramientas educativas, sin enviar el texto a un servicio externo. La ficha se basa únicamente en la información disponible en Hugging Face; los detalles de entrenamiento del modelo base no se han publicado en esta información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantizacion del export ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo base `desklib/ai-text-detector-v1.01` es un clasificador de texto construido sobre DeBERTa-v2, un transformer encoder con atención desacoplada (disentangled attention) que separa la codificación de contenido y de posición. La exportación de Turnitout conserva esa arquitectura y añade una capa de adaptación de la cabeza de clasificación: en lugar de una única salida escalar, expone dos logits `[0, z]`, de forma que la softmax de dos clases coincide con la sigmoide aplicada a `z`. Esto permite usar el pipeline estándar de `text-classification` de Transformers.js sin lógica adicional.

La cuantización a INT8 reduce el peso del artefacto para que pueda descargarse y ejecutarse en un navegador. No se dispone en la información proporcionada de datos sobre el corpus de entrenamiento del modelo base (número de tokens, composición, proporción de texto humano frente a texto IA, generadores utilizados), ni de si se aplicaron técnicas de ajuste fino adicionales, RLHF o DPO. Tampoco se detalla el proceso exacto de calibración de la cuantización ni la pérdida de precisión que introduce.

## Capacidades

- Clasificación binaria de texto: distingue entre texto generado por IA y texto escrito por humanos, con una puntuación de probabilidad.
- Detección de contenido generado por modelos de lenguaje en inglés.
- Inferencia en el navegador del cliente mediante Transformers.js y ONNX Runtime Web, sin backend.
- Integración directa con el pipeline `text-classification` de Transformers.js gracias a la formulación de dos logits.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma declarada.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Verificación de contenido en editores y plataformas: el modelo puede puntuar artículos, comentarios o reseñas enviadas por usuarios para señalar posibles textos generados por IA antes de la revisión humana, ejecutándose en el navegador del moderador.
- Herramientas educativas: una aplicación web puede analizar redacciones de estudiantes y ofrecer una señal de alerta sobre posible uso de generadores de texto, manteniendo el contenido en el dispositivo del docente.
- Demostraciones y prototipos sin servidor: al ser un artefacto ONNX para Transformers.js, permite publicar un Space o una página estática que clasifique texto sin coste de infraestructura de inferencia.
- Moderación de foros y comunidades: integración en formularios de publicación para marcar contenido sospechoso de forma inmediata y local, reduciendo la carga de filtros del lado servidor.
- Investigación sobre detección de IA: sirve como línea base reproducible y ligera para comparar con detectores más grandes en experimentos de evaluación de texto generado.
- Procesamiento por lotes en el cliente: aplicaciones de escritorio o extensiones de navegador que analicen documentos de texto localmente sin enviar datos a terceros, útil por motivos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo ONNX INT8 de 0,6 GB de repositorio, la inferencia cabe holgadamente en memoria de sistema; en GPU el consumo es mínimo (del orden de cientos de MB), aunque no se especifica la cifra exacta.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU y en WebGPU/WebGL a través de ONNX Runtime Web.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles, dado el tamaño del artefacto.
- Opciones de despliegue: Transformers.js en navegador (principal), ONNX Runtime (web, Node.js o nativo), y potencialmente otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware del cliente y del backend (WASM frente a WebGPU).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Turnitout/ai-vs-human-text-detector-desklib | DeBERTa-v2 (ONNX INT8) | no disponible | no disponible | MIT | ONNX | Detección IA/humano en navegador |
| desklib/ai-text-detector-v1.01 | DeBERTa-v2 | no disponible | no disponible | no disponible | safetensors (probable) | Detección IA/humano, modelo base |
| Detectores comerciales tipo GPTZero | no disponible | no disponible | no disponible | propietaria | API | Detección IA/humano como servicio |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la diferencia principal frente al modelo base es la cuantización INT8 y el empaquetado ONNX para Transformers.js.

## Limitaciones y advertencias

- Solo admite inglés; el rendimiento en otros idiomas no está garantizado.
- Los detectores de texto IA presentan tasas de falsos positivos y falsos negativos relevantes, especialmente con texto editado, parafraseado o generado por modelos recientes no vistos en el entrenamiento.
- Riesgo de sesgo: el modelo base puede penalizar estilos de escritura formales, repetitivos o no nativos, clasificándolos erróneamente como generados por IA.
- La cuantización INT8 puede degradar ligeramente la precisión respecto al modelo base original; no se documenta la magnitud de esa pérdida.
- No debe usarse como única evidencia en decisiones académicas, disciplinarias o legales; se recomienda combinarlo con revisión humana.
- Licencia MIT, lo que permite uso comercial, pero se desconoce la licencia y las condiciones del modelo base `desklib/ai-text-detector-v1.01`, por lo que conviene verificar su procedencia antes de un despliegue en producción.
- El repositorio no registra descargas ni likes y fue creado en una fecha futura respecto a la información habitual de Hugging Face, lo que sugiere escasa validación comunitaria.
- No se documentan límites de longitud de entrada ni el truncamiento aplicado a textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Turnitout/ai-vs-human-text-detector-desklib
- Modelo base: https://huggingface.co/desklib/ai-text-detector-v1.01
- Space de demostración: https://huggingface.co/spaces/Turnitout/ai-vs-human-text-detector
- Transformers.js: https://github.com/huggingface/transformers.js
