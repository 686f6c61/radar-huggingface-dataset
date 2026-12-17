# Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del checkpoint base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Plus-Ten. Se trata de un modelo de arquitectura MoE (mixture of experts) con 40 capas y 384 expertos enrutados por capa, donde cada experto recibe una anchura de bits propia (entre 2,5 y 4 bits) elegida mediante un solver que optimiza el error de reconstruccion frente al coste en bytes de decodificacion. El resultado es un pack de 203,2 GB con una media de 2,778 bits por peso en los expertos enrutados.

La relevancia de esta ficha radica en que demuestra una tecnica de cuantizacion mixta de precision variable por experto, evaluada con una herramienta reproducible (KL frente al checkpoint original) y comparada de igual a igual con otro pack EXL3 del mismo checkpoint (Mia-AiLab v3, 2,9 bpw, 213 GB). El pack obtiene KL 0,0143 en respuestas finales frente a 0,0181 del alternativo, con un 21 % menos de divergencia y 10 GB menos de peso.

El modelo base soporta generacion de texto conversacional en ingles, coreano y chino, e incluye componentes adicionales como torre de vision, drafter DSpark (mtp.0-2) y tablas Engram que no estan incluidas en el pack y deben leerse de los shards originales 47 y 48.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), 40 capas, 384 expertos enrutados por capa, 6 activos por token, shared expert |
| Parametros totales | no disponible (el recuento del repo no es verificable; no se infiere tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixed-precision: expertos enrutados 2,5-4 bits (media 2,778 bits); atencion 4 bits (5 en capas 19 y 34); shared expert 4 bits (5 en capa 39); indexer wq_b 6 bits; output head 6 bits; drafter 4 bits |
| Idiomas soportados | en, ko, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, requiere exllamav3 `LinearEXL3`) |
| Tamano del repo | 203,2 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 1589ebaa) |
| Componentes no incluidos | Engram (capas 1 y 14: tablas y wkv), leidos de los shards originales 47 y 48 |

## Arquitectura y entrenamiento

El checkpoint base es un transformer MoE con 40 capas y 384 expertos enrutados por capa, de los cuales 6 se activan por token. La cuantizacion EXL3 asigna a cada experto enrutado una anchura de bits individual en pasos de medio bit: los expertos up (w1 + w3) se distribuyen en 13.269 a 2,5 bits, 1.343 a 3 bits, 517 a 3,5 bits y 231 a 4 bits (media 2,600); los expertos down (w2) en 12.371 a 3 bits, 1.827 a 3,5 bits y 1.162 a 4 bits (media 3,135). La eleccion de anchuras se hace con un solver que fija el presupuesto de bytes de decodificacion y asigna bits segun la contribucion de cada experto a la potencia de salida enrutada en posiciones de decodificacion (P_e), gastando el remanente de forma voraz.

Los pesos de atencion (wq_a, wq_b, wkv, wo_a, wo_b) se cuantizan a 4 bits, con 5 bits en las capas 19 y 34; el shared expert a 4 bits (5 en la capa 39); el indexer wq_b a 6 bits; y la output head a 6 bits. El drafter DSpark (mtp.0-2: main_proj, attention, shared y 128 expertos enrutados) se cuantiza a 4 bits. Se mantienen sin cuantizar el router (gate weight y bias), el compressor, el indexer wk / weights_proj / k_norm, mHC, las normas, los attention sinks, el embedding, la torre de vision y las cabezas markov / confidence del drafter. No se han publicado datos de entrenamiento del checkpoint base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, coreano y chino.
- Razonamiento con modo thinking: el pack evalua por separado tokens de respuestas finales y tokens de thinking, lo que confirma soporte de cadenas de razonamiento.
- Capacidad multimodal: el checkpoint base incluye torre de vision, aunque no se detallan tareas concretas en la informacion disponible.
- Decodificacion especulativa mediante el drafter DSpark (mtp.0-2) incluido en el pack a 4 bits.
- Componentes Engram (capas 1 y 14) presentes en el checkpoint base, pero no incluidos en el pack; deben cargarse desde los shards originales 47 y 48.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de gran tamano en hardware con memoria limitada: el pack de 203,2 GB permite cargar el modelo cuantizado a 2,778 bits por peso en GPUs con 256 GB de VRAM o en configuraciones multi-GPU, reduciendo 10 GB respecto al pack alternativo de 2,9 bpw.
- Evaluacion de calidad de cuantizacion: el pack incluye `quantization_report.json` y `config.json` con las anchuras por capa y por experto, lo que permite reproducir el analisis KL con `tools/kl/evalkl_dsv41.py` y comparar tecnicas de cuantizacion.
- Servicio conversacional multilingue en en/ko/zh: el modelo base esta etiquetado para esos tres idiomas y el pack conserva la output head a 6 bits, lo que mantiene la fidelidad del vocabulario completo (129.280 ids).
- Despliegue con decodificacion especulativa: el drafter DSpark incluido a 4 bits permite acelerar la generacion en entornos exllamav3 sin cargar un modelo auxiliar externo.
- Investigacion sobre cuantizacion mixta por experto: la metodologia de asignacion de bits segun P_e y coste de bytes de decodificacion es replicable y sirve de referencia para otros MoE.
- Integracion en pipelines de evaluacion de modelos: el formato EXL3 con `LinearEXL3` (fp16 pesos y activaciones, sumas fp32, sin prefill INT8) permite medir KL y top-1 frente al checkpoint original con un flujo reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas de fidelidad de cuantizacion frente al checkpoint original (FP8/FP4, revision 1589ebaa), medidas con `tools/kl/evalkl_dsv41.py` sobre 66 prompts y 333.615 tokens:

