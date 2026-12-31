# resoajoe/zero-decode-dct-shield

## Resumen

zero-decode-dct-shield es un modelo de visión por computador para análisis forense de vídeo e imagen desarrollado por el usuario resoajoe. Su particularidad es que opera directamente sobre coeficientes DCT de bloques 8×8 de tramas I cuantizadas (en el espacio Y, Cb, Cr del códec), sin necesidad de decodificar la imagen a píxeles RGB. Esto reduce drásticamente el coste computacional en pipelines de análisis a gran escala.

Con apenas 47.187 parámetros y un peso ONNX de 188,5 KB, el modelo resuelve tres tareas forenses simultáneas en un único forward pass: detección de caras sintéticas (deepfake), detección de reescalado artificial (bicúbico 2×/3×/4×) y detección de manipulación de cuantización por macrobloque. Es relevante ahora porque demuestra que la detección forense en el dominio comprimido puede ser competitiva con la del dominio de píxeles a una fracción del coste: 0,179 ms por trama en CPU, 3,69 veces más rápido que la sola decodificación JPEG a píxeles.

Tags del repositorio: `vision`, `forensics`, `video-codec`, `dct`, `deepfake-detection`, `onnx`, `4kchat`. Licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo pequeño multi-cabeza sobre coeficientes DCT 8×8; detalles de capas no publicados) |
| Parámetros totales | 47.187 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por trama, no texto) |
| Tipos de cuantización | No disponible (artefacto ONNX de 188,5 KB; no se detallan cuantizaciones alternativas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una red neuronal pequeña (47.187 parámetros) empaquetada como ONNX de 188,5 KB que consume bloques DCT 8×8 cuantizados de tramas I en los componentes Y, Cb y Cr. No se han publicado detalles sobre la topología interna (número de capas, tipo de bloques convolucionales o fully connected) ni sobre el dataset exacto de entrenamiento.

La model card indica que la cabeza `synthetic_face` fue entrenada y evaluada sobre imágenes generadas con SD-Turbo y LCM, y que la evaluación en SDXL-Turbo constituye una prueba de generalización a un generador no visto, obteniendo 0,9978 ROC-AUC sin decodificación a píxeles. No se mencionan fases de RLHF/DPO (no aplican en este tipo de modelo), ni datos como número de tokens o composición del dataset.

## Capacidades

- Detección de caras sintéticas (deepfake) directamente sobre bloques DCT cuantizados: ROC-AUC 0,9980 en generadores vistos (SD-Turbo, LCM) y 0,9978 en SDXL-Turbo no visto.
- Detección de reescalado artificial (bicúbico 2×/3×/4× frente a resolución nativa): ROC-AUC 0,9449, EER 12,25 %, AP 0,9124.
- Detección de manipulación de cuantización de macrobloque (cuantización agresiva frente a limpia): ROC-AUC 1,0000, EER 0,00 %, AP 1,0000.
- Inferencia sin decodificación a píxeles: consume las salidas cuantizadas del códec (Y, Cb, Cr en bloques 8×8).
- Multi-tarea en un único modelo: las tres cabezas se ejecutan sobre la misma representación DCT.
- Inferencia en CPU muy rápida: 0,179 ms por trama.
- Paridad numérica con la implementación de referencia: ONNX parity 3,34e-06.

No hay indicación de soporte de tool calling, agentes, razonamiento multi-paso, capacidades conversacionales ni visión general (clasificación de imágenes arbitrarias).

## Casos de uso

- Moderación de contenido en plataformas de vídeo: el modelo puede aplicarse a las tramas I ya cuantizadas de un flujo de vídeo sin decodificar a píxeles, reduciendo el coste de filtrar caras sintéticas en miles de horas de contenido.
- Detección de deepfakes en pipelines de verificación de identidad: al operar sobre coeficientes DCT, puede insertarse como primer filtro económico en un servicio de comprobación de vídeos de usuario antes de pasar a clasificadores más caros.
- Auditoría de reescalado y calidad en CDN de imágenes: las cabezas `fake_upscale` permiten marcar imágenes reescaladas artificialmente (2×/3×/4×) sin recomputar sobre RGB, útil para políticas de contenido y catálogos.
- Análisis forense de manipulación de compresión: la cabeza `codec_macroblock` (ROC-AUC 1,0000) sirve para detectar recompresiones o cuantizaciones anómalas en cadenas de custodia de material audiovisual.
- Clasificación rápida en dispositivos de borde: con 47.187 parámetros y 0,179 ms por trama en CPU, cabe en Raspberry Pi o CPUs de servidor sin GPU para análisis de flujos en tiempo real.
- Pipeline de ingesta en sistemas de vídeo vigilancia: el modelo puede anotar telemetría forense por trama I al vuelo en el servidor de códec, sin añadir un decodificador RGB adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card (todas las métricas en el dominio DCT cuantizado 8×8):

| Cabeza / tarea | ROC-AUC | EER | AP |
|---|---:|---:|---:|
| `synthetic_face` (SD-Turbo + LCM vistos) | 0,9980 | 3,50 % | 0,9982 |
| `synthetic_face` (SDXL-Turbo no visto, zero-decode) | 0,9978 | 2,00 % | 0,9978 |
| `fake_upscale` (bicúbico 2×/3×/4× frente a nativo) | 0,9449 | 12,25 % | 0,9124 |
| `codec_macroblock` (cuantización agresiva frente a limpia) | 1,0000 | 0,00 % | 1,0000 |

Latencia publicada: 0,179 ms por trama en CPU, frente a 0,661 ms de la decodificación JPEG a píxeles (3,69× más rápido). Paridad ONNX: 3,34e-06. No se publican comparativas frente a otros modelos forenses en la información disponible.

## Requisitos de hardware

- VRAM estimada: despreciable; el artefacto ONNX ocupa 188,5 KB y el modelo tiene 47.187 parámetros, por lo que cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU. Funciona en CPU; en GPU (A100, H100, RTX 4090, RTX 3060, etc.) sería innecesaria salvo para lotes muy grandes.
- Cabe en cualquier GPU de consumo y en hardware de borde (Raspberry Pi, Jetson, CPUs de servidor) dada su huella mínima.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en CPU o CUDA; se puede integrar en servidores de transcodificación o pipelines de códec. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia publicada: 0,179 ms por trama en CPU. Throughput estimado a partir de la latencia: aproximadamente 5.500 tramas por segundo por hilo en CPU (cálculo derivado, no publicado por el autor).

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la información proporcionada. Como referencia cualitativa, los clasificadores forenses de deepfake típicos operan sobre píxeles RGB y suelen tener varios millones de parámetros, pero no se han aportado cifras concretas para construir una tabla. No disponible.

## Limitaciones y advertencias

- El modelo solo opera sobre coeficientes DCT cuantizados de tramas I; no está pensado para tramas P/B ni para vídeo sin códec de bloques 8×8.
- Rendimiento en `fake_upscale` notablemente inferior al resto (EER 12,25 %), por lo que no es fiable como único detector para reescalado.
- Generalización a generadores distintos de SDXL-Turbo no verificada: solo se ha probado con SD-Turbo, LCM y SDXL-Turbo.
- No se publican detalles de arquitectura, dataset de entrenamiento ni sesgos conocidos; la ausencia de información impide evaluar robustez frente a compresión adaptativa o códecs no JPEG-like.
- Riesgo de falsos positivos/negativos derivado de la cuantización agresiva del propio vídeo: la cabeza `codec_macroblock` puede confundir manipulación intencional con compresión legítima.
- Licencia MIT: permite uso comercial sin restricciones relevantes, siempre que se mantenga el aviso de copyright.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de adopción ni mantenimiento por parte de la comunidad.
- No soporta texto ni multimodalidad general; las etiquetas `4kchat` del repositorio no se traducen en capacidades conversacionales documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/zero-decode-dct-shield
- No se han encontrado enlaces adicionales (papers, blogs, repos, demos) en la información proporcionada.
