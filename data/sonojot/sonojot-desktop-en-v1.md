# SonoJot/sonojot-desktop-en-v1

## Resumen

SonoJot Desktop Live EN v1 es un motor de reconocimiento automático del habla (ASR) en inglés, desarrollado por SonoJot, disenado para inferencia local en tiempo real sobre CPU. Se trata de un fine-tuning del modelo IBM Granite Speech 5.0 470M TurboCTC, comprimido mediante cirugía de vocabulario y cuantización Gram-GPTQ de 4 bits hasta un tamano de 263,5 MB en formato ONNX, con un pico de RAM de 1.057 MB. Incluye ademas una cabeza de formato acústico-prosódico independiente de 6,25 MB que anade puntuación, mayusculas y normalización de texto inversa (ITN) sin alterar los logits del ASR.

El modelo resuelve el problema de la transcripción local de alta calidad en dispositivos sin GPU dedicada, un escenario habitual en aplicaciones de escritorio, notas de reunion y dictado. Frente a alternativas de mayor tamano como Cohere Transcribe 03-2026 (2B parametros, 4.132 MB), el autor reporta un WER competitivo en varios conjuntos de evaluacion con una huella de disco 16 veces menor y ejecucion nativa en CPU.

La relevancia actual reside en su combinacion de licencia Apache-2.0, despliegue via onnxruntime, soporte de hotwords personalizadas sin reentrenamiento y velocidades de 67,6 a 85,7 veces tiempo real sobre 4 hilos de CPU. La model card esta fechada en diciembre de 2026 y el repositorio acumula 33 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC sobre encoder Conformer (derivado de Granite Speech 5.0 470M TurboCTC), 16 capas, hidden de 1024 dimensiones |
| Parametros totales | 470M (modelo base); el artefacto ONNX int4 ocupa 259,4 MB de pesos ASR |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (Gram-GPTQ, todas las 160 matrices), int8 para la cabeza de formato |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime); cabeza de formato en ONNX int8 |
| Tamano del repositorio | 0,3 GB |
| Tamano en disco | 263,5 MB (ASR) + 6,25 MB (cabeza de formato) |
| Pico de RAM | 1.057 MB |
| Velocidad | 67,6-85,7x tiempo real en 4 hilos de CPU |
| Modelo base | ibm-granite/granite-speech-5.0-470m-turboctc |

## Arquitectura y entrenamiento

El modelo parte del encoder Conformer de IBM Granite Speech 5.0 470M TurboCTC y conserva su cabeza CTC. Sobre esa base, SonoJot aplica una cirugia de vocabulario especifica para ingles y una cuantizacion Gram-GPTQ de 4 bits sobre las 160 matrices del modelo, comprimiendo los 945 MB en BF16 hasta 259,4 MB en ONNX con una perdida de cuantizacion que el autor describe como casi nula. La cabeza de formato es un modulo separado que consume los estados ocultos congelados del Conformer (1024 dimensiones), seis escalares de prosodia CTC y ocho indicios superficiales del texto, sin modificar los logits del ASR; el autor reporta paridad de argmax del 100,00% entre INT8 y FP32.

El entrenamiento se realizo sobre un pool estratificado de aproximadamente 1.150 horas estrictamente permisivas, con tecnicas de aumento DSP (Soft-Knee DSP, respuestas al impulso de sala) y un margen de blank de +0,4. Se empleo consenso multi-profesor con Qwen3-1.7B y Granite-5.0-2B. Los conjuntos de datos citados incluyen LibriSpeech, AMI, VoxPopuli, LoquaciousSet y Common Voice 17.0. El autor indica que el entrenamiento con DSP nativo para campo lejano y voz silenciosa reduce el WER de AMI-SDM en 2,48 puntos porcentuales frente al Granite BF16 de 945 MB.

## Capacidades

