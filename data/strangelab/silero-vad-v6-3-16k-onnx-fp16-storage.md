# strangelab/silero-vad-v6.3-16k-onnx-fp16-storage

## Resumen

`strangelab/silero-vad-v6.3-16k-onnx-fp16-storage` es una versión compacta del detector de actividad de voz (VAD) Silero v6.3 para audio mono de 16 kHz, exportada a ONNX Runtime y publicada por Strange Lab. El modelo original lo desarrolla Silero (equipo de snakers4) y esta variante se limita a reconvertir ocho tensores de pesos de FP32 a FP16 para reducir el tamaño del grafo ONNX descargado en un 49,2% (de 1.250.932 a 635.493 bytes), manteniendo sesgos, entradas, estado recurrente, salidas y cómputo en FP32.

El objetivo es práctico: el cargador por defecto de `onnx-asr` descarga una versión anterior (v6.2) más pesada, y este archivo es un 72,7% más pequeño que ella, lo que reduce el coste de descarga y distribución en aplicaciones de ASR y pipelines de audio. La evaluación del autor sobre 70 clips retenidos de LibriSpeech y AMI muestra un WER de pipeline de 20,07% frente al 20,03% de la v6.3 oficial, con 69 de 70 clips produciendo exactamente las mismas marcas temporales y transcripciones.

