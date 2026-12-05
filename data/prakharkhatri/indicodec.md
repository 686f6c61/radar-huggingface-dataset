# prakharkhatri/IndiCodec

## Resumen

IndiCodec es un códec neuronal de voz de bajo bitrate desarrollado por Prakhar Khatri, diseñado para tokenizar audio de habla en secuencias de enteros que puedan alimentar modelos de lenguaje de voz y sistemas de síntesis (TTS). Convierte voz en dos flujos de tokens (contenido y acústico) y los reconstruye a audio de 24 kHz, operando a 1,09 kbps con 75 tokens por segundo. Su relevancia radica en que mantiene la inteligibilidad en 10 lenguas indias mejor que alternativas genéricas como Mimi o SNAC a bitrates comparables.

El modelo tiene 623,6 millones de parámetros en el fichero de pesos, de los cuales 387 M corresponden al extractor w2v-BERT 2.0 y solo 186 M se emplean en la decodificación. Está construido sobre la arquitectura de NeuCodec de Neuphonic, partiendo de sus pesos publicados, e incorpora un cuantizador de dos flujos basado en FSQ (Finite Scalar Quantization) en lugar de RVQ. La licencia Apache 2.0 permite uso comercial y todos los datos de entrenamiento son de licencia abierta.

La ventana de contexto no aplica en el sentido habitual de los LLM: el encoder y el decoder atienden sobre la totalidad del clip, por lo que no es un modelo de streaming. Está pensado como componente de infraestructura para pipelines de voz, no como modelo generativo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal: encoder w2v-BERT 2.0 (capa 16) + encoder CNN, cuantizacion FSQ de dos flujos, decoder transformer con cabeza iSTFT |
| Parametros totales | 623.654.848 (624 M); 387 M en w2v-BERT 2.0; 186 M en decodificacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (atencion sobre el clip completo, sin streaming) |
| Tipos de cuantizacion | FSQ contenido: 8 dimensiones x 3 niveles = 6.561 ids a 25 Hz (317 bps); FSQ acustico: 6 dimensiones x 6 niveles = 46.656 ids a 50 Hz (775 bps); bitrate total 1,09 kbps |
| Idiomas soportados | en, hi, bn, gu, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache 2.0 (w2v-BERT 2.0 bajo MIT) |
| Formato de pesos | safetensors (un unico `model.safetensors`, repo de 2,5 GB) |

## Arquitectura y entrenamiento

IndiCodec emplea dos flujos de tokens en lugar de una pila de codebooks residuales. El flujo de contenido cuantiza características de la capa 16 de w2v-BERT 2.0 mediante una rejilla FSQ de 8 dimensiones y 3 niveles (6.561 ids) a 25 Hz. El flujo acústico codifica lo que un encoder CNN capta más allá del contenido, mediante una rejilla FSQ de 6 dimensiones y 6 niveles (46.656 ids) a 50 Hz. Cada trama produce un id por flujo, sin codebook aprendido. Un decoder transformer con cabeza iSTFT reconstruye la suma de ambos flujos a audio de 24 kHz. La entrada se remuestrea siempre a 16 kHz.

El entrenamiento partió de los pesos de NeuCodec y se realizó sobre Emilia-YODAS (solo parte inglesa), LibriTTS, LibriTTS-R y VCTK para inglés, y Rasa, IndicVoices-R e IndicVoices de AI4Bharat para las 10 lenguas indias, más unas 15 horas de risas, suspiros y toses de VocalSound. Todos los datos son CC BY 4.0 salvo VocalSound (CC BY-SA 4.0). No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO, por lo que esos datos se consideran no disponibles. La innovación principal es el cuantizador de dos flujos con FSQ dividido y la receta de entrenamiento del encoder, que son nuevos respecto a NeuCodec.

## Capacidades

