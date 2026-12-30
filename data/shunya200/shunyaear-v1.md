# ShUnYA200/ShunyaEar-v1

## Resumen

ShunyaEar-v1 es un clasificador de eventos sonoros (audio tagging) compacto de 926 354 parámetros (3,71 MB en ONNX FP32), desarrollado por el usuario ShUnYA200 como parte del stack offline Shunya Studio (repositorio Shunya-Suite). Resuelve la detección y etiquetado de 50 clases de sonidos ambientales y acústicos del dataset ESC-50, sin depender de PyTorch en inferencia: se ejecuta sobre NumPy más ONNX Runtime en CPU.

El modelo se entrenó íntegramente desde cero sobre ESC-50 (1 600 clips de entrenamiento, sin preentrenamiento en AudioSet), lo que lo sitúa en una categoría de modelos muy ligeros orientados a despliegue en entornos con recursos limitados o sin GPU. Su relevancia actual radica en la combinación de tamaño mínimo, licencia permisiva (Apache 2.0) y velocidad de inferencia: 3,97 ms por clip de 5 segundos en un MacBook Air M4 con un hilo de CPU, es decir, unas 1 261 veces más rápido que tiempo real.

La arquitectura concreta no está detallada en la información disponible; la model card solo indica que es un modelo de clasificación de audio exportado a ONNX, con pipeline `audio-classification` y etiqueta `audio-tagging`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de audio en ONNX; estructura interna no detallada) |
| Parametros totales | 926 354 (3,71 MB en FP32 ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio de 5,0 s por clip) |
| Tipos de cuantizacion | No disponible (se distribuye en FP32 ONNX) |
| Idiomas soportados | No aplica (modelo de audio); idiomas no disponibles |
| Licencia | Apache 2.0 (código y pesos) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna (tipo de red, capas, extractor de características). Sí indica que el modelo tiene 926 354 parámetros, pesa 3,71 MB en FP32 ONNX y se ejecuta sin PyTorch mediante NumPy y ONNX Runtime en CPU. El pipeline declarado es `audio-classification` y las etiquetas incluyen `audio-tagging`, `sound-event-detection`, `esc50` y `onnx`.

El entrenamiento se realizó al 100 % desde cero sobre ESC-50, con cero preentrenamiento en AudioSet, usando 1 600 clips de entrenamiento. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, algo esperable en un clasificador de audio. La evaluación se hizo sobre el split oficial Fold-5 de ESC-50 (n = 400 clips, 50 clases), con una precisión Top-1 de 71,75 % y Top-5 de 91,75 %, frente al 81,3 % de precisión humana citada por los autores y un azar aleatorio del 2,0 %. La diferencia máxima entre la inferencia en PyTorch y en ONNX es de 1,67e-06.

## Capacidades

- Clasificación de eventos sonoros en 50 clases de ESC-50, entre ellas `crying_baby`, `laughing`, `coughing`, `clapping`, `siren`, `car_horn`, `glass_breaking`, `door_wood_knock`, `keyboard_typing`, `rain`, `thunderstorm`, `dog`, `cat`, `footsteps`, `clock_alarm` y `vacuum_cleaner`.
- Audio tagging con devolución de Top-K etiquetas y nivel de confianza (`tag_file` con `top_k`, `top_event` y `confidence`).
- Inferencia offline en CPU pura (NumPy + ONNX Runtime), sin dependencia de PyTorch ni de GPU.
- Procesamiento rápido de clips de 5,0 s con throughput muy superior al tiempo real (3,97 ms por clip en MacBook Air M4 con 1 hilo de CPU).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto; no es un modelo de lenguaje.
- No dispone de modo de visión, audio generativo ni salida de texto libre.

## Casos de uso

