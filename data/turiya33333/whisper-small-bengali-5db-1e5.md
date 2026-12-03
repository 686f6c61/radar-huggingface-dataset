# Turiya33333/whisper-small-bengali-5DB-1e5

## Resumen

whisper-small-bengali-5DB-1e5 es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-small, publicado por el usuario Turiya33333 en Hugging Face. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, disenada originalmente por OpenAI para transcripcion multilingue, y ha sido reentrenado para transcripcion de audio en bengali. Cuenta con 241.734.912 parametros, coherente con el tamano "small" de la familia Whisper.

El problema que aborda es la mejora de la transcripcion en un idioma concreto (bengali) respecto al modelo base multilingue, mediante un ajuste fino supervisado sobre un corpus no especificado en la model card. La model card indica que el conjunto de entrenamiento figura como "None", por lo que la composicion y el origen de los datos no estan documentados publicamente.

Es relevante como ejemplo de adaptacion de bajo coste de un modelo ASR abierto a un idioma de bajos recursos, si bien los resultados declarados (WER de 68,99 % y CER de 27,36 %) son elevados y limitan su uso en produccion sin una evaluacion adicional. La licencia Apache 2.0 facilita su reutilizacion comercial, pero la falta de documentacion sobre datos y condiciones de entrenamiento exige cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bengali (idioma objetivo del ajuste fino); no se documentan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper small: un encoder transformer que procesa espectrogramas log-Mel de audio y un decoder transformer autorregresivo que genera tokens de transcripcion. La ventana de entrada estandar de Whisper es de 30 segundos de audio, con padding para fragmentos mas cortos. No se documentan modificaciones estructurales respecto al modelo base.

El ajuste fino se realizo con el Trainer de Hugging Face durante 10 epocas, con learning rate 1e-5, batch total de 64 (batch 32 x acumulacion de gradientes 2), optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-8, scheduler lineal con 100 pasos de warmup, semilla 42 y precision mixta nativa (AMP). El dataset de entrenamiento no esta identificado en la model card (aparece como "None"), por lo que no se puede verificar su tamano, composicion ni calidad. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Las versiones de framework declaradas son Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Transcripcion de voz a texto (ASR) en bengali, con salida de texto plano.
- Procesamiento de audio de hasta 30 segundos por inferencia (ventana estandar de Whisper).
- Segmentacion y transcripcion por chunks mediante el pipeline de transformers para audios mas largos.
- No se documenta soporte de traduccion a ingles (task translate) ni de deteccion de idioma fiable tras el ajuste.
- No se documenta tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- Capacidades multilingues: no verificadas; el ajuste fino se orienta a bengali y puede degradar el rendimiento en otros idiomas del modelo base.
- No se documentan modos especiales (thinking, vision, audio adicional) mas alla del audio de entrada propio de Whisper.

## Casos de uso

- Transcripcion de reuniones y entrevistas en bengali: el modelo puede convertir grabaciones de audio en texto para actas o subtitulos, aunque el WER declarado (68,99 %) exige revision humana o un modelo superior para produccion.
- Generacion de subtitulos para contenido audiovisual bengali: pipeline de ASR por segmentos de 30 segundos con post-procesado y correccion manual.
- Investigacion en ASR de bajos recursos: punto de partida reproducible para experimentar con ajuste fino adicional, aumento de datos o decodificacion con modelos de lenguaje.
- Prototipado rapido de asistentes de voz en bengali: integracion en demos o pruebas de concepto donde el coste computacional es bajo (241 M de parametros).
- Transcripcion de notas de voz en aplicaciones moviles o de escritorio: el tamano reducido permite despliegue en CPU o GPU consumer con cuantizacion.
- Analisis de corpus orales para linguistica o ciencias sociales: transcripcion masiva con revision posterior para estudios de habla bengali.
- Preetiquetado de datos de audio: generacion de transcripciones iniciales que anotadores humanos corrigen, reduciendo el coste de etiquetado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto de evaluacion (no se especifica el conjunto):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,4597 |
| WER | 68,9932 % |
| CER | 27,3596 % |

Evolucion durante el entrenamiento (seleccion de epochs relevantes):

| Epoca | Paso | Validation loss | WER | CER |
|---|---|---|---|---|
| 1,2675 | 100 | 0,6747 | 87,3996 | 41,2457 |
| 3,8025 | 300 | 0,3183 | 72,5139 | 28,3256 |
| 6,3312 | 500 | 0,3665 | 69,9815 | 27,0276 |
| 8,8662 | 700 | 0,4375 | 68,9932 | 26,9269 |
| 10,0 | 790 | 0,4597 | 68,9932 | 27,3596 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El model-index oficial no contiene resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241 M de parametros); en fp16, alrededor de 0,5 GB. El consumo real depende del tamano de batch y de la longitud de audio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100) para inferencia en fp16; el modelo es muy ligero.
- Cabe en GPU consumer practicamente cualquiera, e incluso en CPU con latencia aceptable para audios cortos.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), vLLM no aplica (no es LLM generativo de texto), llama.cpp no soporta Whisper de forma nativa; alternativas: faster-whisper (CTranslate2), whisper.cpp, Hugging Face Inference Endpoints (el modelo es endpoints_compatible) y TGI no aplica.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turiya33333/whisper-small-bengali-5DB-1e5 | 241,7 M | 30 s por inferencia | 68,99 % (conjunto no especificado) | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | 30 s por inferencia | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s por inferencia | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s por inferencia | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de resultados comparativos de WER en bengali para estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- WER de 68,99 % y CER de 27,36 % en el conjunto de evaluacion declarado: tasas muy altas que indican baja calidad de transcripcion y hacen el modelo inadecuado para produccion sin revision humana o mejoras adicionales.
- Dataset de entrenamiento no documentado ("None" en la model card): no se puede evaluar la representatividad, el dominio ni la calidad de los datos, lo que impide estimar el sesgo y la generalizacion.
- Posible sobreajuste: la validation loss aumenta a partir de la epoca 3-4 mientras el WER sigue bajando ligeramente, lo que sugiere desajuste entre la metrica de perdida y la calidad de transcripcion.
- No se documenta el conjunto de evaluacion, por lo que las cifras no son comparables con otros trabajos sin reproducir la evaluacion.
- El ajuste fino a un solo idioma puede degradar el rendimiento multilingue del modelo base; el uso en otros idiomas no esta verificado.
- Riesgo de alucinacion de texto en segmentos con ruido, silencios o audio fuera de dominio, comportamiento conocido en modelos Whisper.
- Sesgos potenciales derivados de los datos de entrenamiento no documentados (variedades dialectales, genero, edad, acentos).
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre la procedencia de los datos de entrenamiento traslada al usuario la responsabilidad de verificar el cumplimiento normativo.
- Repositorio de 23,2 GB, probablemente por artefactos de entrenamiento (checkpoints, logs de tensorboard); conviene descargar solo los pesos finales.
- El modelo tiene 107 descargas y 0 likes en el momento de la consulta: no hay validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Turiya33333/whisper-small-bengali-5DB-1e5
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
- Documentacion del pipeline ASR de transformers: https://huggingface.co/docs/transformers/main/en/tasks/asr
- faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