- Transcripcion de voz a texto en ingles en tiempo real, optimizada para CPU.
- Puntuacion, mayusculas y normalizacion de texto inversa (ITN) mediante la cabeza de formato acoplada (modo B, audio y prosodia).
- Deteccion de fronteras de frase, comas y signos de interrogacion (F1 de 0,933 en frases, 0,734 en comas, 0,823 en interrogaciones).
- Personalizacion mediante hotwords escritas de 1,7 KB, con reduccion reportada del 39% al 48% en B-WER.
- Auto-trie de sesion rodante para vocabulario raro en reuniones largas (mejora de 2,1 a 4,4 puntos en B-WER en turnos posteriores).
- Robustez en campo lejano y voz silenciosa gracias al entrenamiento con DSP y respuestas al impulso.
- Ejecucion nativa en onnxruntime con ajustes de memoria para reducir el RSS pico.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion; es un modelo puramente ASR.

## Casos de uso

- Dictado de escritorio: el modelo transcribe voz en tiempo real en CPU con 67,6-85,7x tiempo real, adecuado para aplicaciones de notas que no pueden depender de GPU ni de servicios en la nube.
- Notas de reunion: la auto-trie de sesion rodante y la robustez en campo lejano (AMI-IHM 8,08%) permiten transcribir reuniones multiparticipante con vocabulario tecnico recurrente.
- Subtitulado local de contenido en ingles: la cabeza de formato anade puntuacion y mayusculas, lo que mejora la legibilidad de subtitulos generados sin postproceso adicional.
- Asistentes de voz embebidos: el reducido pico de RAM (1.057 MB) y el formato ONNX permiten integrar el modelo en aplicaciones de escritorio o dispositivos con recursos limitados.
- Transcripcion de audio con acentos: el WER de 14,71% en EDACC-500 y 6,34% en FLEURS-EN lo hacen util para contenido de habla no nativa dentro del dominio ingles.
- Dictado con vocabulario personalizado: las hotwords de 1,7 KB permiten adaptar el modelo a nombres propios, jerga o terminos de dominio sin reentrenamiento.
- Procesamiento por lotes en servidores sin GPU: la velocidad en CPU y el bajo consumo de memoria permiten desplegar transcripcion masiva en infraestructura convencional.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con WER en porcentaje, menor es mejor:

| Modelo | Disco / RAM pico | RTFx en CPU 4 hilos | OA-7 | Fast-5 | LS-C | LS-O | AMI-IHM | AMI-SDM | VP | E22 | Giga | SPGI | EDACC | FLEURS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SonoJot Desktop Live EN v1 | 263,5 MB / 1.057 MB | 67,6-85,7x | 5,54 | 5,33 | 1,35 | 2,63 | 8,08 | 21,99 | 5,70 | 8,89 | 9,30 | 2,81 | 14,71 | 6,34 |
| Cohere Transcribe 03-2026 (2B BF16) | 4.132 MB / 4.869 MB | 9,9x | 5,42* | 5,70 | 1,22 | 2,34 | 8,49 | 22,52 | 5,58 | 10,87 | no disponible | no disponible | 15,73 | 6,27 |
| Phonon-2 (2,1 bits) | 163,5 MB / 1.404 MB | 139-151x | 5,21* | 7,24 | 2,11 | 4,32 | 11,37 | 29,87 | 7,11 | 11,33 | no disponible | no disponible | 15,24 | 7,20 |
| IBM Granite 5.0 470M (BF16) | 945 MB | no disponible | 5,78 | 5,48 | 1,36 | 2,71 | 8,15 | 24,47 | 5,83 | 9,35 | 9,48 | 3,55 | 15,52 | 6,53 |

\* Cifra oficial del Open ASR Leaderboard o de la model card del creador.

Resultados de la cabeza de formato en SonoJot-FormatBench-v1 (5.229 utterances):

