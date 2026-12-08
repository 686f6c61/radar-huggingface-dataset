# Parfee/whisper-tiny-minds14-en

## Resumen

whisper-tiny-minds14-en es un ajuste fino (fine-tuning) del modelo openai/whisper-tiny, publicado por el usuario Parfee en Hugging Face. Se trata de un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura encoder-decoder Transformer de Whisper, especializado en el subconjunto en ingles del dataset PolyAI/minds14, que contiene grabaciones de consultas reales de usuarios a un servicio de banca por telefono.

El modelo conserva el tamano compacto del Whisper tiny original, con unos 37,7 millones de parametros, lo que lo situa en la gama mas ligera de la familia Whisper. Su proposito es transcribir audio de dominio bancario en ingles con un vocabulario y unas condiciones acusticas mas cercanas a las de ese dataset que el modelo base, a costa de perder generalidad fuera de ese dominio.

La relevancia de esta ficha es acotada: se trata de un modelo experimental con cero descargas y cero likes en el momento de la consulta, sin model card completada (el autor deja varias secciones como "More information needed") y con un WER declarado de 0,3359 en el conjunto de evaluacion. Es util como referencia de fine-tuning ligero de Whisper, no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper tiny trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser compatible con transformers y safetensors, admite las cuantizaciones habituales del ecosistema (por ejemplo, las de llama.cpp/GGUF o bitsandbytes), aunque el autor no las documenta |
| Idiomas soportados | no disponible (el ajuste se realiza sobre el subconjunto en ingles de minds14) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-tiny, un Transformer encoder-decoder con 37,7 millones de parametros disenado originalmente para ASR multilingue y traduccion de voz. El ajuste fino se realizo con la libreria transformers (version 5.24.1) y PyTorch 2.14.1, sobre el dataset PolyAI/minds14. Los hiperparametros documentados son: learning rate de 1e-05, batch de entrenamiento y evaluacion de 16, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 50 pasos de warmup, 500 pasos totales de entrenamiento y precision mixta nativa (AMP).

La curva de entrenamiento muestra un sobreajuste claro: la perdida de entrenamiento cae de 0,2469 en el paso 100 a 0,0017 en el paso 500, mientras que la perdida de validacion sube de 0,4802 a 0,6046 en el mismo intervalo. El WER de validacion, en cambio, se mantiene relativamente estable (0,3583 en el paso 100, minimo de 0,3270 en el paso 200 y 0,3359 al final), lo que sugiere que el modelo memoriza el conjunto de entrenamiento sin mejorar la generalizacion mas alla de las primeras epochs. No se documenta el numero de tokens de audio utilizados, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un ajuste de ASR supervisado).

## Capacidades

- Transcripcion de voz a texto en ingles sobre audio de dominio bancario y de atencion al cliente telefonica.
- Reconocimiento de habla espontanea con ruido de canal telefonico, propio del dataset minds14.
- Generacion de transcripciones con puntuacion y mayusculas basicas heredadas del modelo Whisper original.
- Compatibilidad con el pipeline automatic-speech-recognition de transformers y con endpoints de Hugging Face (tag endpoints_compatible).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No soporta vision ni audio mas alla de la transcripcion.
- Capacidades multilingues: no documentadas; el ajuste se limita al subconjunto en ingles del dataset.

## Casos de uso

