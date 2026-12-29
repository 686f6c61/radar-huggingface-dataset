# resoajoe/audio-health-nano-v2

## Resumen

audio-health-nano-v2 es un clasificador de audio multi-etiqueta de 47.159 parametros desarrollado por resoajoe, orientado a la monitorizacion en tiempo real de calidad en llamadas WebRTC. El modelo detecta simultaneamente hasta siete fallos de audio: `clipped`, `dropout`, `dc_offset`, `hum`, `bandwidth_loss`, `hiss` y `codec_starved` (degradacion real por codificacion `libopus` a 8-12 kbps). Se distribuye como un unico archivo ONNX de 188 KB, pensado para inferencia en el borde (edge AI) con un solo forward pass.

La version v2 introduce dos cambios respecto a la primera iteracion: robustez frente a reverbieracion de sala, entrenando el 50% de los clips con respuestas al impulso reales medidas del dataset MIT Environmental Impulse Responses (202 salas de entrenamiento y 68 salas no vistas para evaluacion), y una nueva cabeza especifica para `codec_starved` generada re-codificando clips con `ffmpeg libopus` a 8-12 kbps en modo VoIP. El modelo esta publicado bajo licencia MIT y evaluado sobre 1.600 clips multi-etiqueta de ESC-50 fold 5 convolucionados con las 68 salas no vistas.

Su relevancia radica en que resuelve la deteccion de degradaciones de audio en llamadas sin necesidad de GPU ni infraestructura pesada, con un modelo de menos de 200 KB que puede ejecutarse en navegador o en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de audio multi-etiqueta en ONNX; detalles de la red no especificados) |
| Parametros totales | 47.159 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye directamente en ONNX de 188 KB) |
| Idiomas soportados | No aplica (clasificacion de audio, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador multi-etiqueta de audio con 47.159 parametros que produce predicciones simultaneas para siete cabezas de fallo en un unico forward pass. La model card no detalla la topologia interna (tipo de capas, tamaño de entrada o representacion espectral utilizada), por lo que estos datos no estan disponibles.

En cuanto a los datos, el entrenamiento combina clips de ESC-50 (fold 5 como conjunto de evaluacion, con 1.600 clips multi-etiqueta de 0 a 3 fallos simultaneos) y respuestas al impulso del MIT Environmental Impulse Responses. La mitad de los clips de entrenamiento pasan por respuestas al impulso reales de 202 salas, mientras que la evaluacion emplea 68 salas estrictamente no vistas. La cabeza `codec_starved` se entrena con clips codificados y decodificados mediante `ffmpeg libopus` a 8-12 kbps con `-application voip`. No se especifica el numero total de tokens ni si se empleo RLHF o DPO, ya que no aplica a este tipo de modelo de clasificacion. El modelo incluye una regla de rechazo (refusal): se omite la inferencia en silencio cuando RMS < -55 dBFS, umbral en el que las cabezas dependientes de SNR (`hiss`, `bandwidth_loss`, `codec_starved`) no estan definidas.

## Capacidades

- Clasificacion de audio multi-etiqueta con hasta siete fallos simultaneos en un solo forward pass.
- Deteccion de fallos de microfono y linea: `clipped`, `dropout`, `dc_offset`, `hum`, `bandwidth_loss` y `hiss`.
- Deteccion de degradacion por codec real (`codec_starved`) generada con `libopus` a 8-12 kbps.
- Robustez frente a reverbieracion de sala mediante entrenamiento con respuestas al impulso reales.
- Ejecucion en el borde y en navegador al distribuirse como ONNX de 188 KB.
- Compatibilidad con telemetria de calidad en llamadas WebRTC y `4kChat`.
- Regla de rechazo automatica en silencio (RMS < -55 dBFS).
- No soporta generacion de texto, tool calling, agentes, vision ni capacidades multilingues.

## Casos de uso

- Monitorizacion de calidad en llamadas WebRTC: el modelo se ejecuta sobre fragmentos de audio de la llamada y señala en tiempo real que fallos estan presentes, permitiendo generar telemetria de calidad sin infraestructura de servidor.
- Diagnostico de microfonos en soporte tecnico: a partir de una grabacion o stream del usuario, el modelo identifica si el problema es `clipped`, `dc_offset`, `hum` o `hiss`, orientando al agente hacia la causa concreta.
- Deteccion de llamadas con ancho de banda insuficiente: la cabeza `codec_starved` permite marcar llamadas degradadas por el codec (`libopus` 8-12 kbps) y correlacionar con metricas de red.
- Control de calidad en plataformas de voz: analisis por lotes de grabaciones almacenadas para auditar la calidad de las llamadas y detectar degradaciones sistematicas.
- Despliegue en dispositivos de borde o navegador: al ser un ONNX de 188 KB, puede integrarse en el cliente para detectar problemas de audio antes de que el usuario los reporte.
- Integracion en pipelines de `4kChat`: el modelo esta disenado para telemetria de calidad en tiempo real, alimentando paneles de salud de llamadas con las siete etiquetas por defecto.
- Filtrado previo a sistemas de reconocimiento de voz: las etiquetas de salud de audio pueden usarse para descartar o marcar segmentos degradados antes de alimentar un ASR.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.600 clips multi-etiqueta de evaluacion (ESC-50 fold 5, con 68 salas reales no vistas y codificacion `libopus` real):

| Metrica | v2 Nano (188 KB ONNX) | Mejor escalar | Margen |
|---|---|---|---|
| Macro-AP (7 fallos simultaneos) | 0.9191 | 0.5193 | +0.3998 |
| Macro ROC-AUC | 0.9707 | No disponible | No disponible |

Desglose por cabeza de fallo:

| Cabeza de fallo | AP v2 | ROC-AUC | AP mejor escalar | Mejora |
|---|---|---|---|---|
| `clipped` | 0.8200 | 0.9278 | 0.5438 | +0.2762 |
| `dropout` | 0.9881 | 0.9969 | 0.9013 | +0.0868 |
| `dc_offset` | 0.9747 | 0.9915 | 0.2322 | +0.7425 |
| `hum` | 0.9775 | 0.9944 | 0.4686 | +0.5089 |
| `bandwidth_loss` | 0.9430 | 0.9821 | 0.7512 | +0.1918 |
| `hiss` | 0.9702 | 0.9904 | 0.5225 | +0.4477 |
| `codec_starved` | 0.7600 | 0.9121 | 0.2156 | +0.5444 |

No se han publicado resultados de benchmarks en la informacion disponible para comparativas con modelos externos.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 188 KB como ONNX, por lo que la inferencia puede ejecutarse en CPU sin VRAM dedicada.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, movil, navegador o cualquier dispositivo de borde.
- Cabe en GPU consumer y en dispositivos sin GPU: si, por su tamano reducido (menos de 200 KB).
- Opciones de despliegue: ONNX Runtime en servidor, navegador (WebAssembly/WebGPU), dispositivos moviles y entornos embebidos. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de audio ONNX).
- Latencia y throughput estimados: no disponibles. La model card solo indica que requiere un unico forward pass por fragmento de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| audio-health-nano-v2 | 47.159 | No aplica (audio) | Macro-AP 0.9191 en 1.600 clips | MIT | ONNX 188 KB |
| audio-health-nano (v1) | No disponible | No aplica (audio) | No disponible en la informacion proporcionada | MIT | Hugging Face |
| Mejor escalar (referencia de la model card) | No disponible | No aplica | Macro-AP 0.5193 | No disponible | No disponible |