| Configuracion | Tamano | Latencia CPU 4 hilos (20 palabras) | PC-WER | FLEURS | E22 | F1 frases | F1 comas | F1 interrogaciones | F1 mayusculas | ITN real | ITN-763 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Desktop Live (sin formato) | 263,5 MB | no disponible | 16,13% | 12,23% | 20,02% | 0,933 | 0,731 | 0,826 | 0,877 | 73,4% | no disponible |
| Desktop Live + Format Head (modo B) | +6,25 MB | 0,498 ms | 15,88% | 11,84% | 19,93% | 0,933 | 0,734 | 0,823 | 0,890 | 76,0% | 763/763 |
| Cohere Transcribe 03-2026 (sin formato) | 4.132 MB | no disponible | 16,98% | no disponible | no disponible | 0,933 | 0,644 | 0,819 | 0,893 | 81,1% | no disponible |

En VoiceCodeBench (300 clips, 1.482 entidades), el autor reporta 9,54% de WER invariante al formato y 60,19% de CTEM determinista sin la cabeza, y 9,56% de WER y 60,66% de CTEM con la cabeza en modo A.

## Requisitos de hardware

- RAM: pico de 1.057 MB con los ajustes de onnxruntime recomendados (enable_cpu_mem_arena=False, enable_mem_pattern=False, session.set_denormal_as_zero=1).
- Disco: 263,5 MB para el ASR y 6,25 MB adicionales para la cabeza de formato.
- CPU: funciona en 4 hilos con 67,6-85,7x tiempo real; no requiere GPU.
- GPU: no se documenta soporte ni requisitos de GPU; el modelo esta empaquetado para onnxruntime en CPU.
- Cabe en cualquier equipo de consumo, incluidos portatiles modestos, dado el bajo consumo de memoria.
- Despliegue: onnxruntime; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (son frameworks para modelos generativos, no aplicables directamente a este ASR).
- Latencia de la cabeza de formato: 0,498 ms de mediana para 20 palabras en CPU de 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER representativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Desktop Live EN v1 | 470M base, 259,4 MB int4 | no disponible | OA-7 5,54; LS-C 1,35 | Apache-2.0 | Hugging Face, ONNX |
| Cohere Transcribe 03-2026 | 2B | no disponible | OA-7 5,42; LS-C 1,22 | no disponible en la informacion | Hugging Face |
| Phonon-2 | no disponible (2,1 bits) | no disponible | OA-7 5,21; LS-C 2,11 | no disponible en la informacion | Hugging Face |
| IBM Granite 5.0 470M | 470M | no disponible | OA-7 5,78; LS-C 1,36 | no disponible en la informacion | Hugging Face |

SonoJot destaca por su reducido tamano y su ejecucion en CPU, mientras que Cohere Transcribe obtiene mejor WER en LibriSpeech y VoxPopuli a costa de un modelo 16 veces mayor y dependiente de GPU para un rendimiento practico. Phonon-2 es mas pequeno y rapido pero con peor WER en la mayoria de conjuntos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El modelo base es un fine-tuning de Granite Speech; hereda los sesgos acusticos y linguisticos de los datos de entrenamiento (LibriSpeech, AMI, VoxPopuli, Common Voice), con posible sesgo hacia habla de dominio publico y lectura.
- Riesgo de alucinacion en pasajes de audio ruidoso o silencioso, comun en modelos CTC; la cabeza de formato puede introducir puntuacion incorrecta aunque no altere los logits del ASR.
- El WER en habla con acento (14,71% en EDACC-500) y en dominios especificos como GigaSpeech (9,30%) es notablemente superior al de LibriSpeech.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del modelo base y de los conjuntos citados.
- No soporta tool calling, agentes ni razonamiento multi-paso; es exclusivamente un motor ASR.
- El ajuste de memoria de onnxruntime es necesario para alcanzar el pico de 1.057 MB; sin el, el consumo puede ser mayor.
- No se documentan requisitos de contexto ni limites de duracion de audio.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-desktop-en-v1
- Portal de investigacion y benchmarks: https://cody-stevens.github.io/sonojot-research/
- Repositorio de investigacion: https://github.com/Cody-Stevens/sonojot-research
- Aplicacion SonoJot: https://sonojot.com
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
