# resoajoe/camera-health-nano-v2

## Resumen
camera-health-nano-v2 es un detector multi-etiqueta de fallos en video de llamada WebRTC, desarrollado por el usuario resoajoe para el proyecto 4kChat. Con apenas 47.526 parámetros y un fichero ONNX de 189,9 KB, el modelo identifica simultáneamente seis tipos de defectos de cámara y codec (macroblocking, desenfoque, ruido por baja luz, sobreexposición, banding de color y motion blur) en tiempo real, con un coste de 0,19 ms por fotograma en CPU.

Su relevancia radica en que aborda un problema específico de producción (evaluar la calidad de vídeo en llamadas WebRTC) con un modelo diminuto desplegable en el borde, sin GPU y con paridad numérica verificada frente a la inferencia de referencia (diferencia máxima 3,81e-06). Además, el autor documenta un benchmark honesto con evaluación sobre imágenes disjuntas: macro-AP de 0,8795 y macro ROC-AUC de 0,9615 frente a una línea base escalar de 0,6218.

El modelo está orientado a la detección de artefactos reales generados por ffmpeg libx264 en modo ultrafast/zerolatency (CRF 41-48), endurecido frente a controles negativos de H.264 limpio (CRF 22-26) para no disparar falsos positivos en vídeo sano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal pequeña, inferencia ONNX; 47.526 parametros totales) |
| Parametros totales | 47.526 (189,9 KB en ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por fotograma) |
| Tipos de cuantizacion | no disponible; distribucion en ONNX |
| Idiomas soportados | no aplica (procesamiento de imagen/video) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La model card no detalla la topología interna de la red (capas, activaciones o backbone), pero sí especifica que el artefacto es un modelo ONNX de 47.526 parámetros (189,9 KB) con inferencia por fotograma en CPU a 0,19 ms y una diferencia máxima de paridad de 3,81e-06 respecto a la implementación de referencia. La salida es multi-etiqueta sobre seis cabeceras de fallo: `codec_macroblock`, `defocus_blur`, `motion_blur`, `low_light_noise`, `overexposed_clip` y `color_banding`.

El entrenamiento combina fallos ópticos sintéticos con artefactos reales generados por `ffmpeg libx264` ultrafast/zerolatency aplicados sobre retratos y escenas reales. Se incluyeron controles negativos con H.264 limpio (CRF 22-26) para evitar que el modelo se active ante vídeo comprimido sano. No se documenta en la información disponible el número de tokens, el tamaño del dataset, ni si se empleó RLHF o DPO (procedimientos, por otro lado, no aplicables a una tarea supervisada de visión de este tipo).

## Capacidades
- Detección multi-etiqueta simultánea de seis fallos de cámara y codec: `codec_macroblock`, `defocus_blur`, `motion_blur`, `low_light_noise`, `overexposed_clip` y `color_banding`.
- Procesamiento por fotograma en CPU con latencia de 0,19 ms, apto para streaming en tiempo real.
- Inferencia en ONNX con paridad numérica verificada (diferencia máxima 3,81e-06) frente a la implementación de referencia.
- Endurecido frente a controles negativos de H.264 limpio (CRF 22-26) para reducir falsos positivos en vídeo sano.
- Detección de macroblocking real producido por `ffmpeg libx264` ultrafast/zerolatency con CRF 41-48.
- Política explícita de abstención (refusal) sobre fotogramas planos de pantalla compartida (diapositivas, editores de código).
- No dispone de generación de texto, tool calling, capacidades de agente, multilingües ni razonamiento multi-paso.

## Casos de uso
- Monitorización de calidad en llamadas WebRTC: el modelo puede ejecutarse en el cliente o en un servidor de medios para puntuar cada fotograma entrante y disparar alertas o degradaciones adaptativas de bitrate cuando se detecta macroblocking o blur con latencia sub-milisegundo.
- Ajuste adaptativo de codec en 4kChat: integrar la salida multi-etiqueta como señal para decidir si subir o bajar CRF, cambiar perfil de codificación o solicitar recomposición al emisor.
- Telemetría de calidad de experiencia (QoE) agregada: agregar los conteos por tipo de fallo en ventanas de tiempo para construir métricas de salud de cámara por sesión y por dispositivo.
- Detección de problemas de captura en el dispositivo del usuario: identificar `low_light_noise` o `overexposed_clip` permite mostrar avisos accionables ("mejora la iluminación") en la interfaz de la aplicación.
- Filtro de subida de calidad en pipelines de grabación: aplicar el detector fotograma a fotograma para marcar automáticamente segmentos degradados y priorizar su re-codificación o descarte.
- Despliegue en el borde (edge AI) sin GPU: al ocupar 189,9 KB y ejecutarse en CPU en 0,19 ms por fotograma, es adecuado para dispositivos con recursos limitados, navegadores con ONNX Runtime Web o gateways IoT.
- Diagnóstico previo a la publicación de streams: verificar antes de emitir que la señal no contiene artefactos severos de compresión o desenfoque que degraden la experiencia del receptor.

