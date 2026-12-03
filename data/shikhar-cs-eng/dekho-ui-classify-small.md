# shikhar-cs-eng/dekho-ui-classify-small

## Resumen

Dekho UI Classify Small es un clasificador de imágenes especializado en el reconocimiento de iconos de interfaz de usuario en entornos de escritorio. Lo desarrolla Shikhar Srivastava como parte del proyecto Dekho UI, y se obtiene mediante fine-tuning del backbone MobileNetV4 Conv Small (variante `mobilenetv4_conv_small.e2400_r224_in1k` de la librería `timm`). Su función es asignar etiquetas de texto a recortes de iconos extraídos de la pantalla, de modo que un agente de escritorio pueda construir un mapa textual de la interfaz.

El modelo resuelve un problema concreto en el ámbito de la automatización de escritorio y la accesibilidad: los árboles de accesibilidad nativos (UI Automation en Windows, Accessibility en macOS) a menudo devuelven etiquetas incompletas o ausentes para botones e iconos. Dekho proporciona una capa de visión que cubre ese hueco con un vocabulario fijo de 14.502 etiquetas y una cabeza multi-etiqueta con puntuaciones sigmoideas independientes, lo que permite que un mismo icono reciba varias descripciones (forma y función).

Es relevante por su tamaño reducido y su orientación a inferencia local: los pesos de inferencia ocupan 84,4 MB, acepta recortes RGB de 96 × 96 píxeles y funciona tanto en CPU como en GPU, lo que lo hace viable dentro de un pipeline de agente que corre en la propia máquina del usuario sin depender de servicios en la nube. La versión v1.0.0 corresponde al checkpoint de la época 150 del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4 Conv Small (backbone `timm/mobilenetv4_conv_small.e2400_r224_in1k`) con cabeza multi-etiqueta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 96 × 96 px RGB) |
| Tipos de cuantizacion | no disponible (se publica un export ONNX FP32; no se documentan otras cuantizaciones) |
| Idiomas soportados | inglés (etiquetas en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (84,4 MB) y ONNX FP32 opset 17 (84,3 MB) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional MobileNetV4 en su variante Conv Small, reutilizada como extractor de características y rematada con una cabeza de clasificación multi-etiqueta. A diferencia de una clasificación softmax tradicional, la salida son logits independientes por etiqueta a los que se aplica una sigmoid, de forma que varias clases pueden activarse simultáneamente sobre el mismo recorte. El vocabulario es fijo y ordenado, y se distribuye en `labels.json` con 14.502 etiquetas.

El entrenamiento se extendió durante 150 épocas y 171.100 pasos del optimizador. En las últimas 50 épocas se generaron aproximadamente 7,15 millones de renders (unas 143.000 por época, con repeticiones), procedentes de bibliotecas de iconos, ilustraciones de aplicaciones, emoji y símbolos de calculadora seleccionados. Cada fuente se renderiza una vez por época a 16, 24, 48 o 96 píxeles, con fondos que van rotando, y la entrada al modelo se normaliza a 96 × 96 píxeles con lotes de 128. La fase final emplea AdamW con tasa de aprendizaje inicial de 0,0003 y decaimiento coseno, y una función de pérdida de entropía cruzada binaria ponderada que combina positivos etiquetados, negativos explícitos y negativos muestreados débiles.

## Capacidades

- Clasificación multi-etiqueta de recortes de iconos de interfaz con 14.502 conceptos posibles.
- Puntuaciones sigmoideas independientes por etiqueta, sin calibrar, que permiten ranking top-k (el ejemplo de la model card usa top-5).
- Reconocimiento de iconos de controles de reproducción, arte de aplicaciones, emoji y símbolos, según las fuentes de entrenamiento.
- Preprocesado integrado en el helper: ajuste a 96 × 96 con Lanczos, preservación de relación de aspecto, relleno con el color mediano de las esquinas y normalización ImageNet.
- Inferencia local en CPU o GPU.
- Export ONNX de un solo archivo para despliegue con ONNX Runtime.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo: es un componente de percepción dentro de un pipeline mayor.
- No dispone de capacidades de generación de texto, código, matemáticas, visión general, audio ni modo de razonamiento.

## Casos de uso

- Agentes de escritorio: combinado con un detector de elementos de UI y un motor de OCR, el clasificador aporta las etiquetas de los iconos para construir un mapa textual de la pantalla que el agente pueda interpretar y sobre el que pueda actuar.
- Respaldo de accesibilidad: cuando las API de accesibilidad del sistema (UI Automation en Windows, Accessibility en macOS) devuelven etiquetas incompletas, el modelo ofrece una descripción visual alternativa del control a partir del recorte del icono.
- Búsqueda de iconos: dado un recorte desconocido, el modelo ordena las clases conocidas por puntuación y permite localizar el concepto más probable entre el vocabulario fijo.
- Automatización de pruebas de interfaz: un pipeline de QA puede clasificar los iconos de una aplicación en cada build y detectar cambios inesperados en los controles comparando las etiquetas predichas entre versiones.
- Indexación de capturas de pantalla: en un archivo de imágenes de escritorio, el clasificador permite etiquetar los iconos presentes y hacer recuperable el contenido visual por tipo de control.
- Enriquecimiento de datasets de UI: sirve para preetiquetar recortes de iconos a gran escala antes de una revisión humana, reduciendo el coste de anotación gracias a su bajo requisito de cómputo.
- Filtrado previo en pipelines mixtos: ejecutar primero este modelo pequeño y derivar a un modelo mayor (Dekho UI Classify Medium o Dekho UI CLIP) solo los recortes con puntuaciones inciertas, según recomienda el propio autor.

## Benchmarks y rendimiento

Evaluación sobre un benchmark compartido que puntuó 1.386 de 1.881 iconos de test contra 6.098 conceptos; cada clasificador puede ordenar 6.000 conceptos.

| Modelo | Recall@1 | Recall@2 | Recall@5 |
|---|---|---|---|
| MobileNet-V4 Small con backbone congelado | 23,16% | 34,63% | 46,90% |
| Dekho UI Classify Small | 51,41% | 68,09% | 75,59% |

El autor indica además que Dekho UI CLIP obtuvo mejores resultados que ambos clasificadores en el mismo test para iconos nunca vistos, y que Dekho UI Classify Medium es más preciso que Small. La comparativa de latencia se realizó sobre una carga de 79 recortes, pero los valores numéricos de latencia en CPU y en NVIDIA L40S no están disponibles en la información proporcionada.

## Requisitos de hardware

- Pesos de inferencia: 84,4 MB en safetensors; export ONNX FP32 de 84,3 MB.
- VRAM estimada: no disponible de forma explícita; por el tamaño del modelo y la entrada de 96 × 96, la huella es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta latencias medidas en NVIDIA L40S; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 4090 o inferiores) es suficiente.
- CPU: el modelo está diseñado para ejecutarse en CPU, y el helper de inferencia admite `device="cpu"`.
- Opciones de despliegue: PyTorch con `timm==1.0.31`, torchvision, Pillow, NumPy y safetensors; ONNX Runtime con el export opset 17.
- Latencia y throughput: no disponibles en la información proporcionada (solo se menciona que la comparativa se hizo sobre 79 recortes).

