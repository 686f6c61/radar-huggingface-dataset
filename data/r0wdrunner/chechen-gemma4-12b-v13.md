# r0wdrunner/chechen-gemma4-12b-v13

## Resumen

Chechen-Gemma4-12B v13.0 ("NOHCHI-APEX") es un modelo de traduccion neuronal de cuatro direcciones (checheno ↔ ingles, aleman y ruso) desarrollado por el usuario r0wdrunner a partir de `google/gemma-4-12B-it`. El modelo resuelve la traduccion de y hacia checheno, un idioma de bajos recursos, mediante una cirugia de vocabulario in-place que anade 2.048 subpalabras BPE especificas de checheno sin alterar el tamano original del vocabulario (262.144 tokens) ni la tokenizacion de ingles, aleman o codigo.

El desarrollo sigue un pipeline de cinco etapas: limpieza de corpus (70.049 articulos de prosa y noticias modernas en checheno, 16,06 millones de palabras), sustitucion de tokens `<unused>` por subpalabras chechenas, preentrenamiento continuado (CPT) con 8,19 millones de tokens, SFT de cuatro direcciones con 182.400 ejemplos y GRPO iterativo on-policy con recompensas multiples, seguido de un Pareto soup entre SFT y RL.

Es relevante porque demuestra que es posible mejorar drasticamente la eficiencia de tokenizacion de un idioma de bajos recursos (la fertilidad en checheno baja de 3,413 a 2,003 tokens por palabra, una reduccion del 41,32%) manteniendo la licencia Apache 2.0 y un rendimiento competitivo en benchmarks ciegos como WMT24++ y SMOL-Doc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, `gemma4_unified`), con atencion y capas de la base `google/gemma-4-12B-it` |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado; el nombre del modelo indica 12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y FP8 (mencionados en benchmarks); no se detallan otras cuantizaciones |
| Idiomas soportados | Checheno (ce), ingles (en), aleman (de), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 95,8 GB |
| Pipeline | translation |
| Modelo base | google/gemma-4-12B-it |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` y aplica una cirugia de vocabulario in-place: sustituye los tokens `<unused2000>` a `<unused4047>` por 2.048 subpalabras BPE de alta frecuencia en checheno, manteniendo `vocab_size = 262.144` y una tokenizacion identica para ingles, aleman y codigo. Los tokens nativos de palochka (`ӏ`) pasan de 5 a 340, y la fertilidad ciega en checheno sobre WMT24++ (200 frases) baja de 3,413 a 2,003 tokens por palabra. Las embeddings de las nuevas subpalabras se inicializan con la media de las embeddings de sus subpalabras constituyentes (warm-start).

El entrenamiento consta de cuatro fases adicionales: (1) preentrenamiento continuado limpio con 8,19 millones de tokens de checheno moderno, que reduce el BPB ciego de 2,7235 a 0,8795 (perplejidad de 226.350 a 53,61); (2) SFT de cuatro direcciones con 182.400 ejemplos que cubren frases completas, parrafos multi-frase, pares literarios curados y contrastes de connotacion; (3) GRPO iterativo on-policy en dos rondas con 2 × 1.200 prompts contemporaneos disjuntos, G=6 rollouts y retro-traducciones, juzgados por `google/gemma-4-26B-A4B-it` en BF16 con AutoMQM, recall de ida y vuelta y verificadores deterministas de gramatica y connotacion chechena; y (4) un Pareto soup entre SFT y RL con barrido de alpha en {0,0, 0,35, 0,50, 0,65, 1,0}, donde alpha = 1,0 resulto ganador (WMT24++_72: 40,74 → 42,29).

El corpus de entrenamiento excluye explicitamente 272.022 hashes de evaluacion para evitar fuga de datos de WMT24++, SMOL-Doc, INTENT_30, OMIT_30 y Martha-6P, y no contiene articulos stub de Wikipedia.

## Capacidades

- Traduccion neuronal en cuatro direcciones: checheno ↔ ingles, checheno ↔ aleman y checheno ↔ ruso.
- Traduccion de frases completas y parrafos multi-frase con preservacion de intencion y sin omisiones (evaluado con INTENT_30 y OMIT_30).
- Manejo de connotacion y matices gramaticales especificos del checheno mediante verificadores deterministas.
- Formato de prompt conversacional con etiquetas de turno (`<|turn>user`, `<|turn>model`) y canal de pensamiento (etiquetas think).
- Tokenizacion nativa mejorada de checheno: 340 tokens de palochka y reduccion del 41,32% en numero de tokens por palabra.
- Compatible con inferencia en vLLM (BF16 y FP8) y con modo "Deep Inference v3" del autor.
- No se declaran capacidades de tool calling, agentes, vision, audio ni generacion de codigo especificas del ajuste.

## Casos de uso

- Traduccion de noticias y prensa chechena a ruso, ingles o aleman: el modelo se entreno con 70.049 articulos de prosa y noticias modernas, por lo que es adecuado para traducir contenido periodistico contemporaneo con vocabulario actual y sin stubs de Wikipedia.
- Localizacion de documentacion tecnica y humanitaria hacia checheno: la reduccion de fertilidad a 2,003 tokens por palabra abarata el coste por documento y permite procesar volumenes grandes en GPUs de 24 GB.
- Traduccion de documentos legales o administrativos con requisito de fidelidad: el benchmark OMIT_30 mide omisiones y el modelo logra 14/30 en modo greedy y 15/30 en modo Deep, con 0 errores gramaticales, lo que lo hace util para flujos con revision humana.
- Sistemas de atencion al ciudadano en checheno: el modelo soporta conversaciones multi-turno mediante el formato de prompt con etiquetas de turno y puede integrarse en un backend vLLM con latencia de 644 ms de TTFT en modo Deep.
- Traduccion automatica asistida por glosario: el modo Deep con sugerencias de glosario eleva OMIT_30 a 17/30, adecuado para terminologia especializada (medica, legal, administrativa).
- Investigacion en NLP de bajos recursos: el modelo sirve como referencia reproducible de cirugia de vocabulario y GRPO multirrecompensa para idiomas con alfabeto cirilico extendido y palochka.
- Evaluacion comparativa de traduccion chechena: los benchmarks ciegos WMT24++ (600 frases, 6 direcciones) y SMOL-Doc (17 documentos sin solapamiento) permiten usarlo como linea base en estudios academicos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (greedy crudo con vLLM, `max_tokens=768`, salvo indicacion):

| Benchmark | Metrica | v12.0 (Tower-9B) | v13.0 (Gemma-4-12B) |
|---|---:|---:|---:|
| WMT24++ 600 frases (media 6 dir.) | chrF++ | 39,67 | 40,11 (+0,44) |
| en → ce / de → ce / ru → ce | chrF++ | 33,38 / 32,70 / 40,24 | 33,86 / 33,32 / 39,83 |
| ce → en / ce → de / ce → ru | chrF++ | 41,28 / 40,79 / 49,65 | 42,32 / 40,59 / 50,73 |
| WMT24++ 72 frases (BF16 / FP8) | chrF++ | — | 42,42 / 42,76 |
| SMOL-Doc ciego 17 (ru→ce / ce→ru / en→ce / ce→en) | chrF++ | (con solapamiento) | 43,67 / 58,15 / 41,41 / 65,30 |
| INTENT_30 (greedy crudo) | rt_chrF++ / recall | 54,38 / 61,1% | 54,88 / 62,0% |
| OMIT_30 (greedy crudo) | pass / rt_chrF++ / recall | 15/30 / 64,37 / 75,3% | 14/30 / 60,39 / 68,6% |
| Martha-6P (FP8 en L4) | batch / secuencial (417 tokens ce) | — | 1,69 s / 4,71 s |

Resultados en modo Deep Inference v3 sobre NVIDIA L4 24 GB (FP8 Ada):

| Benchmark | Resultado |
|---|---|
| INTENT_30 | 22/30 pass, rt_chrF++ 62,07, recall 63,5%, 29,19 s |
| OMIT_30 | 15/30 pass, 0 errores gramaticales, 27,65 s (17/30 con glosario) |
| Martha-6P | 15,63 s (644 ms TTFT, 0 errores); 7,51 s en modo Fast |

## Requisitos de hardware

- VRAM en FP8: 14,02 GiB de pesos, segun el autor; cabe en una NVIDIA L4 de 24 GB junto con un TTS checheno (OmniVoice) con mas de 2 GB libres.
- VRAM en BF16: no disponible de forma explicita, pero el repo ocupa 95,8 GB en safetensors, lo que sugiere pesos en BF16 de aproximadamente 24 GB mas ficheros auxiliares.
- GPU recomendadas: NVIDIA L4 24 GB (configuracion de produccion del autor), A100/H100 para BF16 con mayor margen, y GPUs consumer de 24 GB (RTX 3090/4090) si se aplica cuantizacion FP8 o inferior; no se publican pruebas en consumer.
- Opciones de despliegue: vLLM (BF16 y FP8 Ada) es el backend usado por el autor; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 644 ms de TTFT en modo Deep; 1,69 s en batch y 4,71 s en secuencial para Martha-6P (417 tokens chechenos) en L4 FP8; 7,51 s en modo Fast.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WMT24++ 6-dir chrF++ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chechen-Gemma4-12B v13.0 | 12B (no verificado) | No disponible | 40,11 (600 frases) | Apache 2.0 | Hugging Face |
| Chechen-Gemma4-12B v12.0 (Tower-9B) | 9B | No disponible | 39,67 | No disponible | Referencia interna del autor |
| google/gemma-4-12B-it (base) | 12B | No disponible | No disponible para checheno | Apache 2.0 | Hugging Face |

No se dispone de datos publicados de otros traductores chechenos comparables en la informacion proporcionada. La comparativa con v12.0 procede de la propia model card del autor.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; el tamano de 12B proviene del nombre del modelo, no de una medicion confirmada.
- La longitud de contexto no se especifica en la model card; no debe asumirse la de la base sin verificacion.
- El modelo solo cubre checheno, ingles, aleman y ruso; no se declara soporte para otros idiomas.
- Riesgo de alucinacion y omisiones en textos largos: OMIT_30 muestra 14/30 en greedy crudo y 15/30 en Deep, con recall de 68,6% en greedy, lo que indica que puede omitir contenido en pasajes complejos.
- Los benchmarks son autoinformados por el autor; no hay evaluacion independiente publicada.
- El modelo base es `google/gemma-4-12B-it`; aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones de uso de la base original para despliegues comerciales.
- El modo Deep Inference y los verificadores deterministas son componentes propietarios del pipeline del autor, no incluidos necesariamente en el repositorio de pesos.
- La tokenizacion mejorada de checheno se logro reutilizando tokens `<unused>`; prompts o herramientas que asuman el vocabulario original de Gemma 4 pueden comportarse de forma distinta.
- El modelo esta orientado a traduccion; no se garantiza un rendimiento adecuado en generacion libre, codigo o razonamiento general.

## Enlaces

- Hugging Face: https://huggingface.co/r0wdrunner/chechen-gemma4-12b-v13
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Juez GRPO mencionado: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
