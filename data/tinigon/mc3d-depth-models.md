# Tinigon/mc3d-depth-models

## Resumen

Tinigon/mc3d-depth-models es un paquete de modelos de estimación de profundidad monocular en formato ONNX y TFLite, publicados por el desarrollador Tinigon como dependencia de su aplicación MC3D Player, que convierte vídeo 2D en 3D. El repositorio no contiene un modelo único, sino cinco conversiones de pesos derivados de Depth Anything V2 (variantes Small y ViT-B), incluyendo ajustes finos realizados por Jokeru1983 orientados a contenido de videojuegos.

La relevancia del paquete es práctica: ofrece artefactos de inferencia con tamaño de entrada fijo, pesos y cómputo en fp16, y salida de profundidad inversa relativa, listos para ejecutarse en Windows (ONNX) y Android (TFLite) sin necesidad de cargar PyTorch. Las conversiones se validaron frente a los modelos originales con una diferencia máxima inferior a 0,02 tras normalización min-max y una correlación superior a 0,995.

Conviene señalar que no se trata de un modelo de lenguaje: la tarea es visión por computador (depth-estimation), no generación de texto, y las licencias son heterogéneas por archivo, con las variantes Ultimate DAV2 restringidas a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Depth Anything V2, variantes ViT-S y ViT-B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de tamaño fijo) |
| Tipos de cuantizacion | fp16 (pesos y cómputo); entrada float32 en ONNX |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | per-model: Apache-2.0 (dav2s) y CC-BY-NC-4.0 (ultimate_dav2_*) |
| Formato de pesos | ONNX (Windows), TFLite (Android) |

## Arquitectura y entrenamiento

Los modelos subyacentes pertenecen a la familia Depth Anything V2, basada en un Vision Transformer con codificador ViT-S o ViT-B y una cabeza de estimación de profundidad densa. El repositorio incluye las variantes `dav2s` (Depth Anything V2 Small original), `ultimate_dav2_s` y `ultimate_dav2_ul` (ViT-S Gaming INet Quality y Ultra-Light) y `ultimate_dav2_b` (ViT-B Gaming INet Quality), estas últimas ajustadas por Jokeru1983 a partir de Depth Anything V2.

Las conversiones aplicadas por MC3D Player consisten en: tamaño de entrada fijo, pesos y cómputo en fp16, atención escrita explícitamente y LayerScale plegado en los pesos. La entrada ONNX es `x` con forma `[1,3,H,W]` en RGB normalizado con estadísticas de ImageNet, y la salida `depth` con forma `[1,H,W]` en profundidad inversa relativa. En Android, la entrada TFLite es `[1,H,W,3]` y la salida `[1,H,W]`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplica al tratarse de un modelo de visión).

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen RGB.
- Salida de profundidad inversa relativa, normalizable para su uso en pipelines de reconstrucción 3D.
- Inferencia con tamaño de entrada fijo, adecuada para despliegue en tiempo real en escritorio y móvil.
- Ejecución en Windows mediante ONNX Runtime y en Android mediante TFLite.
- Variantes ligeras (Ultra-Light de 87 MB, Small de 49-101 MB) para dispositivos con recursos limitados.
- Variantes ajustadas a contenido de videojuegos (Gaming INet) para escenas sintéticas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Conversión de vídeo 2D a 3D en MC3D Player: el modelo genera el mapa de profundidad por fotograma que la aplicación usa para estimar disparidad y renderizar la vista estereoscópica; su tamaño de entrada fijo y fp16 permiten procesar secuencias de vídeo con latencia controlada.
- Efectos de paralaje en vídeo para redes sociales: integrar la variante `dav2s` en un pipeline de postproceso que aplique desplazamiento de píxeles según la profundidad para simular movimiento de cámara.
- Reconstrucción 3D aproximada de escenas: usar la profundidad inversa relativa como entrada a herramientas de malla o nube de puntos para prototipado rápido de escenas de interior.
- Aplicaciones móviles de realidad aumentada: desplegar la variante TFLite de 49 MB en Android para insertar objetos virtuales con oclusión básica basada en profundidad.
- Procesado de capturas de videojuegos: emplear las variantes `ultimate_dav2_*` ajustadas a contenido gaming para generar mapas de profundidad en escenas sintéticas donde los modelos genéricos rinden peor.
- Segmentación asistida por profundidad: combinar el mapa de profundidad con máscaras de segmentación para separar primer plano y fondo en tareas de edición de imagen o vídeo.
- Control de calidad en pipelines de visión: usar la salida de profundidad como señal auxiliar para detectar oclusiones o estimar distancias relativas en sistemas de captura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es la validación de las conversiones frente a los modelos originales: diferencia máxima inferior a 0,02 tras normalización min-max y correlación superior a 0,995.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los archivos (49-393 MB en fp16), la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; cualquier GPU con soporte ONNX Runtime o TFLite es suficiente por el reducido tamaño de los modelos.
- Cabe en GPU de consumo: sí, todas las variantes (el archivo más grande es de 393 MB).
- Opciones de despliegue: ONNX Runtime en Windows, TFLite en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tinigon/mc3d-depth-models (dav2s) | no disponible | no aplica | validación: correlación > 0,995 vs original | Apache-2.0 | ONNX/TFLite |
| Depth Anything V2 Small (original) | no disponible | no aplica | referencia de la conversión | Apache-2.0 | PyTorch |
| Ultimate DAV2 ViT-S Gaming (Jokeru1983) | no disponible | no aplica | ajuste fino para gaming | CC-BY-NC-4.0 | PyTorch / conversiones |
| MiDaS / DPT | no disponible | no aplica | no disponible | MIT (según variante) | PyTorch |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Las variantes `ultimate_dav2_b`, `ultimate_dav2_s` y `ultimate_dav2_ul` están bajo CC-BY-NC-4.0: uso no comercial únicamente.
- La licencia es por archivo (`per-model`); es necesario verificar la licencia de cada artefacto antes de redistribuirlo o integrarlo en un producto.
- La salida es profundidad inversa relativa, no métrica: no permite obtener distancias absolutas en metros sin calibración adicional.
- El tamaño de entrada es fijo; imágenes de otras resoluciones deben redimensionarse, lo que puede afectar a la precisión en escenas con detalle fino.
- Los modelos están ajustados en parte a contenido de videojuegos; su comportamiento en escenas reales puede diferir del de los modelos originales.
- No se han publicado benchmarks propios ni evaluación de sesgos; al ser modelos de visión, el riesgo de alucinación se traduce en mapas de profundidad incorrectos en escenas ambiguas, reflectantes o con oclusiones severas.
- El repositorio no incluye documentación sobre requisitos de hardware ni latencias medidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tinigon/mc3d-depth-models
- Repositorio MC3D Player: https://github.com/tinigon89/MC3D-Player
- Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
- Ultimate DAV2 ViT-S Gaming (Jokeru1983): https://huggingface.co/Jokeru1983/Ultimate_DAV2_ViT-S_Gaming
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
