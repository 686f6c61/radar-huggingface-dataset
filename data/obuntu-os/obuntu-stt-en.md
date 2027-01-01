# obuntu-os/obuntu-stt-en

## Resumen

OSmund STT English (`obuntu-os/obuntu-stt-en`) es un modelo de reconocimiento automático del habla (ASR) en ingles, distribuido en formato CTranslate2 para su uso con `faster-whisper`. Lo desarrolla obuntu-os (anteriormente Obuntu, ahora OSmund), y deriva de `distil-whisper/distil-small.en` mediante un ajuste fino con LoRA orientado a comandos de voz de escritorio y dictado en ingles britanico y general.

El modelo ocupa 168 MB en disco (0,2 GB de repositorio) y se publica bajo licencia MIT, lo que permite uso comercial sin restricciones. Su relevancia practica reside en que ofrece inferencia local y offline con una huella minima de memoria, mejorando ligeramente las metricas de error de palabra del modelo base en los tres benchmarks publicados.

Al tratarse de una variante destilada de Whisper, no es un transformer de gran escala: prioriza velocidad y consumo reducido frente a la cobertura multilingue, ya que solo soporta ingles. Es una opcion adecuada para integraciones en aplicaciones de escritorio o sistemas embebidos donde el coste computacional y la privacidad son prioritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado (encoder-decoder transformer), exportado a CTranslate2 |
| Parametros totales | no disponible (derivado de distil-small.en, tamano de pesos 168 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper destilado small: 30 s por segmento) |
| Tipos de cuantizacion | no disponible (formato CTranslate2; el repo indica 168 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`faster-whisper`) |

## Arquitectura y entrenamiento

El modelo parte de `distil-whisper/distil-small.en`, una version destilada de Whisper Small en la que se reduce el numero de capas del decoder para acelerar la decodificacion manteniendo la calidad del encoder. Sobre esa base se aplico un ajuste fino con LoRA (adaptadores de bajo rango) segun la model card, dirigido especificamente a comandos de voz de escritorio y dictado en ingles britanico y general.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La unica informacion de entrenamiento verificable son los resultados comparativos frente al modelo base en LibriSpeech y MINDS-14, que indican una ganancia moderada en WER.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles.
- Optimizado para comandos de voz cortos de escritorio y dictado continuo.
- Mejora especifica en ingles britanico (`MINDS-14 en-GB`), segun los benchmarks publicados.
- Inferencia local y offline mediante `faster-whisper`/CTranslate2.
- Soporte de tool calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no aplica (modelo ASR).
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales (modo thinking, vision, audio adicional): no disponible.

## Casos de uso

- Dictado de escritorio en ingles: el modelo transcribe voz a texto en tiempo real con una huella de 168 MB, adecuado para aplicaciones de productividad que requieren funcionamiento offline y baja latencia.
- Comandos de voz para sistemas operativos o asistentes locales: su ajuste LoRA esta orientado a frases cortas de comando, lo que reduce errores en entradas breves y repetitivas.
- Subtitulado de grabaciones en ingles britanico: la mejora documentada en `MINDS-14 en-GB` (30,65 % frente a 31,48 % del base) lo hace preferible al modelo original para contenido con acento britanico.
- Integracion en aplicaciones de privacidad estricta: al ejecutarse completamente offline en CTranslate2, no requiere enviar audio a servicios en la nube, cumpliendo requisitos de proteccion de datos.
- Sistemas embebidos y dispositivos de bajo consumo: el tamano reducido permite desplegarlo en Raspberry Pi o mini-PC con CPU, usando `faster-whisper` con cuantizacion disponible en el ecosistema CTranslate2.
- Transcripcion por lotes en pipelines de datos: el formato CTranslate2 ofrece buen throughput en CPU y GPU, util para procesar archivos de audio en tareas de indexacion o busqueda.

## Benchmarks y rendimiento

| Benchmark publico (WER, menor es mejor) | Base `distil-small.en` | OSmund STT (`obuntu-stt-en`) | Delta |
|---|---:|---:|---:|
| LibriSpeech `test-clean` | 3,98 % | 3,80 % | -0,18 pts |
| LibriSpeech `test-other` | 8,96 % | 8,69 % | -0,27 pts |
| MINDS-14 `en-GB` | 31,48 % | 30,65 % | -0,83 pts |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo ASR y esas tareas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16/float32 dado el tamano de 168 MB de pesos; con cuantizacion int8 puede reducirse a unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) con margen sobrado; tambien funciona en GPU de datacenter (A100, H100) aunque es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `faster-whisper` (formato nativo CTranslate2), servidores compatibles con CTranslate2; tambien puede convertirse a otros formatos si se requiere.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; el formato CTranslate2 y la destilacion de Whisper Small suelen ofrecer decodificacion notablemente mas rapida que Whisper Small completo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `obuntu-os/obuntu-stt-en` | no disponible (168 MB) | 30 s por segmento (Whisper) | en | MIT | Hugging Face |
| `distil-whisper/distil-small.en` | no disponible (~166 M aprox., no confirmado) | 30 s por segmento | en | MIT | Hugging Face |
| `openai/whisper-small` | 244 M | 30 s por segmento | multilingue | MIT | Hugging Face |
| `openai/whisper-tiny` | 39 M | 30 s por segmento | multilingue | MIT | Hugging Face |

El modelo de obuntu-os mejora al base `distil-small.en` en los benchmarks publicados y comparte licencia MIT. Frente a `whisper-small` ofrece menor tamano y presumiblemente mayor velocidad, pero pierde cobertura multilingue. Frente a `whisper-tiny` es mas preciso a costa de mayor tamano. No hay datos publicados que permitan comparar WER con modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para transcripcion multilingue.
- Al ser un modelo destilado de Whisper Small, su precision en audio ruidoso o acentos no incluidos en el ajuste puede ser inferior a modelos mayores (medium, large-v3).
- Riesgo de alucinacion en transcripciones: los modelos Whisper pueden generar texto plausible en silencios o audio de baja calidad; conviene aplicar deteccion de actividad de voz (VAD).
- El ajuste LoRA se centro en comandos de escritorio e ingles britanico; el rendimiento en otros dominios (reuniones largas, jerga tecnica, musica) no esta documentado.
- Limitacion practica de contexto: la ventana tipica de Whisper es de 30 segundos por segmento, por lo que audios largos requieren segmentacion externa.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, sin restricciones adicionales conocidas.
- El nombre del modelo conserva "obuntu" aunque el proyecto haya pasado a llamarse OSmund; no es un error, sino compatibilidad hacia atras.
- No hay informacion publicada sobre sesgos especificos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/obuntu-os/obuntu-stt-en
- Repositorio GitHub: https://github.com/osmund-os/obuntu-ai
- Sitio del proyecto: https://osmund.uk
- Modelo base: https://huggingface.co/distil-whisper/distil-small.en
