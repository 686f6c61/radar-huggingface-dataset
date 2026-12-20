# r0wdrunner/noxchai-flash-e4b-v2

## Resumen

NoxchAI-Flash-E4B v2.0 es un modelo especializado en traduccion para checheno (ce), derivado de `google/gemma-4-E4B-it`, publicado por el usuario `r0wdrunner` bajo licencia Apache 2.0. La model card declara 4,67B parametros, 42 capas y Per-Layer Embeddings (PLE) especificos de checheno de 48.000 tokens. Se ha destilado a partir de un modelo profesor denso de 60 capas (`Chechen-Gemma4-31B v15.0`) y endurecido con GKD on-policy en dos rondas, GRPO para deteccion de omisiones de palabras, QAT de 1.200 pasos con Group-32 y un borrador especulativo MTP de 4 capas acoplado a la KV cache.

El modelo cubre traduccion bidireccional entre checheno, ingles, aleman y ruso, con enfasis en direcciones hacia checheno (en→ce, de→ce, ru→ce) y desde checheno. Su propuesta diferencial es el despliegue tanto en GPU (vLLM BF16 con MTP nativo, llama.cpp CUDA) como en VPS de CPU economicas mediante GGUF Q4_0-Exact QAT o Q5_K_M con mmap perezoso de PLE. El repositorio ocupa 61,8 GB e incluye pesos safetensors, GGUF cuantizados y dos radares neuronales de deteccion de omisiones.

