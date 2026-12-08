# SonoJot/sonojot-desktop-en-v1

## Resumen

SonoJot Desktop Live EN v1 es un motor de reconocimiento automático del habla (ASR) en inglés, desarrollado por SonoJot, disenado para transcripcion local en tiempo real en CPU. Se construye como un fine-tuning del modelo IBM Granite Speech 5.0 470M TurboCTC, comprimido mediante cirugia de vocabulario y cuantizacion Gram-GPTQ de 4 bits a un artefacto ONNX de 263,5 MB, acompanado de un cabezal de formato acustico-prosodico de 6,25 MB que anade puntuacion, mayusculas y normalizacion de texto inversa (ITN). El paquete completo ocupa menos de 300 MB en disco y alcanza un pico de RAM de 1.057 MB.

El modelo resuelve el problema de la transcripcion de voz de alta calidad en entornos sin GPU, con licencia permisiva Apache-2.0 y sin dependencia de servicios en la nube. Su relevancia actual radica en que compite en WER con modelos mucho mayores: segun el autor, supera a Cohere Transcribe 03-2026 (2B parametros, 4,13 GB) en varios conjuntos de evaluacion (Fast-5, AMI-IHM, Earnings-22, EDACC) con una dieciseisava parte del tamano en disco.

La arquitectura subyacente es un encoder Conformer CTC de 16 capas con vocabulario ingles, entrenado sobre un pool estratificado de aproximadamente 1.150 horas de audio estrictamente permisivo, con aumentacion DSP para campo lejano y habla silenciosa. El modelo esta orientado exclusivamente al ingles y su uso previsto es la transcripcion en vivo en aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (derivado de IBM Granite Speech 5.0 470M TurboCTC), 16 capas |
| Parametros totales | 470M (modelo base); artefacto final de 263,5 MB en INT4 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 Gram-GPTQ (todas las 160 matrices), INT8 para el cabezal de formato |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime); cabezal de formato en ONNX INT8 |
| Tamano en disco | 263,5 MB ASR + 6,25 MB cabezal de formato |
| Pico de RAM | 1.057 MB |
| Modelo base | ibm-granite/granite-speech-5.0-470m-turboctc |
| Libreria | onnxruntime |
| RTFx (4 hilos CPU) | 67,6-85,7x |

## Arquitectura y entrenamiento

El modelo parte de IBM Granite Speech 5.0 470M TurboCTC, un encoder Conformer con salida CTC. Sobre esa base, SonoJot aplica una cirugia de vocabulario para restringirlo al ingles y una cuantizacion Gram-GPTQ de 4 bits sobre las 160 matrices del modelo, comprimiendo los 945 MB en BF16 hasta 259,4 MB en ONNX con perdida de cuantizacion casi nula segun el autor. El resultado se exporta a ONNX para ejecucion con onnxruntime en CPU.

El entrenamiento se realizo sobre un pool estratificado de aproximadamente 1.150 horas estrictamente permisivo, con datos de LibriSpeech, AMI, VoxPopuli, LoquaciousSet, Common Voice 17 y People's Speech, entre otros. Se aplico aumentacion DSP nativa (Soft-Knee DSP, respuestas de impulso de sala) y un margen de blank de +0,4, con consenso multi-profesor usando Qwen3-1.7B y Granite-5.0-2B. Segun el autor, esto reduce el WER en campo lejano AMI-SDM en 2,48 puntos porcentuales frente al Granite BF16 original de 945 MB. El cabezal de formato es un modelo independiente entrenado en espacio limpio que consume los estados ocultos congelados de 1024 dimensiones del Conformer, seis escalares prosodicos CTC y ocho pistas superficiales, sin modificar los logits del ASR.

## Capacidades

