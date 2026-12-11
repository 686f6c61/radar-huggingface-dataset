# Phips/T-NERVE

## Resumen

T-NERVE es un modelo de superresolución de vídeo temporal con factor de escala 2×, desarrollado por el usuario Phips y publicado bajo licencia Apache 2.0. A diferencia de los upscalers de imagen única, que procesan cada fotograma de forma independiente y producen parpadeo e inestabilidad en el detalle reconstruido, T-NERVE recibe 13 fotogramas de baja resolución consecutivos y genera el fotograma central en alta resolución, manteniendo la coherencia temporal del detalle inventado.

El modelo es extremadamente ligero: 1,84 millones de parámetros, convoluciones puras, sin flujo óptico, sin recurrencia y sin kernels personalizados. Se exporta a ONNX con formas dinámicas y alcanza tiempo real a 720p en una RTX 3060. Está construido sobre la arquitectura NERVE (su predecesor de imagen única) mediante inicialización del fotograma central, de modo que en el paso 0 el modelo equivale al upscaler de imagen única NERVE.

T-NERVE forma parte de la familia BODY-suite del mismo autor, orientada a despliegue sencillo, compatibilidad con herramientas existentes y facilidad de entrenamiento e inferencia. Es la primera red temporal de la familia y el autor advierte que deben esperarse cambios y nuevas versiones a medida que madure esta línea. El checkpoint publicado está orientado a PSNR (sin entrenamiento perceptual/GAN) y entrenado sobre degradación H.264 temporalmente coherente con ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional pura (stacked-window NERVE bidireccional sin estado), sin flujo óptico ni recurrencia |
| Parametros totales | 1,84 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 13 fotogramas consecutivos de baja resolución (ventana temporal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`pretrains/2x_TNERVE_OTF.safetensors`); exportable a ONNX con formas dinámicas |
| Factor de escala | 2× |
| Librería | traiNNer-redux |
| Pipeline | image-to-image |
| Tamaño del repo | 0,8 GB |

## Arquitectura y entrenamiento

T-NERVE es una red convolucional pura que procesa una ventana de 13 fotogramas de baja resolución y emite el fotograma central en alta resolución. La arquitectura se describe como "stacked-window NERVE bidireccional sin estado": no mantiene estado entre ventanas ni emplea flujo óptico, recurrencia o kernels personalizados, lo que simplifica el despliegue y la exportación a ONNX. Las ventanas son "cut-safe", es decir, nunca cruzan cortes de escena, y el modelo incorpora una mezcla adaptativa al movimiento que, en contenido con movimiento extremo, fija el peso a 1,00 (modo estático de respaldo, régimen anti-ghosting) y en contenido tranquilo opera con los 13 fotogramas (salida temporal pura).

El entrenamiento parte de una inicialización del fotograma central desde el modelo 2x NERVE (de modo que el paso 0 equivale al upscaler de imagen única). La receta consiste en 100.000 iteraciones sobre 823 clips de movimiento moderado, seguidas de 100.000 iteraciones sobre un corpus combinado de 1.350 clips (823 de movimiento moderado + 527 de movimiento máximo), todos del dataset FlashVSR_Plus_Dataset bajo licencia Apache 2.0. Se emplea una función de pérdida sensible al detalle estilo FiDeSR, con pesos por píxel derivados de la energía del gradiente de la verdad fundamental y normalizados por la media. La degradación de entrenamiento es H.264 temporalmente coherente más ruido. El checkpoint publicado es un preentrenamiento centrado en PSNR, sin entrenamiento perceptual ni GAN.

## Capacidades

- Superresolución de vídeo temporal 2×: recibe 13 fotogramas de baja resolución y genera el fotograma central en alta resolución.
- Coherencia temporal del detalle: evita el parpadeo y la textura inestable típicos de los upscalers de imagen única.
- Mezcla adaptativa al movimiento: conmuta automáticamente entre salida temporal pura (13 fotogramas) y modo estático de respaldo según la intensidad del movimiento.
- Ventanas seguras frente a cortes de escena: las ventanas de 13 fotogramas nunca cruzan un corte.
- Exportación a ONNX con formas dinámicas.
- Inferencia en tiempo real a 720p en una RTX 3060.
- Variantes disponibles: el checkpoint de publicación (dieta "OTF" de degradación fuerte, centrado en PSNR), una variante perceptual (dieta LPIPS, con rostros y texto más nítidos) y una variante natural (compresión suave, preservación de grano, orientada a anime y CRF ligero).
- No dispone de tool calling, capacidades de agente, multilingües ni de razonamiento: es un modelo puramente visual de image-to-image.

## Casos de uso