- Monitorización acústica de seguridad en interiores: detectar `glass_breaking`, `siren` o `door_wood_knock` en flujos de audio continuos segmentados en ventanas de 5 s; el modelo es adecuado por su tamaño de 3,71 MB y su ejecución en CPU sin GPU.
- Sistemas de domótica y hogar conectado: identificar eventos como `clock_alarm`, `vacuum_cleaner` o `coughing` en un dispositivo embebido con CPU de bajo consumo, aprovechando la inferencia en ONNX Runtime.
- Clasificación de sonidos ambientales para estudios de biodiversidad o urbanismo: etiquetar grabaciones de campo en las 50 clases de ESC-50 (incluidas `rain`, `thunderstorm`, `dog`, `cat`, `footsteps`) en pipelines por lotes sobre CPU.
- Filtrado y triaje de grandes archivos de audio: preetiquetar miles de clips de 5 s a 3,97 ms por clip para priorizar revisiones humanas, usando la confianza Top-1 y Top-5.
- Asistentes de accesibilidad para personas con discapacidad auditiva: notificar eventos acústicos relevantes (`crying_baby`, `siren`, `car_horn`) en tiempo real desde un móvil o un mini-PC con CPU.
- Automatización de control de calidad en entornos industriales o de oficina: detectar `keyboard_typing`, `clapping` o `footsteps` como señales de actividad en grabaciones de 5 s sin requerir infraestructura GPU.
- Prototipado educativo e investigación en audio: experimentar con un modelo de 926 354 parámetros entrenado solo con ESC-50, reproducible y con licencia Apache 2.0, como línea base para comparar con clasificadores más grandes.

## Benchmarks y rendimiento

Evaluación sobre el split oficial Fold-5 de ESC-50 (n = 400 clips, 50 clases, azar aleatorio = 2,0 %):

| Metrica | Valor | Referencia |
|---|---|---|
| Precisión Top-1 | 71,75 % | Humano: 81,3 %; azar: 2,0 % |
| Precisión Top-5 | 91,75 % | No disponible |
| Parametros | 926 354 | — |
| Tamano FP32 ONNX | 3,71 MB | — |
| Latencia por clip de 5,0 s | 3,97 ms (MacBook Air M4, 1 hilo de CPU) | 1 261× tiempo real |
| Diferencia maxima PyTorch vs ONNX | 1,67e-06 | — |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo ocupa 3,71 MB en FP32 ONNX y requiere muy poca memoria adicional para los buffers de entrada.
- GPU recomendadas: ninguna necesaria; el despliegue documentado es en CPU. Cualquier GPU compatible con ONNX Runtime serviría, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier equipo consumer, incluidos portátiles y dispositivos embebidos, al ejecutarse en CPU con 1 hilo (probado en MacBook Air M4).
- Opciones de despliegue: ONNX Runtime con NumPy (documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,97 ms por clip de 5,0 s en MacBook Air M4 con 1 hilo de CPU, equivalente a 1 261× tiempo real. No hay datos para otras plataformas.
- Dependencias de ejecución: `numpy`, `onnxruntime`, `soundfile` y `huggingface_hub`.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, el propio modelo cita la precisión humana en ESC-50 (81,3 %) como techo de referencia, pero no se ofrecen métricas de otros clasificadores de eventos sonoros.

| Modelo | Parametros | Contexto/entrada | Top-1 ESC-50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShunyaEar-v1 | 926 354 | Clip de 5,0 s | 71,75 % (Fold-5) | Apache 2.0 | Hugging Face (ONNX) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Precisión Top-1 de 71,75 %, unos 9,5 puntos por debajo de la precisión humana citada (81,3 %); el margen de error es relevante para aplicaciones críticas.
- Entrenado únicamente con 1 600 clips de ESC-50 y sin preentrenamiento en AudioSet: es probable una capacidad de generalización limitada a dominios acústicos distintos de los del dataset.
- Restringido a las 50 clases de ESC-50; cualquier sonido fuera de ese conjunto se forzará a una de esas etiquetas, con riesgo de falsos positivos.
- La arquitectura interna no está documentada, lo que dificulta auditar el comportamiento o reproducir el entrenamiento.
- No hay información sobre sesgos del dataset ni sobre el rendimiento en condiciones de ruido, micrófonos reales o grabaciones de duración distinta a 5,0 s.
- No se han publicado métricas en GPU ni en otras plataformas distintas de la MacBook Air M4 citada.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo no incluye garantías ni documentación sobre cumplimiento regulatorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShUnYA200/ShunyaEar-v1
- Repositorio Shunya-Suite: https://github.com/Shunya2003/Shunya-Suite
- Dataset ESC-50 (referenciado en la model card): no se proporciona enlace directo en la información disponible
- Paper o blog adicional: no disponible
