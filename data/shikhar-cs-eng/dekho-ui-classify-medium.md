# shikhar-cs-eng/dekho-ui-classify-medium

## Resumen

Dekho UI Classify Medium es un clasificador de imágenes especializado en el reconocimiento de iconos de interfaz de usuario (UI) en entornos de escritorio. Lo desarrolla Shikhar Srivastava y parte de un fine-tuning del backbone MobileNetV4 Conv Medium de la librería timm, concretamente del checkpoint preentrenado en ImageNet-1k (`mobilenetv4_conv_medium.e500_r256_in1k`). Su propósito es proporcionar a los agentes de escritorio una capa de comprensión visual local: dado un recorte de un icono de pantalla, el modelo devuelve una lista ordenada de etiquetas en inglés que describen forma y función del elemento.

El modelo resuelve un problema concreto dentro de la automatización de escritorio: los árboles de accesibilidad nativos (Windows UI Automation, macOS Accessibility) a menudo carecen de etiquetas fiables para iconos, y los modelos multimodales grandes resultan demasiado costosos para ejecutarse en local en cada fotograma. Dekho UI Classify Medium ofrece inferencia en CPU o GPU con un coste reducido, procesando recortes RGB de 96 × 96 píxeles y devolviendo puntuaciones sigmoideas independientes sobre un vocabulario fijo de 14.502 etiquetas.

