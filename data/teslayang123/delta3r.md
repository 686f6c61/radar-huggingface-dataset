# TeslaYang123/Delta3R

## Resumen
Delta3R es un modelo de reconstrucción 3D a partir de secuencias ordenadas de fotogramas RGB que predice poses de cámara, parámetros intrínsecos, mapas de profundidad y confianza de profundidad. Lo publica TeslaYang123 en Hugging Face con el identificador TeslaYang123/Delta3R, con pesos en FP32, soporte para inglés y chino y una licencia comunitaria derivada de Tencent HunyuanWorld-Mirror. Su relevancia radica en que aborda la reconstrucción en streaming mediante una memoria delta que reduce el coste de mantener contexto largo en vídeo, algo útil para robótica, SLAM visual y digitalización de escenas.

El checkpoint público está equilibrado para secuencias cortas y largas y expone dos modos de inferencia: KV para streaming y VO (alineamiento por ventanas con cierre de bucle) para secuencias offline. El repositorio ocupa 18,7 GB e incluye `model.safetensors` para inferencia y `model_with_aux.safetensors` para ajuste fino con cabezas auxiliares de profundidad en las capas 16 y 20.

La arquitectura exacta y el número de parámetros activos no se detallan en la información disponible, aunque el tamaño total de pesos ronda los 1,148 mil millones de parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de reconstrucción 3D con memoria delta para streaming, según el título del paper) |
| Parametros totales | 1.148.183.458 (~1,15 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de 64 fotogramas con 16 de solapamiento en modo VO) |
| Tipos de cuantizacion | no disponible (los pesos publicados están en FP32) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Tencent HunyuanWorld-Mirror Community License (license: other) |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento
Delta3R procesa secuencias ordenadas de imágenes RGB y devuelve poses de cámara, intrínsecos, profundidad y confianza de profundidad. El nombre del paper, "Delta3R: Delta Memory for Streaming 3D Reconstruction", sugiere una memoria delta orientada a mantener el estado de reconstrucción de forma incremental en streaming; los detalles del bloque, la composición del dataset y el número de tokens o fotogramas de entrenamiento no están disponibles en la información proporcionada.

El repositorio distingue dos ficheros de pesos: `model.safetensors`, que contiene los parámetros de inferencia en FP32 más el buffer de convención de cámara, y `model_with_aux.safetensors`, que añade 12 tensores de sondas de profundidad en las capas 16 y 20 para ajuste fino con cabezas auxiliares reinicializadas. Ninguno de los dos incluye estado del optimizador ni del scheduler, por lo que la reanudación exacta del entrenamiento requiere un checkpoint de entrenamiento completo. Ambos ficheros se actualizaron el 31 de diciembre de 2026; la versión anterior sigue disponible para reproducir los resultados originales de benchmark.

## Capacidades
- Reconstrucción 3D a partir de secuencias RGB ordenadas.
- Estimación de pose de cámara e intrínsecos por fotograma.
- Estimación de profundidad y de confianza de profundidad.
- Modo streaming (KV) para procesar vídeo en línea.
- Modo offline (VO) con alineamiento por ventanas de 64 fotogramas y solapamiento de 16 para secuencias con revisitas y cierre de bucle.
- Exportación por defecto de nube de puntos y trayectoria de cámara.
- Ajuste fino con cabezas auxiliares de profundidad preentrenadas en las capas 16 y 20.
- Soporte de idiomas inglés y chino en la documentación y las etiquetas del modelo.

## Casos de uso
- Digitalización de escenas interiores: grabar un recorrido de vídeo de una habitación y obtener una nube de puntos con poses de cámara para inventario o modelado, aprovechando la ventana de 64 fotogramas en modo VO con solapamiento.
- SLAM visual en robótica: usar el modo KV para estimar trayectoria y profundidad en tiempo real sobre fotogramas RGB, reduciendo el coste de memoria gracias a la memoria delta.
- Reconstrucción de vídeo con revisitas: aplicar `--mode vo` con cierre de bucle cuando el operador vuelve a zonas ya vistas, de modo que la trayectoria no se descompense tanto como en streaming puro.
- Aumento de datos para visión por computador: generar pares (imagen, profundidad, pose) sintéticos sobre secuencias propias para entrenar modelos de profundidad o de odometría visual.
- Inspección de obra o instalaciones: reconstruir recorridos de vídeo de espacios industriales para verificar geometría, siempre revisando manualmente antes de tomar medidas.
- Investigación en odometría visual y estructura a partir del movimiento: comparar métricas de pose y profundidad frente a pipelines clásicos usando el checkpoint de inferencia y los scripts del repositorio.
- Prototipado de captura 3D con vídeo móvil: convertir clips grabados con un teléfono en nubes de puntos para demos o validación temprana de producto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Los pesos publicados están en FP32 y suman aproximadamente 1,15 mil millones de parámetros, lo que equivale a unos 4,6 GB solo en parámetros; con activaciones y estado de inferencia, se recomienda una GPU con al menos 12-16 GB de VRAM.
- El backend nativo está orientado a GPU NVIDIA Hopper (H100, H200), según indica la model card; no se especifican versiones alternativas.
- No se detalla compatibilidad con GPU de consumo (RTX 4090, RTX 3090, etc.) ni se proporciona un rango de VRAM oficial para inferencia.
- No se indica soporte de cuantización (los pesos se publican en FP32), por lo que no se puede asegurar el uso de llama.cpp, Ollama ni formatos GGUF.
- Los modos de despliegue documentados son la ejecución del pipeline nativo `delta3r.pipeline` con `--checkpoint` o `--custom-checkpoint` y, para ajuste fino, el comando `wm_common.train` con `model=delta3r`.
- No se publican datos de latencia ni throughput para GPU concretas.

## Comparativa con modelos similares
No disponible: no se proporcionan modelos comparables en la información suministrada.

## Limitaciones y advertencias
- La model card advierte de que las predicciones de cámara y profundidad pueden derivar en secuencias largas y recomienda inspeccionar las reconstrucciones antes de usarlas para medidas.
- El backend nativo está pensado para GPU NVIDIA Hopper; el uso en otras GPU no está documentado.
- Requiere fotogramas con relación de aspecto consistente y nombres que respeten el orden de reproducción.
- No se publican detalles de sesgos, composición de datos ni tasas de alucinación geométrica.
- La licencia Tencent HunyuanWorld-Mirror Community License incluye restricciones territoriales según el propio aviso legal; es obligatorio revisar `License.txt` y `Notice.txt` antes de un uso comercial.
- La actualización del 31 de diciembre de 2026 introduce cambios en los ficheros de inferencia y ajuste fino; si el código informa de un SHA-256 desconocido, la model card indica usar `--custom-checkpoint` en lugar de `--checkpoint`.
- Para reproducir los resultados originales de benchmark hay que usar la revisión anterior del repositorio, no la actual.
- No se han publicado resultados de benchmarks en la información disponible para valorar su precisión frente a alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/TeslaYang123/Delta3R
- Licencia: https://huggingface.co/TeslaYang123/Delta3R/blob/main/License.txt
- Proyecto: https://dekuliutesla.github.io/delta3r.github.io/
- Paper: https://arxiv.org/abs/2612.31363
- Revisión anterior: https://huggingface.co/TeslaYang123/Delta3R/tree/8f7736cecbc2b64594ed5eb917f00d4d125d8359