## Comparativa con modelos similares

| Modelo | Tipo | Recall@1 | Recall@5 | Licencia | Notas |
|---|---|---|---|---|---|
| Dekho UI Classify Small | Clasificador multi-etiqueta (MobileNetV4) | 51,41% | 75,59% | Apache 2.0 | Rápido, vocabulario fijo de 14.502 etiquetas |
| Dekho UI Classify Medium | Clasificador multi-etiqueta | no disponible | no disponible | no disponible | Más preciso que Small según el autor |
| Dekho UI CLIP | Modelo basado en CLIP | no disponible | no disponible | no disponible | Mejor en iconos nunca vistos; más lento según la comparativa del autor |
| MobileNet-V4 Small con backbone congelado | Baseline | 23,16% | 46,90% | no disponible | Referencia sin fine-tuning |

## Limitaciones y advertencias

- El vocabulario es fijo: solo puede asignar las 14.502 etiquetas de `labels.json`; los iconos fuera de ese conjunto no recibirán una descripción correcta.
- Rendimiento limitado: recall@1 del 51,41% implica que aproximadamente la mitad de los iconos no se aciertan en primera posición, por lo que conviene usar top-k y validación posterior.
- Las puntuaciones sigmoideas no están calibradas, según advierte el propio autor; no deben interpretarse como probabilidades fiables sin calibración.
- Sesgos: no se documentan sesgos específicos, pero el modelo se entrenó con bibliotecas de iconos, arte de aplicaciones, emoji y símbolos de calculadora, lo que puede infrarepresentar estilos visuales minoritarios o interfaces no occidentales.
- Idioma: las etiquetas están únicamente en inglés.
- Riesgo de alucinación: al ser un clasificador de vocabulario cerrado, no genera texto libre, pero puede asignar etiquetas plausibles pero incorrectas a iconos ambiguos o de bajo contraste.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Para producción: el autor recomienda combinarlo con CLIP para verificar resultados inciertos y usar Medium cuando se requiera mayor precisión; no debe usarse como única fuente de verdad en un agente autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shikhar-cs-eng/dekho-ui-classify-small
- Modelo base: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
- Paper de referencia citado en los tags: https://arxiv.org/abs/2404.10518
- Perfil del autor: https://www.linkedin.com/in/itisshikhar/
- Export ONNX (dentro del repo): `onnx/dekho-ui-classify-small.onnx`
- Lista de etiquetas (dentro del repo): `labels.json`
- Configuración de preprocesado (dentro del repo): `preprocessing.json`
