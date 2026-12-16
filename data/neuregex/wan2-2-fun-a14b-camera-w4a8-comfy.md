# neuregex/Wan2.2-Fun-A14B-Camera-w4a8-comfy

## Resumen

Wan2.2-Fun-A14B-Camera-w4a8-comfy es una versión cuantizada a 4 bits del modelo de generación de vídeo imagen-a-vídeo Wan 2.2 Fun A14B Control Camera, publicado por Alibaba PAI y redistribuido por el usuario neuregex en formato `asym_w4a8_int8` nativo de ComfyUI. El modelo original permite generar vídeo a partir de una imagen de referencia con control explícito de movimiento de cámara (zoom, paneo, trayectoria), y esta versión reduce el peso de los pesos de 59,2 GB en bf16 a 18,1 GB, un 31 % del tamaño original.

La relevancia práctica de esta ficha radica en que habilita la inferencia del modelo en GPUs de consumo: según las mediciones del autor en una NVIDIA L40S, los ficheros originales no caben en tarjetas de 8, 12 ni 16 GB, mientras que la versión w4a8 sí se ejecuta en esos rangos de VRAM manteniendo una calidad visual prácticamente idéntica a la de los ficheros fp8 de referencia. La arquitectura subyacente es un modelo de difusión de vídeo de tipo transformer (A14B, aproximadamente 14.000 millones de parámetros) con dos etapas de ruido (high noise y low noise), y la cuantización se aplica únicamente a las 406 capas que el fichero fp8 oficial ya cuantizaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo basado en transformer (Wan 2.2, variante A14B con etapas high noise y low noise) |
| Parametros totales | ~14.000 millones (A14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; modelo de difusión de vídeo) |
| Tipos de cuantizacion | `asym_w4a8_int8`: códigos de 4 bits sobre codebook Lloyd-Max, escalas fp8 (E4M3) cada 16 pesos, escala fp32 por fila de salida y rotación Hadamard en grupos de 256 |
| Idiomas soportados | no disponible (la salida es vídeo, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: high noise y low noise, 9,1 GB cada uno) |

## Arquitectura y entrenamiento

El modelo base es Wan 2.2 Fun A14B Control Camera de Alibaba PAI, un modelo de difusión de vídeo condicionado por imagen y por instrucciones de movimiento de cámara. La variante A14B emplea dos submodelos de ruido (high noise y low noise) que se encadenan en el proceso de denoising, cada uno con aproximadamente 14.000 millones de parámetros en precisión bf16. El control de cámara se ejerce mediante condicionamiento adicional que especifica el tipo de movimiento (por ejemplo, zoom-in, paneo lateral) durante la generación.

La cuantización de esta ficha se realizó con Comfy Kitchen 0.2.39, la librería que ComfyUI utiliza para cargar este formato. Se cuantizaron exactamente las 406 capas que el fichero fp8 oficial (`wan2.2_fun_camera_*_fp8_scaled.safetensors`) ya cuantizaba; el resto de tensores permanecen en bf16 original. El error relativo de pesos por capa tras el round-trip, ‖W − Ŵ‖ / ‖W‖, es de 0,073 de media y 0,073 de máximo en ambos ficheros. El autor verificó que, con el mismo workflow y semilla que los ficheros fp8 (zoom-in a través de una biblioteca, 81 fotogramas a 832×480 en una L40S), el movimiento y la escena son los mismos y los fotogramas resultan casi idénticos. No se dispone de información sobre el dataset de entrenamiento, el número de tokens de vídeo ni si hubo etapas de ajuste fino con preferencias.

## Capacidades

- Generación de vídeo imagen-a-vídeo (image-to-video) con una imagen de referencia como entrada.
- Control explícito de movimiento de cámara: zoom, paneo y trayectorias definidas por el usuario.
- Generación de clips de al menos 81 fotogramas a resolución 832×480 (configuración verificada por el autor).
- Integración directa en ComfyUI mediante los nodos estándar `UNETLoader` (Load Diffusion Model), sin necesidad de nodos personalizados.
- Ejecución en GPUs de consumo gracias a la cuantización w4a8, con kernels int8 en tarjetas RTX 30 series y posteriores (en tarjetas anteriores se de-cuantiza cada capa antes de multiplicar, con la misma memoria pero más lento).
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Generación de vídeo publicitario a partir de una fotografía de producto: se introduce la imagen del producto y se especifica un movimiento de cámara (zoom-in, órbita) para obtener un clip de 81 fotogramas a 832×480 en una GPU de 16 GB, algo inviable con los pesos bf16 o fp8 originales.
- Prototipado de vídeo en estaciones de trabajo con RTX 4090 (24 GB): el modelo cabe con margen (31 GB de RAM del proceso frente a 42 GB con los ficheros originales) y reduce el tiempo de ejecución de 364 s a 324 s en la configuración medida.
- Creación de contenido para redes sociales en equipos domésticos con GPUs de 12 o 16 GB: la versión w4a8 es la única que permite ejecutar el modelo en esas tarjetas, con tiempos de aproximadamente 327-330 s por clip en L40S (más lentos en tarjetas menores).
- Integración en pipelines de ComfyUI existentes: al usar el mismo formato `asym_w4a8_int8` y los nodos `UNETLoader` estándar, basta sustituir los ficheros fp8 o bf16 por los w4a8 sin modificar el workflow.
- Generación de transiciones y movimientos de cámara controlados en postproducción: el condicionamiento de cámara permite reproducir movimientos concretos (zoom-in, paneo) sobre una imagen fija, útil para animar storyboards o fondos.
- Evaluación e investigación de cuantización en modelos de difusión de vídeo: el modelo sirve como caso de estudio reproducible de cuantización w4a8 con error relativo de pesos de 0,073 y comparación directa frente a fp8 y bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta mediciones de memoria y tiempo de ejecución en una NVIDIA L40S para un clip de 81 fotogramas a 832×480 con zoom-in:

