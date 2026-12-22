# strangelab/Depth-Anything-3-Metric-Large-GGUF-Q8

## Resumen

Depth-Anything-3-Metric-Large-GGUF-Q8 es una cuantización en formato GGUF (Q8_0) del modelo Depth Anything 3 Metric Large, publicado por el usuario strangelab. Se trata de un modelo de estimación de profundidad monocular métrica orientado a interiores, es decir, predice la distancia en metros de cada píxel a partir de una única imagen. El modelo base es depth-anything/DA3METRIC-LARGE, desarrollado por Depth Anything, y esta versión lo reempaqueta para su uso con el motor depth-anything.cpp sobre CPU.

La relevancia de esta ficha radica en que permite ejecutar un modelo de profundidad métrica de 334 millones de parámetros en hardware de consumo sin GPU, con un archivo de 449,6 MB (un 66,36 % más pequeño que el F32 original de 1.336,7 MB). El autor reporta que la cuantización Q8_0 mantiene prácticamente la misma precisión que el modelo en coma flotante completa (7,24 % frente a 7,25 % de error relativo absoluto medio en el conjunto de prueba NYUv2), reduciendo a la mitad el tiempo de inferencia y la memoria pico.

Es importante señalar que el modelo requiere la longitud focal de la cámara para convertir la salida a metros, y que su dominio declarado es la profundidad métrica en interiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de estimación de profundidad monocular (arquitectura exacta no disponible) |
| Parametros totales | 334.171.394 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0), 449.615.904 bytes |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base DA3METRIC-LARGE más allá de que se trata de un modelo de estimación de profundidad monocular. Tampoco se especifican los datos de entrenamiento, el número de tokens o imágenes, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. El autor indica que la versión cuantizada se ejecuta con depth-anything.cpp, un motor basado en ggml optimizado para CPU.

La innovación destacable de esta publicación es la propia cuantización Q8_0: el autor compara el rendimiento de la versión Q8 frente a la versión F32 original y reporta que el error relativo absoluto medio cambia en -0,009 puntos porcentuales (intervalo de confianza del 95 % emparejado de -0,039 a +0,020), mientras que el tamaño del archivo se reduce un 66,36 % y el tiempo mediano por imagen pasa de 6,235 s a 3,320 s. El modelo también requiere una corrección de cámara basada en la longitud focal para producir profundidades métricas correctas.

## Capacidades

- Estimación de profundidad monocular métrica a partir de una sola imagen.
- Especializado en escenas de interior (indoor depth), según declara el autor.
- Salida en formato PFM (float map) con filas almacenadas de abajo hacia arriba.
- Ejecución en CPU mediante depth-anything.cpp (ggml), sin necesidad de GPU.
- Soporte de múltiples hilos de CPU (el ejemplo usa 4 hilos).
- No dispone de capacidades de generación de texto, razonamiento, código ni tool calling: es exclusivamente un modelo de visión para profundidad.
- No dispone de capacidades multilingües ni de agentes.

## Casos de uso

- Escaneo de interiores con móvil o cámara compacta: el modelo estima la profundidad en metros de una habitación a partir de una foto, lo que permite generar mapas de profundidad para aplicaciones de realidad aumentada o medición de espacios sin sensores LiDAR.
- Robótica móvil de bajo coste en interiores: al ejecutarse en CPU con 806 MB de memoria pico y 3,32 s por imagen, puede integrarse en un robot con Raspberry Pi o mini-PC para detectar obstáculos y estimar distancias a menos de dos metros (el autor valida 729 de 759 puntos correctos en ese umbral).
- Reconstrucción 3D aproximada: los mapas de profundidad métrica alimentan pipelines de fotogrametría o nubes de puntos cuando no se dispone de cámaras de profundidad dedicadas.
- Automatización de inventario y medición de espacios: en aplicaciones de logística o inmobiliaria, una sola foto de una estancia permite estimar dimensiones mediante la profundidad métrica, siempre que se conozca la longitud focal.
- Procesamiento por lotes en servidores sin GPU: el formato GGUF Q8_0 y el motor depth-anything.cpp permiten desplegar la estimación de profundidad en entornos CPU-only, reduciendo costes frente a soluciones que exigen GPU.
- Educación e investigación en visión por computador: el modelo sirve como referencia reproducible para comparar cuantizaciones y motores de inferencia en CPU, con métricas publicadas sobre NYUv2.
- Asistencia a personas con discapacidad visual: un sistema embebido puede procesar imágenes capturadas y convertir la profundidad en avisos de proximidad, aprovechando el bajo consumo de memoria del modelo cuantizado.

