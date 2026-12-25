# Soulfate24/LFM3-Audio-2B-Paretrix-GGUF

## Resumen

LFM3-Audio-2B-Paretrix-GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM3-Audio-2B, publicada por el usuario Soulfate24 dentro de su suite Paretrix Quantization Suite. El modelo base pertenece a la familia LFM3 de Liquid AI, orientada a inferencia en el borde (edge) con capacidad conversacional de audio y texto (pipeline any-to-any). El paquete incluye multiples niveles de cuantizacion hibrida planificados de forma empirica, desde Q8_0 hasta Femto-21pc, acompanados de un borrador de decodificacion especulativa (DSpark Lite) especifico para este modelo.

El problema que resuelve es el de ejecutar un modelo de audio y texto de aproximadamente 1.700 millones de parametros en hardware modesto (GPU de consumo de 8 GB o CPU) sin degradar en exceso la perplexidad. Frente a la cuantizacion uniforme, Paretrix mide la sensibilidad de cada clase de tensor y redistribuye los bits donde mayor retorno hay, lo que permite reducciones de tamano de hasta un 55 % respecto a Q8_0 con perdidas controladas de KLD. En el contexto actual (diciembre de 2026), es relevante porque ofrece tanto variantes de fidelidad cuasi completa como variantes ultraligeras (alrededor de 738 MiB) y un mecanismo de aceleracion especulativa entrenado ad hoc para el modelo, con tasas medidas de hasta 252,7 tokens por segundo en una RTX 4060.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo hibrido de la familia LFM3 (Liquid), multimodal any-to-any; requiere custom_code en transformers |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el borrador DSpark se entrena sobre una ventana de 32.768 tokens de salida |
| Tipos de cuantizacion | Q8_0, Paretrix Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, Nano-27pc, IQ4_XS-imx, Pico-24pc, IQ3_M-imx, Femto-21pc; borrador en BF16 y Paretrix-Balanced |
| Idiomas soportados | en, ar, da, de, el, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh |
| Licencia | lfm1.0 (otra, con fichero LICENSE incluido) |
| Formato de pesos | GGUF (repo de 10,2 GB); el modelo base original se distribuye en transformers |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-Audio-2B, un modelo de la familia LFM3 de Liquid AI con pipeline any-to-any, disenado para conversacion con audio y texto y para despliegue en el borde. La model card no detalla la arquitectura interna (atencion, estados, capas) ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo RLHF o DPO; los metadatos del Hub solo indican la etiqueta `custom_code`, que implica codigo propio fuera del core de transformers.

Lo verdaderamente documentado es el proceso de cuantizacion. Paretrix es una suite de cuantizacion GGUF con conciencia de activaciones: parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mide cada clase de tensor movida individualmente a cada tipo contra los logits en BF16, y planifica cada escalon con una mochila exacta (knapsack) sujeto a un duelo al regimen de veredicto (contexto 4096×8). Ademas incluye un borrador Lite DSpark de 142 MiB (`dspark-lite32K-Paretrix-Balanced.gguf`), entrenado mediante el modulo de lenguaje del modelo a partir del borrador Lite de LFM3-1.7B, sobre respuestas generadas por el propio modelo a prompts de texto, con un vocabulario de salida (`d2t`) de los 32.768 tokens mas escritos. Los datos de calibracion y de evaluacion son los del propio pipeline Paretrix; no se describen los del entrenamiento original.

## Capacidades

- Generacion de texto y conversacion multimodal any-to-any (audio y texto) segun el pipeline declarado.
- Comprension y generacion de voz en 18 idiomas (en, es, fr, de, it, pt, nl, da, sv, fi, el, pl, ar, he, ja, ko, tr, zh).
- Decodificacion especulativa con borrador DSpark propio (hasta 5 tokens de borrador por paso, `--spec-draft-n-max 5`), medido en prompts de texto.
- Inferencia en el borde con llama.cpp y cuantizaciones desde 738 MiB hasta 1.761 MiB.
- Cambio de nivel de calidad y tamano sin cambiar de modelo: 13 escalones documentados con PPL, ΔPPL, KLD, RMS Δp y top-p.
- Capacidades de tool calling y de razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think) o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de voz en el borde: ejecutar la variante Mini-30pc (1.021 MiB) en una mini-PC o en una GPU de 8 GB para llevar conversaciones multilingues locales sin enviar audio a la nube.
- Transcripcion y respuesta conversacional en tiempo real: con el borrador DSpark (142 MiB) se obtienen hasta 252,7 tokens/s frente a 142 t/s del modelo objetivo, suficiente para bajar la latencia percibida en turnos cortos.
- Atencion al cliente multilingue en centros de llamadas: los 18 idiomas cubren Europa, Asia y Oriente Medio y permiten una unica instancia en un servidor con GPU de 8 GB.
- Prototipado rapido en portatiles: la variante Femto-21pc (738 MiB) o Pico-24pc (833 MiB) permite iterar en desarrollo sin dedicar GPU.
- Evaluacion comparativa de cuantizaciones: servir simultaneamente varias variantes en llama-server para medir el impacto real de KLD (0,0014 en Fidelity-48pc frente a 0,1082 en Femto-21pc) sobre el flujo de usuario.
- Agentes locales con ventana amplia: el borrador esta entrenado sobre 32.768 tokens de salida y la configuracion medida usa `-c 16384`, lo que permite mantener contextos largos sobre hardware de consumo.
- Despliegue en contenedores con endpoints compatibles: los tags del Hub incluyen `endpoints_compatible`, lo que facilita su publicacion mediante inferencia gestionada con llama.cpp.

## Benchmarks y rendimiento

Resultados de calidad de la cuantizacion (perplexidad de referencia base no indicada; ΔPPL respecto a BF16):

