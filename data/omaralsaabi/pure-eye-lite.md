# OmarAlsaabi/pure-eye-lite

## Resumen

pure_eye Lite es un pipeline de visión por computador en formato ONNX desarrollado por OmarAlsaabi que combina detección de personas y clasificación de presentación de género percibida ("man" o "woman") en imágenes y vídeo. Está diseñado como la variante más pequeña y rápida de la familia pure_eye, orientada a dispositivos con pocos recursos y ejecución en navegador mediante ONNX Runtime Web con WebGPU.

El sistema se compone de dos modelos encadenados: un detector D-FINE-N (16 MB, entrada de 640 px) y un clasificador TinyCLIP ViT-8M/16 con una cabeza nueva afinada sobre 284.161 recortes de personas de Open Images V7. El conjunto suma 12,0 M de parámetros y el repositorio ocupa 0,1 GB, con variantes de cuantización FP32, FP16 e INT8 del clasificador.

Su relevancia radica en ofrecer una alternativa ligera y de código abierto (Apache-2.0) para filtrado de contenido y preferencias de visualización en el propio dispositivo, con un aviso explícito del autor sobre los riesgos legales del Reglamento de IA de la UE en categorización biométrica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector D-FINE-N + clasificador TinyCLIP ViT-8M/16 con cabeza personalizada |
| Parámetros totales | 12,0 M (conjunto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | FP32, FP16 (WebGPU), INT8 (CPU) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ONNX Runtime) y PyTorch (`best.pt` del clasificador) |

## Arquitectura y entrenamiento

El pipeline encadena dos modelos. El detector es D-FINE-N con pesos originales de los autores de D-FINE entrenados sobre COCO, convertidos a ONNX y sin reentrenar; recibe imágenes RGB float32 normalizadas en 0–1 y redimensionadas a 640×640 (o 416×416 en la variante rápida), y devuelve `labels` (0 = persona), `boxes` y `scores`. El clasificador es TinyCLIP ViT-8M/16 con una cabeza nueva y los últimos 6 bloques afinados sobre 284.161 recortes de personas de Open Images V7 con etiquetas humanas; recibe recortes de la caja de persona con un 10 % de relleno, aplicados en letterbox sobre gris (114) a 224×224 y normalizados con estadísticas de ImageNet, y devuelve P(woman). La puntuación final de cada etiqueta es el producto de la puntuación de persona por la probabilidad de la etiqueta, con umbrales sugeridos en `config.json`.

No se documenta el uso de RLHF, DPO ni datos adicionales de entrenamiento más allá de los indicados. El repositorio incluye un script `predict.py` y variantes del clasificador en FP32, FP16 e INT8; la cuantización INT8 desplazó P(woman) hasta 0,24 respecto a FP32 en una comprobación pequeña.

## Capacidades

- Detección de personas en imágenes y vídeo con cajas delimitadoras y puntuaciones de confianza.
- Clasificación binaria de presentación de género percibida ("man" / "woman") por persona detectada.
- Procesamiento de vídeo con seguimiento y suavizado temporal (implementado en el repositorio de GitHub, no en el modelo).
- Ejecución en navegador mediante ONNX Runtime Web y WebGPU, y en CPU con la variante INT8.
- Entrada de imagen configurable a 640 px (precisión) o 416 px (velocidad, con más fallos en personas pequeñas).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Filtrado de contenido en el propio dispositivo: el pipeline detecta personas y asigna etiquetas de presentación percibida en tiempo real, lo que permite aplicar preferencias de visualización localmente sin enviar imágenes a servidores externos.
- Preferencias de visualización en navegador: con ONNX Runtime Web y WebGPU, la inferencia se ejecuta en el cliente a 10,1–21,4 FPS según el número de personas en el encuadre (Apple M4, FP32), adecuado para interfaces web interactivas.
- Análisis de vídeo en dispositivos de gama baja: la variante de 416 px y el clasificador INT8 (9 MB) reducen el coste computacional para equipos con recursos limitados, a costa de menor precisión en personas pequeñas o lejanas.
- Procesado por lotes de imágenes fijas: con AP50 de 70,5 / 69,6 en 2.610 imágenes de Open Images V7, es utilizable para etiquetado automático de conjuntos de imágenes personales.
- Integración en aplicaciones de escritorio o móviles: los archivos ONNX (16 MB detector + 9–33 MB clasificador) caben en el paquete de una aplicación y no requieren GPU dedicada para la variante INT8.
- Investigación y evaluación de sesgos: al ser código abierto con pesos y umbrales documentados, permite reproducir y auditar el comportamiento del clasificador en distintos subgrupos, aunque el autor advierte que la precisión por tono de piel, edad o cultura no se ha medido.