- Tokenización de voz a enteros: codifica audio de habla en dos flujos de tokens (contenido a 25 Hz y acústico a 50 Hz) aptos para modelos de lenguaje de voz.
- Reconstrucción de audio: decodifica los tokens a voz de 24 kHz con cabeza iSTFT.
- Inteligibilidad multilingüe: mantiene el contenido léxico en 10 lenguas indias con un CER de 6,3 % en FLEURS, frente al 5,2 % del original (solo 1,0 punto de degradación).
- Preservación de hablante: similitud de hablante de 0,964 (coseno de x-vectors WavLM) en Seed-TTS eval.
- Manejo de ruidos no verbales: incluye risas, suspiros y toses en el entrenamiento (VocalSound).
- Entrada flexible de frecuencia de muestreo: cualquier tasa se remuestrea a 16 kHz.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No soporta visión ni audio de música; es exclusivamente voz.

## Casos de uso

- Construcción de modelos de lenguaje de voz (SLM): el códec convierte voz en tokens de 75/s que pueden alimentar un transformer autoregresivo; su bajo bitrate reduce la longitud de secuencia frente a Mimi (100/s) o SNAC (82/s).
- TTS de bajo consumo: el decoder de 186 M puede generar audio de 24 kHz a partir de tokens predichos por un modelo de lenguaje, útil en pipelines de síntesis para lenguas indias donde otros códecs degradan la inteligibilidad.
- Tokenización de corpus de voz para preentrenamiento: permite almacenar grandes volúmenes de habla como secuencias de enteros a 1,09 kbps, reduciendo el almacenamiento frente a audio PCM.
- Sistemas de voz para atención al cliente en India: al mantener CER de 6,3 % en 10 lenguas, es adecuado para transcripción y resíntesis en asistentes telefónicos multilingües.
- Investigación en representaciones discretas de voz: su FSQ dividido sin codebook aprendido facilita experimentos de interpretabilidad y comparación con RVQ.
- Clonación de voz y conversión de hablante: la similitud de hablante de 0,964 permite preservar la identidad en tareas de resíntesis y conversión.
- Compresión de archivos de voz para archivo: a 1,09 kbps, un minuto de audio ocupa aproximadamente 8 KB de tokens, útil para almacenamiento de grabaciones de habla.

## Benchmarks y rendimiento

PESQ-WB (mayor es mejor), sobre hablantes no vistos en entrenamiento:

| Conjunto de prueba | IndiCodec 1,09 kbps | Mimi 8 codebooks 1,10 kbps | SNAC 24 kHz 0,98 kbps | NeuCodec 0,80 kbps |
|---|---|---|---|---|
| LibriTTS-R test (inglés) | 2,41 | 2,32 | 2,29 | 2,19 |
| CMU-Arctic (inglés) | 2,30 | 2,28 | 2,17 | 2,06 |
| Seed-TTS eval (inglés) | 1,99 | 2,07 | 1,82 | 1,81 |
| FLEURS, 10 lenguas indias | 1,90 | 1,84 | 1,69 | 1,69 |

Inteligibilidad y voz (mayor es mejor):

| Métrica | IndiCodec | Mimi | SNAC | NeuCodec |
|---|---|---|---|---|
| ESTOI, CMU-Arctic (inglés) | 0,855 | 0,848 | 0,835 | 0,824 |
| ESTOI, Seed-TTS eval (inglés) | 0,786 | 0,794 | 0,762 | 0,758 |
| ESTOI, FLEURS, 10 lenguas indias | 0,640 | 0,613 | 0,595 | 0,591 |
| Similitud de hablante, Seed-TTS eval | 0,964 | 0,964 | 0,946 | 0,957 |

Palabras tras ida y vuelta (menor es mejor):

| Métrica | IndiCodec | Mimi | SNAC | NeuCodec |
|---|---|---|---|---|
| WER inglés, Seed-TTS eval | 2,5 % | 3,6 % | 4,9 % | 3,5 % |
| WER inglés, CMU-Arctic | 2,3 % | 3,2 % | 3,8 % | 2,8 % |
| CER lenguas indias, FLEURS, 10 lenguas | 6,3 % | 14,3 % | 13,3 % | 8,9 % |
| Tokens por segundo | 75 | 100 | 82 | 50 |

