# resoajoe/deepfake-face-nano-v2

## Resumen
deepfake-face-nano-v2 es un modelo de visión muy compacto (46.913 parámetros, fichero ONNX de 187,6 KB) desarrollado por el usuario resoajoe para la detección de rostros deepfake en vídeo, con un enfoque explícito en llamadas de vídeo en directo sobre WebRTC. Es una actualización directa de resoajoe/deepfake-face-nano (v1), endurecida contra las condiciones reales de compresión de vídeo H.264 (libx264 CRF 22–34) que degradan las señales forenses de los generadores de caras sintéticas.

El modelo está pensado para integrarse en 4kChat como un clasificador de un solo fotograma ("drop-in") que funcione en CPU con una latencia declarada de 0,09 ms por fotograma, lo que permite ejecutar el análisis forense a la tasa de fotogramas de una videollamada sin GPU ni infraestructura adicional. Su relevancia actual radica en que la mayoría de detectores de deepfake entrenados sobre imágenes limpias pierden precisión cuando el flujo pasa por codificadores con pérdida como H.264 o JPEG; v2 se evalúa precisamente bajo esas condiciones.

La información pública del repositorio de Hugging Face es mínima: no hay pipeline asignado, no consta lista de idiomas, el repositorio ocupa 0,0 GB y no se documenta la arquitectura de la red neuronal más allá del binario ONNX. La evaluación proporcionada por el autor presenta métricas claras en varios escenarios, descritos como "zero-shot estrictamente no visto".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de visión exportada a ONNX; arquitectura interna no disponible |
| Parámetros totales | 46.913 (187,6 KB en ONNX) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por fotograma; sin ventana de contexto de texto) |
| Tipos de cuantización | No disponible (se distribuye un ONNX optimizado de 187,6 KB) |
| Idiomas soportados | No disponibles (tarea de visión; etiquetas de salida presumiblemente en inglés: REAL/FAKE/UNCERTAIN, no confirmado) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada | Fotograma de vídeo (rostro); resolución y preprocesado no disponibles |
| Paridad ONNX declarada | 4,08e-06 (respecto a la referencia no documentada) |
| Latencia declarada | 0,09 ms por fotograma en CPU |

## Arquitectura y entrenamiento
No se dispone de detalles sobre la arquitectura interna de la red (tipo de capas, cabezales, mecanismo de atención o clasificación). Lo que sí consta es el artefacto final: un modelo ONNX de 46.913 parámetros y 187,6 KB que opera sobre fotogramas individuales de vídeo y está endurecido específicamente para vídeo WebRTC codificado con libx264 (CRF 22–34), se supone que mediante aumento de datos con degradaciones de compresión equivalentes.

Tampoco se documenta el conjunto de entrenamiento (número de imágenes, identidades, generadores empleados) ni si hubo fases de ajuste con RLHF/DPO (no aplicable en un clasificador de visión). El autor declara una evaluación "zero-shot honesta" sobre caras de CelebA estrictamente no vistas y sobre SDXL-Turbo estrictamente no visto, sin fotogramas negros, y compara los resultados con el baseline v1. Además, describe una política de rechazo (abstención) que devuelve UNCERTAIN en la banda de probabilidad 0,35–0,65 o cuando el modelo complementario camera-health-nano-v2 detecta artefactos de macrobloque o desenfoque por desenfoque de foco.

## Capacidades
- Clasificación forense de rostros en fotogramas de vídeo: distingue caras reales de caras generadas por modelos de difusión (SD-Turbo, LCM, SDXL-Turbo).
- Robustez explícita a compresión H.264 de WebRTC (libx264, CRF 22–34) y a JPEG con calidad 75–95.
- Salida con abstención: el modelo puede emitir UNCERTAIN en lugar de forzar una decisión, algo poco común en clasificadores binarios.
- Integración declarada con camera-health-nano-v2 para descartar fotogramas degradados (macrobloques, desenfoque) antes de decidir.
- Inferencia en CPU extremadamente rápida (0,09 ms por fotograma), adecuada para procesar vídeo en tiempo real.
- Emparejamiento recomendado con resoa-sframe, un esquema de firma criptográfica de fotogramas, para autenticación de llamadas.
- No tiene capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes: es exclusivamente un modelo de visión para clasificación.

## Casos de uso
- Moderación de videollamadas en 4kChat: el modelo se ejecuta en el cliente o en el servidor sobre cada fotograma recibido, a 0,09 ms por fotograma en CPU, para marcar caras sintéticas durante la llamada sin impactar la latencia interactiva.
- Verificación de identidad en onboarding remoto: como primera capa de detección en flujos de KYC, la salida UNCERTAIN permite escalar los casos dudosos (banda 0,35–0,65) a revisión humana en lugar de bloquear automáticamente.
- Detección de suplantación en atención al cliente con vídeo: aplicado al flujo WebRTC de un centro de contacto, aprovecha el entrenamiento sobre compresión libx264 para mantener la precisión pese a la recompresión del operador.
- Análisis forense de material aportado por terceros: sirve para triaje rápido de lotes de capturas de vídeo distribuidas como JPEG (Q=75–95), donde el modelo declara EER del 3,75% sobre SDXL-Turbo no visto.
- Blindaje anti-suplantación junto con resoa-sframe: la firma criptográfica de fotogramas responde a la autenticidad de la fuente y el modelo a la autenticidad del rostro; juntos cubren manipulación de contenido y manipulación de señal.
- Despliegue embebido o en navegador: al ser un ONNX de 187,6 KB, cabe en entornos con recursos muy limitados (terminales móviles, navegadores con ONNX Runtime Web o dispositivos de borde) donde un detector de deepfake convencional no sería viable.
- Filtro previo a revisión humana en plataformas de contenido: reduce el volumen de fotogramas que revisan moderadores descartando automáticamente los casos con confianza alta y derivando solo los inciertos.

