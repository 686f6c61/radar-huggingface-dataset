# Synapsr/komz-mini-v0.1

## Resumen
Komz Mini v0.1 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón, desarrollado por Synapsr a partir del checkpoint `nvidia/stt_fr_fastconformer_hybrid_large_pc`. Se distribuye empaquetado para `sherpa-onnx` en formato ONNX cuantizado a INT8, con un tamaño de 136,5 MB, lo que permite ejecutarlo en dispositivos móviles y CPU sin GPU dedicada. El modelo cubre bretón (`br`) y francés (`fr`), con un tokenizador BPE específico de 1.024 tokens que incluye Peurunvan bretón.

La relevancia del proyecto radica en cubrir una lengua minoritaria con pocos recursos ASR: el autor reporta entrenamiento sobre 208 horas de audio (167 h de radio en bretón de cuatro emisoras, 29,2 h de bretón "Gold" humano y 12 h de radio francesa). El modelo se declara como versión heredada (v0.1) y el propio autor recomienda `Synapsr/komz-mini-v1` o `Synapsr/komz-mini-v0.3` para nuevos proyectos, manteniéndose este repositorio por reproducibilidad y trazabilidad de benchmarks.

Con 115 millones de parámetros y una arquitectura FastConformer híbrida (CTC + RNN-T), el modelo ofrece una velocidad declarada de 75× tiempo real en CPU (4 hilos) con cero bucles de repetición, lo que lo sitúa en el segmento de ASR embebido y despliegue local sin dependencias de nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T), 115M params |
| Parametros totales | 115M (declarado en model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo ASR offline, procesa segmentos de audio a 16 kHz) |
| Tipos de cuantizacion | INT8 (encoder/decoder/joiner ONNX cuantizados) |
| Idiomas soportados | bretón (`br`), francés (`fr`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx), tokens.txt, config.json |
| Tamano del paquete INT8 | 136,5 MB |
| Entrada de audio | PCM mono 16 kHz, feature_dim=80 |
| Tokenizador | BPE de 1.024 tokens (bretón Peurunvan + francés) |
| Libreria | sherpa-onnx |
| Modelo base | `nvidia/stt_fr_fastconformer_hybrid_large_pc` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura FastConformer Hybrid de NVIDIA, que combina dos cabeceras de decodificación: CTC (para alineamiento rápido y decodificación greedy) y RNN-T (transducer, para modelado conjunto). Esta configuración está pensada para inferencia offline de bajo coste, y el checkpoint base es el modelo francés `nvidia/stt_fr_fastconformer_hybrid_large_pc`, reentrenado o ajustado para incorporar bretón con un tokenizador BPE propio de 1.024 tokens.

El corpus de entrenamiento declarado es de 208 horas: 167 horas de radio en bretón procedente de cuatro emisoras, 29,2 horas de bretón "Gold" anotado por humanos y 12 horas de radio francesa. No se especifican en la información disponible los detalles sobre RLHF, DPO ni composición exacta de muestras. Los benchmarks se realizan supuestamente con "zero test leakage" sobre tres conjuntos bretones estrictamente separados de entrenamiento por hablante y episodio.

## Capacidades
- Transcripción de voz a texto (ASR) offline para bretón y francés.
- Decodificación greedy en modo transducer (`model_type="nemo_transducer"`).
- Manejo de cambios de código bretón/francés: el autor reporta un 11,85% de WER en una prueba de estrés con 20 clips de radio con code-switching francés.
- Robustez declarada ante silencio y música al combinarse con VAD (Silero VAD): 100% PASS y cero alucinaciones en las pruebas reportadas.
- Cero bucles de repetición declarados (`0 repetition loops`) en la evaluación del paquete INT8.
- Ejecución en CPU y móvil mediante `sherpa-onnx`, con soporte directo de los cinco ficheros del paquete en la raíz del repositorio.
- No soporta tool calling, agentes, visión ni otras modalidades; es exclusivamente un modelo ASR.

## Casos de uso
- Subtitulado y transcripción de radio en bretón: el paquete ONNX de 136,5 MB y 75× tiempo real en CPU permite procesar archivos de emisoras bretonas localmente en un servidor modesto sin GPU, usando decodificación greedy y VAD para segmentar.
- Aplicaciones móviles offline en bretón: los cinco ficheros (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `tokens.txt`, `config.json`) se integran directamente en apps Android/iOS mediante `sherpa-onnx`, sin conexión a la nube.
- Preservación lingüística y archivo: transcripción de grabaciones históricas de bretón con el tokenizador Peurunvan, facilitando la digitalización de corpus orales de la lengua.
- Atención al ciudadano bilingüe bretón/francés: integración en kioscos o asistentes de voz locales que transcriban consultas en ambos idiomas, apoyándose en el manejo de code-switching.
- Evaluación de calidad ASR para lenguas minoritarias: el modelo sirve como línea base reproducible (repositorio archivado) para comparar futuras versiones Komz Mini/Pro sobre Selaou Gold, Public Gold y Common Voice 22.
- Preprocesamiento de datos para entrenamiento ASR: transcripción automática de horas de audio bretón para generar pseudo-etiquetas y ampliar corpus de entrenamiento interno.
- Transcripción en dispositivos con recursos limitados (Raspberry Pi, CPU de portátil): la velocidad de 75× tiempo real con 4 hilos y 0 bucles de repetición lo hace viable para procesado por lotes en entornos sin GPU.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados) sobre tres conjuntos de test bretón estrictamente separados:

| Modelo | Tamaño | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.1 (CPU INT8) | 136,5 MB | 75,0× RT CPU (4t) | 21,70% / 11,91% | 50,62% / no disponible | 27,25% / 12,45% | 0 |
| `Synapsr/bretagne-whisper-ct2` (ref.) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10% / 8,51% | 52,21% / 29,79% | 17,14% / 11,79% | 1 |

- Prueba de estrés de code-switching francés (20 clips de radio): 11,85% WER.
- Pruebas de estrés con silencio y música (con Silero VAD): 100% PASS, cero alucinaciones.
- Nota: el campo `verified` del model-index está marcado como `false` para todos los resultados; son métricas declaradas por el autor.

## Requisitos de hardware
- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU con 136,5 MB INT8 y 4 hilos, a 75× tiempo real declarados. No requiere GPU.
- GPU: no disponible (el paquete es ONNX INT8 orientado a CPU; no se documentan requisitos de GPU).
- Cabe en cualquier equipo consumer, incluidos móviles de gama media, Raspberry Pi y portátiles sin GPU dedicada.
- Despliegue: `sherpa-onnx` (principal y recomendado), con `OfflineRecognizer.from_transducer`, `model_type="nemo_transducer"`, `decoding_method="greedy_search"`, `provider="cpu"`, sample_rate 16.000, feature_dim 80. Otros frameworks (vLLM, llama.cpp, Ollama, TGI) no son aplicables a un modelo ASR Transducer.
- Latencia y throughput: 75× tiempo real en CPU (4 hilos) según el autor; no se reportan cifras de latencia por segmento.

## Comparativa con modelos similares

| Modelo | Tamaño | Arquitectura | Idiomas | Selaou WER | CV22 WER | Licencia | Disponibilidad |
|---|---:|---|---|---:|---:|---|---|
| Komz Mini v0.1 | 136,5 MB INT8 | FastConformer Hybrid (CTC+RNN-T) | br, fr | 21,70% | 27,25% | cc-by-4.0 | Hugging Face + sherpa-onnx |
| `Synapsr/bretagne-whisper-ct2` | 1.620 MB | Whisper (no especificado en la información) | br (ref.) | 15,10% | 17,14% | no disponible | Hugging Face (ref. del autor) |
| `Synapsr/komz-mini-v0.3` | 136,5 MB INT8 | FastConformer Hybrid (sucesor) | br, fr | ~19,02% (según texto: -2,68 pts) | ~22,52% (-4,73 pts) | cc-by-4.0 | Hugging Face |
| `Synapsr/komz-mini-v1` | 194 MB | FastConformer Hybrid (sucesor) | br, fr | 16,67% | no disponible (Vannetais 14,05%, Public Gold 40,04%) | cc-by-4.0 | Hugging Face |

Nota: los valores de v0.3 y v1 se derivan del texto de la model card; los de v0.1 son los declarados en el model-index. No se dispone de comparativas con Whisper multilingual estándar ni con wav2vec2 bretón en la información proporcionada.

## Limitaciones y advertencias
- Versión heredada (legacy): el autor recomienda explícitamente usar `Synapsr/komz-mini-v1` o `Synapsr/komz-mini-v0.3` para nuevos proyectos; v0.1 se mantiene solo por reproducibilidad.
- Los benchmarks son declarados por el autor con `verified: false`; no han sido verificados de forma independiente.
- WER alto en el conjunto Public Gold Dev (50,62%), lo que indica degradación notable en ese tipo de audio; el rendimiento varía mucho según el dominio (radio, read speech, Common Voice).
- La prueba comparativa con `bretagne-whisper-ct2` muestra que un modelo mucho más grande obtiene mejor WER en Selaou y Common Voice (15,10% y 17,14% frente a 21,70% y 27,25%), aunque Komz es considerablemente más pequeño y rápido en CPU.
- Cobertura limitada a dos idiomas (bretón y francés); no es un modelo multilingüe general.
- Licencia cc-by-4.0: permite uso comercial y derivados con atribución; no se identifican restricciones adicionales en la información disponible, pero conviene revisar la atribución requerida y los términos del checkpoint base NVIDIA.
- Riesgo de alucinación: el autor reporta 0 bucles y 100% de acierto en silencio/música con VAD, pero no se detalla el comportamiento sin VAD ni en audio ruidoso o con acentos no representados.
- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta tool calling ni agentes.
- El tokenizador BPE de 1.024 tokens es específico de bretón Peurunvan; la ortografía o variantes no estándar pueden degradar las transcripciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-mini-v0.1
- Checkpoint base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Versión recomendada v1: https://huggingface.co/Synapsr/komz-mini-v1
- Versión Komz Mini v0.3: https://huggingface.co/Synapsr/komz-mini-v0.3
- Versión Komz Pro v0.3: https://huggingface.co/Synapsr/komz-pro-v0.3
- Colección Komz (Breton Speech-to-Text): https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo de referencia en benchmarks: `Synapsr/bretagne-whisper-ct2` (disponible en Hugging Face según la model card)