El WER en inglés se midió con Whisper large-v3 y el CER en lenguas indias con IndicConformer 600M ASR; el original puntúa 5,2 %, por lo que IndiCodec añade 1,0 punto.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 2,5 GB en safetensors; en FP32 serían unos 2,5 GB, y en FP16/INT8 aproximadamente 1,25 GB / 0,6 GB. El decodificador solo requiere 186 M de parámetros.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; RTX 3060, RTX 4090, A100 o H100 para procesamiento por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB) o superiores; también en GPUs integradas con suficiente memoria compartida para FP16.
- Opciones de despliegue: el paquete oficial `indicodec` con PyTorch 2.6.0 y torchaudio; requiere `vector-quantize-pytorch`, `torchtune`, `torchao`, `local-attention`, `einops`, `librosa` y el repositorio `neucodec` instalado sin dependencias. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no disponibles para códecs de audio).
- Latencia y throughput: no disponibles en la información proporcionada. Al no ser streaming, la latencia escala con la duración del clip completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Bitrate | Tokens/s | Licencia | Contexto | Fuerte en |
|---|---|---|---|---|---|---|
| IndiCodec | 624 M | 1,09 kbps | 75 | Apache 2.0 | clip completo | Lenguas indias (CER 6,3 %) |
| Mimi (Kyutai) | no disponible | 1,10 kbps | 100 | CC BY 4.0 (según model card) | streaming | Inglés general |
| SNAC 24 kHz | no disponible | 0,98 kbps | 82 | MIT (según model card) | clip completo | Audio general |
| NeuCodec | no disponible | 0,80 kbps | 50 | Apache 2.0 | clip completo | Base de IndiCodec |

IndiCodec supera a Mimi, SNAC y NeuCodec en CER de lenguas indias (6,3 % frente a 14,3 %, 13,3 % y 8,9 %) y en PESQ-WB en FLEURS (1,90 frente a 1,84, 1,69 y 1,69). En inglés, Mimi obtiene mejor PESQ en Seed-TTS eval (2,07 frente a 1,99) y mejor ESTOI (0,794 frente a 0,786), mientras que IndiCodec lidera en LibriTTS-R y CMU-Arctic. Mimi ofrece streaming, que IndiCodec no soporta.

## Limitaciones y advertencias

- Solo voz: no está diseñado para música ni para audio ambiental general.
- No es streaming: el encoder y el decoder atienden sobre el clip completo, lo que impide uso en tiempo real con latencia baja.
- Sesgos lingüísticos: entrenado mayoritariamente en inglés y 10 lenguas indias; el rendimiento en otras lenguas no está evaluado y probablemente sea pobre.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la reconstrucción puede introducir artefactos o palabras espurias en pasajes ruidosos; el CER de 6,3 % en lenguas indias implica errores medibles.
- Dependencia de la calidad de entrada: la resolución a 16 kHz puede degradar audio de alta frecuencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial; los pesos de w2v-BERT 2.0 están bajo MIT, con texto de licencia incluido en `indicodec/w2v_bert/LICENSE`.
- Caveat de producción: requiere un entorno Python específico (torch 2.6.0, transformers 4.51.*, torchtune 0.5.0) y la instalación sin dependencias de `neucodec` desde un commit concreto, lo que puede complicar el despliegue reproducible.
- No incluye audio en la release; el dataset de entrenamiento no se distribuye con el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prakharkhatri/IndiCodec
- Versión ligera (58 M, 75 MB en INT8): https://huggingface.co/prakharkhatri/IndiCodec-Lite
- Muestras de audio: https://codeprakhar25.github.io/IndiCodec/
- Código en GitHub: https://github.com/codeprakhar25/IndiCodec
- NeuCodec (base arquitectónica): https://huggingface.co/neuphonic/neucodec
- Repositorio NeuCodec: https://github.com/neuphonic/neucodec
- Dataset Emilia: https://huggingface.co/datasets/amphion/Emilia-Dataset
- Dataset LibriTTS: https://huggingface.co/datasets/mythicinfinity/libritts
- Dataset LibriTTS-R: https://huggingface.co/datasets/mythicinfinity/libritts_r
- Dataset VCTK: https://huggingface.co/datasets/CSTR-Edinburgh/vctk
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset IndicVoices-R: https://huggingface.co/datasets/ai4bharat/indicvoices_r
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
