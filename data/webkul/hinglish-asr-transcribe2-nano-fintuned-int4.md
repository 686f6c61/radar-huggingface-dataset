# webkul/hinglish-asr-transcribe2-nano-fintuned-int4

## Resumen

Hinglish ASR — Cohere Transcribe 2 Nano Fine-Tuned (INT4) es un checkpoint de reconocimiento automático del habla (ASR) desarrollado por Webkul, obtenido mediante ajuste fino de parametros completos sobre el modelo base CohereLabs/cohere-transcribe-2.0-nano y posteriormente cuantizado a 4 bits con bitsandbytes NF4. El modelo esta especializado en voz con cambio de codigo hindi-ingles (Hinglish) y genera transcripciones en hindi romanizado e ingles, siguiendo el estilo de escritura presente en los datos de entrenamiento.

El problema que resuelve es la transcripcion de audio bilingue donde los hablantes alternan entre hindi, ingles y hindi escrito con alfabeto latino, un escenario frecuente en India y en comunidades de la diaspora. La arquitectura subyacente es encoder-decoder: un encoder FastConformer de 24 capas y un decoder Transformer de 4 capas, con entrada de audio mono a 16 kHz.

El checkpoint ocupa aproximadamente 375 MB en disco y, segun la evaluacion interna del proyecto sobre 321 ejemplos (unos 100,2 minutos de audio), obtiene un 7,14 % de WER ITN y un 4,78 % de CER ITN. Es relevante por su tamano reducido, su licencia Apache 2.0 y su enfoque especifico en un caso de uso poco cubierto por los modelos ASR generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: encoder FastConformer de 24 capas + decoder Transformer de 4 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (bitsandbytes NF4 con doble cuantizacion y computo en FP16) |
| Idiomas soportados | Hindi, ingles (incluye hindi romanizado y cambio de codigo Hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano aproximado del repo: 0,4 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura encoder-decoder del base Cohere Transcribe 2 Nano. El encoder es un FastConformer de 24 capas que procesa la onda de audio mono convertida en caracteristicas acusticas, y el decoder es un Transformer de 4 capas que genera la secuencia de tokens de transcripcion. La entrada es una senal de audio mono a 16 kHz y la salida es texto Hinglish en estilo romanizado.

El proceso de entrenamiento consistio en un ajuste fino supervisado de parametros completos sobre el base antes de la cuantizacion, orientado a transcripciones verbatim de habla con cambio de codigo hindi-ingles. Posteriormente se aplico cuantizacion NF4 de 4 bits de bitsandbytes con doble cuantizacion a las capas lineales, manteniendo el computo en FP16. No se introdujo una arquitectura nueva en la version INT4. El numero de tokens de entrenamiento, la composicion exacta del dataset y si hubo etapas de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Transcripcion automatica de voz para audio mono a 16 kHz con salida verbatim.
- Reconocimiento de habla con cambio de codigo hindi-ingles (Hinglish).
- Generacion de transcripciones en hindi romanizado e ingles en el estilo de los datos de entrenamiento.
- Procesamiento de audio mediante la plantilla de chat de ASR incluida (`chat_template.jinja`).
- Configuracion de transcripcion verbatim a traves del procesador (`transcript_mode="verbatim"`).
- Deteccion de idioma opcional mediante el parametro `language` del procesador (en el ejemplo se usa `None`).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de atencion al cliente en banca o telecomunicaciones en India: el modelo convierte grabaciones donde el cliente mezcla hindi romanizado e ingles en texto util para analitica y compliance, gracias a su especializacion en cambio de codigo.
- Subtitulado de contenido de YouTube y podcasts en Hinglish: permite generar subtitulos automaticos de creadores que hablan en hindi romanizado e ingles sin pasar por un modelo ASR generalista que transcribiria en devanagari o perderia el cambio de codigo.
- Analisis de llamadas de centros de contacto para control de calidad: el tamano de 375 MB permite desplegar el modelo en GPUs de consumo o en nodos con CUDA y procesar lotes de audios con un coste de infraestructura bajo.
- Generacion de actas y notas de reuniones internas en empresas con equipos indios: el modelo transcribe reuniones en las que se alternan terminos tecnicos en ingles con conversacion en hindi romanizado, manteniendo el texto legible para hispanohablantes y para el propio equipo.
- Investigacion linguistica sobre cambio de codigo: el checkpoint proporciona transcripciones verbatim que preservan la alternancia de lenguas, utiles para construir corpus anotados de Hinglish.
- Pipeline de voz a texto para asistentes de voz en aplicaciones moviles dirigidas al mercado indio: al ser una version INT4 de 4 bits, encaja en despliegues con presupuesto de VRAM limitado y latencia moderada.
- Accesibilidad y documentacion de entrevistas cualitativas: transcripcion de entrevistas donde los informantes hablan en Hinglish, facilitando su posterior analisis tematico y traduccion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la evaluacion interna del proyecto sobre un conjunto congelado de 321 ejemplos (aproximadamente 100,2 minutos de audio). No son resultados verificados de forma independiente.

| Metrica | Valor |
|---|---|
| WER ITN | 7,14 % |
| CER ITN | 4,78 % |
| WER raw | 7,17 % |
| CER raw | 4,81 % |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) ni comparativas frente a otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 375 MB en disco en formato INT4 NF4; con overhead de activaciones, procesador y cache, la inferencia cabe holgadamente en GPUs con 4 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU CUDA compatible con PyTorch, Transformers, Accelerate y bitsandbytes; se puede ejecutar en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y tambien en A100 o H100 para despliegues de mayor volumen.
- Cabe en GPU de consumo: si, en cualquier GPU NVIDIA con al menos 4 GB de VRAM y soporte CUDA.
- Opciones de despliegue: el checkpoint esta pensado para inferencia en CUDA mediante Transformers y bitsandbytes. La model card indica explicitamente que la carga en CPU no esta soportada por esta configuracion. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos ASR en la informacion proporcionada. El unico punto de referencia es el modelo base CohereLabs/cohere-transcribe-2.0-nano, del que este checkpoint es un ajuste fino cuantizado; no se han publicado cifras del base en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webkul/hinglish-asr-transcribe2-nano-fintuned-int4 | no disponible | no disponible | WER ITN 7,14 % en conjunto interno de 321 ejemplos | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas ASR generalistas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de WER y CER son internos del proyecto y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El modelo esta especializado en Hinglish y en transcripcion en hindi romanizado; su rendimiento en hindi en devanagari, en otros idiomas o en variedades regionales no esta documentado.
- No esta soportada la carga en CPU en esta configuracion; requiere una GPU CUDA compatible con bitsandbytes.
- La cuantizacion INT4 NF4 introduce una perdida de precision potencial respecto al checkpoint en precision completa; no se proporcionan comparativas entre el modelo cuantizado y el no cuantizado.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento en audios ruidosos o con solapamiento de hablantes.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base CohereLabs/cohere-transcribe-2.0-nano y de los datos de entrenamiento antes de un despliegue en produccion.
- El numero de descargas del repositorio es 0 y fue creado en diciembre de 2026, por lo que no existe validacion comunitaria ni historial de uso en produccion.
- No se documenta el tamano del dataset de ajuste fino ni su composicion, lo que dificulta estimar la cobertura de acentos y dominios.

## Enlaces

- Hugging Face: https://huggingface.co/webkul/hinglish-asr-transcribe2-nano-fintuned-int4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Ejemplos de audio de muestra: https://huggingface.co/webkul/hinglish-asr-transcribe2-nano-finetuned/resolve/main/samples/hinglish_rice_chapati.wav ; https://huggingface.co/webkul/hinglish-asr-transcribe2-nano-finetuned/resolve/main/samples/hinglish_life_advice.wav ; https://huggingface.co/webkul/hinglish-asr-transcribe2-nano-finetuned/resolve/main/samples/hinglish_religion.wav ; https://huggingface.co/webkul/hinglish-asr-transcribe2-nano-finetuned/resolve/main/samples/hinglish_winter_food.wav
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