El unico modelo comparable explicitamente mencionado es la version anterior, `resoajoe/audio-health-nano`, de la que no se detallan parametros ni resultados en la informacion proporcionada. No se dispone de otros modelos de audio-classification equivalentes en la informacion disponible.

## Limitaciones y advertencias

- El dominio de despliegue (llamadas WebRTC reales) no ha sido etiquetado ni probado todavia: marca que no hay grabaciones de produccion de llamadas WebRTC etiquetadas y probadas.
- La evaluacion se realiza sobre clips ESC-50 convolucionados con respuestas al impulso y codificacion `libopus`, no sobre audio de llamadas reales.
- El modelo no es valido para audio en silencio: las cabezas dependientes de SNR no estan definidas por debajo de RMS -55 dBFS, por lo que la regla de rechazo debe implementarse obligatoriamente.
- La cabeza `codec_starved` obtiene el rendimiento mas bajo (AP 0.7600), inferior al resto de cabezas; debe considerarse la de menor fiabilidad.
- No se detallan sesgos conocidos, composicion completa del dataset de entrenamiento ni riesgo de alucinacion especifico (no aplica generacion de texto).
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el autor no garantiza el rendimiento en dominios no evaluados.
- El repo tiene 0 descargas y 0 likes y los pesos ocupan 0.0 GB segun la metadata de Hugging Face, lo que indicaria que el archivo ONNX podria no estar presente en el repositorio en el momento de la captura.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/audio-health-nano-v2
- Modelo v1: https://huggingface.co/resoajoe/audio-health-nano
- Dataset ESC-50: https://github.com/karolpiczak/ESC-50 (referenciado en la model card)
- Dataset MIT Environmental Impulse Responses: no disponible enlace directo en la informacion proporcionada
- `ffmpeg libopus`: no disponible enlace directo en la informacion proporcionada
