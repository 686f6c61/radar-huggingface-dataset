# ossia-music/rosvot-onnx

## Resumen

ROSVOT ONNX es la exportacion independiente a formato ONNX (opset 17) del sistema ROSVOT (Robust Singing Voice Transcription and MIDI Extraction), presentado en ACL 2024 y desarrollado originalmente por RickyL-2000. El paquete lo publica el usuario ossia-music para permitir inferencia local en CPU dentro de la aplicacion Ossia. No es un modelo generativo de lenguaje, sino un pipeline de transcripcion de voz cantada que combina tres submodelos: un estimador de pitch RMVPE a 16 kHz, un predictor de fronteras de palabra RWBD a 24 kHz y un encoder mas una cabeza de pitch de ROSVOT a 24 kHz.

El sistema resuelve la extraccion de melodia vocal y la transcripcion a notas MIDI a partir de audio de canto, un problema de transcripcion musical automatica (AMT) donde los enfoques clasicos fallan por vibrato, portamento y ruido instrumental. La relevancia practica es que todo el pipeline esta empaquetado como cuatro grafos ONNX con ficheros de filtros mel precalculados, lo que permite ejecutarlo sin PyTorch en equipos modestos.

El repositorio ocupa aproximadamente 0,3 GB y contiene pesos en FP32 (con los pesos FP16 de RMVPE plegados a FP32 en carga). La licencia declarada del empaquetado es MIT, aunque los checkpoints originales se entrenaron sobre M4Singer (CC BY-NC-SA 4.0), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres redes neuronales (RMVPE para pitch, RWBD para fronteras de palabra, ROSVOT encoder + cabeza de pitch); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible (el repo pesa 0,3 GB; rmvpe.onnx 180,9 MB, rwbd.onnx 45,2 MB, rosvot-encoder.onnx 51,5 MB, rosvot-pitch.onnx 1,9 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio por ventanas; validado con T = 64, 96, 256, 320) |
| Tipos de cuantizacion | FP32 (RMVPE con pesos FP16 plegados a FP32 en carga); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (el modelo opera sobre audio, no sobre texto) |
| Licencia | MIT para el empaquetado ONNX; checkpoints upstream MIT, entrenados sobre M4Singer (CC BY-NC-SA 4.0) |
| Formato de pesos | ONNX (opset 17) y ficheros binarios de filtros mel (`.f32`) |

## Arquitectura y entrenamiento

El pipeline se compone de cuatro grafos ONNX ejecutables de forma independiente. `rmvpe.onnx` es un estimador de pitch a 16 kHz que consume un filtro mel HTK de 128 bandas entre 30 y 8000 Hz (`rmvpe-mel.f32`, matriz `[128, 513]`). `rwbd.onnx` predice fronteras de palabra a 24 kHz. `rosvot-encoder.onnx` extrae caracteristicas por frame y fronteras de nota a 24 kHz, usando un filtro mel Slaney de 40 bandas (primeras 40 de 80, entre 30 y 12000 Hz, `rosvot-mel.f32`, matriz `[40, 257]`). `rosvot-pitch.onnx` es una cabeza clasificadora de pitch a nivel de nota.

Los checkpoints originales provienen del repositorio `RickyL-2000/ROSVOT` en el commit `3c8332bf43adae35f6e4d64971862f2f6139b310` y fueron entrenados sobre el dataset M4Singer. La exportacion se valido frente a los modelos PyTorch oficiales sin modificar: correlacion 1.000000 en los cuatro grafos, con errores relativos maximos de 9,58e-4 en RMVPE, 2,13e-6 en RWBD, 4,24e-6 en el encoder y 8,22e-7 en la cabeza de pitch (100 % de acuerdo en argmax). En CPU, el procesamiento de 30 segundos de audio tarda 0,34 s en RMVPE, 0,10 s en RWBD y 0,10 s en el encoder. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Estimacion de pitch vocal (F0) a 16 kHz mediante RMVPE.
- Prediccion de fronteras de palabra en audio de canto a 24 kHz.
- Extraccion de fronteras de nota y caracteristicas por frame con el encoder ROSVOT.
- Clasificacion de pitch a nivel de nota con la cabeza `rosvot-pitch`.
- Transcripcion de voz cantada a notas MIDI (el objetivo declarado del sistema ROSVOT).
- Extraccion de melodia vocal robusta frente a vibrato, portamento y acompanamiento instrumental (segun la descripcion del proyecto upstream).
- Inferencia local en CPU sin dependencia de PyTorch.
- No soporta tool calling, agentes, vision, audio generativo ni capacidades multilingues de texto.

## Casos de uso

