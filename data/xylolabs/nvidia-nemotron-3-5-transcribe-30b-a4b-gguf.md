# Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF es una cuantización GGUF publicada por Xylolabs del modelo de reconocimiento automático del habla (ASR) NVIDIA Nemotron 3.5 Transcribe 30B-A4B, desarrollado originalmente por NVIDIA. El modelo convierte voz en texto en 40 idiomas y se distribuye como un par de ficheros GGUF: el modelo de lenguaje y el codificador de audio, listos para su uso con llama.cpp a partir de la build b12087.

La arquitectura es de tipo Mixture of Experts (MoE) con aproximadamente 32.900 millones de parámetros totales y unos 4.000 millones activos, según se deduce del sufijo A4B y de los metadatos del Hub. La ficha del cuantizador documenta métricas de degradación tras la cuantización (divergencia KL, acuerdo top-1 y tasa de errores de palabra en 60 clips de FLEURS en inglés, alemán, francés, español y portugués), lo que la hace relevante para quien necesita desplegar transcripción de alta precisión en hardware local sin depender de las versiones en BF16.

La relevancia práctica está en que la ventana de contexto es de 16.384 tokens (según el ejemplo de arranque con `-c 16384`), el modelo admite modos de razonamiento con etiquetas think (aunque el cuantizador recomienda desactivarlos) y el tamaño de los ficheros oscila entre 19,76 GB (IQ4_NL) y 35 GB (Q8_0), lo que permite ejecutarlo en GPUs de consumo de 24 GB con cuantizaciones de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun sufijo A4B; codificador de audio + modelo de lenguaje |
| Parametros totales | 32.913.266.240 |
| Parametros activos | ~4B (por el sufijo A4B; dato exacto no disponible) |
| Longitud de contexto | 16.384 tokens (valor de ejemplo en documentacion) |
| Tipos de cuantizacion | Q8_0 (35,00 GB), Q4_K_M (25,27 GB), IQ4_NL (19,76 GB); cuantizacion con imatrix |
| Idiomas soportados | 40 en total; la model card enumera en, de, fr, es, pt, it, nl, ko, ja, zh |
| Licencia | OpenMDW-1.1 (license: other) |
| Formato de pesos | GGUF (llama.cpp), incluye codificador de audio GGUF |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 80,8 GB |

## Arquitectura y entrenamiento

El modelo original es un sistema ASR compuesto por un codificador de audio y un modelo de lenguaje de tipo Mixture of Experts con 32.913.266.240 parámetros totales. El sufijo A4B indica que aproximadamente 4.000 millones de parámetros están activos por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamaño. El modelo acepta audio de entrada en formato WAV (base64 en la API estilo OpenAI de llama-server) junto con instrucciones de texto, lo que permite tareas de transcripción guiadas.

Xylolabs ha cuantizado ambos componentes (lenguaje y audio) a formato GGUF usando imatrix, y publica métricas de calidad frente a la versión BF16 del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset (la model card original enlaza al dataset Granary-v2 de NVIDIA) ni sobre el uso de RLHF o DPO. Sí se indica que el modelo original incluye código de dos proyectos con licencia Apache-2.0, detallado en THIRD_PARTY_NOTICES.md.

## Capacidades

- Reconocimiento automático del habla en 40 idiomas, con listado explícito de inglés, alemán, francés, español, portugués, italiano, neerlandés, coreano, japonés y chino.
- Codificador de audio GGUF que se descarga automáticamente con llama-server al cargar la cuantización.
- Modo de razonamiento con etiquetas think, activable mediante `chat_template_kwargs.enable_thinking`; desactivado por defecto en los ejemplos recomendados.
- Interfaz compatible con la API de chat de estilo OpenAI en llama.cpp (`/v1/chat/completions`).
- Entrada multimodal: texto e audio (input_audio en formato WAV codificado en base64).
- Compatible con endpoints (tag `endpoints_compatible`) y tag `conversational`.
- No se documentan capacidades de visión, generación de código específica o tool calling en la información disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo puede procesar el audio completo de una reunion en una sola peticion gracias a sus 16.384 tokens de contexto, con precision documentada de un 6,34 % de errores de palabra en Q4_K_M sobre 60 clips de FLEURS por idioma.
- Atencion al cliente con voz: transcribir grabaciones de soporte en ingles, aleman, frances, espanol o portugues con una ventana de contexto suficiente para conversaciones de varias intervenciones, y alimentar el texto a un sistema posterior de analisis.
- Subtitulado multilingue: generar transcripciones de videos en los 10 idiomas listados explicitamente y aplicarles marcas de tiempo por segmento desde llama-server.
- Despliegue en hardware local de consumo: con la cuantizacion IQ4_NL (19,76 GB) o Q4_K_M (25,27 GB) cabe en GPUs de 24 GB, lo que permite transcripcion sin envio de datos a la nube en entornos sanitarios o legales.
- Investigacion y analisis de corpus de audio: transcribir grandes volumenes de grabaciones en penelitian cualitativa en los 40 idiomas soportados, con Q8_0 para maximo acuerdo con BF16 (95,55 % top-1, 0,0169 de KL media).
- Pipelines de accesibilidad: http://localhost:8080/v1/chat/completions expone una API compatible con OpenAI que permite integrar transcripcion en aplicaciones de accesibilidad auditiva mediante un simple `curl` o cliente HTTP.

## Benchmarks y rendimiento