Es relevante para desarrolladores que integran segmentación de voz en entornos con ancho de banda o almacenamiento limitados (navegador, edge, CI), porque el cambio de precisión no altera el comportamiento observable del detector en la práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente para detección de actividad de voz (VAD), exportada a grafo ONNX (opset 15) |
| Parametros totales | No disponible (el autor solo publica el tamaño del grafo: 635.493 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; opera sobre ventanas de audio mono a 16 kHz |
| Tipos de cuantizacion | Pesos en FP16 (8 tensores convertidos desde FP32); sesgos, entradas, estado recurrente y salidas en FP32 |
| Idiomas soportados | No disponible (detección de voz independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (compatible con ONNX Runtime, `onnx-asr`, `@ricky0123/vad-web` y `sherpa-onnx`) |

## Arquitectura y entrenamiento

El modelo es una red recurrente de detección de voz de Silero en su versión v6.3, orientada a audio mono de 16 kHz. Strange Lab no ha reentrenado ni modificado la topología: parte de los pesos oficiales `silero_vad_16k_op15.onnx` del repositorio de Silero y aplica una conversión de precisión en la que ocho tensores de pesos pasan de FP32 a FP16, mientras que el resto del grafo (sesgos, entradas, estado recurrente, salidas y operaciones) permanece en FP32. ONNX Runtime en CPU pliega las conversiones de tipo al cargar el grafo, de modo que el ahorro se materializa principalmente en el tamaño de descarga; el autor indica que el ahorro de memoria en tiempo de ejecución no se ha medido.

No se documentan datos de entrenamiento, número de tokens de audio, composición del dataset ni procesos de ajuste como RLHF o DPO, porque el modelo no se ha entrenado en este repositorio. La innovación técnica destacable es exclusivamente la reducción del grafo (49,2% frente a la v6.3 oficial y 72,7% frente a la v6.2 que descarga el cargador por defecto de `onnx-asr`) sin cambios observables en las marcas temporales ni en las transcripciones en 69 de los 70 clips de la evaluación.

## Capacidades

- Detección de intervalos de voz en audio mono de 16 kHz, con marcas de inicio y fin de segmento.
- Integración directa con `onnx-asr` mediante `load_vad("strangelab/silero-vad-v6.3-16k-onnx-fp16-storage")`.
- Compatibilidad con el cargador local de `onnx-asr` indicando el directorio del modelo y `providers=["CPUExecutionProvider"]`.
- Uso en navegador con `@ricky0123/vad-web` 0.0.31 seleccionando `model: "v6"` y sirviendo el archivo como `silero_vad_v6.onnx`.
- Uso en `sherpa-onnx` 2.0.3 a través del parámetro `--silero-vad-model`.
- Ejemplo opcional de transcripción combinado con el reconocedor Parakeet TDT 0.6B v3 en INT8 sobre CPU.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es exclusivamente un componente de segmentación de audio.

## Casos de uso

- Segmentación previa a ASR en producción: el modelo recorta silencios y separa turnos de habla antes de pasar el audio a un reconocedor como Parakeet o Whisper, reduciendo el cómputo del ASR y mejorando la alineación de transcripciones.
- Aplicaciones web de dictado o asistente de voz: con `@ricky0123/vad-web` y este ONNX de 635 KB, el detector se sirve al navegador con una descarga mínima y permite activar la captura de micrófono solo cuando hay voz.
- Pipelines de audio en edge o dispositivos con almacenamiento limitado: al ocupar menos de 640 KB, cabe en imágenes de contenedor pequeñas, firmware o instalaciones offline donde la v6.3 oficial de 1,25 MB resulta excesiva.
- Procesado por lotes de grabaciones largas: el detector permite trocear audios de reuniones o llamadas en segmentos de voz antes de transcribir, filtrando silencios y ruido de fondo.
- Integración en servidores `sherpa-onnx`: se usa como etapa de VAD en aplicaciones de reconocimiento y diarización ya construidas sobre esa librería, sin cambiar el resto del pipeline.
- Evaluación y benchmarking de ASR: al mantener las mismas marcas temporales que la v6.3 oficial en 69 de 70 clips, sirve como sustituto ligero en experimentos de comparación de reconocedores con el mismo VAD.
- Filtrado de audio para telemetría o analítica de voz: detectar si un clip contiene habla antes de enviarlo a un servicio de transcripción o almacenarlo, ahorrando costes de API y de almacenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente). Evaluación sobre 70 clips retenidos de LibriSpeech y AMI con el mismo reconocedor Parakeet INT8 en CPU y los ajustes por defecto de `onnx-asr` 0.12.0.

| Metrica | v6.3 oficial | Esta version compacta |
|---|---:|---:|
| Tamano del grafo ONNX (bytes) | 1.250.932 | 635.493 |
| WER de pipeline (%) | 20,03 | 20,07 |
| Clips con marcas temporales y transcripciones identicas | — | 69 / 70 |
| Puntos medios de palabra AMI fuera de voz detectada | 76 / 1.519 | 76 / 1.519 |

El autor tambien indica que, sobre la grabación pública de 60 segundos de Silero, el cargador nativo devolvió los mismos 21 intervalos que la v6.3 oficial, mientras que el modelo por defecto del paquete devolvió 19. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el grafo ocupa 635.493 bytes y está pensado para ejecución en CPU con ONNX Runtime.
- GPU recomendadas: no se especifican; el autor documenta ejecución con `CPUExecutionProvider`. Cualquier GPU compatible con ONNX Runtime podría ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier equipo consumer, incluidos portátiles y navegadores, por el tamaño reducido del modelo.
- Opciones de despliegue: ONNX Runtime (CPU), `onnx-asr` 0.12.0, `@ricky0123/vad-web` 0.0.31 en navegador y `sherpa-onnx` 2.0.3.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de latencia ni de rendimiento en tiempo real.

## Comparativa con modelos similares

| Modelo | Tamano del grafo | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `strangelab/silero-vad-v6.3-16k-onnx-fp16-storage` | 635.493 bytes | VAD sobre audio mono 16 kHz | WER de pipeline 20,07%; 69/70 clips identicos a v6.3 | MIT | Hugging Face (98 descargas) |
| Silero VAD v6.3 oficial (16 kHz, ONNX) | 1.250.932 bytes | VAD sobre audio mono 16 kHz | WER de pipeline 20,03% | MIT | Repositorio de Silero |
| Silero VAD v6.2 (descarga por defecto de `onnx-asr`) | No disponible (el autor indica que esta version es un 72,7% menor) | VAD sobre audio mono 16 kHz | No disponible en la informacion | MIT | Hugging Face (`istupakov/silero-vad-onnx`) |
| Exportacion ONNX Community de diciembre de 2024 (8 bits) | 639.383 bytes | VAD sobre audio mono 16 kHz | No disponible en la informacion | MIT | Hugging Face (`onnx-community/silero-vad`) |

## Limitaciones y advertencias

- Solo procesa audio mono a 16 kHz; no se documenta soporte para otras frecuencias de muestreo ni para audio multicanal.
- La conversión a FP16 afecta únicamente a ocho tensores de pesos; el ahorro de memoria en tiempo de ejecución no se ha medido y puede ser nulo o marginal.
- Los resultados de los benchmarks los declara el autor y no están verificados de forma independiente.
- La evaluación se limita a 70 clips de LibriSpeech y AMI; no hay datos sobre dominios ruidosos, acentos no ingleses ni audio telefónico.
- No se documentan sesgos ni comportamiento multilingüe, aunque al ser un VAD la detección de voz es en principio independiente del idioma.
- Licencia MIT: permite uso comercial y modificaciones, pero se recomienda conservar el aviso de copyright.
- Al ser una variante no oficial, conviene fijar la revisión concreta del repositorio en producción para evitar cambios inesperados.
- El paquete `onnx-asr` por defecto selecciona un modelo anterior (v6.2); es necesario indicar explícitamente este ID para cargarlo.
- No sustituye a un sistema de reconocimiento de voz: solo detecta intervalos de habla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/silero-vad-v6.3-16k-onnx-fp16-storage
- Model card con mediciones y limitaciones: https://huggingface.co/strangelab/silero-vad-v6.3-16k-onnx-fp16-storage/blob/0adb4e13113c5ae5970b5e42af291679509e7026/README.md
- Release oficial de Silero VAD v6.3: https://github.com/snakers4/silero-vad/releases/tag/v6.3
- Pesos oficiales de origen (ONNX 16 kHz): https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/src/silero_vad/data/silero_vad_16k_op15.onnx
- Grabación pública de prueba de Silero: https://github.com/snakers4/silero-vad/blob/63d4a2a7bfce8cd9bb39ed8fa0afcb5236d73e01/tests/data/test.wav
- `onnx-asr` v0.12.0: https://github.com/istupakov/onnx-asr/releases/tag/v0.12.0
- Modelo por defecto de `onnx-asr` (v6.2): https://huggingface.co/istupakov/silero-vad-onnx/tree/b3e3ee3cce4c11ceb63b1a0b229d916069c1ddf6
- Exportaciones ONNX Community de diciembre de 2024: https://huggingface.co/onnx-community/silero-vad/tree/e71cae966052b992a7eca6b17738916ce0eca4ec/onnx
- Reconocedor Parakeet TDT 0.6B v3 ONNX (ejemplo opcional): https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Documentación de `@ricky0123/vad-web` en navegador: https://docs.vad.ricky0123.com/user-guide/browser/
- Selección de modelos en `@ricky0123/vad-web`: https://docs.vad.ricky0123.com/user-guide/models/
- Ejemplo de archivo en `sherpa-onnx` 2.0.3: https://github.com/k2-fsa/sherpa-onnx/blob/38016c6e0622e90bf417c35e8b47e0eb805af417/python-api-examples/vad-remove-non-speech-segments-from-file.py