- Reconocimiento de voz en ingles con salida CTC, optimizado para transcripcion en tiempo real.
- Puntuacion, mayusculas y normalizacion de texto inversa (ITN) mediante el cabezal de formato incluido (13 tipos de ITN, 763/763 en el conjunto de prueba del autor).
- Deteccion de fin de frase e interrogacion (F1 de 0,823 en preguntas).
- Personalizacion sin entrenamiento mediante hotwords personalizadas escritas (1,7 KB, reduccion del 39-48 % en B-WER) y auto-trie de sesion rodante para palabras raras en reuniones largas (reduccion de 2,1-4,4 puntos en turnos posteriores).
- Robustez en campo lejano y habla silenciosa gracias al entrenamiento con DSP y respuestas de impulso de sala.
- Ejecucion nativa en CPU con onnxruntime, sin GPU.
- Soporte de evaluacion en VoiceCodeBench para entidades y terminos tecnicos.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Transcripcion en vivo en aplicaciones de escritorio: el modelo cabe en menos de 300 MB y se ejecuta a 67,6-85,7x tiempo real en 4 hilos de CPU, lo que permite dictado y subtitulado local sin conexion ni GPU.
- Reuniones y actas automaticas: con el cabezal de formato se obtiene texto puntuado y con mayusculas, y el auto-trie de sesion mejora el reconocimiento de nombres y terminos raros en turnos posteriores de reuniones largas.
- Subtitulado de contenido audiovisual: el bajo consumo de RAM (1.057 MB) y la velocidad en CPU permiten generar subtitulos en equipos modestos o en entornos de servidor sin acelerador.
- Asistentes de voz en el borde (edge): al ser un artefacto ONNX pequeno y Apache-2.0, se puede integrar en aplicaciones de escritorio o dispositivos con recursos limitados para comandos y dictado.
- Transcripcion de llamadas y atencion al cliente: el modelo maneja audio telefónico y de campo lejano (AMI, Earnings-22) con WER competitivo, adecuado para analitica de conversaciones.
- Dominios con jerga especifica: las hotwords personalizadas permiten adaptar el reconocimiento a vocabulario medico, legal o tecnico sin reentrenar, con reducciones de B-WER del 39-48 %.
- Evaluacion de accesibilidad: dictado por voz para usuarios con movilidad reducida en aplicaciones locales, con latencia baja y sin envio de audio a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), WER en porcentaje, menor es mejor:

| Conjunto | SonoJot Desktop Live EN v1 | Cohere Transcribe 03-2026 (2B) | Phonon-2 (2,1 bits) | Granite 5.0 470M BF16 |
|---|---|---|---|---|
| OpenASR-7 (media) | 5,54 | 5,42* | 5,21* | 5,78 |
| Pooled-8 | 6,06 | no disponible | no disponible | 6,36 |
| Fast-5 | 5,33 | 5,70 | 7,24 | 5,48 |
| LibriSpeech test-clean | 1,35 | 1,22 | 2,11 | 1,36 |
| LibriSpeech test-other | 2,63 | 2,34 | 4,32 | 2,71 |
| AMI-IHM | 8,08 | 8,49 | 11,37 | 8,15 |
| AMI-SDM | 21,99 | 22,52† | 29,87† | 24,47 |
| VoxPopuli | 5,70 | 5,58 | 7,11 | 5,83 |
| Earnings-22 | 8,89 | 10,87 | 11,33 | 9,35 |
| GigaSpeech | 9,30 | no disponible | no disponible | 9,48 |
| SPGISpeech | 2,81 | no disponible | no disponible | 3,55 |
| EDACC-500 (acentos) | 14,71 | 15,73 | 15,24 | 15,52 |
| FLEURS-EN | 6,34 | 6,27 | 7,20 | 6,53 |

*\*Cifra oficial del creador o del leaderboard de Hugging Face. †Rebanada de 500 enunciados de AMI-SDM.*

Rendimiento del cabezal de formato (SonoJot-FormatBench-v1, 5.229 enunciados):