| Variante | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 11,1795 | +0,0080 | 0,0009 | 0,77 % | 98,1 % |
| Fidelity-48pc | 1594 | 11,2026 | +0,0310 | 0,0014 | 0,94 % | 97,7 % |
| Precision-42pc | 1397 | 11,2078 | +0,0362 | 0,0027 | 1,30 % | 96,9 % |
| Q6_K-imx (stock) | 1362 | 11,2022 | +0,0306 | 0,0031 | 1,39 % | 96,7 % |
| Quality-36pc | 1210 | 11,2291 | +0,0576 | 0,0061 | 1,98 % | 95,9 % |
| Q5_K_M-imx (stock) | 1200 | 11,2530 | +0,0815 | 0,0072 | 2,14 % | 95,3 % |
| Compact-33pc | 1115 | 11,2956 | +0,1240 | 0,0114 | 2,70 % | 93,9 % |
| Mini-30pc (recomendada) | 1021 | 11,3771 | +0,2055 | 0,0187 | 3,52 % | 92,5 % |
| IQ4_XS-imx (stock) | 957 | 11,6529 | +0,4813 | 0,0361 | 4,85 % | 90,0 % |
| Nano-27pc | 927 | 11,5574 | +0,3858 | 0,0324 | 4,73 % | 90,1 % |
| Pico-24pc | 833 | 11,6893 | +0,5177 | 0,0584 | 6,18 % | 86,9 % |
| IQ3_M-imx (stock) | 829 | 11,7742 | +0,6026 | 0,0832 | 7,40 % | 85,1 % |
| Femto-21pc | 738 | 12,2673 | +1,0958 | 0,1082 | 8,66 % | 83,4 % |

Rendimiento de decodificacion especulativa con `dspark-lite32K` (142 MiB) sobre Mini-30pc, RTX 4060 8 GB, prefijo de 16.000 tokens, `-c 16384`, `--spec-draft-n-max 5`, build 13415:

| KV | Velocidad | Aceleracion |
|---|---:|---:|
| q8_0 | 252,7 t/s | ×1,78 |
| q5_1 | 225,8 t/s | ×1,95 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: entre ~0,7 GB (Femto-21pc) y ~1,7 GB (Q8_0); hay que anadir la cache KV, que con q8_0 sobre un contexto de 16K se situa segun la medicion alrededor de un uso total compatible con 8 GB en la RTX 4060 del autor.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 4060 8 GB es la referencia medida). Modelos como A100, H100 o RTX 4090 son sobredimensionados pero permiten contextos mas largos y multiples instancias.
- Cabe en GPU de consumo: si, desde tarjetas de 4-8 GB con las variantes Mini-30pc o inferiores; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y llama-server (medido en build 13415 con los PR #31802 y #34380), GGUF con libreria transformers (requiere `custom_code`), y entornos con endpoints compatibles; vLLM, Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput medidos: 252,7 t/s (KV q8_0) y 225,8 t/s (KV q5_1) con el borrador DSpark sobre Mini-30pc en RTX 4060 8 GB; el modelo objetivo solo se midio en relacion a la aceleracion, no se publica su velocidad base absoluta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Audio-2B-Paretrix-GGUF | 1.728.801.600 | no disponible | PPL 11,38 (Mini-30pc), ΔPPL +0,2055 | lfm1.0 | Hugging Face, GGUF |
| Q8_0 stock del mismo modelo | 1.728.801.600 | no disponible | PPL 11,1795, ΔPPL +0,0080 | lfm1.0 | dentro del mismo repo |
| Q6_K-imx / IQ4_XS-imx / IQ3_M-imx stock | 1.728.801.600 | no disponible | PPL 11,2022 / 11,6529 / 11,7742 | lfm1.0 | dentro del mismo repo |
| LiquidAI/LFM3-Audio-2B | 1.728.801.600 | no disponible | no disponible (modelo base) | lfm1.0 | Hugging Face |
| LFM3-1.7B | no disponible | no disponible | no disponible | lfm1.0 | usado como origen del borrador Lite DSpark |

## Limitaciones y advertencias

- La licencia `lfm1.0` es "other" con fichero propio: antes de uso comercial hay que revisar el LICENSE del modelo base; no se documentan aqui sus condiciones.
- El modelo base requiere `custom_code`, por lo que cargarlo en transformers exige `trust_remote_code` y ejecutar codigo del autor.
- El borrador DSpark y las mediciones de velocidad se realizaron unicamente sobre prompts de texto; su comportamiento en entrada de audio no esta documentado.
- Las metricas de calidad son PPL, KLD y estadisticas de distribucion; no hay benchmarks de tareas (MMLU, HumanEval, GSM8K) ni evaluaciones especificas de audio, por lo que el efecto de la cuantizacion en calidad de voz o transcripcion no se puede cuantificar con los datos disponibles.
- En las variantes por debajo de Nano-27pc, la deriva es notable (ΔPPL +0,48 en IQ4_XS-imx, +1,10 en Femto-21pc; KLD hasta 0,1082), con riesgo de degradacion en generacion larga.
- Cada celda del barrido de especulacion es una sola pasada; no hay intervalos de confianza ni repeticiones.
- La longitud de contexto nativa del modelo no aparece en la documentacion; el uso de contextos largos se basa en la ventana de 16K medida y en los 32.768 tokens de entrenamiento del borrador.
- La model card advierte explicitamente que LiquidAI no publica un borrador DSpark para este modelo; el incluido es de terceros y debe validarse en el flujo de produccion concreto.
- Riesgo de sesgo y de alucinacion: no evaluado en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-Audio-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Motor llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero de licencia del paquete: enlace `LICENSE` dentro del repo del modelo