## Benchmarks y rendimiento
Evaluación con imágenes disjuntas: 960 recortes procedentes de 320 fotos no vistas. Macro-AP de 0,8795 (frente a 0,6218 de una línea base escalar de 4 variables, margen de +0,2576) y macro ROC-AUC de 0,9615.

| Cabeza de fallo | AP v2 | ROC-AUC v2 | F1 @ 0.5 | AP línea base escalar |
|---|---:|---:|---:|---:|
| `codec_macroblock` | 0,9998 | 1,0000 | 0,9901 | 0,6140 |
| `defocus_blur` | 0,8950 | 0,9663 | 0,8278 | 0,6682 |
| `motion_blur` | 0,5629 | 0,8775 | 0,5394 | 0,3106 |
| `low_light_noise` | 1,0000 | 1,0000 | 0,9969 | 0,9647 |
| `overexposed_clip` | 0,9825 | 0,9965 | 0,9690 | 0,9134 |
| `color_banding` | 0,8367 | 0,9288 | 0,7876 | 0,2601 |

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU (0,19 ms por fotograma).
- GPU recomendadas: no requiere GPU; funciona en CPU. Compatible con cualquier GPU si se desea acelerar, pero no es necesario.
- Cabe en GPU de consumo: sí, en cualquier GPU y también en CPU de gama baja y dispositivos móviles o navegadores, dado su tamaño de 189,9 KB en ONNX.
- Opciones de despliegue: ONNX Runtime (CPU o Web), ONNX Runtime Web para navegador y cualquier motor compatible con ONNX; no se mencionan vLLM, llama.cpp, Ollama o TGI por no ser aplicables a este tipo de modelo.
- Latencia y throughput: 0,19 ms por fotograma en CPU (según la model card); throughput no disponible de forma explícita, pero a esa latencia equivale a más de 5.000 fotogramas por segundo por hilo en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| camera-health-nano-v2 | 47.526 | fotograma (visión) | macro-AP 0,8795 / macro ROC-AUC 0,9615 | MIT | Hugging Face (ONNX) |
| Línea base escalar de 4 variables (referencia del autor) | no aplica (heurística) | fotograma | macro-AP 0,6218 | no disponible | citada en la model card |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos públicos directamente comparables (detectores multi-etiqueta de fallos en vídeo WebRTC de tamaño nanométrico). La única referencia cuantitativa es la línea base escalar del propio autor.

## Limitaciones y advertencias
- Política de abstención explícita: el modelo puede rechazar o abstenerse ante fotogramas planos de pantalla compartida (diapositivas, editores de código) porque su baja varianza laplaciana y sus escalones de cuantización nítidos pueden confundirse con `defocus_blur` o `color_banding`.
- Sesgo de dominio: entrenado con fallos ópticos sintéticos y artefactos reales de libx264 sobre retratos y escenas; los umbrales pueden desplazarse ante artefactos de codificadores AV1/VP9 en vivo o ante lens flare extremo.
- `motion_blur` es la cabeça más débil (AP 0,5629, F1 @ 0.5 de 0,5394), por lo que su uso en producción debería considerar umbrales más conservadores o combinar con señales adicionales.
- Riesgo de falsos positivos en condiciones no vistas: al no cubrir todos los codificadores y dispositivos, las predicciones pueden desviarse fuera del dominio evaluado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright; no se documentan restricciones adicionales.
- Caveat de producción: la model card no documenta tasas de error en condiciones reales de red, ni robustez ante reescalados o recodificaciones múltiples; se recomienda validación adicional en el pipeline real antes de desplegar decisiones automáticas sobre bitrate.
- Idiomas soportados: no aplica (visión), por lo que no hay riesgo de sesgo lingüístico, pero tampoco evaluación de sesgos demográficos de los sujetos en cámara; no disponible.

## Enlaces
- Hugging Face: https://huggingface.co/resoajoe/camera-health-nano-v2
- No se han encontrado en la búsqueda web otros enlaces (paper, blog, repositorio o demo) asociados al modelo; el resto de datos proviene de la propia model card.