Se trata de un modelo de clasificación multi-etiqueta (no generativo) con licencia Apache 2.0, pesos de 108,4 MB en safetensors y una exportación ONNX FP32 de 107,9 MB. Su relevancia actual radica en que permite construir mapas de pantalla locales combinando detección de elementos, OCR y etiquetado de iconos sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4 Conv Medium (timm), cabeza multi-etiqueta con sigmoide independiente |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 96 × 96 px) |
| Tipos de cuantización | FP32 (safetensors y ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | en (etiquetas en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (opset 17, FP32) |

## Arquitectura y entrenamiento

El modelo es una red convolucional MobileNetV4 Conv Medium, una arquitectura eficiente diseñada para inferencia en dispositivos con recursos limitados. Sobre el backbone preentrenado en ImageNet-1k se añade una cabeza de clasificación multi-etiqueta con 14.502 salidas y activación sigmoidea independiente por clase, lo que permite que un mismo icono reciba varias etiquetas simultáneas (por ejemplo, forma y función). La entrada es un recorte RGB de 96 × 96 píxeles, normalizado con estadísticas de ImageNet y con relleno del espacio sobrante mediante el color mediano de las esquinas para preservar la relación de aspecto.

El entrenamiento se extendió durante 150 épocas y 171.100 pasos de optimizador, con un lote de 128. En las últimas 50 épocas se generaron aproximadamente 7,15 millones de renders (unas 143.000 por época, incluyendo repeticiones), procedentes de librerías de iconos, ilustraciones de aplicaciones, emojis y símbolos de calculadora seleccionados. Cada fuente se renderizó una vez por época a 16, 24, 48 o 96 píxeles con fondos variables. Se usó AdamW con tasa de aprendizaje inicial de 0,0003 y decaimiento coseno, y una pérdida de entropía cruzada binaria ponderada que combina positivos etiquetados, negativos explícitos y negativos muestreados débiles. El checkpoint publicado corresponde a la época 150 (versión v1.0.0).

## Capacidades

- Clasificación multi-etiqueta de recortes de iconos de UI: devuelve hasta k etiquetas ordenadas con puntuaciones sigmoideas no calibradas.
- Reconocimiento de iconos de escritorio en inglés sobre un vocabulario fijo de 14.502 clases incluidas en `labels.json`.
- Inferencia local en CPU o GPU con un coste computacional bajo (recortes de 96 × 96 px).
- Integración con pipelines de detección de elementos y OCR para construir mapas de pantalla textuales.
- Exportación ONNX Runtime con entrada `pixels` float32 `[1, 3, 96, 96]` y salida `logits` por etiqueta.
- Uso como respaldo de accesibilidad cuando las APIs nativas de accesibilidad no proporcionan etiquetas.
- Búsqueda y ranking de iconos conocidos para un recorte dado.
- No soporta tool calling, agentes multi-paso, generación de texto, visión general, audio ni modo de razonamiento: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Agentes de escritorio con mapa de pantalla local: el modelo etiqueta cada recorte de icono detectado y, junto con OCR y detección de elementos, permite al agente construir una representación textual de la pantalla sin enviar datos a la nube.
- Respaldo de accesibilidad: cuando Windows UI Automation o macOS Accessibility devuelven etiquetas incompletas o vacías para botones e iconos, el clasificador aporta etiquetas visuales que pueden leerse en voz alta o exponerse a tecnologías de asistencia.
- Automatización de pruebas de interfaz: en pipelines de CI/CD de aplicaciones de escritorio, el modelo puede verificar que los iconos esperados aparecen en pantalla y con la etiqueta correcta tras cada compilación.
- Indexación y búsqueda de iconos: dado un recorte, el modelo ordena las clases conocidas y permite localizar el icono en una biblioteca o catálogo interno.
- Enriquecimiento de capturas y documentación: al procesar capturas de pantalla de aplicaciones, el clasificador añade etiquetas semánticas a cada icono para generar documentación o bases de conocimiento navegables.
- Automatización de flujos RPA: en robots de proceso que interactúan con aplicaciones de escritorio, el modelo identifica botones de reproducción, ajustes o navegación cuando los selectores textuales no están disponibles.
- Preprocesado para modelos mayores: usar el clasificador como filtro rápido en CPU para decidir qué recortes merecen un modelo más costoso (por ejemplo, un CLIP de UI) en una segunda pasada.

## Benchmarks y rendimiento

Evaluación sobre el benchmark compartido de iconos de UI: 1.386 de 1.881 iconos de test puntuados frente a 6.098 conceptos, con un denominador que incluye iconos cuyos conceptos aceptados el clasificador no puede rankear.

| Modelo | Recall@1 | Recall@2 | Recall@5 |
|---|---|---|---|
| Backbone MobileNet-V4 Medium congelado | 23,38% | 31,96% | 42,21% |
| Dekho UI Classify Medium | 56,68% | 71,85% | 85,18% |

Comparativa de despliegue entre variantes Dekho (datos parciales en la información disponible):

| Modelo | Recall@1 | Recall@2 | Recall@5 | Bundle de tensores | CPU media | NVIDIA L40S media |
|---|---|---|---|---|---|---|
| Dekho UI Classify Small | 51,41% | 68,09% | 75,59% | 84,4 MB | 6,34 ms | 2,93 ms |
| Dekho UI Classify Medium | 56,68% | 71,85% | 85,18% | 108,4 MB | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo pesa 108,4 MB en safetensors y 107,9 MB en ONNX FP32, por lo que cabe holgadamente en cualquier GPU consumer con unos pocos cientos de MB libres.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor reporta latencias medias de 2,93 ms en NVIDIA L40S para la variante Small, y Medium es de tamaño comparable.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~0,5 GB de VRAM libre (GTX 1050, RTX 3050, RTX 4090, etc.).
- Ejecución en CPU: viable; la variante Small reporta 6,34 ms de media en CPU, y Medium es del mismo orden.
- Opciones de despliegue: PyTorch con timm 1.0.31, ONNX Runtime (exportación opset 17), y el helper `DekhoUIClassifier` incluido en el bundle versionado v1.0.0.
- Latencia y throughput: latencia media de 2,93 ms en L40S para Small; no se publican cifras específicas de Medium ni de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Recall@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dekho UI Classify Medium | Clasificador CNN multi-etiqueta | no disponible | 96 × 96 px | 56,68% | Apache 2.0 | Hugging Face |
| Dekho UI Classify Small | Clasificador CNN multi-etiqueta | no disponible | 96 × 96 px | 51,41% | Apache 2.0 | Hugging Face |
| Dekho UI CLIP | Modelo CLIP de UI | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Backbone MobileNet-V4 Medium congelado | Backbone CNN | no disponible | 96 × 96 px | 23,38% | Apache 2.0 (timm) | Hugging Face |

El autor recomienda Dekho UI CLIP para iconos nunca vistos, Dekho UI Classify para etiquetado rápido (Small por velocidad, Medium por precisión) y la combinación de ambos: Small primero y CLIP para verificar resultados inciertos.

## Limitaciones y advertencias

- Vocabulario fijo de 14.502 etiquetas en inglés: no reconoce conceptos fuera de `labels.json` y no genera descripciones libres.
- Rendimiento limitado en iconos no vistos: el propio autor indica que Dekho UI CLIP identifica mejor iconos desconocidos; Medium está pensado para etiquetado rápido sobre clases conocidas.
- Puntuaciones sigmoideas no calibradas: no deben interpretarse como probabilidades directamente; requieren umbrales ajustados por caso de uso.
- Sesgo de dominio: entrenado con librerías de iconos, ilustraciones de apps, emojis y símbolos de calculadora; puede degradarse en interfaces muy específicas, iconos dibujados a mano o capturas de baja resolución.
- Solo inglés: las etiquetas y el vocabulario están en inglés, lo que limita su uso directo en interfaces localizadas a otros idiomas.
- No es un modelo generativo ni multimodal: no responde preguntas, no ejecuta herramientas y no procesa texto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de las fuentes de datos de entrenamiento (librerías de iconos y artwork de aplicaciones) si se redistribuye el modelo.
- Riesgo de falsos positivos en recortes ambiguos: al ser multi-etiqueta con sigmoide independiente, varias clases pueden activarse con puntuaciones medias; se recomienda combinar con detección y OCR para desambiguar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shikhar-cs-eng/dekho-ui-classify-medium
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/itisshikhar/
- Modelo base en timm: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Paper de referencia citado (arXiv:2404.10518): https://arxiv.org/abs/2404.10518
- Exportación ONNX: https://huggingface.co/shikhar-cs-eng/dekho-ui-classify-medium/blob/main/onnx/dekho-ui-classify-medium.onnx
- Lista de etiquetas: https://huggingface.co/shikhar-cs-eng/dekho-ui-classify-medium/blob/main/labels.json
- Configuración de preprocesado: https://huggingface.co/shikhar-cs-eng/dekho-ui-classify-medium/blob/main/preprocessing.json
