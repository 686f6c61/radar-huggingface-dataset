# resoajoe/deepfake-face-nano

## Resumen

`deepfake-face-nano` es un clasificador de imágenes muy compacto (46.913 parámetros, 187 KB en formato ONNX) desarrollado por el usuario de Hugging Face `resoajoe`, orientado a la detección en tiempo real de rostros sintéticos generados por IA en flujos de vídeo WebRTC. Su enfoque se basa en un doble canal de análisis 2D-DCT sobre la componente de luminancia y el residuo cromático R-B, lo que permite identificar artefactos de frecuencia típicos de los generadores de difusión sin necesidad de modelos pesados de visión.

El modelo está pensado para despliegue en el borde (edge AI) y contextos de latencia mínima: el autor reporta una inferencia inferior a 1 ms por rostro, lo que lo hace apto para inspección en vivo dentro de llamadas o pipelines de vídeo. Se distribuye bajo licencia MIT y su repo ocupa 0,0 GB (esencialmente solo el fichero ONNX), lo que facilita su integración en aplicaciones ligeras.

Su relevancia actual reside en la combinación de tamaño mínimo y evaluación frente a recompresión JPEG agresiva (Q=75–95 al 50%), condiciones habituales en videollamadas reales. Es un componente de señal, no una prueba forense definitiva: el propio autor recomienda combinarlo con procedencia criptográfica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador de imágenes basado en características 2D-DCT (luma + residuo cromático R-B), exportado a ONNX |
| Parámetros totales | 46.913 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantización | No disponible (se distribuye en ONNX; el autor no detalla variantes cuantizadas) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (187 KB) |

## Arquitectura y entrenamiento

El modelo emplea un pipeline de extracción de características en el dominio de la frecuencia: aplica una transformada discreta del coseno 2D (2D-DCT) sobre dos canales —la luminancia y un residuo cromático calculado como R-B— y clasifica los coeficientes resultantes con una red de 46.913 parámetros. Esta doble vía busca capturar tanto artefactos de alta frecuencia en la textura como inconsistencias cromáticas introducidas por los generadores de difusión, y está diseñada para ser robusta frente a la recompresión JPEG típica de WebRTC.

El entrenamiento se realizó sobre retratos reales de CelebA disjuntos por sujeto frente a retratos sintéticos generados con `stabilityai/sd-turbo`. Según la model card, se aplicó recompresión JPEG al 50% con calidad Q=75–95 de forma idéntica a reales y sintéticos, endureciendo las condiciones de evaluación. Se reporta además transferencia zero-shot a un generador no visto durante el entrenamiento (`SimianLuo/LCM_Dreamshaper_v7`). No se detalla el número de tokens, el esquema de optimización ni si hubo fases de RLHF/DPO (no aplicables, en cualquier caso, a un clasificador de este tipo). No se mencionan innovaciones como decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación binaria de rostros como reales o generados por IA a partir de una imagen o recorte facial.
- Detección en tiempo real con latencia reportada inferior a 1 ms por inferencia en el dominio de despliegue previsto (edge).
- Robustez frente a recompresión JPEG (Q=75–95 al 50%), condición habitual en códecs de vídeo WebRTC.
- Transferencia zero-shot a generadores de difusión no vistos durante el entrenamiento (evaluada con LCM-Dreamshaper-v7).
- Mecanismo de rechazo ("refusal") que devuelve `unknown` ante rostros de menos de 64 px, desenfoque de movimiento intenso o puntuaciones en el rango [0,35, 0,65].
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imagen).

## Casos de uso

- Moderación en videollamadas WebRTC: integrar el ONNX en el pipeline de captura para marcar en tiempo real recortes faciales sospechosos, aprovechando la latencia inferior a 1 ms y la tolerancia a recompresión JPEG.
- Verificación de identidad en onboarding remoto: ejecutar el clasificador como filtro previo a un sistema de reconocimiento facial para descartar selfies o vídeos sintéticos antes de pasar a etapas más costosas.
- Protección de plataformas de chat con vídeo (tipo `4kChat`): inspeccionar frames a intervalos regulares y elevar alertas cuando la puntuación salga del rango de confianza.
- Filtrado en pipelines de curación de datasets: detectar imágenes sintéticas dentro de corpus de retratos antes de usarlas para entrenar otros modelos, reduciendo contaminación de datos.
- Análisis forense preliminar en dispositivos de borde: desplegar el modelo en cámaras, móviles o gateways con pocos recursos para una primera criba de material sospechoso, dejando el análisis profundo a herramientas posteriores.
- Complemento de sistemas de procedencia: combinarlo con firmas criptográficas (`resoa-sframe`) para añadir una señal independiente a la verificación de autenticidad de contenido en redes sociales o medios.
- Investigación sobre detección de deepfakes: usar el modelo como línea base ligera para comparar técnicas de análisis frecuencial frente a clasificadores más pesados.

