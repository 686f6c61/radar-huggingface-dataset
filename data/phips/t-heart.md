# Phips/T-HEART

## Resumen

T-HEART es un modelo de superresolución de vídeo temporal con factor de escala 2×, desarrollado por el usuario Phips y publicado bajo licencia Apache 2.0. Pertenece a la línea temporal BODY y se posiciona como la variante orientada a calidad (frente a T-NERVE, orientada a tiempo real), pensada para procesamiento offline donde el coste computacional por clip es aceptable a cambio de fidelidad y calidad perceptual. El modelo consume ventanas de 13 fotogramas consecutivos de baja resolución y devuelve el fotograma central en alta resolución.

Técnicamente, T-HEART reutiliza el tronco del modelo de imagen única 2x HEART (linaje HAT-iLN con atención de ventana RIB, exportable a ONNX) y añade un stem temporal que sustituye la primera convolución por una convolución sobre los 3·T canales apilados de la ventana. Cuenta con aproximadamente 16,6 millones de parámetros, lo que supone 9× el tamaño de T-NERVE (1,84 M), y se entrena sobre 225.867 pares de fotogramas del dataset FlashVSR_Plus_Dataset con un currículo de ventana T7→T13.

Su relevancia radica en que demuestra que, a igualdad de configuración de evaluación, un tronco temporal más grande mejora de forma medible la calidad perceptual (LPIPS 0,1895 frente a 0,2489 de T-NERVE, una reducción del 24 %) manteniendo la estabilidad temporal, lo que lo hace adecuado para restauración y reescalado de archivos de vídeo comprimido en flujos de postproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención de ventana (linaje HAT-iLN, RIB window attention) y stem temporal convolucional sobre ventana de 13 fotogramas |
| Parametros totales | ~16,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal de 13 fotogramas de entrada, salida de 1 fotograma central |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints en safetensors; exportación ONNX mencionada) |
| Idiomas soportados | no disponible (modelo de imagen/vídeo, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints EMA); exportable a ONNX |

## Arquitectura y entrenamiento

El tronco es el 2x HEART publicado, basado en la familia HAT-iLN con atención de ventana RIB y exportable a ONNX, sin modificaciones. La adaptación temporal sustituye `conv_first` por una única convolución sobre los 3·T canales de la ventana apilada, inicializada de forma que el fotograma central reproduce el comportamiento del HEART de imagen única (paso 0 ≡ HEART) y los vecinos arrancan a cero. El entrenamiento parte de ese warm-start y aplica un currículo de ventana T7→T13, que según la model card fue la única rama de investigación que superó el cribado (+0,077 dB PSNR, −0,0052 LPIPS, +1,02 dB en la métrica temporal tOF).

Los datos de entrenamiento son 225.867 pares de fotogramas del FlashVSR_Plus_Dataset (Apache 2.0). Se publican tres variantes: `fidelity` (charbonnier + FiDeSR detail α2, 150k iteraciones, máxima PSNR/SSIM), `perceptual` (añade LPIPS(Alex) 0,5 durante 40k iteraciones, recomendada por defecto) y `natural` (etapa light-diet con CRF suave y LPIPS 0,5, para fuentes ligeramente comprimidas y preservación de grano). No se empleó entrenamiento GAN en este nivel; la model card justifica la decisión remitiéndose a la evidencia de artefactos visibles en la escala de 1,84 M de T-NERVE y a la ausencia de una rama GAN entrenada a 16,6 M. La configuración de inferencia de release incorpora un blend adaptativo al movimiento que mezcla el resultado temporal con el renderizado estático de la misma ventana (T=1) mediante una rampa de diferencia de luminancia ajustada por escena, eliminando ghosting en contenido de tipo line-boil.

## Capacidades

- Superresolución de vídeo temporal 2×: recibe 13 fotogramas de baja resolución y genera el fotograma central en alta resolución.
- Superresolución de imagen única: el checkpoint es un HEART de un solo fotograma en la ruta T=1, por lo que puede usarse como upscaler estático.
- Eliminación de artefactos de compresión: la model card muestra reducción de blocking y banding en entradas H.264 con ruido.
- Preservación de detalle perceptual: recuperación de caras y texto con la variante perceptual.
- Estabilidad temporal: métricas de flicker y tLPIPS controladas mediante el blend adaptativo al movimiento.
- Exportación a ONNX para integración en pipelines de inferencia.
- Tres variantes de compromiso fidelidad/percepción/natural seleccionables según la fuente.
- No soporta tool calling, agentes, razonamiento multilingüe ni modalidades de texto o audio: es un modelo puramente image-to-image.

## Casos de uso

- Restauración de archivo audiovisual: reescalado offline de material comprimido a 2× con recuperación de estructura y reducción de blocking, aprovechando que el coste de minutos por clip es aceptable en digitalización de fondos.
- Postproducción y masterizado: upscaling de material de baja resolución antes de conformado final, usando la variante `fidelity` cuando se prioriza PSNR/SSIM y renderizado neutro.
- Mejora de metraje de vigilancia o cámaras de bajo bitrate: la ventana de 13 fotogramas permite explotar coherencia temporal para reconstruir detalle en secuencias con compresión agresiva.
- Limpieza de vídeo generado o recompreso para redes sociales: la variante `natural` preserva grano y evita el aspecto plástico en fuentes con CRF suave.
- Restauración de animación y contenido con line-boil: el blend adaptativo al movimiento elimina ghosting en líneas inestables manteniendo la ventaja temporal en planos tranquilos.
- Upscaling de fotogramas sueltos en pipelines de imagen: al ser un HEART en T=1, puede emplearse como superresolutor de imagen única dentro de flujos existentes.
- Preprocesado para modelos downstream: mejora de resolución previa a detección, segmentación o reconocimiento en pipelines de visión por computador sobre vídeo comprimido.