Metricas publicadas por el cuantizador frente a BF16 (6,28 % de errores de palabra). Se evaluan 60 clips de FLEURS en ingles, aleman, frances, espanol y portugues con codificador de audio Q8_0; la divergencia KL y el acuerdo top-1 se calculan frente al modelo de lenguaje BF16 en WikiText-2, chat, texto coreano y codigo. "Answers" cuenta aciertos en siete preguntas cortas con el modo think activado; BF16 obtiene 7/7.

| Cuantizacion | Tamano | KL media | Top-1 | Errores de palabra | Answers |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 35,00 GB | 0,0169 | 95,55 % | 6,31 % | 7/7 |
| Xylolabs Q4_K_M | 25,27 GB | 0,0205 | 94,64 % | 6,34 % | 6/7 |
| Xylolabs IQ4_NL | 19,76 GB | 0,0347 | 92,81 % | 6,31 % | 7/7 |

Notas del cuantizador: las tres cuantizaciones cometen aproximadamente los mismos errores de palabra que BF16 en estos clips; para japones y coreano se recomienda Q4_K_M o Q8_0 porque IQ4_NL comete mas errores de caracter. El unico fallo de Q4_K_M en "Answers" fue una traduccion inventada con el modo think activado. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible, dado que este es un modelo ASR y no un modelo de razonamiento general.

## Requisitos de hardware

- VRAM estimada: 19,76 GB (IQ4_NL), 25,27 GB (Q4_K_M) y 35,00 GB (Q8_0) solo para los pesos, sin contar el codificador de audio Q8_0 ni el KV cache para 16.384 tokens.
- GPUs recomendadas: A100 40/80 GB, H100 o L40S para Q8_0; RTX 4090, RTX 5090 o A6000 (24 GB) para IQ4_NL y Q4_K_M; GPUs de 48 GB en adelante permiten Q8_0 junto con kernel y KV cache.
- Cabe en GPU de consumo: si, con IQ4_NL (19,76 GB) en GPUs de 24 GB como RTX 4090, y con Q4_K_M (25,27 GB) solo en GPUs de 32 GB o superiores o con particionado CPU/GPU.
- Opciones de despliegue: llama.cpp b12087 o superior (`llama-server -hf Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF:Q4_K_M -c 16384`), servidor compatible con la API OpenAI; el modelo original dispone tambien de soporte en SGLang-Omni y NeMo Speech.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 80,8 GB, por lo que la descarga completa exige almacenamiento suficiente para todos los ficheros de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs Nemotron-3.5-Transcribe-30B-A4B-GGUF | 32,9B totales / ~4B activos | 16.384 tokens | OpenMDW-1.1 | GGUF en Hugging Face |
| NVIDIA Nemotron-3.5-Transcribe-30B-A4B | 32,9B totales / ~4B activos | No disponible | OpenMDW-1.1 | BF16 original en Hugging Face, SGLang-Omni, NeMo Speech |
| Otras publicaciones GGUF del mismo modelo base | 32,9B totales | No disponible | Variable segun publicacion | Mencionadas en BENCHMARKS.md del cuantizador |
| Whisper large-v3 (referencia habitual en ASR) | No disponible | No disponible | No disponible | No disponible |

No se dispone de tablas comparativas con Whisper, Parakeet ni otros modelos ASR en la informacion proporcionada; el cuantizador solo compara sus cuantizaciones con BF16 y con ficheros GGUF de otros publicadores del mismo modelo base.

## Limitaciones y advertencias

- El modo de razonamiento (etiquetas think) provoca deriva: el modelo original y Q4_K_M tienden a abandonar la peticion, incluyendo traducciones inventadas; el cuantizador recomienda fijar `enable_thinking: false`.
- La model card original lista 10 idiomas prominentes (en, de, fr, es, pt, it, nl, ko, ja, zh) e indica 40 en total con listado completo no disponible en los metadatos.
- IQ4_NL muestra mayor tasa de errores de caracter en japones y coreano segun el cuantizador; para esos idiomas recomienda Q4_K_M o Q8_0.
- El modelo esta disenado para ASR y tareas derivadas, no para generacion de codigo, matematicas o razonamiento general; no se documentan capacidades de tool calling.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos y los avisos de terceros (proyectos Apache-2.0) antes de uso comercial.
- Riesgo de alucinacion en audio con ruido o idiomas no listados; el propio cuantizador documenta un caso de traduccion inventada en Q4_K_M con modo think activado.
- El calculo de errores de palabra se hizo sobre solo 60 clips por idioma (300 en total), por lo que las cifras tienen incertidumbre fuera de esas muestras.
- El tamano del repositorio (80,8 GB) dificulta la descarga en entornos con poco ancho de banda o disco.
- Al no haber rendimiento publicado de latencia o throughput, la planificacion de capacidad en produccion requiere mediciones propias.

## Enlaces

- Hugging Face (cuantizacion Xylolabs): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF
- Modelo base original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Informe tecnico: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf
- Demo en vivo: https://huggingface.co/spaces/nvidia/nemotron-transcribe
- SGLang-Omni (guia de despliegue): https://sgl-project.github.io/sglang-omni/cookbook/nemotron_transcribe.html
- Dataset Granary-v2: https://huggingface.co/datasets/nvidia/Granary-v2
- Repositorio GitHub de NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
- Pagina de desarrollador de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Comunidad NVIDIA AI Developer en Discord: https://discord.gg/9xpKQtVvrk
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (en el repo): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF/blob/main/accuracy-by-size.csv
- Aviso de terceros: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF/blob/main/THIRD_PARTY_NOTICES.md
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF/blob/main/LICENSE
- ArXiv citado en los tags: https://arxiv.org/abs/2310.09424
