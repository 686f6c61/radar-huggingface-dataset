# newpane/nepali-slm-script-vs-tokenizer

## Resumen

`newpane/nepali-slm-script-vs-tokenizer` es un paquete de adaptadores PEFT LoRA e tokenizadores reparados publicado por el usuario newpane como acompanamiento de un estudio controlado sobre como afecta la representacion de la escritura (devanagari nativo frente a romanizacion) y la reparacion del tokenizador al rendimiento de modelos de lenguaje pequenos (SLM) en nepalí. No es un modelo unico, sino una coleccion de checkpoints organizados en subcarpetas que cubren tres familias base: `meta-llama/Llama-3.2-3B` (licencia comunitaria de Llama 3.2), `google/gemma-3-1b-pt` (terminos de uso de Gemma) y `HuggingFaceTB/SmolLM2-1.7B` (Apache 2.0).

Cada adaptador se entrena con preentrenamiento continuado (CPT) de 7,5 millones de palabras en nepalí, seguido de SFT con unos 2.000 ejemplos nativos procedentes de Aya, y se guarda con `r=32, alpha=64, bf16`, incluyendo las capas `embed_tokens` y `lm_head` redimensionadas cuando corresponde. El estudio compara seis condiciones: devanagari nativo con el tokenizador original (C2), reparacion del tokenizador por regex con extension de 8k tokens (C3), romanizacion biyectiva sin perdida SLP1 (C4), romanizacion fonetica ASCII limpia (C5) y romanizacion informal calibrada empiricamente (C6), ademas de dos ablaciones (extension ingenua de 8k y SFT solo sin CPT).

Es relevante ahora porque cuantifica de forma empirica un dilema habitual en el desarrollo de SLM para idiomas con poca representacion (devanagari incluido): invertir en reparar el tokenizador o cambiar la escritura de entrada. Los resultados publicados en la model card muestran que la intervencion C3 reduce la latencia forzada p50 un 41 % y p95 un 53 %, y el KV real un 52 %, con un NeCCo rotado del 44,12–44,74 % frente al 39,40 % de la romanizacion estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptadores PEFT LoRA (r=32, alpha=64) sobre modelos base Llama-3.2-3B, Gemma-3-1B-pt y SmolLM2-1.7B |
| Parametros totales | No disponible de forma agregada; depende del base: 3B (Llama 3.2), 1B (Gemma 3 1B), 1.7B (SmolLM2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores en bf16; la cuantizacion dependeria del modelo base y del runtime) |
| Idiomas soportados | Nepalí (ne) y ingles (en); nepalí nativo en devanagari y en variantes romanizadas entrenadas |
| Licencia | other (condicionada por las licencias de cada modelo base: Llama 3.2 Community License, Gemma Terms of Use, Apache 2.0) |
| Formato de pesos | safetensors (adaptadores PEFT LoRA) + ficheros JSON de tokenizador reparado; repo de 17,6 GB |
| Libreria | peft |
| Tamano del repositorio | 17,6 GB |

## Arquitectura y entrenamiento

La familia se construye sobre transformers decoder-only densos de tres proveedores distintos (Llama 3.2 3B, Gemma 3 1B y SmolLM2 1.7B), sobre los que se aplican adaptadores LoRA de rango 32 y alpha 64 en precision bf16, guardando ademas `embed_tokens` y `lm_head` para permitir el redimensionado al extender el vocabulario. El entrenamiento consiste en CPT de 7,5 millones de palabras en nepalí (entre 419 y 853 pasos segun la condicion, por ejemplo 419 pasos en C3 frente a 736 o 853 en C2) seguido de SFT con aproximadamente 2.000 ejemplos nativos en nepalí procedentes de Aya.

Las innovaciones tecnicas se centran en el tokenizador y la representacion de escritura. La condicion C3 aplica una reparacion por regex limitada al rango de script devanagari con extension de 8.000 tokens nuevos y verificacion de superposicion cero de tokens especiales (`BOS=128000`, `EOS=128001`), lo que da lugar a una reduccion del 41 % en latencia forzada p50 y del 53 % en p95 frente a la condicion base, con una reduccion del 52 % del KV real. La condicion C4 emplea romanizacion biyectiva sin perdida SLP1 con round-trip completo (120/120 decodificaciones limpias), mientras que C5 y C6 usan romanizacion ASCII fonetica y romanizacion informal calibrada empiricamente respectivamente. La ablacion ingenua de 8k tokens sin reparacion (`\p{L}+`) consume 1,76 veces mas tokens de CPT que C3, lo que acompana a la idea de que la extension sin reparar degrada la eficiencia. Tambien se distribuyen cuatro ficheros JSON de tokenizador entrenados con `+8k` tokens, con auditoria de superposicion cero (7/7 verificado).

