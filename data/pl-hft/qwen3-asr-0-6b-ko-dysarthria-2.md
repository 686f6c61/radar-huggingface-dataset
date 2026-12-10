# PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria

## Resumen

Qwen3-ASR-0.6B-ko-dysarthria es un modelo de reconocimiento automático del habla (ASR) en coreano, especializado en voz disártrica, desarrollado por PL-HFT. Se construye fusionando el adaptador LoRA `PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA` (r=64, lora_alpha=128, 250 módulos) sobre el modelo base `Qwen/Qwen3-ASR-0.6B-hf`, que combina un LLM Qwen3-0.6B con el codificador de audio AuT. El checkpoint resultante es autónomo y elimina la dependencia de PEFT en tiempo de ejecución, lo que acelera el arranque y la inferencia en streaming.

El problema que resuelve es concreto: al ajustar el modelo base únicamente con habla disártrica, el error sobre habla típica se degrada de forma severa (CER del 4,63 % al 15,01 % con fine-tuning completo, y al 8,02 % con LoRA solo disártrica). El entrenamiento conjunto de una época sobre un corpus combinado elimina ese compromiso entre dominios y reduce el CER simultáneamente en habla disártrica (4,26 % a 0,79 %) y típica (4,63 % a 1,97 %).

El modelo tiene 782.426.112 parámetros (611 tensores en safetensors bfloat16, 1.564.928.088 bytes) y un repositorio de 1,6 GB. Es relevante por su tamaño compacto, su licencia Apache 2.0 y su enfoque en accesibilidad: permite desplegar transcripción de habla con alteraciones motoras en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: LLM Qwen3-0.6B + codificador de audio AuT (Qwen3-ASR) |
| Parametros totales | 782.426.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentos de audio de hasta 29,5 s) |
| Tipos de cuantizacion | bfloat16 (pesos publicados); GGUF disponible en repositorio separado |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 611 tensores) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR: un codificador de audio AuT que procesa la señal acústica y un LLM Qwen3-0.6B que genera la transcripción como texto condicionado. La entrada de audio es mono a 16 kHz con segmentos de duración máxima de 29,5 s. El entrenamiento se realizó como SFT con plantilla de chat, donde la salida del asistente sigue el formato `language Korean<asr_text>{transcript}`; tras la inferencia debe eliminarse el prefijo hasta `<asr_text>`.

El ajuste se hizo mediante LoRA de una época sobre un corpus combinado de habla disártrica y habla típica coreana (datasets AI-Hub 013 y 109), con r=64, lora_alpha=128 y 250 módulos adaptados. Posteriormente, el adaptador se fusionó en el modelo base en float32 y se guardó en bfloat16. La innovación principal es metodológica: el entrenamiento conjunto evita el olvido catastrófico del habla típica que provoca el ajuste solo con disártrica, manteniendo mejoras en ambos dominios. No se documentan fases de RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla en coreano, con especial robustez ante voz disártrica.
- Transcripción de habla típica coreana sin degradación significativa respecto al modelo base.
- Procesamiento de segmentos de audio de hasta 29,5 s, mono, 16 kHz.
- Inferencia en streaming (el formato fusionado elimina las envolturas de PEFT y reduce la latencia de arranque).
- Salida con etiquetas de idioma y texto delimitado por la etiqueta `asr_text`.
- Despliegue en CPU, CUDA y MPS según el fragmento de código de la model card.
- No se documentan tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Subtitulado y transcripción de reuniones con participantes con disartria: el modelo mantiene un CER del 0,79 % en habla disártrica, lo que permite generar actas fiables en entornos corporativos inclusivos.
- Aplicaciones de accesibilidad para comunicación aumentativa: integrado en un dispositivo o app móvil, transcribe la voz del usuario con alteraciones motoras para sintetizar o mostrar texto en tiempo real.
- Atención al cliente telefónica en coreano: al conservar un CER del 1,97 % en habla típica, puede usarse como capa ASR en sistemas de IVR sin degradar la experiencia de usuarios sin disartria.
- Documentación clínica: transcripción de sesiones de logopedia o evaluación de pacientes con disartria, donde el bajo CER facilita el análisis posterior del habla.
- Investigación en fonética clínica: el modelo permite comparar transcripciones de habla patológica y típica con una única arquitectura, reduciendo la variabilidad entre herramientas.
- Despliegue en edge o en hardware modesto: con 782 M de parámetros y pesos en bfloat16, cabe en GPUs de consumo y en CPU, lo que habilita transcripción local sin enviar audio a la nube.
- Generación de corpus etiquetados: uso como anotador automático de grabaciones coreanas con disartria para ampliar datasets de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Dataset de evaluacion | Muestra | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disartria + habla tipica (AI-Hub 013 + 109) | 38.599 | 1,51 | 5,70 |
| Disartria coreana (AI-Hub 013) | 15.495 | 0,79 | 1,98 |
| Habla tipica coreana (AI-Hub 109) | 23.104 | 1,97 | 8,02 |
| Discurso externo coreano (AI-Hub 71627) | 10.000 | 13,11 | 32,03 |

