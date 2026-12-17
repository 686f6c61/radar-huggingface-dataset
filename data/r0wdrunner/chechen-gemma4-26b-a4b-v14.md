# r0wdrunner/chechen-gemma4-26b-a4b-v14

## Resumen

Chechen-Gemma4-26B-A4B v14.0 ("NOHCHI-MOE") es un ajuste fino orientado a traduccion en cuatro direcciones (checheno ↔ ingles, aleman y ruso) construido sobre el modelo base google/gemma-4-26B-A4B-it, un transformer con mezcla dispersa de expertos (MoE) de 26.000 millones de parametros totales y 3.800 millones activos por token. Lo publica el usuario r0wdrunner en Hugging Face bajo licencia Apache 2.0, con un pipeline declarado de traduccion y soporte de los idiomas ce, en, de y ru.

El ajuste se centro en ampliar el vocabulario BPE con 2.048 tokens nativos de checheno (incluida la palochka `ӏ`), lo que segun el autor reduce un 41,32% el numero de tokens necesarios para texto checheno y mantiene identicos en bytes los segmentos en ingles, aleman y codigo. El entrenamiento se realizo en BF16 sin compresion sobre una GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB, en tres fases: preentrenamiento continuado (6,55 millones de tokens), SFT (70.400 ejemplos) y CPO contrastivo (6.400 pares), mas un GRPO con verificador gramatical y un "Pareto Soup" final de pesos.

Su relevancia es doble: por un lado, es un caso practico de adaptacion de un MoE grande a un idioma de bajos recursos sin perder el resto de capacidades del modelo base; por otro, el propio autor advierte de forma explicita que, en fidelidad global de traduccion, su modelo denso de 12.000 millones chechen-gemma4-12b-v13 sigue siendo superior, y que el 88% de los parametros del MoE (22,8B dentro de los tensores fusionados Gemma4TextExperts) permanecio congelado durante el ajuste PEFT. Es, por tanto, un lanzamiento de investigacion, no un modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla dispersa de expertos (MoE), familia Gemma 4 (`26B-A4B`) |
| Parametros totales | 26.000 millones (segun el autor: 26B-A4B) |
| Parametros activos | 3.800 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; el autor menciona despliegue en FP8 sobre GPU de 40-48 GB; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | Checheno (ce), ingles (en), aleman (de), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 206,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un MoE con 26B de parametros totales y 3,8B activos por token. El ajuste se hizo con PEFT LoRA sobre `nn.Linear`, lo que afecta a la atencion, al MLP compartido y a `router.proj` (aproximadamente 1.000 millones de parametros adaptados), dejando congelado el 88% de los parametros del modelo (22,8B dentro de los tensores fusionados 3D `Gemma4TextExperts`). El autor identifica esta limitacion como la causa raiz de que el modelo no supere a su denso de 12B en fidelidad de traduccion.

El proceso de entrenamiento se dividio en tres etapas mas un ajuste final, todas en BF16 puro sin compresion: `stage1_cpt` (preentrenamiento continuado en checheno, 400 pasos × 16 × 1024 = 6,55 millones de tokens; BPB en WMT24++ checheno de 2,6560 a 0,9574 y perplejidad de 166.787 a 76,27); `stage2_sft` (SFT unificado, 1.100 pasos × 64 = 70.400 ejemplos, perdida de 3,0614 a 1,691); `stage3_cpo` (CPO contrastivo con NLL, 400 pasos × 16 = 6.400 pares, perdida de 1,0886 a 0,946, margen +1,3811 y tasa de victoria del 89,69%); y `v14.0`, un "Pareto Soup" por shards con peso `w_anchor = 0,50` que mezcla `stage3_cpo` con dos rondas de GRPO con verificador gramatical. La innovacion principal es la extension in-place del vocabulario BPE con 2.048 tokens chechenos (340 tokens nativos de palochka `ӏ`), que reduce un 41,32% los tokens necesarios para checheno sin alterar los bytes de los segmentos en ingles, aleman o codigo.

## Capacidades

