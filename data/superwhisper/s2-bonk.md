# superwhisper/s2-bonk

## Resumen

S2-Bonk es un detector de eventos vocales y bocetos musicales a nivel de trama (frame-level) desarrollado por Superwhisper. Analiza audio a 16 kHz y puntúa tramas de 40 ms (25 Hz) para identificar vocalizaciones no verbales interpretadas —whooshes, explosiones, láseres, tarareos, silbidos, beatboxing, melodías, pops y zumbidos— ignorando deliberadamente el habla ordinaria, las onomatopeyas pronunciadas como palabras, los ruidos corporales y el audio ambiental. Se distribuye en tres variantes: dos cabezas add-on que reutilizan el encoder de Cohere Transcribe 2.0 (0,94 M y 3,30 M parámetros) y un modelo standalone de 1,98 B parámetros que acepta audio crudo.

El modelo resuelve un problema concreto en pipelines de dictado y transcripción: distinguir sonidos vocales performativos de habla real, evitando que el ASR transcriba onomatopeyas o las descarte como ruido. Es relevante porque ofrece una huella local muy ligera para Apple Silicon (1,14 GB en MLX 4-bit con ~40x tiempo real) y formatos portables (ONNX, CoreML, Safetensors), lo que permite integrarlo en aplicaciones de escritorio y móviles sin infraestructura de servidor. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de eventos de audio frame-level; cabezas ConvNeXt-1D (nano) y BiGRU + TCN dilatada (2b-head); standalone con encoder de audio + cabeza de clasificación |
| Parametros totales | 0,94 M (nano-head) / 3,30 M (2b-head) / 1,98 B (standalone 2b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio por trama de 40 ms a 25 Hz; el add-on CoreML acepta 1..256 frames del encoder; longitud máxima de audio no disponible |
| Tipos de cuantizacion | FP32, FP16, BF16, MLX 8-bit, MLX 4-bit |
| Idiomas soportados | no disponible (modelo de clasificación de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX, CoreML (.mlpackage), MLX Safetensors |

## Arquitectura y entrenamiento

S2-Bonk opera como un clasificador de eventos de sonido sobre tramas de 40 ms. Las dos variantes add-on son cabezas ligeras que consumen directamente el `last_hidden_state` del encoder de Cohere Transcribe 2.0: la nano-head usa una ConvNeXt-1D pura (sin BiGRU, compatible con Apple Neural Engine) y la 2b-head combina BiGRU con una TCN dilatada. El modelo standalone `s2-bonk-2b` (1,98 B parámetros) integra encoder y cabeza y procesa audio crudo a 16 kHz sin depender de un ASR externo.

La decodificación de eventos se realiza mediante `decode_spans` con umbrales `t_on=0.72` y `t_off=0.52`, y agrupación con `merge_gap_sec = 0.50`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible. Sí se documenta que el conjunto de evaluación incluye trampas de onomatopeyas pronunciadas, lo que indica un entrenamiento orientado a discriminar sonidos performativos frente a habla.

## Capacidades

- Detección frame-level de eventos de sonido vocal no verbal a 25 Hz (tramas de 40 ms).
- Clasificación de categorías como whooshes, explosiones, láseres, tarareos, silbidos, beatboxing, melodías, pops y zumbidos.
- Discriminación explícita de habla ordinaria, onomatopeyas pronunciadas, ruidos corporales y audio ambiental.
- Integración como add-on sobre el encoder de Cohere Transcribe 2.0 (nano y 2B) sin cargar pesos de encoder adicionales.
- Ejecución standalone sobre audio crudo de 16 kHz.
- Exportación a ONNX, CoreML (Apple Neural Engine) y MLX (4-bit/8-bit) para despliegue local.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni multilingüismo de texto.

## Casos de uso

- Dictado asistido con detección de efectos vocales: integrar la nano-head sobre Cohere Transcribe 2.0 Nano para marcar en la transcripción cuándo el usuario emite un sonido performativo (un whoosh o un beatbox) en lugar de habla, evitando que el ASR lo transcriba como texto erróneo.
- Edición de audio y postproducción: usar el standalone `s2-bonk-2b` en MLX 4-bit (1,14 GB) para localizar automáticamente eventos vocales en grabaciones de podcast o doblaje y generar marcadores de tiempo con `decode_spans`.
- Filtrado de ruido en pipelines de ASR: la cabeza 2b-head, con 3,30 M parámetros, puede insertarse en un pipeline existente de Cohere Transcribe 2.0 para etiquetar segmentos no verbales antes de la transcripción, reduciendo falsos positivos del ASR.
- Aplicaciones móviles y de escritorio en Apple Silicon: el paquete CoreML para Apple Neural Engine (1,9 MB) permite ejecutar la detección en iPhone o Mac sin GPU dedicada ni dependencia de PyTorch.
- Herramientas de accesibilidad: detectar vocalizaciones no verbales en tiempo real para personas con dificultades motoras que usan sonidos como entrada de control, aprovechando la latencia de trama de 40 ms.
- Análisis de contenido musical amateur: identificar bocetos melódicos, tarareos y beatboxing en grabaciones caseras para indexación o búsqueda por tipo de evento.
- Despliegue cross-platform en servidores CPU/GPU: la exportación ONNX FP16 (3,96 GB para el standalone) permite ejecutar la detección en entornos Linux sin stack Apple.

## Benchmarks y rendimiento

Evaluación sobre xQc-Bench (203 clips, 142 eventos vocales, 0,553 horas de habla negativa limpia, 27 trampas de onomatopeyas pronunciadas, `merge_gap_sec = 0.50`):

| Modelo | Event Recall | Falsos positivos / h | Event F1 | Frame AP | Trampas de habla | Recall interno |
|---|---|---|---|---|---|---|
| `s2-bonk-2b` | 78,2% (111/142) | 5,4 (3) | 0,816 | 0,865 | 0/27 | 82,7% |
| `s2-bonk-2b-head` | 77,5% (110/142) | 9,0 (5) | 0,815 | 0,877 | 1/27 | 83,7% |
| `s2-bonk-nano-head` | 72,5% (103/142) | 7,2 (4) | 0,789 | 0,855 | 0/27 | 80,6% |

## Requisitos de hardware

- VRAM estimada para el standalone `s2-bonk-2b`: ~4 GB en BF16/FP16, ~2,1 GB en MLX 8-bit, ~1,14 GB en MLX 4-bit.
- Cabezas add-on: 1,9 MB (nano) y 6,6 MB (2b-head) en FP16, sin VRAM apreciable; requieren el encoder de Cohere Transcribe 2.0 ya cargado.
- GPU recomendadas: cualquier Apple Silicon para MLX y CoreML (ANE); GPUs NVIDIA (A100, H100, RTX 4090) o CPU para PyTorch/ONNX; no se especifican modelos concretos en la documentación.
- Cabe en GPU consumer: sí, el standalone en MLX 4-bit (1,14 GB) y en ONNX FP16 (3,96 GB) cabe en GPUs de 8 GB o más; las cabezas add-on caben en cualquier dispositivo.
- Opciones de despliegue: MLX (Apple Silicon, sin PyTorch), PyTorch (CUDA/CPU/MPS), ONNX Runtime, CoreML (Apple Neural Engine). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de audio).
- Rendimiento: ~40x tiempo real en Apple Silicon estándar con el standalone MLX; latencia por trama de 40 ms (25 Hz). No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. S2-Bonk es un detector de eventos vocales especializado sin alternativas documentadas en la model card ni en los resultados de búsqueda; los modelos de la misma categoría (YAMNet, PANNs, AST) no aparecen referenciados.

## Limitaciones y advertencias

- El conjunto de evaluación xQc-Bench es pequeño (203 clips, 0,553 horas de habla negativa) y de dominio específico; el rendimiento en otros dominios o acentos no está validado.
- Tasa de falsos positivos de 5,4 a 9,0 por hora en el standalone y la cabeza 2b-head; puede requerir ajuste de umbrales `t_on`/`t_off` para producción.
- La cabeza 2b-head produjo 1 falso positivo en las 27 trampas de onomatopeyas pronunciadas; la nano-head y el standalone, 0.
- El modelo está entrenado para audio a 16 kHz; no se documenta comportamiento con otras frecuencias de muestreo.
- No se documentan sesgos por idioma, acento, género o tipo de voz; el modelo no procesa texto y no tiene capacidades multilingües de texto.
- Licencia Apache 2.0: permite uso comercial sin restricciones documentadas, pero el repo incluye un archivo NOTICE que debe revisarse.
- El repositorio completo ocupa 11,2 GB; la model card recomienda descargar solo el archivo de la variante necesaria.
- No se documenta el proceso de entrenamiento (datos, técnicas de alineación), lo que limita la evaluación de riesgos de generalización.

## Enlaces

- Hugging Face: https://huggingface.co/superwhisper/s2-bonk
- Web de Superwhisper: https://superwhisper.com/
- Descargas de Superwhisper: https://superwhisper.com/download
- Superwhisper en Google Play: https://play.google.com/store/apps/details?id=com.superultra.superwhisper&hl=en-US
- Feedback de Superwhisper: https://feedback.superwhisper.com/
- Repositorio GitHub (no oficial): https://github.com/bitsnaps/SuperWhisper