El autor reporta ademas las siguientes comparaciones de ablacion: el modelo base obtiene 4,63 % CER en habla tipica y 4,26 % en disartrica; el fine-tuning completo solo con disartrica degrada el habla tipica a 15,01 % CER; el LoRA solo con disartrica la degrada a 8,02 % CER.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB en bfloat16 para los pesos; con activaciones y buffers de audio, cabe holgadamente en GPUs con 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte bfloat16 (RTX 30xx/40xx, A100, H100); tambien funciona en Apple Silicon via MPS y en CPU en float32.
- Cabe en GPU de consumo: si, incluidas GTX 16xx (con float16/float32) y RTX 3050 en adelante.
- Opciones de despliegue: transformers >= 5.13.0 con `Qwen3ASRForConditionalGeneration`; existe una version GGUF para `transcribe.cpp` en `PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF`. No se documenta soporte para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que la fusion elimina las envolturas de PEFT y acelera el arranque y la inferencia en streaming, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | CER disartria (coreano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria | 782 M | 29,5 s por segmento | 0,79 % (AI-Hub 013) | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-ASR-0.6B-hf (base) | ~0,6 B | No disponible | 4,26 % (segun el autor) | Apache 2.0 | Hugging Face |
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA | ~0,6 B + adaptador | 29,5 s por segmento | 0,79 % (segun el autor) | Apache 2.0 | Hugging Face (requiere PEFT) |

No se dispone de datos publicados de otros modelos ASR coreanos especializados en disartria en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Solo soporta coreano; no se ha validado su comportamiento en otros idiomas.
- Los segmentos de audio deben ser de 16 kHz, mono y de hasta 29,5 s; audios mas largos requieren segmentacion previa.
- El rendimiento cae de forma notable en dominio externo: CER del 13,11 % y WER del 32,03 % en el test de discurso externo (AI-Hub 71627), frente a menos del 2 % en los tests internos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- Riesgo de alucinacion en audio ruidoso o muy degradado, comun en modelos ASR generativos; conviene validar con umbrales de confianza en produccion.
- La salida incluye prefijos como `language Korean` y la etiqueta `asr_text` que deben eliminarse; un parseo incorrecto puede introducir texto espurio en la transcripcion.
- Requiere transformers >= 5.13.0 con `Qwen3ASRForConditionalGeneration`; versiones anteriores no cargan el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta evaluacion de sesgos por genero, edad o tipo de disartria.
- No se documentan capacidades de diarizacion, puntuacion automatica ni marcas de tiempo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria
- Adaptador LoRA: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA
- Version GGUF: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Coleccion del autor: https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Model card en coreano: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria/blob/main/README.ko.md
