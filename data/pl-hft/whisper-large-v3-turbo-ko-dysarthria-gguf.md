# PL-HFT/whisper-large-v3-turbo-ko-dysarthria-GGUF

## Resumen

Whisper-large-v3-turbo-ko-dysarthria-GGUF es la exportación cuantizada en formato GGUF del modelo PL-HFT/whisper-large-v3-turbo-ko-dysarthria, un ajuste fino mediante LoRA del checkpoint openai/whisper-large-v3-turbo de OpenAI. Lo desarrolla PL-HFT y está especializado en reconocimiento automático de habla (ASR) en coreano, con un foco explícito en habla disártrica (trastornos del habla de origen neurológico, laríngeo o auditivo). El problema que aborda es el sobreajuste de dominio: un ajuste fino solo sobre habla disártrica degrada gravemente el reconocimiento de hablantes típicos, por lo que el autor entrenó conjuntamente sobre un corpus combinado de habla disártrica y habla típica.

La arquitectura subyacente es la de Whisper large-v3-turbo (encoder-decoder transformer con frontend de audio), con 808.904.208 parámetros totales según el dato de safetensors del modelo base. El repositorio distribuye cuatro presets GGUF de un solo archivo que empaquetan encoder, decoder, tokenizer y frontend de audio para inferencia autónoma con transcribe.cpp, lo que permite ejecutar el modelo en entornos C++ ligeros con soporte de CPU y Metal sin depender de Python.