## Benchmarks y rendimiento

El autor publica resultados sobre 24 habitaciones distintas del conjunto de prueba NYUv2 (una imagen por habitación), ejecutados con cuatro hilos de CPU en un Apple M4. Los datos son declarados por el autor (no verificados).

| Modelo | Archivo (MB) | Error relativo absoluto medio | Tiempo mediano | Memoria pico mediana (MB) |
|---|---:|---:|---:|---:|
| DA3 Metric Large Q8_0 | 449,6 | 7,24 % | 3,320 s | 806 |
| DA3 Metric Large F32 | 1.336,7 | 7,25 % | 6,235 s | 1.694 |
| V2 Hypersim Large Q8_0 | 454,2 | 23,77 % | 5,690 s | 957 |
| V2 Hypersim Small Q8_0 | 36,8 | 23,94 % | 0,695 s | 233 |

Métricas adicionales reportadas para DA3 Metric Large Q8_0:

| Metrica | Valor |
|---|---|
| Ahorro de peso frente a F32 | 66,36 % |
| Mayor incremento de error en una habitación frente a F32 | 0,1571 puntos porcentuales |
| Error relativo absoluto sin corrección de cámara | 27,988 % |
| Puntos válidos para la comprobación de dos metros | 759 |
| Aciertos en profundidad inferior a dos metros | 729 |
| Tamaño del archivo Q8_0 | 449.615.904 bytes |

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; en GPU, el archivo Q8_0 ocupa 449,6 MB y la memoria pico en CPU es de 806 MB (mediana).
- GPU recomendadas: no disponible; el autor valida la ejecución en CPU (Apple M4 con 4 hilos).
- Cabe en cualquier GPU de consumo moderna (incluso integradas) por el tamaño reducido del archivo, aunque el motor depth-anything.cpp está orientado a CPU.
- Opciones de despliegue: depth-anything.cpp (da3-cli), con soporte para ejecución multihilo en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: 3,320 s medianos por imagen incluyendo la carga en Apple M4 con 4 hilos (Q8_0); 6,235 s para F32. No se reporta throughput para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Error relativo (NYUv2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DA3 Metric Large Q8_0 (este) | 334.171.394 | no aplica | 7,24 % | Apache 2.0 | GGUF en Hugging Face |
| DA3 Metric Large F32 | 334.171.394 | no aplica | 7,25 % | Apache 2.0 | F32 en Hugging Face (mudler/depth-anything.cpp-gguf) |
| V2 Hypersim Large Q8_0 | no disponible | no aplica | 23,77 % | no disponible | GGUF |
| V2 Hypersim Small Q8_0 | no disponible | no aplica | 23,94 % | no disponible | GGUF |

La comparativa se limita a los modelos incluidos en la prueba del autor. No se dispone de datos de otros modelos de profundidad métrica comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo requiere la longitud focal de la cámara para convertir la salida a metros; sin esa corrección, el error relativo absoluto sube al 27,988 %.
- Los resultados se basan en un único tipo de cámara de interior y en 24 habitaciones de NYUv2; la generalización a otros dominios (exteriores, cámaras distintas) no está validada.
- El autor advierte que los resultados describen una sola cámara de interior.
- El formato PFM almacena las filas de abajo hacia arriba, lo que puede provocar errores de orientación si no se maneja correctamente.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en escenas con poca luz, superficies reflectantes o texturas repetitivas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base depth-anything/DA3METRIC-LARGE.
- El modelo no es un modelo de lenguaje: no genera texto ni mantiene conversaciones; cualquier aplicación que lo use debe integrarlo como componente de visión.
- La cuantización Q8_0 introduce una degradación mínima, pero el autor reporta un aumento máximo de 0,157 puntos porcentuales en una habitación concreta.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Depth-Anything-3-Metric-Large-GGUF-Q8
- Modelo base: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Repositorio depth-anything.cpp: https://github.com/localai-org/depth-anything.cpp/tree/14f7461d1f704761a038ac9f50dbde8fdb7275e2
- Archivo F32 de referencia: https://huggingface.co/mudler/depth-anything.cpp-gguf/tree/c6777c9f402fc5e2b840c0e5ac42ef1286763547
- Conjunto de datos NYUv2: https://huggingface.co/datasets/dronefreak/NYUv2/tree/c459ef3391e7ae3c912b4aee49d6772660e4ddb4
- Protocolo de comparación: https://huggingface.co/strangelab/Depth-Anything-3-Metric-Large-GGUF-Q8#room-test