## Capacidades

- Generacion de texto en nepalí nativo (devanagari) y en variantes romanizadas entrenadas (SLP1 sin perdida, fonetica ASCII e informal).
- Modelado de lenguaje y prediccion de siguiente token evaluado con bits-per-byte (BPB) y NeCCo rotado.
- Comprension y generacion en ingles (ne y en segun etiquetas de idioma del repositorio).
- Ajuste fino tipo instructivo mediante SFT con unos 2.000 ejemplos nativos en nepalí de Aya.
- Soporte de tokenizadores reparados con cero solapamiento de tokens especiales, utilizable en pipelines que exigen mantener IDs `BOS=128000`/`EOS=128001`.
- Uso como material de evaluacion comparativa (blind human eval y metricas automatizadas del repositorio acompanante).
- Tool calling, function calling, razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Vision, audio o modo pensamiento: no disponible; el estudio cubre solo texto.

## Casos de uso

- Investigacion comparativa de tokenizadores para idiomas de bajos recursos: los adaptadores C2–C6 permiten evaluar el impacto de cambiar de escritura o reparar el vocabulario en modelos de 1–3B con presupuestos de CPT controlados (7,5M palabras), lo que es adecuado para estudiantes e investigadores que necesitan experimentos reproducibles.
- Integracion en pipelines NLP para nepalí en devanagari: el adaptador `llama-3.2-3b/c2_dev_orig` ofrece el mejor NeCCo rotado (44,74 %) y BPB (0,4628) del estudio, por lo que es la opcion indicada cuando el texto de entrada ya esta en devanagari y no se quiere tocar el vocabulario.
- Reduccion de coste de inferencia mediante tokenizador reparado: `c3_repaired_8k_FIXED_v2` reduce la latencia forzada p50 un 41 % y p95 un 53 %, y el KV real un 52 %, util en despliegues con presupuesto de memoria restringido y trafico en nepalí.
- Traduccion, transliteracion y normalizacion entre devanagari y ASCII: el adaptador C4 con romanizacion SLP1 sin perdida mantiene round-trip completo (120/120 decodificaciones limpias), adecuado para conversion bidireccional fiable de corpus.
- Analisis de robustez ante ortografia informal: C6 cubre Romanizacion `rom-std` y `rom-nat` con BPB de 0,653 y 0,659, adecuado para entornos de chat o redes sociales donde los usuarios escriben nepalí con ortografia informal.
- Benchmarking de SLM: el repositorio acompanante ofrece una aplicacion live de evaluación ciega (`nepali-slm-blind-eval.vercel.app`) para comparar salidas sin sesgo del evaluador, util en revision de calidad de modelos.
- Base para adaptadores especificos por dominio: los adaptadores LoRA de 7,5M palabras son reentrenables con CPT adicional sobre corpus sectoriales (sanidad, legal, educacion) manteniendo la compatibilidad con el modelo base en Hugging Face.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del repositorio:

| Condicion | Modelo base | NeCCo rotado | BPB | Latencia / KV |
|---|---|---|---|---|
| C2 `c2_dev_orig` | Llama-3.2-3B | 44,74 % | 0,4628 | No disponible |
| C3 `c3_repaired_8k_FIXED_v2` | Llama-3.2-3B | No disponible | No disponible | −41 % p50 / −53 % p95, −52 % KV |
| C5 `c5_rom_std` | Llama-3.2-3B | 39,40 % | No disponible | No disponible |
| C6 `c6_rom_nat` | Llama-3.2-3B | No disponible | 0,653 / 0,659 | No disponible |
| Ablacion A `ablation_naive_8k_FIXED_v2` | Llama-3.2-3B | 44,12 % | No disponible | 1,76x mas tokens CPT que C3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas NeCCo y BPB se refieren a evaluacion en nepalí y no son directamente comparables con benchmarks en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del base. Llama 3.2 3B en bf16 requiere aproximadamente 6–8 GB de VRAM considerando pesos, activaciones y KV; en cuantizacion 4 bits (no suministrada) bajaría a 2–3 GB. Gemma 3 1B y SmolLM2 1.7B en bf16 caben en 3–4 GB.
- GPU recomendadas: A100 40/80GB, H100, L40S para produccion; RTX 4090, RTX A6000 y similares para experimentos. Los adaptadores son ligeros, pero se cargan sobre el modelo base completo.
- GPU consumer: si, en RTX 4090, RTX 4080, RTX 3090 y similares, siempre que el base quepa en VRAM. Con `device_map="auto"` es posible repartir entre GPU y CPU, a costa de latencia.
- Opciones de despliegue: `transformers` + `peft` (como en la model card; es el flujo documentado oficialmente). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible y dependen de que el runtime admita adaptadores PEFT con embeddings redimensionados.
- Latencia y throughput: no disponible en terminos absolutos; solo se publican variaciones relativas (−41 % p50, −53 % p95 y −52 % KV en C3 frente a la base). El modelo base exige compliance con su licencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Complemento |
|---|---|---|---|---|---|
| `newpane/nepali-slm-script-vs-tokenizer` (C2) | Base 3B (Llama 3.2) | No disponible | ne, en | other + Llama 3.2 Community License | Adaptadores LoRA + 4 tokenizadores `+8k` + evaluacion blind |
| `newpane/nepali-slm-script-vs-tokenizer` (Gemma 3 1B) | Base 1B | No disponible | ne, en | other + Gemma Terms | Variantes romanizadas C4/C5/C6 |
| `newpane/nepali-slm-script-vs-tokenizer` (SmolLM2 1.7B) | Base 1.7B | No disponible | ne, en | other + Apache 2.0 | Variantes C2 y C4 |
| Modelos nepalí alternativos (p. ej. adaptaciones de Gemma/Llama a ne) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se han podido comparar con modelos especificos del mismo idioma porque la informacion disponible no incluye alternativas de referencia con metricas publicadas. La ventaja de este paquete es la comparabilidad interna (C2 a C6 con el mismo presupuesto de CPT).

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar el modelo base correspondiente (Llama-3.2-3B, Gemma-3-1B-pt o SmolLM2-1.7B) y cargar el adaptador PEFT, con lo que el peso total supera el del repositorio (17,6 GB).
- La licencia `other` obliga a cumplir simultaneamente la licencia de cada base; para uso comercial con Llama 3.2 y Gemma 3 hay que revisar sus condiciones (incluyendo la política de uso aceptable y obligaciones de atribucion).
- La model card excluye intencionadamente el checkpoint `c3` original pre-correccion por contener un error; utilice solo `c3_repaired_8k_FIXED_v2` o `ablation_naive_8k_FIXED_v2`.
- La longitud de contexto no esta documentada; no se garantiza soporte para conversaciones multi-turno largas.
- El alcance linguistico es nepalí y ingles; no se documenta soporte para otros idiomas del sur de Asia ni para escrituras relacionadas.
- El entrenamiento SFT usa solo unos 2.000 ejemplos, por lo que el ajuste a instrucciones puede ser fragil en dominios no vistos.
- Los adaptadores con vocabulario extendido requieren la logica de `resize_token_embeddings(len(tok), pad_to_multiple_of=64, mean_resizing=False)` y la verificacion de `BOS=128000`/`EOS=128001`; omitirlo produce fallos silenciosos.
- Riesgo de alucinacion en generacion no documentado en la informacion disponible; al ser modelos pequenos (1–3B) y con SFT reducido, es esperable generar contenido incorrecto en temas tecnicos o factuales.
- No hay benchmarks en ingles publicados; no se conoce el impacto del CPT+LoRA en las capacidades originales de los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/newpane/nepali-slm-script-vs-tokenizer
- Repositorio GitHub acompanante: https://github.com/sagarnewpane/nepali-slm-script-vs-tokenizer
- Aplicacion de evaluacion ciega: https://nepali-slm-blind-eval.vercel.app
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Modelo base Gemma 3 1B-pt: https://huggingface.co/google/gemma-3-1b-pt
- Modelo base SmolLM2 1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