- Restauración y escalado de archivo audiovisual: el modelo puede procesar material de baja resolución fotograma a fotograma manteniendo la coherencia temporal del detalle, lo que evita el parpadeo en secuencias largas y es adecuado para digitalizaciones de vídeo antiguo con compresión H.264.
- Mejora de vídeo en directo o streaming: con tiempo real a 720p en una RTX 3060 y exportación ONNX de formas dinámicas, puede integrarse en pipelines de emisión para escalar la señal de entrada antes de la codificación final.
- Preprocesado para pipelines de visión por computador: al reducir el ruido de compresión y aumentar la resolución de forma temporalmente estable, sirve como etapa previa a detectores o trackers que se benefician de fotogramas de mayor calidad.
- Restauración de anime y animación: la variante natural preserva el grano y mantiene limpio el line art en escenas tranquilas, lo que la hace adecuada para escalar series animadas con compresión ligera.
- Mejora de contenido generado o subido por usuarios: plataformas que reciben vídeo de baja calidad pueden aplicar T-NERVE para normalizar la resolución antes de la transcodificación, con un coste computacional mínimo gracias a sus 1,84 M de parámetros.
- Escalado en dispositivos con recursos limitados: su tamaño reducido y la exportación a ONNX permiten desplegarlo en entornos de borde o en GPUs de consumo, sin necesidad de kernels personalizados ni de infraestructura especializada.
- Restauración de rostros y texto en vídeo: la variante perceptual, entrenada con dieta LPIPS, produce rostros y texto más nítidos en material con degradación fuerte, útil en vídeo de vigilancia o documentos filmados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,84 M de parámetros y convoluciones puras, el modelo cabe holgadamente en cualquier GPU de consumo. No se especifica una cifra exacta de VRAM en la información disponible.
- GPU recomendadas: RTX 3060 o superior para tiempo real a 720p (dato aportado por el autor). GPUs de gama alta (A100, H100, RTX 4090) permitirían mayores resoluciones o mayor throughput, aunque no se publican cifras concretas.
- Cabe en GPU de consumo: sí, el autor cita explícitamente la RTX 3060 a 720p en tiempo real.
- Opciones de despliegue: exportación a ONNX con formas dinámicas; la librería de referencia es traiNNer-redux, que incluye una CLI de inferencia. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: tiempo real a 720p en RTX 3060 según el autor; no se publican valores numéricos de latencia ni de FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Escala | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-NERVE | 1,84 M | 13 fotogramas | 2× | Apache 2.0 | Superresolución de vídeo temporal convolucional |
| NERVE (2x) | no disponible | 1 fotograma | 2× | no disponible | Superresolución de imagen única (predecesor) |
| Bicubic 2× | 0 | 1 fotograma | 2× | n/a | Interpolación clásica, línea base de los demos |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros modelos de superresolución de vídeo en la información proporcionada. La comparación con NERVE y bicubic se basa únicamente en la descripción cualitativa del autor y en los vídeos de demostración incluidos en la model card.

## Limitaciones y advertencias

- Modelo en fase temprana: el autor advierte explícitamente que es su primera red temporal y que deben esperarse mejoras, cambios y nuevas versiones; no se recomienda como solución estable a largo plazo sin prever actualizaciones.
- Orientado a PSNR: el checkpoint publicado no ha recibido entrenamiento perceptual ni GAN, por lo que la nitidez percibida puede ser inferior a la de variantes perceptuales o modelos generativos.
- Ventana temporal fija de 13 fotogramas: no maneja dependencias más largas y requiere gestión de ventanas deslizantes con cuidado en los cortes de escena.
- Mezcla adaptativa al movimiento: en contenido con movimiento extremo el modelo recurre al modo estático de respaldo (peso 1,00), con lo que pierde la ventaja temporal en esos tramos.
- Entrenado sobre un corpus concreto (FlashVSR_Plus_Dataset) y una degradación específica (H.264 temporalmente coherente con ruido): puede generalizar peor a otros tipos de degradación no representados.
- Sin datos de benchmarks publicados: no es posible comparar su rendimiento cuantitativo con alternativas de forma rigurosa.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar el aviso de licencia y verificar las licencias del dataset de entrenamiento (el autor indica que es Apache 2.0).
- No es un modelo lingüístico: no soporta tool calling, agentes, razonamiento ni capacidades multilingües; su ámbito es exclusivamente la superresolución de vídeo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phips/T-NERVE
- Modelo predecesor NERVE (2x): https://huggingface.co/Phips/NERVE
- Checkpoint de publicación: https://huggingface.co/Phips/T-NERVE/resolve/main/pretrains/2x_TNERVE_OTF.safetensors
- Vídeo de comparación con bicubic (entrada LR): https://huggingface.co/Phips/T-NERVE/resolve/main/examples/tnerve_vs_bicubic_auto_lr_input.mp4
- Vídeo de salida T-NERVE: https://huggingface.co/Phips/T-NERVE/resolve/main/examples/tnerve_vs_bicubic_auto_tnerve_output.mp4
- Vídeo de comparación con clip FlashVSR: https://huggingface.co/Phips/T-NERVE/resolve/main/examples/flashvsr_auto_inputclip.mp4
- Vídeo de la variante perceptual: https://huggingface.co/Phips/T-NERVE/resolve/main/examples/tnerve_perceptual_auto_inputclip.mp4
- Vídeo de la variante natural: https://huggingface.co/Phips/T-NERVE/resolve/main/examples/tnerve_perceptual_inputclip.mp4