## Benchmarks y rendimiento

Resultados de la model card sobre el benchmark held-out (12 clips Apache 2.0, degradación alineada con entrenamiento, PSNR/SSIM en canal Y y LPIPS(Alex), ejecutado el 2026-12-10):

| Sistema | PSNR | SSIM | LPIPS |
|---|---|---|---|
| Bicubic 2x | 29,46 | 0,821 | 0,278 |
| T-HEART fidelity | 31,89 | 0,886 | 0,178 |
| T-HEART perceptual | 31,25 | 0,872 | 0,116 |
| T-HEART natural | 31,05 | 0,867 | 0,118 |
| T-NERVE fidelity (1,84 M) | 31,16 | 0,871 | 0,211 |
| T-NERVE perceptual (1,84 M) | 30,72 | 0,859 | 0,147 |

Comparativa de release (escena held-out fija, stride 1):

| Configuración | LPIPS ↓ | RGB PSNR | tLP ↓ | Flicker ↓ |
|---|---|---|---|---|
| 2x_TNERVE_perceptual | 0,2489 | 23,88 | 0,0142 | 0,120 |
| 2x_THEART_perceptual | 0,1895 | 23,92 | 0,0134 | 0,101 |

Auditoría temporal cruda (19 pares, stride 1):

| Variante | tOF | tLPIPS | E*warp | tLP | Flicker |
|---|---|---|---|---|---|
| fidelity (T13) | 37,62 | 0,0161 | 1,225 | 0,0140 | 0,101 |
| perceptual | 34,17 | 0,0221 | 1,836 | 0,0174 | 0,101 |
| natural | 33,37 | 0,0239 | 1,914 | 0,0190 | 0,101 |

Cadena de fidelidad en validación (c4c56 heavy diet):

| Etapa | Iteraciones | PSNR | SSIM | LPIPS |
|---|---|---|---|---|
| Currículo T7 | 75k | 32,65 | 0,8949 | 0,1945 |
| Fase T13 (release fidelity) | 75k | 32,14 | 0,8968 | 0,2008 |
| Etapa perceptual | 40k | 31,62 | 0,8850 | 0,1195 |
| Etapa natural (light diet) | 40k | 33,31 | 0,9104 | 0,1088 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~16,6 M de parámetros en fp32 el peso del modelo ronda los 66 MB, por lo que la VRAM vendrá dominada por las activaciones de la ventana de 13 fotogramas a resolución de trabajo.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) debería poder ejecutarlo, aunque el rendimiento a 720p/1080p no está documentado.
- Cabe en GPU consumer: sí, previsiblemente, dado el reducido número de parámetros, aunque no se especifican requisitos mínimos.
- Opciones de despliegue: exportación ONNX mencionada en la model card; librería de referencia traiNNer-redux. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo image-to-image).
- Latencia y throughput: no disponibles; el modelo se posiciona explícitamente como offline, con coste de minutos por clip aceptable.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | LPIPS (held-out) | PSNR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| T-HEART perceptual | ~16,6 M | Temporal 13 frames, offline | 0,116 | 31,25 | Apache 2.0 | Hugging Face |
| T-NERVE perceptual | 1,84 M | Temporal, tiempo real 720p | 0,147 | 30,72 | Apache 2.0 (línea BODY) | Hugging Face |
| Bicubic 2x | — | Interpolación | 0,278 | 29,46 | — | Referencia |
| 2x HEART (imagen) | ~16,6 M (tronco) | Imagen única | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los sistemas incluidos en la propia model card; no se dispone de datos de otros superresolutores temporales de la literatura en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en superresolución de vídeo/imagen: no procesa texto, audio ni tareas de razonamiento; no dispone de tool calling ni capacidades de agente.
- No se ha entrenado con GAN en esta escala, por lo que la nitidez percibida puede ser inferior a la de modelos con adversarial loss, a cambio de evitar artefactos.
- El blend adaptativo al movimiento permanece a peso 0 en todas las ventanas held-out; su comportamiento en regímenes de movimiento extremo no está validado más allá de la evidencia cualitativa.
- Riesgo de ghosting en contenido con movimiento muy rápido si se desactiva o mal ajusta el blend.
- El rendimiento está medido con una degradación alineada con el entrenamiento (H.264 + ruido); fuentes con degradaciones distintas pueden degradar los resultados.
- No hay información sobre sesgos, idiomas ni comportamiento en dominios fuera de la distribución de FlashVSR_Plus_Dataset.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del dataset de entrenamiento (FlashVSR_Plus_Dataset, Apache 2.0 según la model card).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phips/T-HEART
- Modelo base de imagen 2x HEART: https://huggingface.co/Phips/HEART
- Documento de hallazgos (FINDINGS.md) referenciado en la model card: https://huggingface.co/Phips/T-HEART/blob/main/FINDINGS.md
- Dataset de entrenamiento FlashVSR_Plus_Dataset: no disponible (enlace no incluido en la información proporcionada)
- Repositorio traiNNer-redux (librería): no disponible en la información proporcionada