## Benchmarks y rendimiento

| Métrica | Man / woman |
|---|---|
| Vídeo AP50, solo fotogramas pasados (en vivo) | 58,1 / 55,2 |
| Vídeo AP50, vídeo completo | 59,8 / 56,4 |
| Imágenes fijas AP50 | 70,5 / 69,6 |

Los resultados de vídeo se obtuvieron sobre 18 vídeos de prueba de PersonPath22 con seguimiento y suavizado del repositorio de GitHub; las etiquetas de género de esos vídeos fueron generadas por modelos de IA (Qwen3-VL-2B y MiVOLO v2, con desacuerdos revisados por Claude) y no verificadas por una persona. Los resultados de imágenes fijas corresponden a 2.610 imágenes de prueba de Open Images V7.

Rendimiento: 21,4 / 15,0 / 10,1 FPS con 1 / 5 / 10 personas en el encuadre (Apple M4, ONNX Runtime Web, WebGPU, FP32, solo modelos, clasificando a cada persona en cada fotograma). La precisión de la variante de 416 px no se midió.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los modelos suman 12,0 M de parámetros (16 MB detector FP32 + 9–33 MB clasificador según cuantización), por lo que caben holgadamente en memoria de cualquier GPU consumer.
- GPU recomendadas: no se especifican; el autor reporta pruebas en Apple M4 con WebGPU. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede ejecutarlo, aunque no hay datos publicados para esas tarjetas.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño de los pesos.
- Opciones de despliegue: ONNX Runtime (CPU, FP32/INT8), ONNX Runtime Web con WebGPU (FP16/FP32) y PyTorch para el clasificador (`best.pt`).
- Latencia y throughput: 21,4 / 15,0 / 10,1 FPS con 1 / 5 / 10 personas (Apple M4, WebGPU, FP32, solo modelos). No hay datos de latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pure_eye Lite | 12,0 M | No aplica | AP50 70,5 / 69,6 en imágenes; 58,1 / 55,2 en vídeo | Apache-2.0 | Hugging Face (ONNX + PyTorch) |
| pure_eye Quality | No disponible | No aplica | No disponible | No disponible | Hugging Face (enlace en la model card) |
| pure_eye Live | No disponible | No aplica | No disponible | No disponible | Hugging Face (enlace en la model card) |
| D-FINE-N (detector base) | No disponible | No aplica | No disponible en la información | Apache-2.0 | GitHub de D-FINE |

No se dispone de datos de benchmarks de las variantes Quality y Live ni de otros modelos comparables de detección de personas con clasificación de género en la información proporcionada.

## Limitaciones y advertencias

- Solo emite las etiquetas "man" o "woman", por lo que no puede representar a todas las personas, y comete errores.
- La precisión es menor en personas pequeñas, lejanas o mayormente ocultas; en vídeo es mejor para hombres que para mujeres.
- No se ha medido la precisión por tono de piel, edad o cultura; a los niños se les asignan las etiquetas de adultos.
- Las etiquetas describen presentación de género percibida a partir de la apariencia, no la identidad de género de nadie.
- Las etiquetas de género de los vídeos de evaluación fueron generadas por modelos de IA y no verificadas por una persona.
- La cuantización INT8 del clasificador es menos exacta: P(woman) se desplazó hasta 0,24 respecto a FP32 en una comprobación pequeña.
- El Reglamento de IA de la UE incluye la categorización biométrica por atributos sensibles como de alto riesgo; el autor recomienda asesoramiento legal antes de distribuir en la UE.
- Uso previsto: filtrado de contenido y preferencias de visualización en el dispositivo de la propia persona. No debe usarse para vigilancia, identificación, control de acceso ni ninguna decisión sobre una persona.
- La variante de 416 px no tiene precisión medida y falla más en personas pequeñas.

## Enlaces

- Hugging Face: https://huggingface.co/OmarAlsaabi/pure-eye-lite
- Repositorio GitHub (código, seguimiento en vídeo y demo en navegador): https://github.com/Omaralsaabi/pure_eye
- Versión Quality: https://huggingface.co/OmarAlsaabi/pure-eye-quality
- Versión Live: https://huggingface.co/OmarAlsaabi/pure-eye-live
- D-FINE (detector base): https://github.com/Peterande/D-FINE
- TinyCLIP (clasificador base): https://github.com/wkcn/TinyCLIP
