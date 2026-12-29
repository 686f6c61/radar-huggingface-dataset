# opencerebral/Annabelle

## Resumen

Annabelle es un modelo de síntesis de voz (text-to-speech) en inglés americano desarrollado por OpenCerebral, con 10,19 millones de parámetros y salida de audio a 24 kHz. Se entrenó desde cero a partir de clips sintéticos filtrados generados por Kokoro-82M (voz `af_bella`), lo que lo convierte en un caso de destilación de un modelo de 82 M de parámetros a uno de 10,2 M con calidad evaluada superior en todas las métricas automáticas reportadas.

La arquitectura combina un predictor acústico StyleTTS2 con un vocoder iSTFTNet de dos etapas, condicionado por un vector de estilo constante de 128 dimensiones. Está pensado como una alternativa ligera para despliegues de TTS en entornos con recursos limitados, no para clonación de voz ni para multilingüismo.

Su relevancia actual reside en que demuestra que es posible entrenar un modelo de voz competitivo con hardware de consumo (una RTX 3060 de 12 GB y una V100 de 32 GB) y publicarlo bajo licencia Apache 2.0, con un WER de 2,54 % en un conjunto de 300 frases de prueba, mejor que el del propio profesor Kokoro-82M (2,93 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (predictor acústico) + iSTFTNet (vocoder de dos etapas) |
| Parámetros totales | 10.190.814 (40,8 MB en safetensors float32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS por utterance, sin ventana de contexto) |
| Tipos de cuantización | No disponible (pesos publicados en float32) |
| Idiomas soportados | Inglés (variante americana, IPA vía `misaki` + `espeak-ng`, vocabulario de 178 tokens) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (float32) |

Detalles adicionales de arquitectura: encoder de texto de 3 capas Conv1d + BiLSTM con dimensión oculta 192 (sin ALBERT); decodificador con 3 AdaIN ResBlocks de dimensión 256 y 1 upsampling; vocoder con `gen_channels` 128, tasas de upsampling `[10, 6]`, `n_fft` 20 y `hop` 5; frecuencia de muestreo de 24.000 Hz (600 muestras por frame de duración).

## Arquitectura y entrenamiento

El modelo sigue el esquema StyleTTS2: un predictor acústico que produce representaciones de voz condicionadas por un vector de estilo aprendido y constante de 128 dimensiones (64 para el decodificador y 64 para prosodia), seguido de un vocoder iSTFTNet de dos etapas que convierte el espectrograma en forma de onda. Los bloques de vocoder y AdaIN (`istftnet.py`, `modules.py`, `custom_stft.py`) están adaptados de Kokoro-82M (Apache 2.0) y StyleTTS2 (MIT), con anchos configurables e InstanceNorm a nivel de frame con máscara en el predictor de F0 y energía para que los lotes con padding coincidan con la inferencia de una sola frase.

El entrenamiento se realizó íntegramente desde cero con 19.231 clips sintéticos (53,9 horas) generados por Kokoro-82M (`af_bella`) a partir de texto de FineWeb, a velocidades `{0.9, 1.0, 1.1}`. El filtrado exigió CER sin espacios ≤ 2 % según Whisper-small y UTMOS22 ≥ 4,2 (≥ 4,4 en etapas posteriores). Se optimizó con AdamW y decaimiento coseno, con pérdidas de mel L1 (peso 45), MR-STFT (2), BCE de duración, L1 de F0 y N, GAN MPD/MRD, feature matching (2) y WavLM feature matching. El proceso tuvo cuatro etapas (`run1` de 100k pasos, `run2` de 30k, `run3` de 12k y `run5` de 4k, con ventanas crecientes de 0,6 s a 2,4 s) y una edición posterior en espacio de pesos de 10 pasos iterativos restringida a los sesgos `fc.bias` AdaIN del decodificador (13.584 parámetros, 0,133 % del modelo), que mejoró las cuatro métricas automáticas sin modificar pesos convolucionales, recurrentes ni de fase STFT.

## Capacidades

- Síntesis de voz en inglés americano a 24 kHz desde texto, con control de velocidad (`speed` configurable, por defecto 1,0).
- Fonemización automática a IPA americano mediante `misaki` con respaldo en `espeak-ng`.
- Voz única fija: no admite clonación de voz, zero-shot ni cambio de hablante.
- Sin capacidades de razonamiento, generación de texto, código, matemáticas ni visión.
- No dispone de tool calling ni de soporte para agentes.
- No hay modo de pensamiento ni etiquetas think.
- Inferencia en CPU o GPU (CUDA) mediante código PyTorch personalizado, sin dependencia de marcos de servicio estándar.

## Casos de uso

- Lectura de artículos y contenido web: el modelo convierte texto plano en audio a 24 kHz con voces claras; su bajo tamaño permite servir la síntesis directamente desde el backend de una aplicación de lectura sin GPU dedicada.
- Audiolibros y narración de documentos: con control de velocidad (`speed`) y prosodia estable, es adecuado para generar capítulos completos por lotes en entornos de CPU o GPU modesta.
- Asistentes de voz embebidos: 10,2 M de parámetros y 40,8 MB de pesos float32 permiten integrarlo en dispositivos con memoria limitada, siempre que el texto esté en inglés.
- Pruebas de accesibilidad y lectores de pantalla: la salida a 24 kHz y el WER de 2,54 % lo hacen fiable para convertir avisos y mensajes de interfaz en voz comprensible.
- Generación de audio para vídeo y prototipos: al ser un modelo destilado de Kokoro-82M, ofrece una alternativa de menor huella de memoria para pipelines que generan locuciones sintéticas de forma repetida.
- Investigación en destilación TTS: el caso documentado de destilación + edición en espacio de pesos (0,133 % de parámetros) sirve como referencia metodológica para experimentos de optimización directa sobre métricas de calidad de audio.

## Benchmarks y rendimiento

Evaluación realizada con el mismo harness sobre 300 frases reservadas de FineWeb, ajustes por defecto, velocidad 1,0, salida cruda a 24 kHz remuestreada a 16 kHz para la puntuación. Jueces: UTMOS22, SCOREQ, DNSMOS (OVRL) y WER de Whisper-small. La métrica "Quality" sigue la fórmula del Klein TTS Index: `0,40 * (100 - WER%) + 0,25 * S(UTMOS) + 0,20 * S(SCOREQ) + 0,15 * S(DNSMOS)`, con `S(v) = 25 * (v - 1)`, sin término de tamaño de parámetros.

| Modelo | Parámetros | UTMOS | SCOREQ | DNSMOS | WER | Quality |
|---|---:|---:|---:|---:|---:|---:|
| Klein-TTS-X1.5-Pro | 13,1 M | 4,455 | 4,761 | 3,431 | 3,04 % | 88,30 |
| **Annabelle** | **10,2 M** | **4,448** | **4,751** | **3,381** | **2,54 %** | **88,22** |
| Annabelle (pre-edit `run5`) | 10,2 M | 4,336 | 4,648 | 3,372 | 2,67 % | 86,92 |
| Kokoro-82M (`af_bella`, profesor) | 82,0 M | 4,362 | 4,689 | 3,375 | 2,93 % | 87,19 |
| Klein-TTS-X1.5-Flash | 1,7 M | 4,358 | 4,625 | 3,402 | 2,92 % | 86,95 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 40,8 MB en float32; con activaciones, buffers y vocoder se maneja con holgura en menos de 1 GB de GPU.
- GPU recomendadas: cualquier GPU CUDA moderna sirve; el entrenamiento se hizo con una RTX 3060 de 12 GB y una V100 de 32 GB, y la inferencia funciona incluso en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta CUDA, incluidas GTX 1060 o superiores y todas las RTX.
- Opciones de despliegue: el autor proporciona código PyTorch personalizado (`modeling_annabelle.py`, `istftnet.py`, `modules.py`, `custom_stft.py`) con método `from_pretrained` y CLI directa; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje con formato GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/voz | WER (300 frases) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Annabelle | 10,2 M | Voz única inglesa, 24 kHz | 2,54 % | Apache 2.0 | Hugging Face (repo propio) |
| Kokoro-82M (`af_bella`) | 82,0 M | Multi-voz, 82 M de parámetros | 2,93 % | Apache 2.0 | Hugging Face |
| Klein-TTS-X1.5-Pro | 13,1 M | No disponible | 3,04 % | No disponible | No disponible en la información |
| Klein-TTS-X1.5-Flash | 1,7 M | No disponible | 2,92 % | No disponible | No disponible en la información |

## Limitaciones y advertencias

- Modelo de voz única: no permite clonación de voz, cambio de hablante ni control fino de estilo más allá del vector constante aprendido y la velocidad.
- Solo inglés americano: no sintetiza otros idiomas ni acentos no presentes en los datos del profesor.
- Es un modelo de 10,2 M de parámetros destilado de audio sintético: la diversidad prosódica y de entonación está acotada por la voz única del profesor y por el filtrado agresivo del conjunto de datos.
- Riesgo de errores de pronunciación en nombres propios, siglas y texto no estándar, dado el vocabulario IPA limitado a 178 tokens y el respaldo en `espeak-ng`.
- Los pesos se publican en float32 sin cuantizaciones oficiales; no hay pesos GGUF ni versiones optimizadas para CPU incluidas.
- No se han documentado sesgos demográficos ni evaluaciones de robustez fuera de las métricas automáticas de audio.
- Dependencias externas: `misaki[en]` y `espeak-ng`; sin ellas falla la fonemización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria ni soporte documentado más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/opencerebral/Annabelle
- Perfil del autor: https://huggingface.co/opencerebral
- Wiki del autor: https://wiki.kunix.org/
- Sitio de OpenCerebral: https://oc.kunix.org/
- Licencia: https://huggingface.co/opencerebral/Annabelle/blob/main/LICENSE
- Modelo profesor Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio StyleTTS2: https://github.com/yl4579/StyleTTS2