| Tarjeta | Ficheros originales | Con estos ficheros |
|---|---|---|
| 8 GB | fallo por falta de memoria | ejecuta · 337 s · 37 GB RAM |
| 12 GB | fallo por falta de memoria | ejecuta · 327 s · 37 GB RAM |
| 16 GB | fallo por falta de memoria | ejecuta · 330 s · 32 GB RAM |
| 24 GB | ejecuta · 364 s · 42 GB RAM | ejecuta · 324 s · 31 GB RAM |

## Requisitos de hardware

- VRAM mínima: 8 GB, según las mediciones del autor en L40S con ComfyUI limitado a cada tamaño de tarjeta; por debajo de cierto tamaño ComfyUI mantiene parte de los pesos en RAM del sistema.
- RAM del sistema: 31-37 GB durante la ejecución según el tamaño de tarjeta (el proceso de ComfyUI llega a usar hasta 37 GB con 8 o 12 GB de VRAM).
- GPUs recomendadas: NVIDIA L40S (mediciones oficiales del autor), RTX 4090 (24 GB, ejecución holgada), y en general cualquier GPU con 8 GB o más de VRAM.
- GPUs de consumo: sí cabe en tarjetas de 8, 12, 16 y 24 GB. Las RTX 30 series y posteriores usan kernels int8; las anteriores de-cuantizan cada capa antes de multiplicar (misma memoria, más lentas).
- Opciones de despliegue: ComfyUI (versión del 19 de octubre de 2026 o posterior, probada en el commit `e3bee7f`, posterior a 0.42.0), con los nodos estándar `UNETLoader` (Load Diffusion Model). No se mencionan otras opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 324-337 s por clip de 81 fotogramas a 832×480 en L40S según el tamaño de tarjeta; en tarjetas menores el tiempo aumenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / tamaño | VRAM mínima observada | Licencia |
|---|---|---|---|---|
| Wan2.2-Fun-A14B-Camera-w4a8-comfy (esta ficha) | ~14B | w4a8 safetensors, 18,1 GB totales (9,1 GB por fichero) | 8 GB | Apache 2.0 |
| Wan2.2-Fun-A14B-Control-Camera (fp8_scaled) | ~14B | fp8 safetensors, 15,3 GB por fichero | >16 GB (falla en 16 GB según mediciones) | Apache 2.0 |
| Wan2.2-Fun-A14B-Control-Camera (bf16) | ~14B | bf16 safetensors, 29,6 GB por fichero | >24 GB (falla en 24 GB con los originales) | Apache 2.0 |

La comparativa se limita a las tres variantes del mismo modelo base, ya que no se dispone de información sobre modelos alternativos de control de cámara en vídeo en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce un error relativo de pesos de 0,073 por capa (media y máximo); aunque el autor reporta fotogramas casi idénticos a fp8 en su prueba, no se ha evaluado la degradación en otros prompts, resoluciones o movimientos de cámara.
- El modelo solo se ha verificado con ComfyUI en la versión del 19 de octubre de 2026 (commit `e3bee7f`) o posterior; versiones anteriores no cargarán el formato `asym_w4a8_int8`.
- En GPUs anteriores a la serie RTX 30 no hay kernels int8: cada capa se de-cuantiza antes de multiplicar, lo que mantiene la memoria pero reduce la velocidad.
- Los tiempos medidos (324-337 s por clip) corresponden a una L40S; en tarjetas de consumo como una RTX 4090 o inferiores los tiempos serán mayores, aunque no se han publicado cifras concretas.
- La RAM del sistema necesaria (31-37 GB) puede ser un cuello de botella en equipos con poca memoria, incluso si la GPU tiene VRAM suficiente.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni limitaciones de contenido del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Alibaba PAI y se recomienda revisar las condiciones del modelo original antes de desplegarlo en producción.
- Los ficheros han sido modificados respecto al original (pesos cuantizados); el autor declara que no se cambió nada más.

## Enlaces

- Hugging Face: https://huggingface.co/neuregex/Wan2.2-Fun-A14B-Camera-w4a8-comfy
- Modelo base: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control-Camera
- Comunidad (Discord del autor): https://discord.gg/HxfP9TnctJ
