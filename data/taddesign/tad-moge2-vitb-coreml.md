# TadDesign/tad-moge2-vitb-coreml

## Resumen

TadDesign/tad-moge2-vitb-coreml es una conversión a CoreML en precisión FP16 del modelo MoGe-2 ViT-B (variante normal), desarrollado originalmente por Microsoft. MoGe-2 es un modelo de estimación de geometría monocular que, a partir de una única imagen, predice un mapa de puntos 3D (point map) invariante a transformaciones afines, además de una máscara de validez. Esta versión concreta está empaquetada como `.mlpackage` para su ejecución en dispositivos Apple, concretamente en el Neural Engine mediante el compute unit `.cpuAndNeuralEngine`.

El modelo está pensado para captura de interiores basada únicamente en fotografías dentro de la aplicación TAD Scan, y no como un modelo de lenguaje. No genera texto ni mantiene conversaciones: su única salida son tensores geométricos (`points` de forma (1, 3, 196, 259) y `mask` de forma (1, 196, 259)). Es relevante para desarrolladores iOS que necesiten estimación de profundidad y geometría en tiempo real sin conexión, con una latencia declarada de aproximadamente 0,13-0,16 s por fotograma en un iPhone 14 Pro.

El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT. La información disponible sobre el modelo original (arquitectura interna, datos de entrenamiento, benchmarks) es muy limitada en la model card proporcionada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B) para geometría monocular; detalles internos no disponibles |
| Parametros totales | no disponible (variante ViT-B, tamaño exacto no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (CoreML) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | CoreML `.mlpackage` (pesos en `weight.bin`) |

## Arquitectura y entrenamiento

La model card indica que se trata de una conversión del modelo `Ruicheng/moge-2-vitb-normal` de Microsoft, basado en un backbone ViT-B. La salida es un mapa de puntos afín-invariante (`points`) y una máscara de validez (`mask`), lo que sitúa al modelo en la familia de estimadores de geometría monocular que recuperan estructura 3D a partir de una sola imagen. La conversión se realizó con el script `tools/moge/convert.sh` (con `VARIANT=B`) de la aplicación TAD Scan.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un modelo de visión de este tipo). Tampoco se detallan innovaciones técnicas internas como atención lineal o decodificación especulativa. La única innovación documentada es el empaquetado para el Neural Engine de Apple con precisión FP16, que permite inferencia en dispositivo.

## Capacidades

- Estimación de profundidad y geometría monocular a partir de una única imagen.
- Predicción de un mapa de puntos 3D afín-invariante (`points`, forma (1, 3, 196, 259)).
- Predicción de máscara de validez (`mask`, forma (1, 196, 259)) para identificar regiones fiables.
- Ejecución en el Neural Engine de Apple (`.cpuAndNeuralEngine`).
- Inferencia en dispositivo sin conexión, orientada a captura de interiores.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-step.
- No dispone de capacidades multilingües (no es un modelo de lenguaje).
- No se documentan modos especiales como thinking, visión general o audio más allá de la estimación geométrica.

## Casos de uso

- Captura de interiores con fotos en iOS: la app TAD Scan usa el modelo para reconstruir geometría de una habitación a partir de fotografías, aprovechando la salida de point map y máscara de validez.
- Escaneo de espacios sin conexión: al ejecutarse en el Neural Engine, permite estimar profundidad en dispositivos Apple sin enviar imágenes a la nube, útil en entornos con privacidad estricta.
- Realidad aumentada: el mapa de puntos 3D puede alimentar la colocación de objetos virtuales sobre superficies reales estimadas en tiempo real (0,13-0,16 s por fotograma en iPhone 14 Pro).
- Medición aproximada de distancias: a partir de la geometría estimada se pueden derivar dimensiones relativas de objetos y estancias para aplicaciones de interiorismo.
- Preprocesado para pipelines de fotogrametría: la máscara de validez permite filtrar píxeles poco fiables antes de un reconstrucción multi-vista posterior.
- Prototipado rápido en iOS: al ser un `.mlpackage` con licencia MIT, se puede integrar en apps de investigación y demos sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado es la latencia de inferencia: aproximadamente 0,13-0,16 s por fotograma en un iPhone 14 Pro ejecutando en el Neural Engine.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo se ejecuta en el Neural Engine de Apple.
- GPU recomendadas: no aplica (orientado a dispositivos Apple con Neural Engine; probado en iPhone 14 Pro).
- Cabe en dispositivos de consumo Apple con Neural Engine; no se documenta compatibilidad con GPU de escritorio.
- Opciones de despliegue: CoreML (`.mlpackage`) con compute unit `.cpuAndNeuralEngine`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia: ~0,13-0,16 s por fotograma en iPhone 14 Pro. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TadDesign/tad-moge2-vitb-coreml | no disponible (ViT-B) | no aplica | Geometría monocular (CoreML) | MIT | Hugging Face |
| Ruicheng/moge-2-vitb-normal (original) | no disponible (ViT-B) | no aplica | Geometría monocular | MIT | Hugging Face |
| Otros estimadores mononucleares (p. ej. Depth Anything, MiDaS) | no disponible en esta ficha | no aplica | Profundidad monocular | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a aspectos de formato y licencia.

## Limitaciones y advertencias

- Modelo de visión: no genera texto ni admite instrucciones en lenguaje natural; no debe evaluarse como un LLM.
- La información sobre sesgos, datos de entrenamiento y evaluación es muy escasa; no se puede garantizar un comportamiento libre de sesgos geométricos en escenas no representadas en el dataset original.
- Riesgo de estimaciones erróneas en escenas con poca textura, superficies reflectantes o iluminación adversa; la máscara de validez mitiga parcialmente este riesgo, pero no lo elimina.
- Orientado a iOS y Neural Engine; no se documenta funcionamiento en otras plataformas.
- Licencia MIT permite uso comercial, pero se recomienda revisar la licencia del modelo original de Microsoft y los términos de la app TAD Scan.
- No se documentan limitaciones de idioma (no aplica) ni de contexto (no aplica).
- Para producción, conviene validar la latencia y precisión en el dispositivo objetivo, ya que los datos aportados corresponden a un único modelo de iPhone.

## Enlaces

- Hugging Face: https://huggingface.co/TadDesign/tad-moge2-vitb-coreml
- Modelo original: https://huggingface.co/Ruicheng/moge-2-vitb-normal
- Repositorio MoGe de Microsoft: https://github.com/microsoft/MoGe
