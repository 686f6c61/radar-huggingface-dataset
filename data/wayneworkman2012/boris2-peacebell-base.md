# wayneworkman2012/boris2-peacebell-base

## Resumen

Boris 2 Peacebell Base es un modelo de lenguaje causal decoder-only de pequeno tamano (aproximadamente 153 millones de parametros) entrenado desde cero por el autor independiente wayneworkman2012. Se distribuye bajo la licencia propietaria wcpult-1.0 con acceso restringido (gated) en Hugging Face, y esta orientado exclusivamente al idioma ingles.

El modelo emplea una arquitectura transformer decoder-only con embeddings posicionales rotatorios (RoPE) y tokenizacion byte-level BPE. Su entrenamiento combina corpus abiertos de gran escala como ClimbMix, DCLM, FineMath, Cosmopedia y SmolLM, junto con datasets matematicos especializados (MetaMathQA, Calc-ape210k, Calc-mawps, Orca-Math, UltraData-Math), lo que sugiere un enfasis en razonamiento numerico y generacion de texto en ingles.

Es relevante como ejemplo de modelo pequeno entrenado integramente desde cero con datos abiertos, util para experimentacion en entornos con recursos limitados y para estudiar el impacto de mezclas de datos matematicos en modelos de escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal LM con RoPE |
| Parametros totales | 153.130.582 (~153 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | wcpult-1.0 (licencia propietaria "other") |
| Formato de pesos | safetensors |
| Tokenizador | Byte-level BPE |
| Libreria | transformers (requiere custom_code) |
| Tamano del repositorio | 0,6 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica con atencion causal y embeddings posicionales rotatorios (RoPE), disenada para generacion de texto autoregresiva. Con 153 millones de parametros se situa en la categoria de "small language model", comparable en escala a modelos como GPT-2 small o SmolLM-135M. El tokenizador es byte-level BPE, lo que garantiza cobertura completa de bytes sin tokens UNK.

El entrenamiento se realizo desde cero ("trained-from-scratch") sobre una mezcla de datasets abiertos: corpus generales como karpathy/climbmix-400b-shuffle, nvidia/Nemotron-ClimbMix, mlfoundations/dclm-baseline-1.0, HuggingFaceTB/smollm-corpus y HuggingFaceTB/cosmopedia, junto con datasets matematicos como HuggingFaceTB/finemath, openbmb/UltraData-Math, meta-math/MetaMathQA, MU-NLPC/Calc-ape210k, MU-NLPC/Calc-mawps, microsoft/orca-math-word-problems-200k y opencerebral/LibreMath-v1. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta de la mezcla, ni si se aplicaron fases de ajuste fino supervisado, RLHF o DPO. El modelo se publica como "base-model", es decir, sin ajuste instruccional.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste a instrucciones).
- Razonamiento matematico basico y resolucion de problemas aritmeticos, favorecido por la inclusion de datasets como Calc-ape210k, Calc-mawps y MetaMathQA en el entrenamiento.
- Continuacion de texto y modelado de lenguaje general.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades multimodales (vision, audio).
- El modelo es de tipo base: no se garantiza seguimiento fiable de instrucciones sin ajuste adicional.

## Casos de uso

- Experimentacion academica en modelos pequenos: sirve como punto de partida para estudiar el efecto de mezclas de datos matematicos en modelos de ~150 M de parametros, entrenando variantes con y sin datasets como FineMath o MetaMathQA y comparando resultados.
- Fine-tuning para tareas especificas en ingles: al ser un modelo base pequeno, es adecuado para ajuste fino supervisado en dominios concretos (clasificacion, resumen, generacion de respuestas) con presupuestos de computo reducidos.
- Prototipado rapido en local: con 153 M de parametros cabe en GPU de consumo (incluso en CPU con cuantizacion), lo que permite iterar en pipelines de generacion de texto sin infraestructura en la nube.
- Educacion y docencia: util para demostrar el ciclo completo de entrenamiento desde cero, tokenizacion byte-level BPE y despliegue con transformers.
- Investigacion sobre razonamiento aritmetico: el enfasis en datasets de problemas de palabras (Calc-mawps, ape210k, Orca-Math) lo hace interesante para evaluar hasta que punto un modelo de 153 M puede resolver problemas matematicos elementales.
- Base para destilacion: puede actuar como estudiante en procesos de destilacion desde modelos mayores, aprovechando su bajo coste de inferencia y su licencia especifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (153 M x 4 bytes), ~0,3 GB en fp16/bf16 y ~0,15-0,2 GB en cuantizacion de 4-8 bits. El repositorio ocupa 0,6 GB en safetensors.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, e incluso en GPUs integradas o CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (requiere custom_code y confiar en codigo remoto), potencialmente llama.cpp/Ollama si se convierte a GGUF (no se distribuye GGUF oficialmente), y servidores compatibles con transformers como TGI o vLLM (no verificados para este modelo).
- Latencia y throughput estimados: no disponibles; por el tamano, se espera inferencia en milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boris 2 Peacebell Base | ~153 M | No disponible | Ingles | wcpult-1.0 (gated) | Hugging Face (acceso restringido) |
| SmolLM-135M | 135 M | 2.048 tokens (segun model card publica) | Ingles | Apache 2.0 | Hugging Face (abierto) |
| GPT-2 small | 124 M | 1.024 tokens | Ingles | MIT (pesos originales) | Hugging Face (abierto) |
| Qwen2.5-0.5B | ~494 M | 32.768 tokens | Multilingue | Apache 2.0 | Hugging Face (abierto) |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa. Boris 2 Peacebell Base destaca por su entrenamiento desde cero con mezcla matematica, pero queda por detras en apertura de licencia y acceso respecto a alternativas como SmolLM o GPT-2.

## Limitaciones y advertencias

- Modelo base sin ajuste instruccional: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes o repetitivas.
- Riesgo de alucinacion alto por su escala reducida (153 M) y por no haber pasado por fases de alineacion documentadas (RLHF/DPO no confirmados).
- Solo soporta ingles; el rendimiento en otros idiomas sera deficiente.
- Longitud de contexto no documentada; no debe asumirse una ventana larga.
- Licencia propietaria wcpult-1.0 con acceso restringido (gated): es necesario aceptar condiciones en Hugging Face y revisar los terminos antes de cualquier uso comercial. No es una licencia open source estandar.
- Requiere custom_code en transformers: implica ejecutar codigo remoto del autor, lo que supone un riesgo de seguridad en entornos de produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- Repositorio con pocas descargas (685) y likes (5): ecosistema y soporte comunitario muy limitados.
- Fechas de creacion/actualizacion en 2026 segun metadatos del Hub; verificar la vigencia y procedencia del modelo antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/wayneworkman2012/boris2-peacebell-base
- Datasets referenciados en los tags (todos en Hugging Face):
  - karpathy/climbmix-400b-shuffle
  - nvidia/Nemotron-ClimbMix
  - HuggingFaceTB/finemath
  - openbmb/UltraData-Math
  - HuggingFaceTB/smollm-corpus
  - HuggingFaceTB/cosmopedia
  - mlfoundations/dclm-baseline-1.0
  - meta-math/MetaMathQA
  - MU-NLPC/Calc-ape210k
  - MU-NLPC/Calc-mawps
  - microsoft/orca-math-word-problems-200k
  - opencerebral/LibreMath-v1
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
