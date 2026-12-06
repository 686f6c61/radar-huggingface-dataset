# shu223/Depth-Anything-3-Small-MultiView-CoreML

## Resumen

Depth Anything 3 Small Multi-View Core ML es una conversión a Core ML del modelo Depth Anything 3 Small (DA3-SMALL) de ByteDance, realizada por el desarrollador independiente shu223. El modelo original es un estimador de profundidad monocular y multivista basado en transformer con condicionamiento por pose de cámara; esta versión conserva la ruta multivista y de condicionamiento por pose, de modo que acepta dos o tres imágenes junto con sus poses (por ejemplo, obtenidas de ARKit) y devuelve un mapa de profundidad y un mapa de confianza por vista, además de la pose estimada, todo en un marco métrico consistente.

La relevancia de esta ficha está en que traslada un modelo de investigación a inferencia totalmente local en el Neural Engine de Apple, con latencias de decenas a centenas de milisegundos en iPhone. El grafo se ha reescrito para el dispositivo: la atención entre vistas se calcula por sectores (slices) y la cabeza de profundidad y el tamaño de entrada se han modificado para ganar velocidad, manteniendo los pesos originales en FP16. El paquete pesa 72-87 MB según variante y requiere iOS 17 o 18.

El modelo resuelve un problema concreto: reconstrucción 3D y escaneo en el dispositivo sin depender de la nube, fusionando las profundidades de varias vistas en una malla o nube de puntos. Frente a la otra conversión Core ML disponible en el Hub, que procesa una imagen cada vez, esta mantiene la geometría multivista, lo que permite coherencia entre vistas y escala métrica a partir de las poses.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de estimación de profundidad multivista con condicionamiento por pose de cámara (Depth Anything 3 Small), convertido a Core ML |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 2 o 3 vistas a 392 × 392 o 504 × 504 píxeles) |
| Tipos de cuantización | FP16 (pesos originales); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`, con `weight.bin` interno) |
| Modelo base | depth-anything/DA3-SMALL |
| Tamaño del repositorio | 0,2 GB |
| Entrada | 2 o 3 imágenes + poses de cámara (p. ej. ARKit) |
| Salida | Mapa de profundidad y mapa de confianza por vista + pose estimada |
| Requisito mínimo | iOS 17 (variante 504 sin optimizar) / iOS 18 (resto) |
| Descargas / likes | 79 / 1 |

## Arquitectura y entrenamiento

El modelo base DA3-SMALL es un transformer de estimación de profundidad que, en su ruta multivista, procesa conjuntamente varias imágenes y sus poses de cámara para producir profundidades en un marco común. La conversión a Core ML conserva los pesos originales en FP16 y reescribe el grafo para el Neural Engine: la atención entre vistas se ejecuta en 8 sectores (variantes `fast` a 392) o en 16 sectores (variante `504-sliced`), y en las variantes `fast` se sustituye además la cabeza de profundidad y se reduce la entrada a 392 × 392. La variante `504-sliced` solo reordena operaciones y comparte `weight.bin` con la conversión plana, con una diferencia de profundidad media de 0,03-0,05 % respecto al modelo PyTorch original en un Mac.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta ficha no está en el entrenamiento sino en la ingeniería de despliegue: troceado de la atención para evitar fallos del Neural Engine (una atención a 504 con 16 sectores no retorna en el iPhone 17 Pro si se aplica a 2 vistas, y una a 392 con 16 sectores tampoco, de ahí la elección de 2 vistas a 392 y 3 vistas a 392 en 8 sectores), y versionado del modelo en los metadatos de Core ML para permitir actualizaciones controladas desde la app.

## Capacidades

- Estimación de profundidad multivista con 2 o 3 imágenes de entrada y salida coherente entre vistas en un único marco geométrico.
- Condicionamiento por pose de cámara: acepta poses externas (ARKit) y también estima la pose, lo que permite escala métrica a partir de las poses suministradas.
- Generación de mapas de confianza por vista, útiles para filtrar píxeles poco fiables antes de fusionar.
- Fusión a malla o nube de puntos: las profundidades de todas las vistas salen en el mismo sistema de referencia.
- Inferencia totalmente local en el Neural Engine de Apple, sin conexión a red.
- Ejecución en iOS 17/18 y en Apple Silicon; pensado para iPhone 12 Pro y iPhone 17 Pro como dispositivos de referencia.
- No soporta tool calling, agentes ni procesamiento de lenguaje: es un modelo puramente visual.
- No se documentan capacidades multilingües ni modos de razonamiento.

## Casos de uso

- Escaneo 3D con ARKit en iPhone: la variante recomendada `DA3-Small-3views-392-fast` se integra en una app de escaneo que captura tres vistas con sus poses y fusiona las profundidades en una malla TSDF; el autor reporta 270-293 ms por inferencia en un iPhone 12 Pro dentro de una app de escaneo con malla TSDF en GPU.
- Reconstrucción de nube de puntos en el dispositivo: al compartir marco las vistas, las profundidades se pueden proyectar con las poses y convertir a metros sin postproceso en servidor.
- Escaneo de interiores y objetos para AR: la coherencia métrica entre vistas permite alinear la reconstrucción con el mundo real usando las poses de ARKit.
- Digitalización de patrimonio o documentación de campo: captura de 2-3 fotos con poses y generación de geometría in situ, sin subir imágenes a la nube por privacidad.
- Previsualización rápida de profundidad en apps de fotografía computacional: la variante `2views-392-fast` ofrece 53,6-54,6 ms por inferencia en iPhone 17 Pro, adecuada para retroalimentación en tiempo real.
- Control de calidad de reconstrucción: el mapa de confianza por vista permite descartar regiones con bordes de objeto poco fiables antes de fusionar.
- Prototipado en Apple Silicon: las variantes `504-sliced` reproducen la salida del modelo PyTorch original con una diferencia media de 0,03-0,05 %, útil para validar pipelines antes de pasar a dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de profundidad y no de lenguaje. Sí se documentan métricas de latencia y memoria en dispositivo:

| Dispositivo | Comparación | Condición | Resultado |
|---|---|---|---|
| iPhone 17 Pro (A19 Pro) | `3views-504-sliced` → `3views-392-fast` | Imágenes fijas, build Debug | 224 → 91 ms |
| iPhone 12 Pro (A14) | `3views-504-sliced` → `3views-392-fast` | Imágenes fijas, build Debug | 579,5 → 183,4 ms |
| iPhone 17 Pro (A19 Pro) | `2views-392-fast` | Imágenes fijas, build Debug | 53,6-54,6 ms |
| iPhone 17 Pro (A19 Pro) | `3views-504` → `3views-504-sliced` | Release, ARKit, a mano, 120 s desde estado térmico nominal | 464,3 → 310,5 ms; memoria de app 1.121 → 762 MB |
| iPhone 12 Pro (A14) | `3views-504` → `3views-504-sliced` | Release, ARKit, a mano, 1 min | 774 → 566 ms; memoria del Neural Engine 760 → 367 MB |
| iPhone 12 Pro (A14) | `3views-392-fast` | App de escaneo con malla TSDF en GPU, Debug, a mano 1-2 min, estado térmico serio | 270-293 ms por inferencia; memoria de app 330-356 MB |

Precisión relativa: con poses de ARKit, la escala métrica de los ficheros a 392 difiere de la del `504-sliced` en una mediana del 2,6 % (3 vistas) y del 4,5 % (2 vistas). Las variantes `fast` sacrifican algo de precisión en bordes de objeto (la salida de pose no cambia).

## Requisitos de hardware

- Inferencia pensada para el Neural Engine de Apple: iPhone con A14 (iPhone 12 Pro) o superior; referencia en A19 Pro (iPhone 17 Pro).
- Memoria de app observada: 330-356 MB en un iPhone 12 Pro con la variante `3views-392-fast` dentro de una app de escaneo; 762 MB en iPhone 17 Pro con `3views-504-sliced`.
- Memoria del Neural Engine: 367 MB en iPhone 12 Pro con `3views-504-sliced` (frente a 760 MB sin trocear).
- No se documentan requisitos de VRAM para GPU de escritorio; el modelo está orientado a Core ML en Apple Silicon y dispositivos iOS.
- Opciones de despliegue: Core ML en iOS 17/18 y en Apple Silicon; descarga mediante `hf download` del `.mlpackage`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: 53,6-54,6 ms (2 vistas, 392, iPhone 17 Pro) hasta 566 ms (3 vistas, 504 troceado, iPhone 12 Pro en condiciones ARKit).
- Advertencia de carga: la primera compilación del modelo para el Neural Engine puede tardar de uno a varios minutos en un iPhone 12 Pro; las cargas posteriores son rápidas.

## Comparativa con modelos similares

| Modelo | Vistas | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shu223/Depth-Anything-3-Small-MultiView-CoreML (esta ficha) | 2 o 3 | 392 × 392 o 504 × 504 | Core ML FP16 | Apache 2.0 | Hugging Face, iOS 17/18 |
| mlboydaisuke/Depth-Anything-3-Small-CoreML | 1 | no disponible | Core ML | no disponible | Hugging Face (a noviembre de 2026) |
| depth-anything/DA3-SMALL (original) | multivista | 504 × 504 nativo | PyTorch | Apache 2.0 (según modelo base) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de las diferencias de profundidad y escala métrica reportadas por el autor (0,03-0,05 % frente a PyTorch en Mac; 2,6 % y 4,5 % de desviación de escala métrica de las variantes `fast` frente a `504-sliced`). La comparación con otros estimadores de profundidad (p. ej. MiDaS, Depth Anything V2) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto, no soporta tool calling ni agentes; no debe evaluarse con benchmarks de lenguaje.
- Las variantes `fast` degradan ligeramente la profundidad y la confianza, sobre todo en bordes de objeto, y desvían la escala métrica un 2,6 % (3 vistas) y un 4,5 % (2 vistas) respecto a `504-sliced`.
- Restricciones del Neural Engine: ciertas combinaciones de vistas, resolución y número de sectores no retornan (2 vistas a 504 con 16 sectores y 3 vistas a 392 con 16 sectores fallan en iPhone 17 Pro); hay que ceñirse a las variantes publicadas.
- Primera carga lenta por compilación del modelo para el Neural Engine (de uno a varios minutos en iPhone 12 Pro).
- Estado térmico: en sesiones largas de escaneo el dispositivo entra en estado térmico serio y la latencia sube (270-293 ms en iPhone 12 Pro con malla TSDF en GPU).
- Solo se han medido dos dispositivos (iPhone 12 Pro e iPhone 17 Pro); el rendimiento en otros modelos de iPhone o en Apple Silicon no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base DA3-SMALL y de los datos de entrenamiento originales, no detallados aquí.
- No se documentan sesgos, tasas de alucinación (no aplica a un modelo de profundidad) ni comportamiento en idiomas; la ausencia de información no implica ausencia de limitaciones.
- El versionado del modelo se gestiona por metadatos (`versionString`); una app debe comparar la versión descargada con `models.json` para actualizar, ya que el nombre de fichero no cambia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shu223/Depth-Anything-3-Small-MultiView-CoreML
- Modelo base DA3-SMALL: https://huggingface.co/depth-anything/DA3-SMALL
- Conversión Core ML alternativa (monovista): https://huggingface.co/mlboydaisuke/Depth-Anything-3-Small-CoreML
- Paper de referencia (arXiv:2511.10647): https://arxiv.org/abs/2511.10647
- Ficheros del repositorio (carpeta `models/`): https://huggingface.co/shu223/Depth-Anything-3-Small-MultiView-CoreML/tree/main/models