## Benchmarks y rendimiento
Datos de la model card del autor (evaluación descrita como zero-shot sobre identidades y generadores no vistos; no hay resultados de terceros):

| Condición de evaluación | ROC-AUC v2 | EER v2 | AP v2 |
|---|---:|---:|---:|
| Multi-generador visto (SD-Turbo + LCM) bajo libx264 CRF 24–32 | 0,9897 | 4,00% | 0,9914 |
| SDXL-Turbo estrictamente no visto bajo libx264 CRF 24–32 | 0,9856 | 5,25% | 0,9859 |
| SDXL-Turbo estrictamente no visto bajo JPEG Q=75–95 | 0,9897 | 3,75% | 0,9893 |
| Baseline v1 sobre SDXL-Turbo no visto bajo libx264 CRF 24–32 | 0,9408 | 12,75% | 0,9342 |

| Métrica de inferencia | Valor |
|---|---|
| Latencia por fotograma (CPU) | 0,09 ms |
| Paridad numérica ONNX | 4,08e-06 |
| Tamaño del artefacto | 187,6 KB / 46.913 parámetros |

## Requisitos de hardware
- VRAM para inferencia: no aplica; el autor destaca ejecución en CPU y el modelo mide 187,6 KB, por lo que cabe en memoria RAM ordinaria o en memoria de cliente web.
- GPU recomendadas: ninguna es necesaria; cualquier GPU puede ejecutar el grafo ONNX, pero el autor no aporta cifras de rendimiento en GPU.
- GPU de consumo: cabe de sobra en cualquier GPU de consumo, así como en CPU sin aceleración, y en dispositivos de borde o navegadores mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU o Web), integración directa en el pipeline de 4kChat; vLLM, llama.cpp, Ollama o TGI no son aplicables porque el modelo no es un LLM.
- Latencia y throughput: 0,09 ms por fotograma en CPU según el autor (equivalente a más de 10.000 fotogramas por segundo en un solo hilo, cifra no verificada de forma independiente).

## Comparativa con modelos similares
Los detectores de deepfake de código abierto habituales (por ejemplo, clasificadores basados en EfficientNet/ResNet de decenas de millones de parámetros o los clasificadores de la familia DeepFakeDetection) no disponen de datos de benchmark públicos en la información proporcionada para comparar en igualdad de condiciones. La única comparación documentada es con el propio baseline v1, que aparece en la tabla de benchmarks. Por tanto:

| Modelo | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| deepfake-face-nano-v2 | 46.913 | No aplica (por fotograma) | MIT | ONNX en Hugging Face (repo vacío: 0,0 GB declarados) |
| deepfake-face-nano (v1) | No disponible | No aplica | MIT (según el enlace) | Hugging Face |
| Detector basado en EfficientNet-B0 (referencia sintética del fabricante) | ~5,3 M | No aplica | MIT | No disponible en la información proporcionada |
| Detector basado en ResNet-50 (referencia sintética del fabricante) | ~25,6 M | No aplica | MIT | No disponible en la información proporcionada |

Nota: las dos últimas filas se incluyen solo como referencia hacia modelos de la misma categoría descritos en la información, pero no se han emparejado en igualdad de condiciones; la comparativa de rendimiento con ellos está "no disponible".

## Limitaciones y advertencias
- Modelo de 46.913 parámetros: su naturaleza compacta sugiere una capacidad de generalización limitada fuera de las condiciones de compresión simuladas; el autor solo acredita resultados frente a SD-Turbo, LCM y SDXL-Turbo, y no hay datos frente a otros generadores (Flux, video-diffusion, GANs de caras de alta fidelidad).
- Evaluación autoinformada por el autor: no hay benchmarks independientes, ni reproducción pública, ni descripción de la partición de evaluación.
- El repositorio de Hugging Face aparece con tamaño de 0,0 GB, sin pipeline ni datos de idiomas: el artefacto ONNX puede no estar realmente publicado o la metadata no estar sincronizada; conviene verificar los ficheros antes de depender de él.
- Sin ficha de riesgos de sesgo: no se documenta el sesgo de género, edad o tono de piel del entrenamiento; los clasificadores de deepfake suelen degradarse en rostros no presentes en el dataset de entrenamiento.
- Riesgo de falsos positivos y negativos: con EER del 4–5,25% en las condiciones declaradas, un pipeline de producción debería mantener la banda UNCERTAIN (0,35–0,65) y no decidir automáticamente.
- La abstención depende de un segundo modelo (camera-health-nano-v2) cuyos parámetros, licencia y disponibilidad no se documentan; sin él, la política de rechazo queda incompleta.
- Uso de la licencia MIT: permite uso comercial y modificación sin restricciones relevantes, siempre que se conserve el aviso de copyright.
- La criptofirma de fotogramas se encomienda a un proyecto externo (resoa-sframe); la detección de deepfake no cubre manipulación del canal de transporte.
- No aplicable para texto: no debe usarse como modelo de propósito general ni para tareas lingüísticas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/resoajoe/deepfake-face-nano-v2
- Modelo baseline v1: https://huggingface.co/resoajoe/deepfake-face-nano
- Firma criptográfica de fotogramas (resoa-sframe): https://github.com/resoajoe/resoa-sframe
- Modelo complementario camera-health-nano-v2: referenciado en la model card sin enlace proporcionado
- Proyecto 4kChat: referenciado en la model card sin enlace proporcionado
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
