# palmfuture/Qwen4-35B-A3B-EXL3-4.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.0bpw es una cuantizacion de la comunidad del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario palmfuture. Se trata de una conversion al formato EXL3 (ExLlamaV3) con un objetivo de 4.0 bits por peso (4.17 bpw efectivos), pensada para reducir el peso del modelo en VRAM manteniendo una fidelidad alta respecto al BF16 original. El modelo base es un transformer de tipo MoE (mezcla de expertos) con capacidades multimodales (vision) y modo de razonamiento.

La cuantizacion emplea un codebook `mul1`, calibracion multilingue que incluye tailandes, y deja sin cuantizar en BF16 el encoder de vision, los embeddings de tokens y el PLE de n-gramas. Los pesos EXL3 residentes en GPU ocupan 19,90 GiB, mientras que el PLE BF16 se puede descargar a disco (38,15 GiB). El repositorio completo ocupa 62,4 GB.

Es relevante porque permite ejecutar un modelo MoE de aproximadamente 31.000 millones de parametros totales en configuraciones de GPU de consumo (se documentan pruebas en RTX 3060 de 12 GB, incluso con 2 y 4 GPUs), con benchmarks de servido y evaluacion de calidad frente a BF16 incluidos por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida (Gated DeltaNet, QSA), vision encoder y MTP; formato EXL3 |
| Parametros totales | 31.157.733.907 |
| Parametros activos | no disponible (modelo MoE; el nombre indica A3B, aproximadamente 3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible en la model card; los benchmarks de servido prueban hasta 490K tokens con pool KV de 836.096 tokens |
| Tipos de cuantizacion | EXL3 4.0 bpw objetivo / 4.17 bpw efectivo; 8 bpw en Gated DeltaNet, QSA, shared_expert, MTP shared_expert y lm_head; BF16 sin cuantizar en PLE, embeddings y vision encoder |
| Idiomas soportados | en, th, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con componentes de atencion hibrida: Gated DeltaNet y QSA (atencion con estado). Incluye un encoder de vision (pipeline image-text-to-text), pesos MTP (multi-token prediction) con fecha 2026-12-07, y un PLE de n-gramas en BF16 que se puede descargar a disco en 128 shards. La cuantizacion EXL3 distribuye la precision de forma no uniforme: 4 bpw en los 40 expertos enrutados y en los expertos MTP, y 8 bpw en los modulos sensibles (Gated DeltaNet, QSA, shared_expert, lm_head).

La receta de cuantizacion usa exllamav3 v1.7.1 (commit e79f70a), codebook `mul1`, `--out_scales always`, `--no_swap`, y una calibracion de 256 x 2048 muestras tailandesas y multilingues (`calib-mix3-x4`). La evaluacion se hizo sobre un suite de 243 prompts y 80.189 tokens de asistente comparando logits frente a BF16 exacto. No se detallan en la informacion proporcionada los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento, con subconjuntos `think` y `nothink` evaluados por separado.
- Generacion de codigo, con evaluacion especifica en categorias `code` y `code_th`.
- Matematicas, con categoria `math` evaluada.
- Vision: pipeline image-text-to-text con encoder de vision BF16 sin cuantizar.
- Tool calling / function calling: la evaluacion reporta Tools 20/20 en los benchmarks de servido.
- Salida JSON estructurada: JSON 12/12 en los benchmarks.
- Capacidades multilingues: ingles, tailandes, chino y multilingue; la calibracion y evaluacion ponen enfasis en tailandes.
- Modo de razonamiento (thinking) y prediccion multi-token (MTP) con decodificacion especulativa adaptativa (k=1..3) en la receta de servido.
- Soporte de contexto largo: needle de 490K tokens con 3/3 aciertos en las pruebas.

## Casos de uso

- Atencion al cliente multilingue: el modelo gestiona conversaciones multi-turno en ingles, chino y tailandes; el cache de prefijo de vision y texto documentado (TTFT de 21,88 s a 0,087 s en 64K) lo hace viable para sesiones largas con historial acumulado.
- Generacion de codigo en produccion: la categoria `code` obtiene un KL de 0,0143 y 97,70% de acuerdo top-1 frente a BF16, y el modelo soporta tool calling, por lo que puede integrarse en pipelines que invocan herramientas y devuelven JSON estructurado.
- Analisis de documentos con imagenes: al conservar el encoder de vision en BF16 y soportar hasta 48 imagenes simultaneas (verificado en 7,24 s), es adecuado para extraccion de datos de capturas, formularios o graficos.
- Razonamiento matematico asistido: la categoria `math` es la de mayor fidelidad (KL 0,0123, 97,63% top-1), apropiada para tutoria o resolucion de problemas paso a paso con modo thinking.
- Procesamiento de lenguaje natural en tailandes: la calibracion especifica en tailandes y las categorias `sci_th`, `tech_th` y `think_th` lo orientan a tareas de soporte tecnico y cientifico en ese idioma.
- Despliegue en hardware de consumo: con 19,90 GiB de pesos EXL3 en GPU y PLE descargable a disco, se puede servir en 2 o 4 RTX 3060 de 12 GB, util para prototipos y entornos de investigacion con presupuesto limitado.
- Traduccion y transcripcion multilingue: las categorias `trans`, `trans_big`, `bi_th` y `accent` miden fidelidad en traduccion y manejo de acentos, adecuado para pipelines de localizacion.

## Benchmarks y rendimiento

Calidad frente a BF16 (suite de 243 prompts, 80.189 tokens de asistente):

| Metrica | Valor |
|---|---|
| SQNR medio | 49,31 dB |
| KL medio vs BF16 | 0,0536 |
| Acuerdo top-1 | 94,38% |

Comparativa de variantes EXL3:

| Modelo | BPW objetivo / efectivo | Pesos EXL3 (GPU) | SQNR medio | KL medio | Top-1 |
|---|---|---|---|---|---|
| EXL3-3.5bpw | 3,50 / 3,69 | 17,93 GiB | 46,93 dB | 0,0794 | 93,13% |
| EXL3-4.0bpw (este) | 4,00 / 4,17 | 19,90 GiB | 49,31 dB | 0,0536 | 94,38% |

Rendimiento por categoria (seleccion):

| Categoria | Tokens | KL | Top-1 |
|---|---|---|---|
| math | 1.939 | 0,0123 | 97,63% |
| tool | 1.090 | 0,0129 | 98,44% |
| code | 6.471 | 0,0143 | 97,70% |
| code_th | 7.900 | 0,0238 | 96,71% |
| json | 177 | 0,0510 | 98,87% |
| en | 6.801 | 0,0859 | 92,06% |
| vi_names | 4.548 | 0,1234 | 90,13% |
| Overall | 80.189 | 0,0536 | 94,38% |

Servido en RTX 3060 (sm_86, 512 tokens de salida):

| Configuracion | Pool KV | Prefill | EN (tok/s) | TH (tok/s) | Code (tok/s) |
|---|---|---|---|---|---|
| 4x RTX 3060 (Full) | 836.096 tok | 2.840,1 (40K) | 131,5 / 250,3 / 356,7 (1/4/8s) | 117,4 / 237,0 / 321,2 | 165,5 / 352,7 / 428,4 |
| 4x RTX 3060 (Text-Only) | 965.120 tok | 3.081,0 (40K) | 135,5 / 272,7 / 388,3 | 122,4 / 247,9 / 359,4 | 177,4 / 378,8 / 500,9 |
| 2x RTX 3060 (Text-Only) | 55.552 tok | 1.857,2 (18K) | 118,0 / 162,3 (1/2s) | 106,1 / 150,4 (1/2s) | 161,3 / 234,4 (1/2s) |

## Requisitos de hardware

- VRAM para pesos EXL3: 19,90 GiB residentes en GPU; el PLE BF16 (38,15 GiB) se puede descargar a disco.
- Vision: con `--vision-max-images 48 --vision-image-tokens 24576`, el uso de VRAM de vision en GPU 0 baja a 0,95 GiB.
- GPU probadas: RTX 3060 de 12 GB en configuraciones de 2 y 4 unidades; el autor documenta la receta para sm_86 (Ampere).
- Cabe en GPU de consumo: si, con 2 o 4 RTX 3060 de 12 GB segun la configuracion documentada.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato), con la receta de servido `palmfuture/Qwen4-35B-A3B-EXL3-SM86` basada en TensorFold y soporte de MTP adaptativo, KV NVFP4 paginado y cache de prefijo.
- Throughput: hasta 500,9 tok/s en code con 4x RTX 3060 text-only; prefill de 2.840-3.081 tok/s en 40K tokens.
- Aceleracion de cache: TTFT de 21,88 s a 0,087 s en 64K multi-turno (251x) y de 183,67 s a 0,193 s en 436K (952x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / BPW | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.0bpw | 31,16B totales | no disponible (probado a 490K) | EXL3 4,0 / 4,17 | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-EXL3-3.5bpw | 31,16B totales | no disponible | EXL3 3,5 / 3,69 | Apache-2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen4-35B-A3B (BF16) | 31,16B totales | no disponible | BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion no oficial de la comunidad, sin afiliacion con Qwen/Alibaba, turboderp/ExLlamaV3 ni TensorFold.
- La fidelidad no es perfecta: el acuerdo top-1 global es del 94,38%, con categorias mas degradadas como `vi_names` (90,13%) y `en` (92,06%).
- El formato EXL3 requiere ExLlamaV3; no es directamente compatible con vLLM, llama.cpp u Ollama sin conversion adicional.
- El modelo base es de tipo MoE con vision y MTP; el numero de parametros activos no se confirma en la informacion disponible.
- La longitud de contexto nativa no se especifica en la model card; las cifras de 490K corresponden a pruebas de servido con pools KV concretos, no a una garantia de contexto del modelo.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; aplican los del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El rendimiento medido corresponde a sm_86 (RTX 3060); en otras arquitecturas de GPU los numeros pueden variar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/palmfuture/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.5bpw: https://huggingface.co/palmfuture/Qwen4-35B-A3B-EXL3-3.5bpw
- Receta de servido sm_86: https://github.com/palmfuture/Qwen4-35B-A3B-EXL3-SM86
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TensorFold: https://github.com/ashhart/TensorFold
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Perfil del autor: https://huggingface.co/palmfuture
