# r0wdrunner/noxchai-flash-e4b-v2

## Resumen

NoxchAI-Flash-E4B v2.1 (también etiquetado como "Grammar Mastery") es un modelo de traducción especializado en checheno, desarrollado por el usuario r0wdrunner y derivado mediante destilación del modelo base google/gemma-4-E4B-it. Con 4,67B parámetros y 42 capas, incorpora Per-Layer Embeddings (PLE) específicos de checheno con un vocabulario de 48.000 tokens, y ha sido destilado a partir de un "super-teacher" denso de 60 capas y 31B denominado Chechen-Gemma4-31B v15.0.

El modelo cubre las seis direcciones de traducción entre checheno (ce) y tres idiomas europeos (en, de, ru), con un pipeline declarado de "translation". Su relevancia actual radica en que aborda un caso históricamente desatendido por los modelos multilingües generalistas: el checheno, lengua de la familia naj-Daguestán con morfología ergativa y declinación compleja. El autor reporta entrenamiento de posajuste específico de gramática (SFT de parámetro completo, CPO y GRPO) más cuantización consciente del entrenamiento (QAT) en 400 pasos, y distribuye pesos en safetensors y GGUF para ejecución tanto en GPU (vLLM) como en CPU (llama.cpp).

La licencia es Apache 2.0 y el repositorio ocupa 86,6 GB, lo que indica la presencia de múltiples artefactos (pesos BF16, GGUF, borradores especulativos MTP y radares neuronales) más que un único conjunto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Gemma 4 (42 capas) con Per-Layer Embeddings (PLE) de 48.000 tokens para checheno; decodificación especulativa MTP acoplada a KV (borrador de 4 capas, 2 pasos) |
| Parametros totales | 4,67B (según model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens en la configuración de ejemplo de vLLM; hasta 4096 en llama-server (`-c 4096`); longitud máxima nativa no disponible |
| Tipos de cuantizacion | BF16 (GPU), Q5_K_M, Q4_0-Exact, Q8_0 (para el borrador MTP); QAT de 400 pasos con Group-32 |
| Idiomas soportados | Checheno (ce), inglés (en), alemán (de), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y mantiene una arquitectura transformer densa de 42 capas, ampliada con Per-Layer Embeddings (PLE) específicos de checheno con un vocabulario de 48.000 tokens. Según la model card, se destiló directamente desde un modelo denso de 60 capas y 31B (Chechen-Gemma4-31B v15.0) usado como super-teacher. El posajuste se describe como "Complete Chechen Grammar Mastery": SFT de parámetro completo sobre los 4,67B, con replay antiolvido en seis direcciones, minería de errores on-policy con 25.000 auditorías en vivo, CPO sobre pares mínimos gramaticales y dos rondas de GRPO con un verificador en vivo y un detector de omisiones. La model card afirma explícitamente que no hay reglas gramaticales codificadas a mano en tiempo de ejecución.

Como innovación técnica, el modelo se acompaña de un borrador especulativo MTP de 4 capas y 2 pasos acoplado a la caché KV (publicado aparte como r0wdrunner/noxchai-flash-e4b-v2-mtp), que en vLLM BF16 sobre una NVIDIA L4 reporta un aumento de velocidad de 1,78× en decodificación de flujo único (de 28,8 a 51,4 tok/s) y 891,6 tok/s con lote de 64. También se incluyen dos "radares" neuronales de omisión de palabras (un clasificador FP16 de 33,27 MB y una sonda de estados ocultos GGML de 6,86 MB) para detección de palabras omitidas en la traducción. La cuantización se realizó con QAT de 400 pasos en grupo de 32, y la model card reporta que Q5_K_M conserva la paridad gramatical del BF16 mientras Q4_0-Exact la degrada.

## Capacidades

- Traducción en seis direcciones entre checheno e inglés, alemán y ruso (en→ce, de→ce, ru→ce, ce→en, ce→de, ce→ru).
- Generación de texto conversacional en los cuatro idiomas declarados (etiqueta `conversational`).
- Producción de texto con morfología chechena compleja: la model card reporta entrenamiento sobre 12 sistemas gramaticales del checheno (casos, ergatividad, concordancia, etc.) sin reglas codificadas en tiempo de ejecución.
- Decodificación especulativa mediante borrador MTP acoplado a KV, soportada en vLLM y en llama.cpp (`--spec-type draft-mtp`).
- Detección de omisiones de palabras mediante dos radares neuronales incluidos en el repositorio (`radar/`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y despliegue en vLLM.
- Soporte de tool calling / function calling: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Traducción automática checheno↔ruso para administraciones y servicios públicos: el modelo cubre ru→ce (37,56 chrF++ en WMT24++) y ce→ru (49,17 chrF++), las dos direcciones con mejor rendimiento reportado, lo que lo hace apto para señalización, formularios y avisos institucionales en la región del Cáucaso Norte.
- Localización de documentación técnica y productos en checheno: con Q5_K_M en CPU (10,3 tok/s en 8 vCPU y 4,86 GB de RSS) puede desplegarse en un VPS modesto para traducir manuales, fichas de producto o interfaces de software sin GPU.
- Traducción literaria y editorial con control de calidad asistido: el repositorio incluye radares de omisión de palabras (AUROC 0,965 en la sonda GGML) que permiten marcar segmentos donde el modelo ha omitido léxico, un fallo frecuente en lenguas de bajos recursos; útil en un pipeline de revisión humana de novelas o artículos.
- Servicio de traducción de alto rendimiento en GPU: con vLLM BF16 más el borrador MTP, el modelo alcanza 891,6 tok/s con lote de 64 y traduce un ensayo de seis párrafos en 3,29 s, adecuado para APIs de traducción con tráfico concurrente.
- Traducción de contenidos de noticias y redes sociales en tiempo casi real: la latencia de 340,6 ms hasta el primer token y 6,73 s para un texto de seis párrafos en el escenario "Martha-6P" permiten integrarlo en flujos de moderación o publicación multilingüe.
- Investigación lingüística sobre el checheno: al estar entrenado explícitamente sobre 12 sistemas gramaticales y publicar suites de evaluación abiertas (GRAMMAR_MASTERY_60, INTENT_30, OMIT_30), sirve como banco de pruebas para estudiar morfología ergativa en modelos neuronales.
- Despliegue en entornos sin GPU (edge, VPS de 8-16 GB): la combinación de Q5_K_M con mmap perezoso de PLE (sin `--mlock`) mantiene el consumo en torno a 4,86 GB de RSS, viable para organismos con infraestructura limitada.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Suite | Metrica | E4B v2.0 | E4B v2.1 BF16 | E4B v2.1 Q5_K_M CPU |
|---|---|---|---|---|
| GRAMMAR_MASTERY_60 (12 pilares) | Aciertos | 42/60 (70,0%) | 52/60 (86,7%) | 54/60 |
| GRAMMAR_MASTERY_60 | Frases sin error | 48/60 (80,0%) | 58/60 (96,7%) | 58/60 (96,7%) |
| Suite diagnóstica de 24 pilares | Casos limpios | 15/24 | 23/24 | 24/24 ("Rush Hour exacto") |
| WMT24++ (600 frases, 6 direcciones) | chrF++ medio | no disponible | 39,09 | 39,56 (WMT72) |
| WMT24++ en→ce / de→ce / ru→ce | chrF++ | no disponible | 33,19 / 32,27 / 37,56 | no disponible |
| WMT24++ ce→en / ce→de / ce→ru | chrF++ | no disponible | 42,44 / 39,9 / 49,17 | no disponible |
| Blind 10 Books (600 frases) | Frases sin error / errores / fugas / bucles | no disponible | 87,83% / 83 / 2 / 0 | no disponible |
| SMOL-Doc Blind 17 | chrF++ ru→ce / en→ce / ce→en | no disponible | 40,47 / 38,86 / 59,34 | no disponible |
| INTENT_30 | Aciertos (legacy / true-morph) | no disponible | 23 / 23 | 19 / 20 |
| OMIT_30 | Aciertos (legacy / true-morph) | no disponible | 11 / 16 | 16 / 20 |
| Martha-6P (ensayo de 6 párrafos) | Latencia / errores gramaticales | no disponible | 0 errores, 0 bucles | 6,73 s (340,6 ms TTFT) |

Rendimiento empírico de inferencia reportado por el autor:

| Runtime y cuantización | Velocidad de decodificación | Lote / Martha-6P | VmRSS en Linux | WMT72 chrF++ | Paridad GM60 |
|---|---|---|---|---|---|
| GPU vLLM BF16 base (NVIDIA L4) | 28,8 tok/s | 664,4 tok/s (b64) / 5,05 s | no disponible | 39,65 | 58/60 limpio (2 errores) |
| GPU vLLM BF16 + MTP acoplado a KV (L4) | 51,4 tok/s (1,78×) | 891,6 tok/s (b64) / 3,29 s | no disponible | no disponible | 58/60 limpio (2 errores) |
| CPU llama-server Q5_K_M (3,527 GB) | 10,3 tok/s (8 vCPU) | 46,26 s | 4855,0 MB | 39,56 | 58/60 limpio (2 errores) |
| CPU llama-server Q4_0-Exact (2,804 GB) | 14,2 tok/s (8 vCPU) | 35,71 s | 6275,3 MB | 39,64 | 51/60 limpio (11 errores) |
| CPU llama-server Q4_0-Exact + MTP Q8_0 (n_max=3) | 15,6 tok/s (8 vCPU) | 33,64 s | 5115,7 MB | no disponible | 51/60 limpio (11 errores) |

Radares de omisión incluidos:

| Radar | Tamaño | AUROC de validación | Recall@8%FPR | Latencia GPU / CPU |
|---|---|---|---|---|
| `standalone_omission_radar.pt` (FP16) | 33,27 MB | 0,854 | 0,678 | 3,36 ms / 2,39 ms |
| `noxchai_omission_radar.nxrd` (sonda GGML FP16) | 6,86 MB | 0,965 | 0,916 | no disponible |

## Requisitos de hardware

- VRAM para inferencia en GPU: no se publica una cifra explícita. Con 4,67B parámetros en BF16 el peso ronda los 9,3 GB, más caché KV para contexto de 2048-4096 tokens; el autor no confirma estos números.
- GPU recomendadas: la única GPU con mediciones reportadas es la NVIDIA L4 (28,8 tok/s en BF16; 51,4 tok/s con el borrador MTP). No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible (no se reportan pruebas en RTX 3090, 4090 u otras).
- CPU: Q5_K_M (3,53 GB en disco) funciona en 8 vCPU con 4,86 GB de VmRSS; Q4_0-Exact (2,80 GB) con 6,28 GB de VmRSS. La model card indica que cabe en VPS de 8-16 GB.
- Despliegue en GPU: vLLM BF16 con `--enable-prefix-caching` y configuración especulativa MTP (`num_speculative_tokens: 3`), usando el borrador r0wdrunner/noxchai-flash-e4b-v2-mtp.
- Despliegue en CPU: llama-server con `-ngl 0 -c 4096 -np 1 -kvu --cache-reuse 256`. La model card advierte explícitamente de no usar `--mlock` (para mantener el mmap perezoso de PLE) y de no anteponer `<bos>` manualmente al llamar a `/completion`.
- Latencia y throughput: 340,6 ms hasta el primer token y 6,73 s para un ensayo de seis párrafos en CPU Q5_K_M; 3,29 s en GPU L4 con MTP y lote 64. En flujo único en CPU, 10,3 tok/s (Q5_K_M) y 14,2-15,6 tok/s (Q4_0-Exact, con y sin MTP).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables publicados en la información proporcionada. El modelo base google/gemma-4-E4B-it es el único punto de referencia directo, pero no se han incluido sus métricas en la model card para traducir al checheno. Tampoco hay datos sobre otros sistemas de traducción checheno (por ejemplo, NLLB o modelos específicos de lenguas del Cáucaso) que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento en checheno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r0wdrunner/noxchai-flash-e4b-v2 | 4,67B | 2048-4096 (config.) | WMT24++ chrF++ medio 39,09 (6 dir.) | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de traducción checheno | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al ser un modelo destilado de un super-teacher propio y entrenado con datos generados por ese mismo modelo (back-translation nativa), puede heredar los sesgos y errores sistemáticos del teacher.
- Riesgo de alucinación: la model card reporta 83 errores en 600 frases de la suite Blind 10 Books y 2 fugas de contenido; el riesgo de omisión de palabras es real, de ahí la inclusión de radares específicos, pero no se cuantifica la tasa de alucinación semántica.
- Limitaciones de contexto e idioma: el modelo solo cubre checheno, inglés, alemán y ruso; no se declara soporte para otras lenguas. La longitud de contexto recomendada es de 2048 tokens en vLLM y 4096 en llama-server; no se especifica la ventana nativa máxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de google/gemma-4-E4B-it, cuyos términos de uso originales no se detallan en la información proporcionada; conviene verificar la compatibilidad de licencias antes de un despliegue comercial.
- Caveat de cuantización: Q4_0-Exact degrada la precisión gramatical (51/60 limpio frente a 58/60 en BF16 y Q5_K_M, con 11 errores frente a 2); la model card recomienda Q5_K_M para producción en CPU.
- Caveat de despliegue en CPU: no usar `--mlock` (el mmap perezoso de PLE es necesario para mantener el consumo de RAM bajo) y no anteponer `<bos>` manualmente en `/completion`.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; las suites son propias (GRAMMAR_MASTERY_60, INTENT_30, OMIT_30, Martha-6P) salvo WMT24++ y SMOL-Doc.
- El tamaño del repositorio (86,6 GB) incluye múltiples artefactos; no debe interpretarse como el tamaño de un único conjunto de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/r0wdrunner/noxchai-flash-e4b-v2
- Borrador especulativo MTP: https://huggingface.co/r0wdrunner/noxchai-flash-e4b-v2-mtp
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper, blog, repositorio de código o demo: no disponible