- Transcripcion de grabaciones vocales a MIDI: alimentar el pipeline con una pista vocal aislada y obtener las notas con pitch y tiempos, util para productores que quieren reconstruir una melodia en un DAW.
- Correccion de afinacion en produccion musical: usar la salida de pitch por frame de RMVPE para detectar desviaciones respecto a la nota objetivo y aplicar correcciones automatizadas.
- Generacion de partituras o tablaturas a partir de canto: combinar las fronteras de nota del encoder con la cabeza de pitch para segmentar frases y exportar notacion.
- Analisis musicologico de repertorio vocal: procesar lotes de grabaciones para extraer estadisticas de ambito tonal, intervalos y ritmo sin depender de GPU.
- Sincronizacion de letras con audio (karaoke): usar RWBD para alinear fronteras de palabra con la transcripcion textual y generar ficheros de temporizacion.
- Herramientas de practica musical en escritorio: integrar el pipeline en una aplicacion local (como Ossia) que evalue la afinacion del usuario en tiempo casi real, aprovechando el coste de CPU bajo (0,34 s por 30 s de audio en RMVPE).
- Investigacion en transcripcion musical automatica: usar los grafos ONNX como linea base reproducible para comparar con otros sistemas AMT sin montar el entorno PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las metricas de validacion de la exportacion frente a PyTorch y los tiempos de inferencia en CPU:

| Grafo | Ventana validada | Correlacion | Error relativo maximo | Tiempo CPU (30 s de audio) |
|---|---|---|---|---|
| `rmvpe.onnx` | T = 64, 256 | 1.000000 | 9,58e-4 | 0,34 s |
| `rwbd.onnx` | T = 96, 320 | 1.000000 | 2,13e-6 | 0,10 s |
| `rosvot-encoder.onnx` | T = 96, 320 | 1.000000 | 4,24e-6 | 0,10 s |
| `rosvot-pitch.onnx` | N = 1, 12, 64 | 1.000000 | 8,22e-7 (100 % argmax) | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para inferencia en CPU y el repositorio completo pesa 0,3 GB, por lo que cabe en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no se documentan; al ser grafos ONNX de 0,3 GB, cualquier GPU con soporte ONNX Runtime (por ejemplo RTX 3060 o superior) podria ejecutarlos, pero no hay datos de rendimiento en GPU.
- Cabe en GPU de consumo: si, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (opset 17) en local; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: en CPU, 0,34 s para RMVPE, 0,10 s para RWBD y 0,10 s para el encoder sobre 30 s de audio; el tiempo de la cabeza de pitch no esta documentado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ROSVOT ONNX (este) | Pipeline AMT vocal (RMVPE + RWBD + ROSVOT) | No disponible (0,3 GB en disco) | No aplica | Validacion de exportacion 1.000000 de correlacion; sin benchmarks publicados | MIT (empaquetado); datos M4Singer CC BY-NC-SA 4.0 | Hugging Face, ONNX |
| ROSVOT original (RickyL-2000) | Pipeline AMT vocal en PyTorch | No disponible | No aplica | Resultados ACL 2024 no incluidos en la informacion | MIT | GitHub |
| RMVPE aislado | Estimador de pitch | No disponible | No aplica | No disponible en la informacion | No disponible | Upstream dentro de ROSVOT |
| Basic Pitch (referencia AMT) | Transcripcion polifonica | No disponible | No aplica | No disponible en la informacion | No disponible | No verificado en esta busqueda |

No se dispone de datos comparativos de benchmarks entre ROSVOT y alternativas como Basic Pitch o CREPE en la informacion proporcionada; la comparativa se limita a la naturaleza del pipeline y su licencia.

## Limitaciones y advertencias

- Los checkpoints originales se entrenaron sobre M4Singer (CC BY-NC-SA 4.0); aunque el codigo upstream y el empaquetado sean MIT, el uso comercial de los pesos requiere revisar los terminos del dataset.
- No hay benchmarks publicados de calidad de transcripcion (precision de notas, F0, alineacion) en la informacion disponible; solo se garantiza equivalencia numerica con PyTorch.
- El modelo esta especializado en voz cantada; no es un modelo de lenguaje y no procesa texto ni mantiene conversaciones.
- No se documentan sesgos, cobertura de idiomas ni comportamiento con generos musicales fuera de la distribucion de M4Singer.
- Riesgo de alucinacion en el sentido de notas espurias en pasajes con ruido o instrumentacion densa: no cuantificado en la informacion disponible.
- Las ventanas de validacion (T = 64, 96, 256, 320) sugieren procesamiento por segmentos; el manejo de audio mas largo que la ventana no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La fecha de creacion registrada (2026-12-21) es posterior a la fecha habitual de publicacion; conviene verificar la integridad de los ficheros con los SHA-256 listados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ossia-music/rosvot-onnx
- Repositorio upstream ROSVOT: https://github.com/RickyL-2000/ROSVOT
- Aplicacion Ossia: https://github.com/micooz/ossia
- Scripts de exportacion y validacion: incluidos en el repositorio (`scripts/checkpoints.json`, `scripts/export.py`, `scripts/validate.py`, `scripts/requirements.lock`, `scripts/README.md`)
- Paper de referencia: ROSVOT, ACL 2024 (Robust Singing Voice Transcription and MIDI Extraction); no se proporciona URL directa en la informacion disponible.
