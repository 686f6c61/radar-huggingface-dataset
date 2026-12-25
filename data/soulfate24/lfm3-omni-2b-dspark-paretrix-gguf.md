# Soulfate24/LFM3-Omni-2B-DSpark-Paretrix-GGUF

## Resumen

LFM3-Omni-2B-DSpark-Paretrix-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario Soulfate24 bajo la suite Paretrix Quantization Suite. El modelo base es un modelo omni (texto, audio y vision, con pipeline any-to-any y capacidades de speech-to-speech) de aproximadamente 1,73 mil millones de parametros desarrollado por Liquid AI, orientado a despliegue en dispositivo (edge) y conversacion en tiempo real.

La aportacion principal de esta ficha no es el modelo base, sino la metodologia de cuantizacion: Paretrix es una suite de cuantizacion hibrida, guiada por activaciones e imatrix, que planifica cada nivel de compresion mediante un problema de mochila exacto sobre mediciones por clase de tensor contra los logits en BF16. El repositorio ofrece 13 niveles de cuantizacion nombrados (de Fidelity-48pc a Femto-21pc) con metricas objetivas de perplejidad, KLD, RMS de delta de probabilidad y top-p, ademas de un borrador de decodificacion especulativa (DSpark draft) de 142 MiB entrenado por el propio autor.

Es relevante ahora porque permite ejecutar un modelo omni de 2B con contexto de 32K y capacidades de audio y vision en GPUs de consumo de 8 GB, con un aumento de velocidad medido de hasta x2,32 en decodificacion especulativa y una perdida de fidelidad de logits controlada (KLD de 0,0016 en el nivel Fidelity-48pc frente a 0,0011 de Q8_0 stock).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-Omni-2B, familia Liquid Foundation Models, arquitectura hibrida; el repo declara `custom_code` y requiere transformers con codigo remoto) |
| Parametros totales | 1.728.801.600 (~1,73 B) segun metadatos del Hub |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (segun la ventana de entrenamiento del draft DSpark: readout sobre los 32.768 tokens mas frecuentes) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y niveles Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; borrador en Paretrix-Balanced y BF16 |
| Idiomas soportados | 24: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr |
| Licencia | other / lfm1.0 (licencia Liu/LFM 1.0, con condiciones de uso comercial) |
| Formato de pesos | GGUF (llama.cpp); el draft tambien en BF16 y Balanced |

## Arquitectura y entrenamiento

La ficha corresponde a una derivacion cuantizada, no a un entrenamiento desde cero. El modelo base, LiquidAI/LFM3-Omni-2B, pertenece a la familia LFM (Liquid Foundation Models) de Liquid AI. La informacion disponible no detalla la arquitectura interna (si es transformer puro, hibrida con SSM/attention lineal u otra), el numero de tokens de entrenamiento ni si se aplico RLHF o DPO; los tags del repositorio indican soporte multimodal (audio, vision, speech-to-speech), capacidad conversacional y despliegue edge.

La innovacion tecnica del repo es doble. Por un lado, la cuantizacion Paretrix: en lugar de aplicar un unico ancho de bits a toda la red, se mide la respuesta del modelo al mover cada clase de tensor, de forma aislada, a cada tipo de cuantizacion (alrededor de cuatro bases: Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), comparando contra los logits en BF16; con esas celdas se resuelve una mochila exacta que planifica cada nivel y se dirime un duelo bajo un regimen de veredicto fijo (contexto 4096 x 7). Por otro lado, el modulo de decodificacion especulativa DSpark: un borrador "Lite" de 142 MiB, entrenado a traves del language model del propio modelo partiendo del draft Lite de LFM3-1.7B, sobre respuestas generadas por el modelo a prompts de texto, con un readout sobre los 32.768 tokens mas frecuentes (d2t). Se añade una variante cuantizada (Paretrix-Balanced) y un BF16 fuente. El autor indica que LiquidAI no publica DSpark para este modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de audio y speech-to-speech (pipeline any-to-any).
- Vision: el repo etiqueta vision y omni, por lo que el modelo base admite entrada de imagen y audio.
- Razonamiento y respuestas a preguntas sobre las modalidades anteriores.
- Multilingue en 24 idiomas, con ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, castellano, vietnamita, tailandes, indonesio, hindi, ruso, polaco, danes, griego, finlandes, hebreo, neerlandes, sueco y turco.
- Decodificacion especulativa con borrador DSpark (hasta 5 tokens candidatos por paso en la prueba publicada).
- Compatibilidad con llama.cpp y gguf (endpoint compatible con inferencia local).
- Capacidad de despliegue en dispositivo/edge: los niveles mas bajos (Femto-21pc, 738 MiB) permiten ejecucion con poca memoria.
- Tool calling y soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo base es any-to-any con audio y speech-to-speech, lo que permite construir un asistente conversacional en local que recibe y devuelve audio sin salto a la nube, ejecutandose en GPU consumer gracias a los niveles Mini/Pico de 830-1020 MiB.
- Atencion al cliente multilingue: gestiona conversaciones en 24 idiomas con contexto de 32.768 tokens, suficiente para historicos de tickets y guias de producto; los niveles Quality-36pc o Compact-33pc equilibran calidad y huella (1100-1200 MiB).
- Asistencia visual en dispositivo: al admitir vision, puede describir imagenes o leer capturas en aplicaciones de accesibilidad o soporte tecnico con un consumo de memoria minimo.
- Transcripcion y resumen de reuniones locales: combinando audio de entrada y texto de salida, el modelo puede transcribir y resumir en un portatil con RTX 4060 8 GB usando el nivel Mini-30pc y el borrador DSpark, que duplica la velocidad de decodificacion en texto.
- Prototipos de vision especulativa con borrador propio: el repositorio incluye un draft DSpark de 142 MiB; integrado en llama-server con `--spec-type draft-dspark --spec-draft-n-max 5` acelera la generacion en 2,3x en los niveles optimizados, util en demos interactivas.
- Experimentacion academica en cuantizacion: los datos de la tabla permiten estudiar el compromiso entre tamano (738-1761 MiB), KLD (0,0011-0,1442) y top-p (81,3-98,2 %) como caso de estudio reproducible con llama.cpp.
- Despliegue en entornos con memoria muy limitada: los niveles Pico-24pc (833 MiB) y Femto-21pc (738 MiB) permiten ejecutar el modelo en Raspberry Pi 5 con 8 GB o en mini-PC sin GPU dedicada, manteniendo una top-p superior al 81 %.