| Tokens evaluados | Cantidad | KL | Mismo top token |
|---|---:|---:|---:|
| Respuestas finales | 50.662 | 0,0143 | 97,31 % |
| Thinking | 263.911 | 0,0233 | 93,81 % |
| Todos los tokens del asistente | 314.807 | 0,0218 | 94,37 % |
| Todas las posiciones (incluido prompt) | 333.549 | 0,0336 | 93,75 % |

Comparativa con el mismo instrumento frente al pack Mia-AiLab v3 2,9 bpw:

| Tokens evaluados | KL este pack | KL Mia 2.9 | Diferencia | Mismo top token (este / Mia) |
|---|---:|---:|---:|---:|
| Respuestas finales | 0,0143 | 0,0181 | -21 % | 97,31 % / 97,06 % |
| Thinking | 0,0233 | 0,0292 | -20 % | 93,81 % / 93,11 % |
| Todos los tokens del asistente | 0,0218 | 0,0274 | -20 % | 94,37 % / 93,75 % |
| Todas las posiciones | 0,0336 | 0,0410 | -18 % | 93,75 % / 93,07 % |

Colas de KL por token (mediana / p99 / peor 1 %, este pack frente a Mia): respuestas finales 9,29e-07 / 0,235 / 0,415 frente a 1,14e-06 / 0,305 / 0,544; thinking 6,68e-03 / 0,220 / no disponible frente a 8,38e-03 / 0,280 / no disponible. Perplejidad sobre los mismos tokens: original 1,223, este pack 1,233, Mia 1,236.

## Requisitos de hardware

- VRAM estimada para inferencia: 203,2 GB de pesos en el pack, mas overhead de activaciones y KV cache no cuantificada; no se dispone de cifra exacta de VRAM total.
- GPU recomendadas: el autor midio con una GB10 (Grace Blackwell) ejecutando el original y el pack capa por capa; para carga completa se requiere hardware con al menos 256 GB de memoria (multi-GPU o nodos con H100/B200 de 80/192 GB en configuracion tensor-parallel).
- Cabe en consumer GPU: no, el pack de 203,2 GB excede la VRAM de cualquier GPU de consumo (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: exllamav3 (`LinearEXL3`, fp16 pesos y activaciones, sumas fp32, sin prefill INT8); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo reporta que un token decodificado lee 3,05 GB de pesos de expertos enrutados (frente a 2,96 GB si todos los expertos se leyeran por igual a la media almacenada), con anchuras ponderadas por decodificacion entre 2,67 y 3,29 bits por capa.

## Comparativa con modelos similares

| Modelo | Bits expertos enrutados | Tamano del pack | KL respuestas finales (mismo instrumento) | Mismo top token | Licencia |
|---|---:|---:|---:|---:|---|
| Este pack (Plus-Ten EXL3 2.8bpw) | 2,778 | 203,2 GB | 0,0143 | 97,31 % | MIT |
| Mia-AiLab EXL3 v3 2.9bpw | 2,90 | 213 GB | 0,0181 | 97,06 % | no disponible |
| Checkpoint original (FP8/FP4) | referencia | no disponible | 0 (referencia) | 100 % | no disponible |

No se dispone de comparativas con modelos de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- El pack no incluye las tablas Engram (capas 1 y 14) ni su wkv; es obligatorio leerlas de los shards originales 47 y 48 para que el modelo funcione correctamente.
- La cuantizacion introduce divergencia frente al checkpoint original: KL 0,0143 en respuestas finales y 0,0233 en thinking, con un 2,69 % de tokens cuya prediccion top-1 difiere en respuestas finales.
- Las cifras de KL del pack Mia-AiLab publicadas en su propia model card (0,0101 / 97,13 %) no son comparables con las de este pack porque usan distinto instrumento, datos y posiciones; solo son validas las comparaciones con el mismo instrumento.
- El recuento de parametros del repo no es verificable y no debe usarse para inferir tamano de pesos ni VRAM.
- Idiomas soportados limitados a en, ko y zh; no se menciona soporte de castellano.
- La licencia MIT se aplica al pack, pero no se detalla la licencia del checkpoint base deepseek-ai/DeepSeek-V4.1-Flash-1214 en la informacion disponible; conviene verificarla antes de uso comercial.
- El despliegue requiere exllamav3 y hardware de al menos 256 GB de memoria; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- No se han publicado benchmarks estandar de capacidades (razonamiento, codigo, matematicas), por lo que el rendimiento funcional del modelo base no esta verificado en esta ficha.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack alternativo Mia-AiLab EXL3 v3 2.9bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Herramienta de evaluacion KL: `tools/kl/evalkl_dsv41.py` (incluida en el repositorio del pack)
- Informe de cuantizacion: `quantization_report.json` (incluido en el repositorio del pack)
