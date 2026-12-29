# resoajoe/talkcodec-50k

## Resumen

talkcodec-50k es un códec neuronal de ultra-bajo bitrate orientado a vídeo de talking-head, desarrollado por el usuario resoajoe y publicado en Hugging Face bajo licencia Apache 2.0. Su funcionamiento se basa en transmitir una única keyframe de referencia seguida de 64 bytes por fotograma que codifican 10 keypoints 2D aprendidos de forma no supervisada y sus Jacobianos afines locales cuantizados a int8. La reconstrucción del movimiento se realiza mediante un decodificador ONNX de 715 KB que aplica feature warping sobre la referencia.

Está pensado como mecanismo de respaldo (fallback) para el sistema propietario `4kChat` en escenarios de conectividad degradada, concretamente por debajo de 120 kbps de ancho de banda ascendente, donde H.264 o AV1 producen congelados o macrobloques. El códec reporta 26,28 kbps en bruto y 49,51 kbps cuando se añade `resoa-sframe` (PQ E2EE más procedencia Merkle) a 30 fps.

Su relevancia actual reside en la combinación de bitrate extremadamente bajo con latencia de decodificación muy reducida (2,222 ms en GPU), lo que habilita casos de uso en el edge y en comunicaciones WebRTC con recursos de red críticos. No obstante, se trata de un prototipo de investigación v1 entrenado sobre warps sintéticos de movimiento facial aplicados a retratos reales, no sobre vídeo webcam de VoxCeleb2, y el propio autor recomienda un fine-tuning antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal de keypoints 2D con feature warping y Jacobianos afines locales; decodificador ONNX de 715 KB |
| Parametros totales | no disponible (repo de 0,0 GB; el decodificador ocupa 715 KB en ONNX) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vídeo; ventana evaluada de 30 fotogramas a 30 fps) |
| Tipos de cuantizacion | Keypoints y Jacobianos cuantizados a int8; ONNX con modelos cuantizados |
| Idiomas soportados | no disponible (modelo de visión/vídeo, no multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El códec emplea un esquema de compresión neuronal de vídeo basado en keypoints: se transmite una keyframe de referencia y, para cada fotograma posterior, 64 bytes que contienen 10 keypoints 2D aprendidos de forma no supervisada junto con sus Jacobianos afines locales de 2×2 cuantizados a int8. La reconstrucción se ejecuta con un decodificador ONNX de 715 KB que realiza feature warping sobre la keyframe de referencia, generando movimiento facial suave y continuo.

El entrenamiento se realizó sobre warps sintéticos de movimiento facial sobre retratos reales, según indica la model card. No se documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, dado que se trata de un modelo de visión/vídeo. El dominio de evaluación comprende 10 secuencias de talking-head de 30 fotogramas, con sujetos disjuntos respecto al entrenamiento, a resolución 128×128 y 30 fps, con movimiento de cabeza suave y articulación local de boca y mandíbula. El propio autor advierte que el prototipo v1 no fue entrenado sobre vídeo webcam real de VoxCeleb2.

## Capacidades

- Reconstrucción de movimiento de talking-head de forma continua mediante warping de keypoints 2D sobre una keyframe.
- Codificación de 64 bytes por fotograma (10 keypoints más Jacobianos affines locales a int8).
- Decodificación en ONNX con latencias de 2,222 ms en GPU y 54,06 ms en CPU.
- Integración con `resoa-sframe` para PQ E2EE y procedencia Merkle (bitrate resultante de 49,51 kbps).
- Compatibilidad con flujos WebRTC como códec de respaldo en condiciones de ancho de banda crítico.
- Activación controlada por umbral de bitrate (< 120 kbps) y política de refresco de keyframe en cortes de escena, yaw de cabeza superior a 35° o oclusión de manos sobre el rostro.
- Sin capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión general fuera del dominio de talking-head.

## Casos de uso

- Videollamadas WebRTC en redes móviles degradadas: por debajo de 120 kbps de uplink, H.264 o AV1 producen congelados y macrobloques; talkcodec-50k mantiene movimiento facial continuo con 26,28 kbps en bruto y decodificación de 2,22 ms en GPU.
- Kioscos y terminales de atención en el edge: al requerir solo 715 KB de modelo ONNX y decodificación de 54 ms en CPU, puede ejecutarse sin GPU en dispositivos con recursos muy limitados.
- Comunicaciones con privacidad reforzada: la combinación con `resoa-sframe` añade cifrado PQ extremo a extremo y procedencia Merkle por 49,51 kbps, adecuada para entornos donde se exige trazabilidad criptográfica del flujo.
- Teleasistencia en zonas rurales o con cobertura móvil intermitente: el uso de 64 bytes por fotograma reduce drásticamente el consumo de datos, permitiendo sesiones de talking-head prolongadas sobre enlaces de baja calidad.
- Monitoreo biométrico remoto de bajo coste: la política de refresco de keyframe ante cortes de escena y yaw superior a 35° permite mantener identidad facial estable durante la sesión sin reenviar vídeo completo.
- Prototipado de códecs neuronales de vídeo: al ser ONNX y Apache 2.0, sirve como base reproducible para experimentar con feature warping de keypoints en pipelines propios.
- Evaluación comparativa de códecs en condición de bitrate extremo: el artículo reporta comparación directa frente a libx264 y libsvtav1 a ~40 kbps, útil para estudios de rendimiento en régimen ultra-bajo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 10 secuencias de talking-head de 30 fotogramas, con sujetos disjuntos y resolución 128×128 a 30 fps:

| Codec | Bitrate medido | Inter-Frame RGB-PSNR | Latencia de decodificación |
|---|---|---|---|
| talkcodec-50k (tokens int8, ONNX de 715 KB) | 26,28 kbps (49,51 kbps con PQ E2EE) | 22,61 dB | 2,222 ms en GPU / 54,06 ms en CPU |
| H.264 (libx264, objetivo 40k) | 57,28 kbps | 33,93 dB | ASIC de hardware |

La conclusión documentada es un ahorro de bitrate de aproximadamente 2,18× frente a libx264 en la misma prueba, a cambio de una penalización de 11,32 dB en PSNR. No se han publicado resultados de benchmarks en otras tareas (MMLU, HumanEval, GSM8K, etc.) por tratarse de un códec de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el decodificador ONNX ocupa 715 KB y las cuantizaciones a int8 reducen la huella, pero el autor no desglosa memoria en función de la resolución o del batch.
- GPU recomendadas: la model card reporta 2,222 ms de latencia en GPU sin especificar modelo; no se da lista de GPUs recomendadas (no disponible).
- Cabe en GPU de consumo: sí, con gran margen, dado el tamaño de 715 KB del decodificador; no se confirma modelo concreto en la información disponible.
- Opciones de despliegue: ONNX; soporte de WebRTC con activación por umbral de bitrate y refresco de keyframe. vLLM, llama.cpp, Ollama y TGI no aplican a este códec.
- Latencia y throughput estimados: 2,222 ms por fotograma en GPU y 54,06 ms en CPU; bitrate de 26,28 kbps en bruto (49,51 kbps con `resoa-sframe`).

## Comparativa con modelos similares

| Modelo | Tipo | Bitrate | PSNR inter-frame | Latencia de decodificación | Licencia |
|---|---|---|---|---|---|
| talkcodec-50k | Códec neuronal de keypoints 2D, ONNX | 26,28 kbps (49,51 kbps con PQ E2EE) | 22,61 dB | 2,222 ms GPU / 54,06 ms CPU | Apache 2.0 |
| H.264 (libx264) | Códec clásico | 57,28 kbps a objetivo 40k | 33,93 dB | ASIC de hardware | Patentes H.264 aplicables |
| libsvtav1 | Códec clásico AV1 | comparado a ~40 kbps (resultado no facilitado) | no disponible | no disponible | Licencia AV1 (Royalty-free con condiciones) |

No se publican resultados comparativos frente a otros códecs neuronales de talking-head en la información disponible.

## Limitaciones y advertencias

- Prototipo de investigación v1 entrenado sobre warps sintéticos aplicados a retratos reales, no sobre vídeo webcam real de VoxCeleb2; el autor recomienda fine-tuning antes de producción.
- Calidad reducida ante giros de cabeza fuera de plano extremos (yaw superior a 35°), oclusiones por manos sobre el rostro y fondos complejos.
- Penalización de 11,32 dB en inter-frame RGB-PSNR frente a H.264 en las pruebas del autor.
- Requiere política de fallback: activación solo por debajo de 120 kbps de uplink y refresco obligatorio de keyframe ante cortes de escena, giros grandes u oclusiones.
- Resolución de entrenamiento y evaluación limitada a 128×128; comportamiento a resoluciones superiores no documentado.
- No soporta texto, código, tool calling ni idiomas; es exclusivamente un códec de vídeo de talking-head.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios, sin garantía; no aplican restricciones adicionales más allá de las obligatorias de la licencia.
- Repositorio con 0 descargas y 0 likes al momento de la ficha, tamaño de 0,0 GB y sin actualizaciones posteriores a la creación; no se ha publicado documentación sobre composición de dataset, tokens de entrenamiento ni proceso de RLHF/DPO.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/talkcodec-50k
- No se han encontrado otros enlaces a papers, blogs, repositorios o demos en la información disponible.