| Configuracion | Tamano | Latencia 4 hilos (20 palabras) | PC-WER | FLEURS | Earnings-22 | Sentence F1 | Comma F1 | Case F1 | ITN real |
|---|---|---|---|---|---|---|---|---|---|
| Desktop Live (crudo) | 263,5 MB | no disponible | 16,13 % | 12,23 % | 20,02 % | 0,933 | 0,731 | 0,877 | 73,4 % |
| Desktop Live + Format Head (modo B) | +6,25 MB | 0,498 ms | 15,88 % | 11,84 % | 19,93 % | 0,933 | 0,734 | 0,890 | 76,0 % |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU con onnxruntime.
- RAM: pico de 1.057 MB con la configuracion de ORT del autor (arena de memoria CPU y patrones de memoria desactivados, denormales a cero).
- GPU: no necesaria; no se documenta aceleracion por GPU.
- CPU: se reportan 67,6-85,7x tiempo real con 4 hilos; el cabezal de formato tarda 0,498 ms de mediana con 20 palabras en 4 hilos.
- Cabe en cualquier equipo de escritorio moderno; no requiere GPU de consumo.
- Despliegue: onnxruntime (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 67,6-85,7x en CPU de 4 hilos; no se publican cifras de latencia absoluta por utterance mas alla del cabezal de formato.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Pico de RAM | RTFx CPU (4 hilos) | WER OpenASR-7 | Licencia | Ejecucion |
|---|---|---|---|---|---|---|---|
| SonoJot Desktop Live EN v1 | 470M (INT4) | 263,5 MB (+6,25 MB cabezal) | 1.057 MB | 67,6-85,7x | 5,54 | Apache-2.0 | CPU (ONNX) |
| Cohere Transcribe 03-2026 | 2B (BF16) | 4.132 MB | 4.869 MB | 9,9x | 5,42* | no disponible | no disponible |
| Phonon-2 | no disponible (2,1 bits) | 163,5 MB | 1.404 MB | 139-151x | 5,21* | no disponible | no disponible |
| IBM Granite 5.0 470M (stock) | 470M (BF16) | 945 MB | no disponible | no disponible | 5,78 | no disponible | no disponible |

*\*Cifra oficial del creador o del leaderboard de Hugging Face.*

SonoJot ofrece el mejor equilibrio entre tamano, RAM y WER en CPU del grupo, con licencia Apache-2.0 explicita. Phonon-2 es mas pequeno y rapido pero con peor WER en la mayoria de conjuntos. Cohere Transcribe es ligeramente mejor en OpenASR-7 y LibriSpeech, pero ocupa 16 veces mas disco y es mucho mas lento en CPU.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false).
- El WER en audio con acentos (EDACC-500: 14,71 %) y en campo lejano (AMI-SDM: 21,99 %) es notablemente superior al de audio limpio; el rendimiento en produccion dependera de la calidad del microfono y del entorno.
- Riesgo de alucinacion y errores en nombres propios, terminos tecnicos y entidades; el autor mitiga esto con hotwords, pero no lo elimina.
- El cabezal de formato introduce un coste adicional de 6,25 MB y una dependencia extra; su entrenamiento es en espacio limpio y su comportamiento fuera de dominio no esta documentado.
- No se documentan sesgos especificos, pero al entrenar sobre datasets publicos en ingles puede heredar sesgos de acento, genero y origen de esos corpus.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento deben cumplir sus propias condiciones; verificar la procedencia completa antes de produccion.
- No hay soporte documentado de tool calling, agentes ni otras modalidades.
- La fecha de creacion indicada (2026-12-01) es futura respecto a la informacion disponible; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-desktop-en-v1
- Portal de investigacion y benchmarks: https://cody-stevens.github.io/sonojot-research/
- Repositorio de investigacion: https://github.com/Cody-Stevens/sonojot-research
- Aplicacion SonoJot: https://sonojot.com
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