Es relevante ahora porque baja el coste de despliegue de un ASR especializado a ficheros de entre 536 MB y 886 MB, manteniendo según el autor el WER de F16 en varios presets, y porque cubre un nicho poco atendido como es la accesibilidad para personas con disartria en coreano. La licencia MIT facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer con frontend de audio) |
| Parametros totales | 808.904.208 (modelo base en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; segmentos de audio de hasta 29,5 s (contrato de entrenamiento) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_0, Q4_K_M |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF de un solo archivo (589 tensores por preset: 356 F32 + 233 cuantizados/mixtos); modelo base en safetensors FP16 |
| Entrada de audio | WAV mono a 16 kHz |
| Runtime | transcribe.cpp (commit fcdf11c), transcribe-cli |
| Tamano de los ficheros | Q8_0: 886,4 MB; Q6_K: 692,5 MB; Q5_0: 586,2 MB; Q4_K_M: 536,1 MB |
| Tamano del repo | 2,7 GB |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo y se ajustó mediante LoRA sobre el perfil de datos `combine`, que fusiona dos corpus públicos coreanos de AI-Hub (The Open AI Dataset Project, financiado por MSIT y apoyado por NIA). El corpus disártrico (AI-Hub 013, "구음장애 음성인식 데이터") aporta 161.911 segmentos y 283,86 horas (40,66 % por segmentos, 44,20 % por duración); el corpus de habla típica (AI-Hub 109, "자유대화 음성(일반남여)") aporta 236.282 segmentos y 358,32 horas (59,34 % y 55,80 % respectivamente). El desglose por trastorno en el corpus disártrico es: laríngeo 57,9 % (164,44 h), habla y audición 22,3 % (63,36 h) y neurológico 19,7 % (56,05 h).

El preprocesado se realizó con Speech-dataset-pipeline: VAD de Silero y alineamiento forzado CTC en coreano con kresnik/wav2vec2-large-xlsr-korean, reteniendo únicamente segmentos "Green" estrictamente alineados de hasta 29,5 s y preservando pausas intraenunciado naturales. El ajuste fue de 1 época LoRA sobre el corpus combinado y posteriormente se fusionaron los pesos (merge) con el checkpoint base, generando el modelo FP16 de origen (SHA-256 de model.safetensors: 6fe0b2da3fd1774c3d52a243d18997dbfe2ce9da78af91ba0f9d8fc6c803d89c). La innovación principal es metodológica: el entrenamiento conjunto evita la degradación en hablantes típicos que provoca el ajuste fino solo en dominio disártrico, mejorando simultáneamente ambos dominios. No se documentan detalles de RLHF ni DPO.

## Capacidades

- Reconocimiento automático de habla en coreano (tarea `transcribe`) sobre audio WAV mono a 16 kHz.
- Reconocimiento robusto de habla disártrica de origen laríngeo, neurológico y de habla y audición, además de habla típica.
- Transcripción de segmentos de hasta 29,5 s (longitud de entrenamiento); para audio más largo hay que segmentar.
- Soporte opcional de timestamps mediante el flag `--timestamps` de transcribe-cli (en el ejemplo se usa `none`).
- Inferencia autónoma en C++ con transcribe.cpp, incluyendo ejecución en CPU y Metal.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá del ASR ni modo de razonamiento; es un modelo puramente ASR.
- Capacidad multilingüe limitada al coreano según la model card (idiomas: ko).

## Casos de uso

- Subtitulado y transcripción de contenido en coreano: el modelo procesa segmentos de hasta 29,5 s y puede encadenarse para generar subtítulos con marcas de tiempo en pipelines de vídeo.
- Accesibilidad para personas con disartria: transcripción de voz de usuarios con trastornos del habla en aplicaciones de comunicación asistida, aprovechando el entrenamiento específico sobre 283,86 horas de habla disártrica.
- Dictado y notas clínicas: conversión de voz a texto en entornos sanitarios coreanos donde el hablante puede tener deterioro motor del habla, con despliegue local que evita enviar audio a la nube.
- Asistentes de voz embebidos: integración en dispositivos de recursos limitados mediante los presets Q4_K_M (536,1 MB) o Q5_0 (586,2 MB) con transcribe.cpp en C++/CPU.
- Transcripción de reuniones y llamadas en coreano: el modelo cubre habla típica gracias al entrenamiento conjunto, lo que permite usarlo tanto en usuarios sanos como con trastornos del habla en la misma aplicación.
- Investigación en ASR clínico: evaluación de CER/WER sobre subconjuntos por tipo de trastorno (laríngeo, neurológico, habla y audición) para estudiar el rendimiento diferencial.
- Preprocesado de datasets de voz: transcripción masiva local de audio coreano a 16 kHz con presets de alta precisión (Q8_0) para generar etiquetas o verificar alineamientos.

## Benchmarks y rendimiento

La model card no incluye una tabla numérica de resultados, pero sí afirma cualitativamente que los presets Q6_K y Q5_0 igualan el WER de F16 en dos conjuntos de evaluación de 90 enunciados, y que el entrenamiento conjunto mejora las tasas de error tanto en hablantes disártricos como típicos. No se han publicado resultados numéricos de benchmarks (CER, WER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de fichero, Q8_0 (886,4 MB) requiere en torno a 1 GB de memoria para los pesos, y Q4_K_M (536,1 MB) alrededor de 0,6 GB, sin contar overhead del runtime.
- GPU recomendadas: no especificadas en la model card; el runtime transcribe.cpp soporta CPU y Metal, por lo que es apto para Apple Silicon y GPUs compatibles con Metal.
- Cabe en cualquier GPU de consumo moderna e incluso en CPU, dado el tamaño reducido de los ficheros (536-886 MB).
- Opciones de despliegue: transcribe.cpp (transcribe-cli, commit fcdf11c); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PL-HFT/whisper-large-v3-turbo-ko-dysarthria-GGUF | 808,9 M | segmentos <= 29,5 s | coreano | MIT | GGUF |
| openai/whisper-large-v3-turbo | 809 M (aprox., mismo backbone) | segmentos de 30 s | multilingüe | MIT | safetensors |
| PL-HFT/whisper-large-v3-turbo-ko-dysarthria | 808,9 M | segmentos <= 29,5 s | coreano | MIT | safetensors (FP16) |
| PL-HFT/whisper-large-v3-turbo-ko-dysarthria-LoRA | 808,9 M (base + adaptador) | segmentos <= 29,5 s | coreano | MIT | PEFT/LoRA |

Frente al Whisper large-v3-turbo original, este modelo sacrifica cobertura multilingüe a cambio de especialización en coreano y en habla disártrica. Frente a su modelo base en safetensors, ofrece el mismo comportamiento con un tamaño mucho menor y despliegue en C++. No se dispone de datos de rendimiento comparativo numérico con alternativas.

## Limitaciones y advertencias

- Especializado exclusivamente en coreano; no debe usarse para otros idiomas.
- Entrenado para segmentos de hasta 29,5 s; audio más largo requiere segmentación previa.
- Solo acepta WAV mono a 16 kHz; es necesario remuestrear y convertir el canal con herramientas como ffmpeg.
- Riesgo de alucinación en ASR: posibles transcripciones inventadas en silencios, ruido o audio fuera de distribución.
- Sesgos potenciales derivados de los corpus de AI-Hub (dominio, acento, demografía y tipos de trastorno representados); el desglose por trastorno está desequilibrado (laríngeo 57,9 %).
- Los datos de entrenamiento no se redistribuyen en el repositorio; su uso está sujeto a las condiciones de AI-Hub.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones de los datasets de origen si se va a explotar comercialmente.
- La afirmación de que Q5_0 y Q6_K igualan el WER de F16 se basa en dos conjuntos de 90 enunciados; es una evidencia limitada.
- Dependencia de un runtime concreto (transcribe.cpp en un commit fijado), lo que puede limitar la portabilidad y el mantenimiento a largo plazo.
- No dispone de tool calling, agentes ni capacidades multimodales; es únicamente un modelo ASR.

## Enlaces

- Repositorio GGUF: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria-GGUF
- Modelo base fusionado: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria
- Adaptador LoRA: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria-LoRA
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Runtime transcribe.cpp (commit fcdf11c): https://github.com/handy-computer/transcribe.cpp/tree/fcdf11ce393741db1bf7a84c9d3b6d74c6684866
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Colección Korean Dysarthria Speech Recognition (ASR): https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Dataset disártrico AI-Hub 013: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=608
- Dataset habla típica AI-Hub 109: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=109
- Portal AI-Hub: https://www.aihub.or.kr
- Modelo de alineamiento forzado: https://huggingface.co/kresnik/wav2vec2-large-xlsr-korean
