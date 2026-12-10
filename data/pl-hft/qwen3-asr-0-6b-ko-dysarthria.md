# PL-HFT/qwen3-asr-0.6b-ko-dysarthria

## Resumen

Qwen3-ASR-0.6B-ko-dysarthria es un modelo de reconocimiento automatico del habla (ASR) especializado en coreano, con enfasis en habla disartrica (trastornos del habla de origen neurologico). Lo publica el autor PL-HFT como un checkpoint fusionado (merge) de un adaptador LoRA sobre el modelo base Qwen/Qwen3-ASR-0.6B-hf, que combina un LLM Qwen3 de 0,6B parametros con el codificador de audio AuT. El resultado es un modelo de 782 millones de parametros reales (611 tensores, 1,56 GB en bfloat16) que transcribe audio a texto en coreano.

El problema que resuelve es concreto y bien documentado: al ajustar Qwen3-ASR-0.6B solo con habla disartrica, el modelo pierde precision sobre habla tipica (el CER sube del 4,63 % al 15,01 % en ajuste completo y al 8,02 % con LoRA solo de disartria). Este modelo aplica un ajuste LoRA conjunto sobre un corpus combinado de habla disartrica y tipica, con lo que reduce el CER en ambos dominios a la vez (0,79 % en disartria y 1,97 % en habla tipica). Es relevante porque demuestra que un modelo pequeno puede cubrir dos dominios de habla sin sacrificar uno por el otro.

La arquitectura es la de Qwen3-ASR (LLM mas encoder de audio), con un contrato de audio estricto: 16 kHz mono y segmentos de hasta 29,5 segundos. La licencia es Apache 2.0 y los pesos estan en safetensors, listos para transformers 5.13.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR: LLM Qwen3-0.6B + encoder de audio AuT |
| Parametros totales | 782.426.112 (611 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio <= 29,5 s) |
| Tipos de cuantizacion | bfloat16 (pesos publicados); version GGUF disponible en repo separado (transcribe.cpp) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, bfloat16, 1.564.928.088 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR: un codificador de audio AuT que procesa la senal acustica y un LLM Qwen3 de 0,6B parametros que genera la transcripcion como texto condicionado. El checkpoint publicado es la fusion en float32 del adaptador LoRA PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA (r=64, lora_alpha=128, 250 modulos) sobre Qwen/Qwen3-ASR-0.6B-hf, guardada despues en bfloat16. Al eliminar los hooks de PEFT en tiempo de ejecucion, el arranque y la inferencia en streaming son mas rapidos que usando el adaptador por separado.

El entrenamiento es un SFT con plantilla de chat (chat-template SFT) de una sola epoca sobre el corpus combinado de habla disartrica y tipica. La salida del asistente sigue el formato `language Korean<asr_text>{transcript}`, que debe recortarse tras la etiqueta `<asr_text>` en postproceso. El corpus de entrenamiento combina datos de AI-Hub 013 (habla disartrica) y AI-Hub 109 (habla tipica). La innovacion principal no es arquitectonica sino de estrategia de entrenamiento: el ajuste conjunto elimina el compromiso entre dominios que aparece al especializar solo en disartria.

## Capacidades

- Transcripcion de voz a texto en coreano, tanto de habla tipica como disartrica.
- Reconocimiento robusto de habla con alteraciones neurologicas (disartria), con CER declarado por debajo del 1 % en el conjunto de test de disartria.
- Procesamiento de audio en formato 16 kHz mono con segmentos de hasta 29,5 segundos.
- Salida con prefijo de idioma y etiqueta `<asr_text>` que permite separar metadatos de la transcripcion.
- Inferencia en GPU CUDA, Apple MPS y CPU (con float32 en CPU).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene capacidades de vision, audio generativo ni traduccion; el idioma de salida es coreano.

## Casos de uso