- Transcripcion de llamadas de banca telefonica en ingles: el modelo se ajusto especificamente sobre minds14, por lo que es adecuado para prototipos de transcripcion de consultas de clientes en ese dominio, siempre que se acepte un WER en torno al 33 %.
- Etiquetado y mineria de datos de contact center: uso del modelo para pretranscribir grandes volumenes de audio telefonico y despues revisar manualmente, gracias a su bajo coste computacional (37,7 M de parametros).
- Prototipado rapido de pipelines ASR: al caber en cualquier GPU consumer e incluso en CPU, sirve para validar arquitecturas de preprocesado, segmentacion y postprocesado antes de escalar a modelos mayores.
- Educacion e investigacion: ejemplo reproducible de fine-tuning de Whisper con transformers Trainer, util para comparar estrategias de ajuste y detectar sobreajuste en datasets pequenos.
- Demos y pruebas de concepto en entornos con recursos limitados: despliegue en dispositivos de borde o contenedores pequenos donde un Whisper large no es viable.
- Baseline para comparativas: punto de partida para medir mejoras al pasar de whisper-tiny a whisper-base o whisper-small sobre el mismo dataset y condiciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| WER (PolyAI/minds14) | 0,3359 |
| WER ortho (PolyAI/minds14) | 0,3405 |
| Loss de evaluacion | 0,6046 |

Evolucion del entrenamiento declarada por el autor:

| Paso | Epoch | Training loss | Validation loss | WER ortho | WER |
|---|---|---|---|---|---|
| 100 | 3,45 | 0,2469 | 0,4802 | 0,3652 | 0,3583 |
| 200 | 6,90 | 0,0507 | 0,5310 | 0,3356 | 0,3270 |
| 300 | 10,34 | 0,0057 | 0,5789 | 0,3473 | 0,3400 |
| 400 | 13,79 | 0,0024 | 0,5996 | 0,3430 | 0,3383 |
| 500 | 17,24 | 0,0017 | 0,6046 | 0,3405 | 0,3359 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (por ejemplo, whisper-tiny base o whisper-base) sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (37,7 M de parametros, aproximadamente 150 MB de pesos); en fp16 alrededor de 75 MB, mas el overhead de activaciones y del procesador de audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problema en RTX 3060, RTX 4090, A100 o H100, aunque en estas ultimas el modelo esta muy infrautilizado.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en CPU.
- Opciones de despliegue: pipeline de transformers, Text Generation Inference no aplica (es ASR), vLLM no es la via habitual para Whisper, llama.cpp/Ollama solo si se convierte a GGUF (no documentado por el autor), y Hugging Face Inference Endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia muy baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana de audio | WER en minds14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parfee/whisper-tiny-minds14-en | 37,7 M | ventana de 30 s (heredada de Whisper) | 0,3359 (declarado) | apache-2.0 | Hugging Face, 0 descargas |
| openai/whisper-tiny | 37,7 M | ventana de 30 s | no disponible en esta ficha | apache-2.0 | Hugging Face, ampliamente usado |
| openai/whisper-base | 74 M | ventana de 30 s | no disponible en esta ficha | apache-2.0 | Hugging Face, ampliamente usado |

No se dispone de datos de WER de los modelos comparables sobre PolyAI/minds14 en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable. La comparacion se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Sobreajuste evidente: la perdida de validacion aumenta a partir del paso 100 mientras la de entrenamiento cae casi a cero; el WER final no mejora respecto al minimo intermedio (0,3270 en el paso 200).
- WER elevado (0,3359) para uso en produccion: aproximadamente una de cada tres palabras se transcribe mal en el conjunto de evaluacion, lo que exige revision humana.
- Dominio muy restringido: ajustado sobre minds14 (consultas bancarias telefonicas en ingles); su rendimiento fuera de ese dominio no esta documentado y probablemente sea peor que el del modelo base.
- Idiomas: no se documenta soporte multilingue; el ajuste se limita al subconjunto en ingles.
- Sesgos: no documentados por el autor; al entrenarse sobre un dataset de un dominio concreto, puede heredar sesgos acusticos y de vocabulario de ese corpus.
- Riesgo de alucinacion en la transcripcion: como todo modelo Whisper, puede generar texto plausible que no corresponde al audio, especialmente con ruido o silencios.
- Model card incompleta: secciones de descripcion, usos previstos y datos de entrenamiento marcadas como "More information needed".
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre el origen y consentimiento de los datos de entrenamiento.
- Modelo experimental con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Parfee/whisper-tiny-minds14-en
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/PolyAI/minds14
- Repositorio de transformers: https://github.com/huggingface/transformers
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