## Benchmarks y rendimiento

Resultados reportados por el autor con recompresión JPEG al 50% (Q=75–95):

| Conjunto de evaluación | ROC-AUC | EER | AP | Mejor escalar simple (AUC / AP) |
|---|---|---|---|---|
| Generador visto (SD-Turbo, caras no vistas) | 0,9766 | 8,2% | 0,9729 | 0,7404 / 0,7687 |
| Zero-shot generador no visto (LCM-Dreamshaper-v7) | 0,9511 | 10,9% | 0,9606 | 0,8823 / 0,9000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (187 KB ONNX) más el coste de los buffers de entrada/salida; en la práctica, el modelo cabe en cualquier dispositivo con unos pocos MB de memoria disponible.
- GPU recomendadas: no requiere GPU; funciona en CPU, GPU integrada o NPU. En GPU dedicada (RTX 4090, A100, H100) la latencia sería dominada por el overhead de lanzamiento, no por el cómputo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en microcontroladores o DSP con runtime ONNX.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), WebGPU/ONNX Runtime Web para navegador, y en general cualquier runtime compatible con ONNX. No aplican vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: el autor reporta menos de 1 ms por inferencia en el escenario de despliegue previsto (edge); no se detallan cifras de throughput ni el hardware exacto de medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `deepfake-face-nano` | 46.913 | No aplica | 2D-DCT luma + residuo cromático, ONNX | MIT | Hugging Face |
| Clasificadores CNN de detección de deepfakes (p. ej. variantes tipo XceptionNet) | Decenas de millones | No aplica | CNN sobre píxeles | Variable | No disponible en la búsqueda |
| Modelos de visión-lenguaje para detección (p. ej. LLaVA-based detectors) | Miles de millones | Decenas de miles de tokens | VLM con prompt | Variable | No disponible en la búsqueda |

No disponible una comparativa cuantitativa directa con alternativas publicadas en la información proporcionada; la model card solo compara frente a "mejores escalares simples" (AUC/AP de características estadísticas triviales), no frente a otros modelos de detección.

## Limitaciones y advertencias

- Dominio de despliegue no validado: el autor indica explícitamente que los pipelines de face-swap en vivo (DeepFaceLive/Roop) y generadores propietarios (Midjourney, Flux) no se han probado.
- No debe usarse como prueba única: el autor recomienda combinarlo con procedencia criptográfica (`resoa-sframe`).
- Mecanismo de rechazo limitado: devuelve `unknown` en rostros menores de 64 px, con desenfoque de movimiento fuerte o con puntuaciones entre 0,35 y 0,65, lo que reduce la cobertura en condiciones reales adversas.
- Riesgo de sesgo: entrenado con retratos de CelebA y generadores concretos (SD-Turbo), por lo que la generalización a otras demografías, iluminaciones o generadores puede degradarse.
- Riesgo de alucinación/falsos positivos y negativos: con EER de 8,2–10,9% en las condiciones medidas, la tasa de error es no trivial para decisiones automatizadas.
- Licencia MIT: permite uso comercial sin restricciones, pero no exime de la responsabilidad sobre falsos positivos en aplicaciones sensibles (moderación, verificación de identidad).
- Metadatos incompletos: sin idiomas, sin detalles de cuantización ni de hardware de evaluación; el repo pesa 0,0 GB y no se listan ficheros adicionales de documentación o demo.
- Estado del proyecto: 0 descargas y 0 likes en el momento de la consulta, con creación y actualización el mismo día (2026-12-29); se trata de un lanzamiento muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/deepfake-face-nano
- Repositorio de procedencia criptográfica mencionado: https://github.com/resoajoe/resoa-sframe
- Generador visto en entrenamiento: https://huggingface.co/stabilityai/sd-turbo
- Generador usado para transferencia zero-shot: https://huggingface.co/SimianLuo/LCM_Dreamshaper_v7
