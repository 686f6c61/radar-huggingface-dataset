# strangelab/silero-vad-v6.3-16k-onnx-fp16-storage

## Resumen

Silero VAD v6.3 es un modelo de deteccion de actividad vocal (voice activity detection) para audio mono a 16 kHz. El modelo original lo desarrolla Silero (Snakers4), y esta variante la publica Strange Lab (`strangelab`) como exportacion ONNX optimizada para `onnx-asr`. Su funcion es identificar que segmentos de una grabacion contienen voz y devolver sus marcas temporales de inicio y fin, lo que resulta util como etapa previa a sistemas de reconocimiento automatico del habla, diarizacion o procesado de audio en tiempo real.

La aportacion concreta de esta version es el tamano: el grafo ONNX ocupa 635.493 bytes, un 49,2 % menos que el fichero oficial de v6.3 a 16 kHz (1.250.932 bytes) y un 71,2 % menos que el grafo de 2.204.103 bytes que `onnx-asr` descargaba el 24 de diciembre de 2026. El ahorro se consigue convirtiendo ocho tensores de pesos de FP32 a FP16, mientras sesgos, entradas, estado recurrente, salidas y computo permanecen en FP32.

Es relevante para despliegues de ASR en CPU y en navegador, donde el coste de descarga y la huella del modelo importan. Segun las mediciones del autor (no verificadas), las marcas temporales y transcripciones coinciden con v6.3 oficial en 69 de 70 clips de prueba, con un WER de pipeline de 20,07 % frente al 20,03 % de la version oficial usando el mismo reconocedor Parakeet INT8 en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente de deteccion de actividad vocal (detalle de capas no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica: procesa audio mono a 16 kHz en ventanas; tamano de ventana no disponible |
| Tipos de cuantizacion | Pesos FP16 en el grafo ONNX; sesgos, entradas, estado recurrente, salidas y computo en FP32 |
| Idiomas soportados | no disponible (la deteccion de voz no es dependiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (635.493 bytes, libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo es una exportacion a ONNX del detector de actividad vocal Silero VAD v6.3 para audio de 16 kHz. Strange Lab parte de los pesos oficiales de Silero (`silero_vad_16k_op15.onnx`) y aplica una conversion selectiva: solo ocho tensores de pesos pasan a FP16, manteniendo el resto de la grafica en FP32. ONNX Runtime en CPU pliega las conversiones de tipo al cargar el grafo, de modo que el ahorro principal es de tamano de descarga; el ahorro de memoria en tiempo de ejecucion no ha sido medido por el autor.

No se publican datos sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni si hubo fases de ajuste fino con retroalimentacion humana. El autor incluye el script de conversion (`convert.py`) en el repositorio. La evaluacion se realizo sobre 70 clips reservados de LibriSpeech y AMI, encadenados a un reconocedor Parakeet TDT 0.6B v3 en INT8 sobre CPU.

## Capacidades

- Deteccion de intervalos de voz en audio mono a 16 kHz, devolviendo tiempos de inicio y fin en segundos.
- Integracion directa con `onnx-asr` mediante `load_vad("strangelab/silero-vad-v6.3-16k-onnx-fp16-storage")`.
- Compatibilidad con `onnx-asr` 0.12.0 (incluye `segment_batch`, usado por el demo) y con 0.13.0 (iteracion sobre `vad.segment()`).
- Uso como etapa previa a transcripcion: el repo incluye un ejemplo opcional con Parakeet TDT 0.6B v3 INT8.
- Compatibilidad declarada con `@ricky0123/vad-web` 0.0.31 seleccionando `model: "v6"` y sirviendo el fichero como `silero_vad_v6.onnx`.
- Ejemplo de uso nativo en CPU con `sherpa-onnx` 2.0.3.
- No dispone de generacion de texto, razonamiento, tool calling ni capacidades multimodales: es exclusivamente un detector de voz.

## Casos de uso

- Segmentacion previa a ASR: recortar silencios y musica antes de pasar el audio a un reconocedor como Parakeet o Whisper, reduciendo el audio a procesar y el consumo de CPU o GPU en lotes largos.
- Transcripcion de reuniones y grabaciones de AMI: el modelo se ha evaluado con clips de AMI y solo 76 de 1.519 puntos medios de palabra quedaron fuera de la voz detectada, lo que lo hace adecuado para dividir hablantes y turnos en audio de sala.
- Deteccion de voz en navegador: con `@ricky0123/vad-web` 0.0.31 y el fichero servido como `silero_vad_v6.onnx`, se pueden activar y cerrar eventos de habla en cliente sin enviar audio en silencio al servidor.
- Puerta de activacion en asistentes de voz: usar el detector como filtro barato en CPU que solo despierta al modelo de reconocimiento cuando hay voz, reduciendo consumo en dispositivos embebidos.
- Limpieza de datasets de audio: filtrar automaticamente clips sin voz o recortar silencios iniciales y finales en corpus de entrenamiento, con un coste de descarga de 635 KB por instancia.
- Pipelines de transcripcion por lotes en CPU: al ser un grafo ONNX de menos de 640 KB con pesos FP16, se puede desplegar en contenedores ligeros con `onnxruntime` sin GPU y sin dependencias de frameworks de deep learning.
- Integracion en `sherpa-onnx`: el autor indica un ejemplo de uso con el fichero nativo de CPU en la version 2.0.3, util para aplicaciones de reconocimiento en tiempo real en escritorio y servidor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), sobre 70 clips reservados de LibriSpeech y AMI con el mismo reconocedor Parakeet INT8 en CPU:

| Metrica | v6.3 oficial | v6.3 compacto |
|---|---:|---:|
| Tamano del grafo ONNX (bytes) | 1.250.932 | 635.493 |
| WER de pipeline en holdout (%) | 20,03 | 20,07 |
| Puntos medios de palabra de AMI fuera de voz detectada | 76 / 1.519 | 76 / 1.519 |
| Clips con marcas temporales y transcripcion identicas a v6.3 oficial | no disponible | 69 / 70 |

Adicionalmente, el autor indica que en la grabacion publica de 60 segundos de Silero, el grafo compacto y la descarga estandar actual devolvieron los mismos 21 intervalos de voz, mientras que el grafo anterior de v6.2 devolvio 19.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta pensado para `CPUExecutionProvider` de ONNX Runtime; el grafo ocupa 635.493 bytes en disco.
- VRAM estimada: no aplica en el caso CPU; el ahorro de memoria en tiempo de ejecucion no ha sido medido por el autor.
- GPU recomendadas: no disponibles; no se documenta un backend GPU para esta exportacion.
- GPU de consumo: irrelevante para el caso de uso previsto, que es CPU y navegador.
- Opciones de despliegue: `onnx-asr` 0.12.0 o 0.13.0, `onnxruntime` 1.32.0 con `soundfile` 0.14.0 para el demo, `@ricky0123/vad-web` 0.0.31 en navegador y `sherpa-onnx` 2.0.3 en CPU nativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano del grafo | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| silero-vad-v6.3-16k-onnx-fp16-storage | 635.493 bytes | audio mono 16 kHz | WER 20,07 %; 76/1.519 fallos AMI | MIT | Hugging Face (`strangelab`) |
| Silero VAD v6.3 oficial (16 kHz ONNX) | 1.250.932 bytes | audio mono 16 kHz | WER 20,03 %; 76/1.519 fallos AMI | MIT (proyecto Silero) | GitHub `snakers4/silero-vad` |
| Grafo v6.3 de `istupakov/silero-vad-onnx` | 2.204.103 bytes | audio mono 16 kHz | no disponible | MIT | Hugging Face (`istupakov`) |
| Exportacion ONNX Community de diciembre de 2024 (8 bits) | 639.383 bytes | audio mono 16 kHz | no disponible | MIT | Hugging Face (`onnx-community`) |
| Grafo v6.2 anterior de `istupakov/silero-vad-onnx` | no disponible | audio mono 16 kHz | 19 intervalos en la grabacion publica de 60 s frente a 21 | MIT | Hugging Face (`istupakov`) |

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor con `verified: false`; no hay verificacion independiente publicada.
- La medicion se limita a 70 clips reservados de LibriSpeech y AMI y a un unico reconocedor (Parakeet INT8 en CPU); no hay datos de otros dominios ni de audio ruidoso.
- El ahorro de memoria en tiempo de ejecucion no se ha medido: el beneficio confirmado es solo el tamano de descarga.
- Solo soporta audio mono a 16 kHz; no se documenta comportamiento con otras frecuencias de muestreo ni con audio multicanal.
- El paquete `onnx-asr` 0.13.0 exige nombre o ruta de modelo y su adaptador carece de `segment_batch`, metodo que usa `demo.py`; el demo requiere la version 0.12.0.
- Fijar la version del paquete Python no fija el fichero descargado del Hub; conviene fijar una revision concreta para reproducibilidad.
- No se documentan sesgos, tasa de alucinacion ni comportamiento multilingue porque la tarea es deteccion de voz y no generacion de texto.
- Licencia MIT: permite uso comercial con atribucion y sin garantia; revise los terminos del proyecto Silero original y de los ficheros de terceros que acompanen al despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/strangelab/silero-vad-v6.3-16k-onnx-fp16-storage
- Mediciones y limitaciones (README del autor): https://huggingface.co/strangelab/silero-vad-v6.3-16k-onnx-fp16-storage/blob/0adb4e13113c5ae5970b5e42af291679509e7026/README.md
- Release de Silero v6.3: https://github.com/snakers4/silero-vad/releases/tag/v6.3
- Pesos oficiales de origen: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/src/silero_vad/data/silero_vad_16k_op15.onnx
- Grabacion publica de prueba de 60 s: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/tests/data/test.wav
- Grafo v6.3 de `istupakov/silero-vad-onnx`: https://huggingface.co/istupakov/silero-vad-onnx/tree/4eb445749f1adca3812a6a971e870c7d344d733d
- Grafo v6.2 anterior de `istupakov/silero-vad-onnx`: https://huggingface.co/istupakov/silero-vad-onnx/tree/b3e3ee3cce4c11ceb63b1a0b229d916069c1ddf6
- Exportaciones ONNX Community de diciembre de 2024: https://huggingface.co/onnx-community/silero-vad/tree/e71cae966052b992a7eca6b17738916ce0eca4ec/onnx
- `onnx-asr` v0.12.0: https://github.com/istupakov/onnx-asr/releases/tag/v0.12.0
- Parakeet TDT 0.6B v3 ONNX (ejemplo opcional de transcripcion): https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Documentacion de `@ricky0123/vad-web` para navegador: https://docs.vad.ricky0123.com/user-guide/browser/
- Seleccion de modelo en `@ricky0123/vad-web`: https://docs.vad.ricky0123.com/user-guide/models/