Es relevante ahora porque combina un modelo base reciente (familia Gemma 4), tecnicas de cuantizacion consciente del entrenamiento (QAT) con paridad declarada frente a BF16, y decodificacion especulativa integrada, un conjunto poco habitual en modelos especializados en lenguas de bajos recursos como el checheno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de `google/gemma-4-E4B-it`, con Per-Layer Embeddings (PLE) especificos de checheno (48.000 tokens) |
| Parametros totales | 4,67B (segun la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de despliegue usan `-c 4096` en llama.cpp y `--max-model-len 2048` en vLLM |
| Tipos de cuantizacion | QAT Q4_0-Exact, Q5_K_M (GGUF); BF16 (safetensors); borrador MTP en Q8_0 |
| Idiomas soportados | ce (checheno), en, de, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y anade 42 capas con PLE de checheno de 48.000 tokens, lo que permite representar el vocabulario checheno sin inflar el resto de la red. La destilacion se realiza desde un profesor denso de 60 capas (`Chechen-Gemma4-31B v15.0`) mediante GKD (Generalized Knowledge Distillation) on-policy en dos rondas. Sobre esa base se aplica GRPO con un radar neuronal de omision de palabras ("Missing-Word Omission Radar") para penalizar traducciones que pierden terminos del original, y un proceso de QAT de 1.200 pasos con Group-32 que busca que las cuantizaciones Q4_0-Exact y Q5_K_M mantengan la calidad del BF16.

La innovacion tecnica mas destacable es el borrador especulativo MTP (Multi-Token Prediction) de 4 capas acoplado a la KV cache (`r0wdrunner/noxchai-flash-e4b-v2-mtp`), con verificacion de coincidencia Top-1 declarada de 22,72% a 69,93% en el paso 1 y de 22,0% a 66,72% en el paso 2. El despliegue en CPU aprovecha mmap perezoso de los PLE para mantener el consumo de RAM contenido. El autor advierte explicitamente de no usar `--mlock` en CPU.

## Capacidades

- Traduccion bidireccional checheno ↔ ingles, aleman y ruso, con enfasis en direcciones hacia checheno.
- Generacion de texto conversacional en los cuatro idiomas declarados.
- Traduccion de documentos largos y libros completos (la model card reporta pruebas ciegas sobre 10 libros y 600 frases).
- Razonamiento multi-turno en contexto conversacional (pipeline `conversational`).
- Compatibilidad con endpoints estilo OpenAI (`endpoints_compatible`) y despliegue en vLLM y llama.cpp.
- Decodificacion especulativa nativa mediante el borrador MTP acoplado a KV.
- Radares neuronales auxiliares para detectar omisiones de palabras en la traduccion (AUROC 0,854 y 0,965 segun el radar).
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion tecnica al checheno: el modelo traduce en→ce, de→ce y ru→ce con chrF++ declarado de 33,74, 32,84 y 39,37 en WMT24++, adecuado para localizacion de manuales y guias.
- Traduccion de contenido editorial y libros: las pruebas ciegas sobre 10 libros reportan 87,5% de frases sin errores, 87 errores, 5 fugas y 0 bucles en 600 frases, lo que lo hace viable para flujos editoriales con revision humana.
- Atencion al ciudadano en checheno: el pipeline conversacional y el soporte multilingue permiten construir asistentes que respondan en checheno a consultas en ruso, ingles o aleman.
- Despliegue en VPS de CPU de bajo coste: con GGUF Q4_0-Exact y mmap perezoso de PLE, el modelo corre a 38,0 tok/s en CPU de 8 hilos con 4,95 GB de RSS, util para servicios de traduccion con trafico moderado sin GPU.
- Traduccion por lotes en GPU con vLLM: el modo BF16 con MTP nativo alcanza 5.049,3 tok/s en batch de 64, apropiado para pipelines de traduccion masiva de corpus.
- Deteccion automatica de omisiones en traduccion: los radares incluidos (`standalone_omission_radar.pt` y `noxchai_omission_radar.nxrd`) permiten marcar frases candidatas a revision humana con latencias de 2,39-3,36 ms.
- Integracion en pipelines de CI/CD de localizacion: la compatibilidad con endpoints estilo OpenAI y llama-server facilita su inclusion en flujos automatizados de traduccion y control de calidad.

## Benchmarks y rendimiento

| Suite | Metrica | Resultado declarado |
|---|---|---|
| WMT24++ (600 frases, 6 direcciones) | chrF++ medio | 39,64 (hacia ce: 35,32) |
| WMT24++ en→ce / de→ce / ru→ce | chrF++ | 33,74 / 32,84 / 39,37 |
| WMT24++ ce→en / ce→de / ce→ru | chrF++ | 43,12 / 39,86 / 48,9 |
| Blind 10 Books (600 frases) | Frases sin error / errores / fugas / bucles | 87,5% / 87 / 5 / 0 |
| SMOL-Doc Blind 17 | chrF++ ru→ce / en→ce | 42,12 / 40,36 |
| INTENT_30 | Aciertos legacy / true-morph | 25 / 26 |
| OMIT_30 | Aciertos legacy / true-morph | 14 / 19 (17 / 21 con Live Studio v3.3) |
| Martha-6P (ensayo de 6 parrafos) | Latencia / errores gramaticales | 1,34 s (87,7 ms TTFT), 0 errores, 0 bucles |
| Radar `standalone_omission_radar.pt` | AUROC / Recall@8%FPR | 0,854 / 0,678 |
| Radar `noxchai_omission_radar.nxrd` | AUROC / Recall@8%FPR | 0,965 / 0,916 |

Rendimiento de inferencia declarado (RTX PRO 6000 Blackwell Server Edition y CPU de 8 hilos):

| Runtime y cuantizacion | Velocidad decode | Batch / Martha-6P | Aceptacion draft | VmRSS |
|---|---|---|---|---|
| vLLM BF16 base | 129,1 tok/s | 3.336,2 tok/s (b64) / 3,21 s | — | — |
| vLLM BF16 + KV-MTP | 245,3 tok/s | 5.049,3 tok/s (b64) / 1,67 s | — | — |
| llama-server CUDA Q4_0-Exact | 263,4 tok/s | 1,66 s | — | 1.269,4 MB |
| llama-server CUDA Q4_0-Exact + Q8_0 MTP | 372,2 tok/s | 1,19 s | 34,7% | 1.324,6 MB |
| llama-server CPU Q4_0-Exact (sin `--mlock`) | 38,0 tok/s | 11,5 s | — | 4.952,1 MB |
| llama-server CPU Q5_K_M (sin `--mlock`) | 34,7 tok/s | 12,57 s | — | 5.647,3 MB |

No se han publicado resultados de benchmarks comparativos frente a modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos GGUF Q4_0-Exact ocupan 2,812 GB y Q5_K_M 3,527 GB, a los que se suman buffers de KV cache y overhead del runtime.
- GPU recomendadas: la model card cita NVIDIA RTX PRO 6000 Blackwell Server Edition para las mediciones de vLLM y CUDA. No se detallan requisitos para A100, H100 ni RTX 4090.
- Compatibilidad con consumer GPU: no confirmada en la informacion disponible; por tamano de pesos cuantizados (2,8-3,5 GB) es plausible en GPUs de 8 GB o mas, pero el autor no lo declara.
- Despliegue: vLLM (BF16 con MTP nativo), llama.cpp/llama-server (b13523+ para MTP, CUDA y CPU), GGUF Q4_0-Exact y Q5_K_M.
- Latencia y throughput declarados: 38,0 tok/s en CPU de 8 hilos con Q4_0-Exact y 4,95 GB de RSS; 263,4 tok/s en CUDA sin MTP y 372,2 tok/s con MTP Q8_0; 245,3 tok/s en vLLM BF16 con MTP.
- Nota operativa del autor: en CPU, omitir `-md` es mas rapido y nunca pasar `--mlock`; no anteponer `<bos>` manualmente en `/completion`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| NoxchAI-Flash-E4B v2.0 | 4,67B | no disponible (ejemplos con 2.048-4.096) | Traduccion checheno (ce/en/de/ru) | Apache 2.0 |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base generalista multilingue | Gemma (terminos propios) |
| Chechen-Gemma4-31B v15.0 | 31B (denso, 60 capas) | no disponible | Profesor de traduccion chechena | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas de terceros en la informacion proporcionada. La comparativa se limita al modelo base y al profesor citados por el autor.

## Limitaciones y advertencias

- Modelo especializado en traduccion chechena: no se declaran capacidades de vision, audio, tool calling ni agentes, por lo que no es adecuado como modelo generalista.
- El recuento de parametros (4,67B) procede de la model card y no esta verificado; el tamano del repositorio (61,8 GB) incluye multiples formatos y cuantizaciones.
- La longitud de contexto no se declara de forma explicita; los ejemplos de despliegue usan 2.048 tokens en vLLM y 4.096 en llama.cpp, valores que pueden no reflejar el maximo real.
- Riesgo de alucinacion y omisiones en traduccion: el propio autor incluye radares neuronales porque detecta omisiones de palabras, lo que indica que el problema existe y requiere control de calidad.
- En CPU, el uso de `--mlock` degrada el rendimiento y aumenta el consumo de RAM; el despliegue en CPU debe seguir las flags recomendadas.
- Los resultados de benchmarks son declarados por el autor y no se han contrastado con evaluaciones independientes.
- La licencia Apache 2.0 se declara como linaje completo desde `google/gemma-4-E4B-it` y `google/gemma-4-31B-it`; conviene verificar los terminos del modelo base original antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/r0wdrunner/noxchai-flash-e4b-v2
- Borrador MTP: https://huggingface.co/r0wdrunner/noxchai-flash-e4b-v2-mtp
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