## Benchmarks y rendimiento

Los datos publicados son metricas de fidelidad de la cuantizacion y de velocidad del borrador; no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

Tabla de cuantizaciones del repo (PPL y KLD contra BF16, nivel de veredicto 4096 x 7):

| Nivel | MiB | PPL | Delta PPL | KLD | RMS delta p | top-p | Pareto |
|---|---:|---:|---:|---:|---:|---:|---|
| Q8_0 (stock) | 1761 | 12,8832 | +0,0242 | 0,0011 | 0,85 % | 98,2 % | si |
| Fidelity-48pc | 1594 | 12,8958 | +0,0368 | 0,0016 | 1,02 % | 98,0 % | si |
| Precision-42pc | 1397 | 12,8698 | +0,0108 | 0,0030 | 1,45 % | 97,1 % | si |
| Q6_K-imx (stock) | 1362 | 12,8545 | -0,0045 | 0,0035 | 1,55 % | 96,9 % | si |
| Quality-36pc | 1210 | 12,8885 | +0,0295 | 0,0073 | 2,23 % | 95,7 % | si |
| Q5_K_M-imx (stock) | 1200 | 12,8725 | +0,0135 | 0,0086 | 2,40 % | 95,1 % | si |
| Compact-33pc | 1114 | 12,9163 | +0,0573 | 0,0136 | 3,09 % | 93,8 % | si |
| Mini-30pc (recomendado) | 1021 | 13,1005 | +0,2416 | 0,0222 | 3,99 % | 92,0 % | si |
| IQ4_XS-imx (stock) | 957 | 13,1991 | +0,3402 | 0,0413 | 5,46 % | 90,1 % | no |
| Nano-27pc | 927 | 13,2491 | +0,3902 | 0,0390 | 5,33 % | 89,4 % | si |
| Pico-24pc | 833 | 13,3307 | +0,4717 | 0,0704 | 7,10 % | 86,7 % | si |
| IQ3_M-imx (stock) | 829 | 13,2256 | +0,3667 | 0,1004 | 8,40 % | 84,5 % | si |
| Femto-21pc | 738 | 13,5855 | +0,7265 | 0,1442 | 10,03 % | 81,3 % | si |

Notas de la tabla: † = valor de referencia para la fila Q6_K-imx; el nivel recomendado (una marca por tamano desde Paretrix 3.4.0) es el que, entre los de KLD menor que 0,045, tiene top-p mas cercana a 91,5 %.

Rendimiento del borrador DSpark (Compact-33pc, draft Paretrix-Balanced, RTX 4060 8 GB, build 13415, prefijo de 16.000 tokens, plantilla de chat en cada prueba, `--spec-draft-n-max 5`):

| Objetivo | Borrador | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| LFM3-Omni-2B Compact-33pc | dspark-lite32K (Lite, 142 MiB) | 142 MiB | 253,9 t/s (x1,77) | 258,6 t/s (x2,32) |

