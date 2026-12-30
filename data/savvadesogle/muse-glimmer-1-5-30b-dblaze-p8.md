# savvadesogle/Muse-Glimmer-1.5-30B-DBlaze-P8

## Resumen

DBlaze-P8 es un modelo borrador (drafter) para decodificación especulativa DFlash-2, asociado al modelo objetivo Muse-Glimmer-1.5-30B de meta-models. Lo publica el usuario savvadesogle en Hugging Face y está pensado para acelerar la generación del modelo objetivo sin pérdida de calidad: cada token propuesto se verifica contra el modelo objetivo, de modo que la distribución final se mantiene idéntica. Su relevancia radica en que integra decodificación especulativa en un motor de inferencia SYCL para Intel Arc (Aila), una alternativa poco común frente a los ecosistemas CUDA habituales.

A diferencia de un borrador ajustado con LoRA, DBlaze-P8 entrena los pesos completos de las cinco capas del drafter: 2.772.159.744 parámetros entrenables, con solo `embed_tokens` y `lm_head` congelados. El repositorio ocupa 5,5 GB en safetensors BF16 y se cuantiza en tiempo de carga en el motor Aila (nf4, q2, bf16, q1, q3, int4sym). No incluye tokenizador propio: hereda el del modelo objetivo Muse-Glimmer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 draft model (`DFlash2DraftModel`), 5 capas, `block_size = 16`, `target_layer_ids = [1, 13, 25, 37, 49]`, `selector_rank = 256`, `selector_top_k = 16`, `conv_kernel_size = 2` |
| Parametros totales | 2.772.159.744 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo; el ejemplo de ejecucion usa `--context 8192`) |
| Tipos de cuantizacion | BF16 en el repositorio; en carga con Aila: nf4, q2 (por defecto), bf16, q1, q3, int4sym, int4sym-all |
| Idiomas soportados | No disponibles (heredados del modelo objetivo Muse-Glimmer) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors BF16 (81 tensores, `model-00001/00002.safetensors`, `config.json`, `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 de cinco capas que se acopla a los estados intermedios del modelo objetivo en las capas 1, 13, 25, 37 y 49. Propone bloques de hasta 16 tokens (`block_size = 16`) que el modelo objetivo verifica posteriormente. La configuración incluye un selector con rango 256 y top-k 16, y una convolución con kernel de tamaño 2. El drafter no tiene tokenizador ni plantilla de chat propios: usa los del modelo objetivo Muse-Glimmer-1.5-30B (o su variante INT4).

El entrenamiento se realizó sobre capturas on-policy del modelo objetivo con 6.000 prompts procedentes de 11 conjuntos de datos públicos, con verificación de cero coincidencias exactas y cero solapamientos de 8-gramas frente a los conjuntos de evaluación reservados. Los 2.772.159.744 parámetros de las cinco capas están descongelados; solo `embed_tokens` y `lm_head` permanecen congelados. Según el autor, esto supone 32,4 veces más parámetros entrenables que su drafter LoRA de la fase 7. No se detalla si hubo fases de RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Decodificación especulativa sin pérdida matemática: cada token propuesto se verifica con el modelo objetivo; con `temp > 0` se preserva la distribución exacta del objetivo y con `temp = 0` se reproduce su argmax token a token.
- Propuesta de bloques de 16 tokens por paso de verificación, lo que reduce el número de pasos de decodificación del modelo objetivo.
- Integración con el motor Aila (SYCL) para Intel Arc, con runtime DFlash-2 y kernels específicos (`DFlash2DraftModel.cpp`, `DFlash2Runtime.cpp`, `src/ops/DFlash2*`).
- Cuantización en carga para reducir el consumo de memoria del drafter (nf4, q2, bf16, q1, q3, int4sym, int4sym-all).
- Compatibilidad declarada con Muse-Glimmer-1.5-30B y Muse-Glimmer-1.5-30B-INT4 como modelos objetivo.
- No es un modelo generativo autónomo: no genera respuestas por sí mismo, no hace tool calling ni razonamiento multi-paso, y no aporta capacidades multilingües propias más allá de las del modelo objetivo.

## Casos de uso

- Aceleración de inferencia de Muse-Glimmer-1.5-30B en Intel Arc: el drafter se carga junto al modelo objetivo en Aila y propone tokens que el objetivo verifica, reduciendo el coste por token generado en GPUs Arc A770 sin cambiar la salida del modelo.
- Despliegue en hardware no NVIDIA: permite aprovechar decodificación especulativa en un entorno SYCL, útil para equipos con Arc A770 que no pueden usar los motores CUDA habituales (vLLM, TGI).
- Servicio de chat con contexto de 8.192 tokens: el ejemplo de ejecución del autor configura `--context 8192` y `--sessions 1`, adecuado para asistentes conversacionales de un solo usuario o pruebas de latencia.
- Evaluación de pipelines de decodificación especulativa: sirve como banco de pruebas para medir el impacto de un drafter de pesos completos frente a uno LoRA en la tasa de aceptación de tokens.
- Inferencia con memoria limitada: la cuantización en carga (q2 por defecto, nf4, q1, q3) permite ajustar el drafter a la VRAM disponible en GPUs de consumo o de gama profesional.
- Integración en servidores AilaServer con pipeline paralelo: el ejemplo reparte el modelo con `--pp-split 26,26` en dos dispositivos, con la etapa 1 alojando `lm_head` y el drafter DFlash-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de DBlaze-P8 en la información disponible. La model card indica explícitamente que DBlaze-P8 no se ha medido todavía en Intel Arc A770 y que las cifras de rendimiento publicadas por la rama del motor Aila corresponden al drafter `Muse-Glimmer-1.5-30B-assistant`, no a este modelo. La tabla de benchmarks de longitud de contexto de la model card (2× Intel Arc A770, `26,26`, `--prefill-chunk-size 16384`) aparece truncada en la información proporcionada, por lo que no se reproducen sus valores.

## Requisitos de hardware

- VRAM del drafter: 5,16 GiB en BF16 (81 tensores); con cuantización en carga q2 o nf4 el consumo se reduce sustancialmente, aunque no se publican cifras exactas de VRAM resultante.
- El modelo objetivo Muse-Glimmer-1.5-30B o su variante INT4 se ejecuta en paralelo, por lo que la VRAM total depende del objetivo y de la cuantización elegida.
- GPU recomendadas: Intel Arc A770 (2 unidades en el ejemplo del autor, con `--pp-devices 0,1 --pp-split 26,26`). No hay datos de ejecución en A100, H100 ni RTX 4090.
- Motor de despliegue: Aila, fork `feat/muse-glimmer-15-pp3200` (MIT, basado en Blackwood416/Aila), con backend SYCL y ejecutables `AilaServer.exe` y `AilaWorker.exe`.
- Variables y flags relevantes: `AILA_DFLASH2_MODEL`, `AILA_DFLASH2_QUANT`, `--dflash2-model`, `--dflash2-quant`, `--prefill-chunk-size 16384`, `--reuse-sessions 0` (el caché de prefijos por defecto bloquea peticiones repetidas).
- Latencia y throughput: no disponibles para este drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DBlaze-P8 (este modelo) | 2,77B (drafter DFlash-2) | No disponible (depende del objetivo) | Sin benchmarks publicados | apache-2.0 | Hugging Face, 135 descargas |
| Muse-Glimmer-1.5-30B-assistant (drafter del mismo autor) | No disponible | No disponible | Cifras publicadas en la rama Aila para 2× Arc A770 | No disponible | Referenciado en la model card |
| Drafter LoRA fase 7 (mismo autor) | 32,4× menos parámetros entrenables que DBlaze-P8 | No disponible | No disponible | No disponible | Referenciado en la model card |

No se dispone de datos suficientes para comparar con otros drafters de decodificación especulativa de terceros.

## Limitaciones y advertencias

- No es un modelo independiente: requiere Muse-Glimmer-1.5-30B o su variante INT4 como modelo objetivo y no puede generar texto por sí solo.
- Sin benchmarks propios: no hay mediciones de tasa de aceptación, latencia ni throughput en Intel Arc A770; las cifras de la rama Aila corresponden a otro drafter.
- Sin tokenizador ni plantilla de chat propios: cualquier diferencia en el tokenizador del objetivo afecta al drafter.
- `--reuse-sessions 0` es obligatorio en la rama indicada: el caché de prefijos por defecto cuelga peticiones repetidas (0 tokens hasta agotar el tiempo de espera).
- La plantilla de chat ATEM de Muse-Glimmer no tiene interruptor `enable_thinking` y por defecto usa `xhigh` (fuerza 512); el servidor aplica `low` (8) por defecto y permite sobrescribirlo con `AILA_DEFAULT_REASONING_EFFORT`.
- Los modos `int4sym` e `int4sym-all` solo se activan mediante variable de entorno.
- Licencia apache-2.0 en el repositorio, pero el uso comercial está sujeto también a la licencia del modelo objetivo y del motor Aila (MIT).
- Sesgos y riesgo de alucinación: no documentados para el drafter; heredados del modelo objetivo, que no se detalla en la información disponible.
- Idiomas soportados no declarados en los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/savvadesogle/Muse-Glimmer-1.5-30B-DBlaze-P8
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo objetivo INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Motor Aila (rama feat/muse-glimmer-15-pp3200): https://github.com/savvadesogle/Aila/tree/feat/muse-glimmer-15-pp3200
- Aila original: https://github.com/Blackwood416/Aila
- Configuración DFlash-2: https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/src/models/DFlash2Config.hpp
- Documentación Arc A770: https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/docs/MuseGlimmer_A770.md
- Guía de compilación y ejecución (inglés): https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/docs/muse_glimmer/README_BUILD_AND_RUN.en.md
- Guía de compilación y ejecución (ruso): https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/docs/muse_glimmer/README_BUILD_AND_RUN.md
- Model card extendida: https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/docs/muse_glimmer/MODEL_CARD.md
- Estado del proyecto: https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/docs/muse_glimmer/STATE.en.md
- Backlog: https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/docs/muse_glimmer/BACKLOG.en.md
- Sumas de verificación: https://huggingface.co/savvadesogle/Muse-Glimmer-1.5-30B-DBlaze-P8/blob/main/SHA256SUMS
