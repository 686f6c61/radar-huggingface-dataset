# wang410922/ComfyUI-FPS-Converter

## Resumen

ComfyUI-FPS-Converter es un nodo personalizado para ComfyUI que implementa conversión de tasa de fotogramas (FPS) mediante interpolación de fotogramas con la arquitectura RIFE. Lo desarrolla el usuario wang410922 y se publica en Hugging Face bajo licencia MIT. Aunque se aloja en un repositorio de modelos, no es un modelo de lenguaje ni de difusión: es un componente de software para pipelines de vídeo en ComfyUI.

El problema que resuelve es la conversión precisa entre tasas de fotogramas no enteras, como el preset por defecto de 24 fps a 30 fps (factor 1,25). En lugar de duplicar fotogramas, el nodo aplica un remapeo de marcas de tiempo y llama a RIFE en posiciones temporales arbitrarias, de modo que los intervalos entre fotogramas quedan uniformes y la duración del vídeo se mantiene.

Es relevante porque se integra en flujos de trabajo de generación de vídeo con MiniMax H3 (R2V), incluyendo nodos de procesamiento por lotes secuencial y de división y fusión de segmentos, y porque permite alimentar las ranuras de vídeo de referencia de H3 con material a 24 fps mientras se exporta a 30 fps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de red neuronal propio: nodo de ComfyUI que envuelve modelos RIFE 4.7 / 4.17 para interpolación de fotogramas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (pesos RIFE en `.pth`; el nodo expone `dtype` float16, bfloat16 y float32 en tiempo de ejecución) |
| Idiomas soportados | zh, en (interfaz y documentación; el procesamiento de vídeo es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) para RIFE; el paquete se distribuye como código Python para `custom_nodes` |

## Arquitectura y entrenamiento

El nodo no entrena ningún modelo. Su núcleo es una capa de lógica de remapeo temporal: cada fotograma objetivo j se mapea a la posición `pos = j / 1.25` sobre la línea temporal de origen y, cuando esa posición cae entre dos fotogramas fuente, se invoca RIFE para sintetizar el fotograma intermedio en ese timestep arbitrario. El número de fotogramas de salida se calcula como `(N-1)*1.25+1`, de forma que el primer y el último fotograma coinciden con los originales y la duración no cambia.

Los pesos RIFE se descargan automáticamente en `ComfyUI/models/rife/` desde los GitHub Releases de Fannovel16/ComfyUI-Frame-Interpolation. Hay tres variantes: `rife49.pth` (versión 4.7, por defecto, equilibrio velocidad/calidad), `rife47.pth` (versión 4.7 anterior) y `rife417.pth` (versión 4.17). El nodo expone parámetros de inferencia como `ensemble` (activado por defecto, mejora la calidad a costa de memoria), `fast_mode` (activado por defecto, se desactiva si aparecen artefactos en movimiento rápido), `batch_size`, `scale_factor` y `clear_cache_after_n_frames`.

Además del convertidor, el paquete incluye dos nodos auxiliares: SequentialVideoBatch, que lee varios clips de una carpeta y los procesa de uno en uno reutilizando el modelo ya cargado, y SplitVideoProcessMerge, que divide un vídeo en N segmentos por fotogramas (repartiendo el resto a los primeros), interpola cada segmento y los vuelve a unir.

## Capacidades

- Conversión de FPS con factores no enteros (24→30 por defecto, 30→60, 24→60 y cualquier par `src_fps`/`tgt_fps` configurable).
- Interpolación de fotogramas real mediante RIFE en timesteps arbitrarios, no duplicación de fotogramas.
- Entrada unificada como lote `IMAGE`, por lo que funciona igual con vídeo (VHS_LoadVideo) y con secuencias de imágenes.
- Salida de `output_fps` (INT) para conectar directamente al `frame_rate` de VHS_VideoCombine y conservar la duración.
- Procesamiento secuencial de varios clips desde una carpeta con orden natural por nombre de fichero (`clip2` antes que `clip10`).
- División y fusión de un vídeo largo en segmentos para reducir el uso de memoria.
- Ranuras `segment_1/2/3` con fotogramas originales sin interpolar, pensadas para `ref_video_0/1/2` de MiniMax H3 R2V.
- Normalización automática de resolución al primer segmento cuando los clips tienen tamaños distintos.
- Flujo de trabajo incluido `workflow_H3_R2V_3videos.json` para generación de vídeo con tres vídeos de referencia.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio propias.

## Casos de uso