Las cifras de velocidad se midieron sobre prompts de texto, y cada velocidad relativa es frente al modelo solo con el mismo tipo de KV.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel. Femto-21pc 738 MiB, Pico-24pc 833 MiB, Nano-27pc 927 MiB, Mini-30pc 1021 MiB, Compact-33pc 1114 MiB, Quality-36pc 1210 MiB, Q5_K_M 1200 MiB, Precision-42pc 1397 MiB, Fidelity-48pc 1594 MiB, Q8_0 1761 MiB. A ello hay que sumar la cache KV (q8_0 o q5_1) y el borrador DSpark (142 MiB) si se usa.
- GPU recomendadas: segun la medicion del autor, RTX 4060 8 GB ejecuta laraga el nivel Compact-33pc con borrador y KV q8_0 a 253,9 tokens/s. Los niveles Mini-30pc y menores caben con holgura en cualquier GPU de 6-8 GB; Fidelity-48pc y Q8_0 requieren 4-5 GB de VRAM. No hay datos publicados para A100, H100 o RTX 4090; el modelo es de clase 2B, por lo que en estas GPU el cuello de botella es la latencia de kernel, no la memoria.
- Cabe en GPU consumer: si, desde una GTX 1650/RTX 3050 de 4 GB (niveles Femto/Pico) hasta RTX 3060, 4060, 4070 y superiores para los niveles altos. Tambien cabe en Apple Silicon con Metal (unified memory) y en CPU con memoria suficiente para los niveles bajos.
- Opciones de despliegue: llama.cpp (llama-server, con `--spec-type draft-dspark`) es el camino documentado; gguf-py y transformers con codigo remoto (`custom_code`) para el modelo base. vLLM, TGI y Ollama: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: 253,9 t/s con KV q8_0 y 258,6 t/s con KV q5_1 en RTX 4060 8 GB, medida en un prefijo de 16.000 tokens con borrador de 5 tokens por paso y longitud de contexto fijada en 16.384. Sin borrador el modelo solo no publica cifras absolutas.
- Entrenamiento/ajuste: el repo no documenta requisitos de fine-tuning; es un artefacto de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs BF16 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LFM3-Omni-2B-DSpark-Paretrix-GGUF (Mini-30pc) | 1,73 B | 32.768 | 0,0222 | lfm1.0 | GGUF (llama.cpp) |
| LiquidAI/LFM3-Omni-2B (BF16) | 1,73 B | no disponible | 0 (referencia) | lfm1.0 | transformers, safetensors |
| Mismo modelo en Q6_K-imx (stock) | 1,73 B | 32.768 | 0,0035 | lfm1.0 | GGUF (llama.cpp) |
| Mismo modelo en IQ4_XS-imx (stock) | 1,73 B | 32.768 | 0,0413 | lfm1.0 | GGUF (llama.cpp) |

Comparativas directas con otros modelos de 2B omni de audio y vision no estan disponibles en la informacion proporcionada. La comparativa relevante es interna a la familia de cuantizaciones: a igual tamano en MiB, los niveles Paretrix superan o igualan en KLD y top-p a las cuantizaciones estandar (por ejemplo, Nano-27pc, 927 MiB y KLD 0,0390, frente a IQ4_XS-imx, 957 MiB y KLD 0,0413; Mini-30pc, 1021 MiB y KLD 0,0222, frente a la interpolacion entre Q5_K_M y IQ4_XS).

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion especifica del autor; al estar entrenado mayoritariamente en ingles y otras lenguas de altos recursos, se espera menor calidad en los idiomas con menos datos (tailandes, bengali, hebreo, etc.).
- Riesgo de alucinacion: no se ha publicado evaluacion de alucinacion; el modelo base es de 2B, clase en la que la tasa de invenciones facticas es tipicamente alta.
- Los niveles por debajo de KLD 0,045 (Mini-30pc y menores) degradan de forma perceptible la distribucion de salida: Femto-21pc tiene top-p 81,3 % y KLD 0,1442, lo que puede romper tareas sensibles a formato o exactitud.
- Las metricas de fidelidad se midieron en regimen de fuentes (4096 x 7) y con prompts de texto; el comportamiento en audio y vision bajo cuantizacion no esta publicado.
- Las velocidades del borrador DSpark se midieron en una sola GPU (RTX 4060 8 GB), un build concreto de llama.cpp (13415, con PR 31802 y PR 34380) y en un prefix de 16.000 tokens; el rendimiento puede variar en otros entornos.
- Restricciones de licencia: es licencia LFM 1.0 (other). Usa el modelo base de LiquidAI, cuya licencia condiciona el uso comercial; revisar los terminos (incluidos limites de ingresos o atribucion, segun la version) antes de desplegar en produccion.
- Es un repositorio de terceros: Soulfate24 no es el autor original del modelo; la verificacion de las cuantizaciones y del borrador es responsabilidad de quien despliega.
- El borrador DSpark fue entrenado por el autor, no por LiquidAI; su calidad en tareas no textuales no esta documentada y puede no reflejar el comportamiento del check base.
- Requiere transformers con `custom_code`, lo que implica confianza en codigo remoto del repo si se carga por esa via; para inferencia local, usar solo llama.cpp.
- El repo ocupa 20,1 GB, muy por encima del modelo individual, porque aloja todos los niveles; descargar solo un archivo por ejecucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-Omni-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Suite de cuantizacion Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Generador del borrador DSpark (`16_dspark-generator.py`, via la suite Paretrix): https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
