# Phips/T-HEART

## Resumen
T-HEART es un modelo de superresolucion de video temporal (2x) desarrollado por Phips dentro de la suite BODY, disenado para uso offline donde la calidad prima sobre la velocidad. Consume ventanas de 13 fotogramas LR consecutivos (seguras frente a cortes de escena) y produce el fotograma central en alta resolucion, con un tronco de tipo HEART de aproximadamente 16,6 millones de parametros basado en atencion de ventana HAT-iLN.

Se trata de la variante de calidad de la linea temporal BODY, complementaria a T-NERVE (1,84M de parametros, orientada a tiempo real a 720p). T-HEART multiplica por 9 los parametros de T-NERVE y emplea solo operaciones estandar (sin flujo optico, sin recurrencia ni kernels personalizados), lo que facilita el despliegue y el entrenamiento. Se inicializa desde el modelo de imagen unica 2x HEART mediante inicializacion del fotograma central, de modo que el paso 0 es identico al modelo padre.

Su relevancia actual radica en que ofrece una alternativa de codigo abierto (Apache-2.0) para restauracion y reescalado de video comprimido con degradaciones realistas (H.264 y ruido), con tres variantes de lanzamiento orientadas a fidelidad, percepcion y fuentes naturalmente comprimidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional/transformer con atencion de ventana HAT-iLN (tronco HEART), temporal sobre ventanas de 13 fotogramas |
| Parametros totales | ~16,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana temporal de 13 fotogramas LR consecutivos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de imagen/video) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (variantes de lanzamiento); exportacion ONNX mencionada en etiquetas |

## Arquitectura y entrenamiento
T-HEART emplea un tronco HEART-class con atencion de ventana HAT-iLN que procesa ventanas de 13 fotogramas LR consecutivos y devuelve el fotograma central a 2x. La arquitectura es puramente temporal y utiliza operaciones estandar, sin flujo optico, sin recurrencia y sin kernels personalizados, lo que simplifica la inferencia y el entrenamiento. Las ventanas son seguras frente a cortes de escena (nunca cruzan un corte), lo que evita artefactos en transiciones.

El entrenamiento parte de una inicializacion desde el modelo de imagen unica 2x HEART (paso 0 equivalente a HEART de imagen unica) y utiliza 225.867 pares de fotogramas del dataset FlashVSR_Plus_Dataset (Apache-2.0), publicado como BODY-video-sr-compressed; la etapa natural se entrena sobre BODY-video-sr-natural. Se aplica un curriculum de ventana T7 a T13 y se generan tres variantes de lanzamiento: fidelity (charbonnier + FiDeSR detail alfa 2, 150k iteraciones), perceptual (anade LPIPS(Alex) 0,5, 40k iteraciones) y natural (etapa light-diet con CRF suave y LPIPS 0,5). La degradacion de entrenamiento coincide con H.264 y ruido.

## Capacidades
- Superresolucion de video 2x temporal con ventanas de 13 fotogramas y salida del fotograma central.
- Superresolucion de imagen unica (el paso 0 es equivalente al modelo HEART de imagen unica).
- Eliminacion de artefactos de compresion (bloqueo y banding) en fuentes H.264.
- Preservacion de textura y grano en la variante natural.
- Procesamiento seguro frente a cortes de escena mediante ventanas que no cruzan transiciones.
- Mezcla adaptativa al movimiento autocalibrada por clip (rampa de mezcla impresa en la etiqueta cuando se activa).
- Exportacion a ONNX para integracion en pipelines.
- No soporta tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso
- Restauracion de archivo de video comprimido: el modelo elimina bloqueo y banding de fuentes H.264 y recupera estructura cercana al ground truth, adecuado para digitalizar material antiguo o de baja tasa de bits en procesos offline.
- Reescalado 2x de video para produccion: con ventanas de 13 fotogramas y salida del fotograma central, se puede procesar un clip completo fotograma a fotograma manteniendo coherencia temporal, util en postproduccion donde se aceptan minutos por clip.
- Mejora de video para plataformas de streaming: la variante perceptual (LPIPS 0,1895, tLP 0,0134) reduce parpadeo y mejora rostros y texto, adecuada para normalizar contenido subido por usuarios antes de publicarlo.
- Restauracion de grabaciones de vigilancia o camaras de baja calidad: la variante natural preserva grano y texturas en fuentes ligeramente comprimidas, util para analisis forense o archivo de material de camaras.
- Pipeline de imagen unica: al ser el paso 0 equivalente a 2x HEART, puede usarse como upscaler de imagenes individuales dentro de flujos de trabajo que ya emplean HEART.
- Integracion en herramientas de escritorio: al usar solo operaciones estandar y disponer de exportacion ONNX y CLI de inferencia, se puede incrustar en aplicaciones de escritorio o servidores sin dependencias de kernels personalizados.
- Procesamiento por lotes en servidor: al ser offline y no requerir tiempo real, se puede ejecutar en colas de trabajo nocturnas para reescalar bibliotecas completas de video.