- Exportación de material generado a 24 fps para distribución a 30 fps: el nodo inserta fotogramas intermedios reales con RIFE en lugar de duplicar, manteniendo el movimiento continuo y la duración original al conectar `output_fps` al `frame_rate` de Video Combine.
- Preparación de vídeos de referencia para MiniMax H3 R2V: las ranuras `segment_1/2/3` entregan los fotogramas originales a 24 fps que exige H3, sin interpolar, mientras el resto del flujo puede exportarse a 30 fps.
- Procesamiento por lotes de varios clips con memoria limitada: SequentialVideoBatch procesa un clip cada vez, carga el modelo RIFE una sola vez y reutiliza los pesos en los siguientes, lo que evita mantener varios vídeos en memoria simultáneamente.
- Interpolación de vídeos largos en GPU de gama media: SplitVideoProcessMerge divide el vídeo en N segmentos por fotogramas, interpola cada uno y los recompone, reduciendo el pico de VRAM frente al procesado íntegro.
- Conversión de secuencias de imágenes a vídeo con tasa de fotogramas objetivo: el nodo acepta lotes `IMAGE` procedentes de Load Image Sequence o ImageBatch y permite fijar la tasa de salida antes de Video Combine o Save Image.
- Integración en pipelines de ComfyUI existentes: al ser un nodo nativo de `custom_nodes`, se inserta entre Load Video y Video Combine sin cambiar el resto del grafo y expone el parámetro `enable_interpolation` para saltar la interpolación cuando solo se necesita decodificar y concatenar.
- Generación de vídeo con múltiples referencias: el flujo `workflow_H3_R2V_3videos.json` toma tres clips de `ComfyUI/input/clips/` y los asigna a `<Video 1>`, `<Video 2>` y `<Video 3>` en el prompt de H3 para combinar identidad, acción, cámara, estilo y sonido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de PSNR, SSIM, LPIPS ni comparativas cuantitativas frente a otros interpoladores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica. El nodo recomienda `batch_size=1`, `dtype=float16` y desactivar `ensemble` en caso de OOM, y `scale_factor=0.5` para escenas con movimiento amplio o poca memoria.
- GPU recomendadas: no se especifican modelos concretos. La model card indica `float16` como opción rápida y de bajo consumo, `bfloat16` para NVIDIA Ampere (serie 30) o superior, y `float32` para máxima calidad o GPUs antiguas.
- GPU de consumo: no se confirma compatibilidad con modelos concretos; el ajuste de `batch_size`, `scale_factor` y `clear_cache_after_n_frames` (valor por defecto 10) está pensado para entornos con VRAM limitada.
- Despliegue: exclusivamente como nodo personalizado de ComfyUI en `ComfyUI/custom_nodes/ComfyUI-FPS-Converter/`, con dependencias `torch`, `torchvision`, `numpy` y `einops`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- El flujo de H3 R2V requiere ComfyUI 0.30.0 o superior por los nodos nativos de MiniMax H3, y los ficheros `minimax_h3_ref2va_pruned_int8_convrot.safetensors`, `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `minimax_h3_video_vae_int8_convrot.safetensors`, `minimax_h3_audio_vae_fp32.safetensors` y, opcionalmente, el LoRA turbo de 4 pasos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Factores de FPS | Licencia | Integración |
|---|---|---|---|---|
| ComfyUI-FPS-Converter (este paquete) | Nodo ComfyUI sobre RIFE 4.7/4.17 | Cualquier par configurable, preset 24→30 | MIT | Nodos nativos de `custom_nodes` con lotes secuenciales y división de segmentos |
| ComfyUI-Frame-Interpolation (Fannovel16) | Nodo ComfyUI con múltiples interpoladores (RIFE, FILM, etc.) | Configurable | no disponible en la información proporcionada | Origen de los pesos RIFE que descarga este paquete |
| RIFE (repo original) | Modelo de interpolación de fotogramas | Depende de la implementación | no disponible en la información proporcionada | Uso fuera de ComfyUI, sin nodos de flujo de trabajo |

Los datos de los dos comparadores no están detallados en la información proporcionada; la comparación se limita a lo indicado en la model card.

## Limitaciones y advertencias

- El paquete no es un modelo de IA entrenado ni una librería de inferencia de propósito general: es código de nodo para ComfyUI que depende de pesos RIFE descargados de un repositorio externo (GitHub Releases de Fannovel16/ComfyUI-Frame-Interpolation), por lo que la disponibilidad del nodo depende de que esa descarga funcione o de colocar manualmente los `.pth` en `ComfyUI/models/rife/`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial de uso ni validación comunitaria.
- La interpolación con RIFE puede generar artefactos en movimiento rápido; la model card recomienda desactivar `fast_mode` en esos casos.
- El uso de `ensemble` aumenta la calidad pero también el consumo de memoria; en GPUs con poca VRAM conviene desactivarlo.
- La licencia MIT cubre el código del nodo, pero no se detallan en la información disponible las condiciones de los pesos RIFE descargados por separado.
- El flujo de H3 R2V impone restricciones concretas a los vídeos de referencia: 24 fps, entre 5 y 15 segundos por clip y al menos 5 fotogramas; si se incumplen, el flujo puede fallar.
- Los segmentos con resoluciones distintas se normalizan a la del primer clip, lo que puede alterar la composición de los demás.
- La descarga automática de pesos y de los modelos de H3 requiere conexión a internet y espacio en disco; si falla, hay que colocarlos manualmente en los directorios indicados.
- No hay información sobre sesgos, alucinación ni rendimiento multilingüe porque el componente no genera texto ni contenido semántico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wang410922/ComfyUI-FPS-Converter
- Origen de los pesos RIFE (GitHub Releases de Fannovel16/ComfyUI-Frame-Interpolation): https://github.com/Fannovel16/ComfyUI-Frame-Interpolation
- Flujo de trabajo incluido en el paquete: `workflow_H3_R2V_3videos.json`
- Nodos nativos de MiniMax H3 en ComfyUI (plantilla `video_minimax_h3_r2v`): requiere ComfyUI 0.30.0 o superior