- Traduccion en cuatro direcciones: checheno ↔ ingles, checheno ↔ aleman y checheno ↔ ruso (seis direcciones en total).
- Generacion de texto multilingue en los cuatro idiomas declarados (ce, en, de, ru).
- Traduccion de documentos y parrafos de varias frases, con pruebas especificas sobre corpus tipo `SMOL-Doc` y libros no vistos.
- Manejo de la ortografia chechena nativa, incluida la palochka `ӏ`, gracias a los 340 tokens dedicados del vocabulario ampliado.
- Capacidades heredadas del modelo base instructivo Gemma 4 (razonamiento y seguimiento de instrucciones), aunque el autor no detalla evaluaciones especificas de ellas en esta ficha.
- Despliegue nativo en vLLM con BF16 y soporte de `--enable-prefix-caching`.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica y administrativa entre checheno y ruso: el modelo cubre la direccion ru→ce y ce→ru con las puntuaciones mas altas de la matriz (47,40 en ce→ru y 37,47 en ru→ce segun WMT24++), por lo que es adecuado para borradores de documentacion oficial que luego revisa un hablante nativo.
- Localizacion de contenido web y aplicaciones al checheno: la extension de vocabulario BPE con 2.048 tokens reduce un 41,32% el numero de tokens por texto checheno, lo que abarata el coste de inferencia y acelera la generacion en pipelines de localizacion por lotes.
- Investigacion sobre adaptacion de MoE a idiomas de bajos recursos: el autor preserva todos los checkpoints BF16 (`stage1_cpt`, `stage2_sft`, `stage3_cpo`, `v14.0`) para facilitar experimentos futuros de LoRA sobre los expertos 3D o destilacion MoE-to-E2B, lo que convierte al modelo en una base de partida para estudios comparativos.
- Evaluacion de tecnicas de alineacion (CPO + GRPO con verificador gramatical): las etapas documentadas con perdidas, margenes y tasas de victoria permiten reproducir y comparar metodos de preferencia sobre un caso real de traduccion.
- Traduccion de libros y textos literarios en modo borrador: el modelo obtiene un 84,67% de salida limpia en 10 libros no vistos con 101 errores gramaticales, el minimo historico del autor, lo que sirve para una primera pasada que despues se edita manualmente.
- Servicio de traduccion de alta concurrencia en GPU de 80-96 GB: con 1.227-1.833 tokens/s en BF16 por lotes (aproximadamente 1,6 veces mas rapido que el denso de 12B), es adecuado para entornos donde el throughput importa mas que la fidelidad maxima.
- Clasificacion de intenciones y omisiones en checheno: las suites `INTENT_30` y `OMIT_30` miden el reconocimiento de intencion y la omision de contenido, utiles para construir filtros de calidad en pipelines de traduccion automatica.

## Benchmarks y rendimiento

Datos publicados por el autor en evaluacion ciega con vLLM nativo en BF16 y temperatura 0,0. Se compara con su modelo denso de 12B, que el propio autor recomienda para produccion:

| Suite | v14.0 (26B-A4B, BF16) | v13.1 (12B, BF16, recomendado) | Notas |
|---|---:|---:|---|
| WMT24++ 600 (media 6 direcciones) | 37,97 | 41,53 | en→ce 31,20; de→ce 30,62; ru→ce 37,47; ce→en 41,71; ce→de 39,40; ce→ru 47,40 |
| WMT24++ 600 rendimiento | 1.227-1.833 tok/s | ~900-1.150 tok/s | Inferencia MoE dispersa con 3,8B activos |
| SMOL-Doc ciego 17 | ru→ce 39,28 · ce→ru 54,36 · en→ce 35,31 · ce→en 58,44 | 45,79 / 58,57 / 41,61 / 63,55 | Sin fuga de evaluacion (285.014 hashes excluidos) |
| 10 libros ciegos no vistos (600) | 84,67% limpio · 101 errores · rt 34,78 · rec 39,6% | 85,67% limpio · 101 errores · rt 42,09 | Empate en el minimo de errores gramaticales (101) |
| INTENT_30 | 12/30 (12/30 morfologico) · 1 error gramatical · rt 46,68 | 20/30 · 7 errores gramaticales · rt 57,66 | Menor numero de errores gramaticales en INTENT_30 |
| OMIT_30 | 9/30 (11/30 morfologico) · 2 errores gramaticales · rt 41,87 | 11/30 (14/30 FP8) · rt 59,39 | v13.1 con Studio v3.2.1 alcanza 24/30 morfologico |
| Martha-6P | 6,13 s por lote / 18,83 s secuencial (1.198 tokens) | 3,30 s / 9,17 s (434 tokens) | Mas verboso en parrafos de varias frases |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica BF16 sobre GPU de 80-96 GB y FP8 sobre GPU de 40-48 GB. El repo pesa 206,5 GB en safetensors, coherente con pesos BF16 de un modelo de 26B mas checkpoints por etapa.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell de 96 GB (usada para el entrenamiento), A100/H100 de 80 GB para BF16, y GPUs de 40-48 GB para despliegue en FP8.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16 ni en FP8 segun los requisitos indicados; no se documentan cuantizaciones de 4 bits ni GGUF que permitan reducir el consumo.
- Opciones de despliegue: vLLM con `--dtype bfloat16 --language-model-only --enable-prefix-caching` (comando documentado por el autor). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.227-1.833 tokens/s en BF16 por lotes en WMT24++ 600; 6,13 s por lote y 18,83 s secuenciales en Martha-6P (1.198 tokens). El modelo es aproximadamente 1,6 veces mas rapido que el denso de 12B en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en traduccion chechena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r0wdrunner/chechen-gemma4-26b-a4b-v14 | 26B totales / 3,8B activos (MoE) | No disponible | WMT24++ 37,97; 1.227-1.833 tok/s | Apache 2.0 | Hugging Face |
| r0wdrunner/chechen-gemma4-12b-v13 | 12B denso | No disponible | WMT24++ 41,53; ~900-1.150 tok/s | No disponible en la informacion | Hugging Face |
| google/gemma-4-26B-A4B-it (modelo base) | 26B totales / 3,8B activos (MoE) | No disponible | No disponible para checheno | No disponible en la informacion | Hugging Face |

El propio autor recomienda el denso de 12B para traduccion en produccion por su mayor fidelidad global (41,53 frente a 37,97 en WMT24++ 600 y mejores resultados en SMOL-Doc, INTENT_30 y OMIT_30), a cambio de menor throughput. El modelo base Gemma 4 26B-A4B-it no esta ajustado al checheno y no se han publicado resultados comparables en la informacion disponible.

## Limitaciones y advertencias

- Fidelidad de traduccion inferior a la de su modelo denso de 12B en la mayoria de suites (WMT24++ 37,97 frente a 41,53; SMOL-Doc inferior en las cuatro direcciones), por lo que el autor no lo recomienda para produccion.
- El 88% de los parametros del MoE (22,8B dentro de los tensores fusionados Gemma4TextExperts) permanecio congelado durante el ajuste PEFT LoRA, lo que limita la adaptacion real al checheno.
- Mayor verbosidad en parrafos de varias frases: 1.198 tokens frente a 434 en Martha-6P, con latencia secuencial de 18,83 s frente a 9,17 s.
- Rendimiento bajo en reconocimiento de intencion y omision de contenido: 12/30 en INTENT_30 y 9/30 en OMIT_30, frente a 20/30 y 11/30 del denso de 12B.
- Riesgo de alucinacion y errores gramaticales residuales: 101 errores gramaticales en 10 libros no vistos y 84,67% de salida limpia, es decir, aproximadamente un 15% de salidas con algun defecto.
- Cobertura linguistica limitada a checheno, ingles, aleman y ruso; no se documenta comportamiento en otros idiomas.
- Longitud de contexto no disponible, lo que impide planificar usos con documentos muy largos.
- Requisitos de hardware elevados (80-96 GB en BF16, 40-48 GB en FP8) y ausencia de cuantizaciones de baja precision documentadas, lo que excluye su despliegue en GPU de consumo.
- Licencia Apache 2.0 declarada como "commercial-safe" por el autor, pero el modelo base google/gemma-4-26B-A4B-it tiene su propia licencia (Gemma) cuyos terminos no se detallan en la informacion disponible; conviene verificarlos antes de un uso comercial.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/r0wdrunner/chechen-gemma4-26b-a4b-v14
- Modelo denso recomendado por el autor: https://huggingface.co/r0wdrunner/chechen-gemma4-12b-v13
- Modelo base: google/gemma-4-26B-A4B-it (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