- Subtitulado y transcripcion de contenido en coreano: el modelo procesa segmentos de hasta 29,5 s y permite dividir audio largo en bloques para generar subtitulos con CER bajo en habla tipica (1,97 % en el test de AI-Hub 109).
- Accesibilidad para personas con disartria: transcripcion de voz con trastornos neurologicos en aplicaciones de comunicacion asistida, donde el modelo logra un CER del 0,79 % en el test de AI-Hub 013.
- Historia clinica y documentacion medica: dictado de notas por parte de pacientes o profesionales con alteraciones del habla, aprovechando el ajuste especifico en disartria.
- Atencion al cliente en coreano: transcripcion de llamadas y conversaciones para analitica o generacion de actas, con un modelo pequeno (782 M parametros) que puede desplegarse en infraestructura modesta.
- Investigacion en ASR clinico: linea base reproducible para comparar estrategias de ajuste (LoRA frente a ajuste completo, entrenamiento conjunto frente a especializado) sobre los corpus AI-Hub 013 y 109.
- Procesamiento por lotes de corpus de voz: transcripcion masiva de grabaciones en coreano con un modelo de 1,56 GB en bfloat16, adecuado para pipelines con GPU de gama media.
- Despliegue en el borde o en local: al ser un modelo de 0,6B con version GGUF para transcribe.cpp, puede ejecutarse en equipos sin GPU dedicada para transcripcion en tiempo casi real.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto de test | N | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disartria + tipico (AI-Hub 013 + 109) | 38.599 | 1,51 | 5,70 |
| Disartria (AI-Hub 013) | 15.495 | 0,79 | 1,98 |
| Tipico (AI-Hub 109) | 23.104 | 1,97 | 8,02 |
| Externo, habla de conferencias (AI-Hub 71627) | 10.000 | 13,11 | 32,03 |

El autor documenta ademas la evolucion del CER en habla tipica segun la estrategia de ajuste: 4,63 % en el modelo base, 15,01 % con ajuste completo solo en disartria, 8,02 % con LoRA solo en disartria y 1,97 % con el ajuste conjunto de este checkpoint. En disartria, el CER baja del 4,26 % (base) al 0,79 % (modelo fusionado).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,6 GB de pesos mas memoria para activaciones y el encoder de audio; en la practica, entre 3 y 4 GB en GPU.
- En CPU, el modelo requiere float32 (unos 3,1 GB de pesos) y es viable para transcripcion por lotes no interactiva.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4); para mayor throughput, A100 o H100 en despliegues por lotes.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM; tambien en Apple Silicon via MPS.
- Opciones de despliegue: transformers >= 5.13.0 con Qwen3ASRForConditionalGeneration (requerido, sin peft); version GGUF para transcribe.cpp en el repo PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria | 782 M | coreano | ASR con ajuste conjunto disartria + tipico | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen/Qwen3-ASR-0.6B-hf | no disponible | multilingue | ASR general | no disponible | Hugging Face |
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA | 782 M (base + adaptador) | coreano | Adaptador LoRA sobre el base | Apache 2.0 | Hugging Face (peft) |

La comparacion con otros modelos ASR especializados en disartria coreana no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce coreano; no transcribe otros idiomas ni traduce.
- El rendimiento cae de forma notable en habla de conferencias externa (CER 13,11 %, WER 32,03 %), por lo que no debe asumirse un rendimiento uniforme fuera de los dominios de entrenamiento.
- El audio debe ser 16 kHz mono y segmentos de hasta 29,5 s; los segmentos mas largos requieren troceado previo.
- La salida incluye el prefijo `language Korean<asr_text>`; es obligatorio aplicar postproceso para extraer la transcripcion limpia.
- Requiere transformers >= 5.13.0; versiones anteriores no cargaran el modelo.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Riesgo de alucinacion en audio ruidoso o fuera de dominio: como modelo generativo, puede producir texto plausible no presente en la senal.
- Sesgos: no se documentan analisis de sesgo por edad, genero o variante dialectal; el corpus AI-Hub puede no representar toda la variacion del coreano.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones de los corpus AI-Hub empleados en el entrenamiento si su uso deriva de ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/qwen3-asr-0.6b-ko-dysarthria
- Adaptador LoRA: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA
- Version GGUF: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Coleccion del autor: https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Model card en coreano: https://huggingface.co/PL-HFT/qwen3-asr-0.6b-ko-dysarthria/blob/main/README.ko.md