## Benchmarks y rendimiento
Datos de evaluacion publicados en la model card (escena fija de validacion, stride 1, configuracion de lanzamiento con mezcla):

| Configuracion | LPIPS ↓ | RGB PSNR | tLP ↓ | Flicker ↓ |
|---|---|---|---|---|
| 2x_TNERVE_perceptual (tiempo real) | 0,2489 | 23,88 | 0,0142 | 0,120 |
| 2x_THEART_perceptual (este repo) | 0,1895 (−24 %) | 23,92 | 0,0134 | 0,101 |

T-NERVE mantiene mejores columnas de estabilidad con flujo optico (tOF 37,74 frente a 36,61), lo que refleja su punto de operacion en tiempo real que sacrifica percepcion por suavidad. T-HEART tiene 9 veces mas parametros y funciona en modo offline.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con ~16,6 M de parametros, la huella de pesos es reducida (decenas de MB en fp32) y la VRAM dominante depende de la resolucion de los 13 fotogramas de entrada.
- GPU recomendadas: no disponible; al ser un modelo pequeno y offline, es apto para GPU de consumo y profesionales.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna (RTX 3060 o superior), aunque no se publican cifras concretas.
- Opciones de despliegue: CLI de inferencia incluido, exportacion ONNX, libreria traiNNer-redux; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen/video).
- Latencia y throughput estimados: no disponible; el autor indica explicitamente que el modelo es offline y que se aceptan minutos por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Calidad (LPIPS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-HEART (este repo) | ~16,6 M | Temporal, offline, 13 fotogramas | 0,1895 (perceptual) | Apache-2.0 | Hugging Face |
| T-NERVE | 1,84 M | Temporal, tiempo real 720p | 0,2489 (perceptual) | No disponible en la informacion | Hugging Face (linea BODY) |
| 2x HEART | No disponible | Imagen unica (padre de T-HEART) | No disponible | No disponible en la informacion | Hugging Face (Phips/HEART) |

## Limitaciones y advertencias
- Modelo de primera generacion de la linea temporal BODY: el autor advierte de que cabe esperar mejoras, cambios y nuevas versiones.
- Disenado para uso offline: no es adecuado para tiempo real; requiere minutos por clip.
- Depende de ventanas de 13 fotogramas: el procesamiento debe respetar cortes de escena para evitar artefactos.
- Entrenado con degradaciones especificas (H.264 y ruido): su rendimiento fuera de ese dominio de degradacion no esta garantizado.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, codigo ni multilingues.
- Riesgo de alucinacion de detalle: como todo modelo de superresolucion perceptual, puede generar texturas plausibles pero no reales, especialmente en la variante perceptual.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (FlashVSR_Plus_Dataset, BODY-video-sr-compressed y BODY-video-sr-natural), tambien Apache-2.0 segun la model card.
- No se publican datos de sesgos, latencia ni requisitos de VRAM concretos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Phips/T-HEART
- Modelo padre 2x HEART: https://huggingface.co/Phips/HEART
- Dataset BODY-video-sr-compressed: https://huggingface.co/datasets/Phips/BODY-video-sr-compressed
- Dataset BODY-video-sr-natural: https://huggingface.co/datasets/Phips/BODY-video-sr-natural
- Ejemplos y videos de comparacion: https://huggingface.co/Phips/T-HEART/tree/main/examples
