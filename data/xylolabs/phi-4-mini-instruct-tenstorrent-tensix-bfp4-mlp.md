# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP es una version cuantizada de microsoft/Phi-4-mini-instruct preparada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (arquitectura NPU con soporte tt-metal y ttnn). El modelo conserva la arquitectura transformer densa del Phi-4-mini original (4.450.618.368 parametros) pero sustituye los pesos de las capas MLP por formato block-floating-point bfloat4_b, mantiene la atencion en bfloat8_b y deja el resto de tensores en bf16.

La relevancia de esta publicacion es practica: demuestra un flujo de cuantizacion de 4 bits por bloques (block floating point) especifico para el backend Tensix, con un empaquetado de 3,444 GB (frente a los 8,9 GB del repositorio completo) y una divergencia medida frente a BF16 de KL media de 0,0503 sobre 16.312 posiciones en una referencia bilingue ingles/coreano. No es un modelo nuevo: es un artefacto de despliegue orientado a hardware Tenstorrent.

El modelo base es un transformer de 3.800 millones de parametros con ventana de contexto de 128.000 tokens, entrenado por Microsoft para instrucciones, razonamiento y codigo. Esta version mantiene la licencia MIT y el tokenizador original, y anade un adaptador (`phi3_longrope_generation`) que reconstruye el prefijo de cache cuando la generacion supera los 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Phi-4-mini), pesos cuantizados para Tensix |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; adaptador de reconstruccion de prefijo a partir de 4.096 tokens |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion en bfloat8_b; resto en bf16 (block floating point) |
| Idiomas soportados | en (segun model card; el modelo base soporta mas idiomas) |
| Licencia | MIT (pesos); adaptador y herramientas Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con `quant4.json` e indice de shards |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Phi-4-mini-instruct: transformer decoder-only denso con atencion por grupos (GQA), RoPE y capas MLP con proyecciones gate/up/down. No hay mezcla de expertos ni mecanismos SSM. La innovacion de esta publicacion no esta en el entrenamiento sino en la cuantizacion: Xylolabs aplica un esquema de block floating point donde cada bloque de la matriz MLP se representa con mantisa de 4 bits y exponente compartido (bfloat4_b), mientras que las proyecciones de atencion se mantienen en bfloat8_b y las capas de normalizacion, embeddings y cabeza de salida permanecen en bf16.

El proceso de cuantizacion (herramienta `tensix-bfp-gptq` v0.1.0, Apache 2.0) genera los tensores ya empaquetados para el layout TILE de ttnn, de modo que `ttnn.as_tensor` con `ttnn.bfloat4_b` reproduce exactamente los valores almacenados. El autor no documenta el dataset de calibracion ni el numero de tokens usado para el ajuste post-entrenamiento; solo reporta la divergencia KL frente a BF16. No hay informacion sobre RLHF o DPO adicional en esta version: se conserva el alineamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento aritmetico y de sentido comun heredado de Phi-4-mini.
- Generacion y explicacion de codigo en varios lenguajes.
- Seguimiento de instrucciones con formato estructurado.
- Soporte de tool calling y function calling heredado del modelo base (no validado especificamente en esta cuantizacion).
- Generacion con cache de prefijo largo gracias al adaptador de reconstruccion a partir de 4.096 tokens.
- Capacidades multilingues limitadas: la model card declara solo `en`, aunque el modelo base cubre mas idiomas.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Permite ejecutar un modelo de 4.450 millones de parametros en NPUs Tensix con pesos de 3,444 GB, reduciendo la huella de memoria frente a bf16.
- Prototipado en entornos con aceleradores TT: util para equipos que ya trabajan con tt-metal y quieren un modelo de instrucciones listo para `ttnn.as_tensor`.
- Asistentes de codigo en local: el modelo base rinde bien en generacion de codigo; la version cuantizada sirve para autocompletado en IDE sobre una NPU dedicada.
- Chat de atencion al cliente con contexto largo: la ventana de 128.000 tokens y el adaptador de prefijo permiten mantener historiales extensos, aunque la calidad decae con la cuantizacion.
- Extraccion de informacion estructurada: clasificacion y resumen de documentos con salida JSON, aprovechando el seguimiento de instrucciones.
- Evaluacion comparativa de cuantizacion: referencia para medir el impacto de bfloat4_b en MLP frente a bf16 usando la metrica KL publicada.
- Investigacion en compiladores y kernels: `pack_tensix.py` y `verify_grid.py` sirven como banco de pruebas para validar el empaquetado de matrices en Tensix.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16, no resultados de tareas estandar.

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4) | 3,444 GB |
| KL media vs BF16 | 0,0502733368136 |
| Posiciones evaluadas | 16.312 |
| Referencia | 16 secuencias, ingles/coreano |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- VRAM/DRAM estimada: 3,444 GB para los pesos empaquetados en bfp4; en ejecucion con Transformers en GPU se carga en bfloat16 y requiere aproximadamente 9 GB, mas cache KV.
- Hardware objetivo: NPUs Tenstorrent Tensix con tt-metal y ttnn.
- GPU consumer: cabe en RTX 4090 (24 GB) y en GPUs de 12 GB si se ejecuta en bf16 con offload; no es el objetivo del artefacto.
- Despliegue: Transformers 5.23.0 (obligatorio segun la model card), ttnn para Tensix, y `pack_tensix.py`/`verify_grid.py` para empaquetado y verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Phi-4-mini-instruct (base) | 3.800 M | 128.000 | MIT | Referencia bf16, sin cuantizar |
| Esta version (BFP4 Tensix) | 4.450 M (segun safetensors) | 128.000 | MIT | Cuantizada para Tensix, 3,444 GB |
| Phi-3.5-mini-instruct | 3.800 M | 128.000 | MIT | Generacion anterior, sin soporte Tensix documentado |
| Qwen2.5-3B-Instruct | 3.100 M | 32.768 | Apache 2.0 | Alternativa densa de tamano similar, sin cuantizacion Tensix |

La comparativa de rendimiento en tareas no esta disponible para esta version.

## Limitaciones y advertencias

- La cuantizacion bfloat4_b en MLP introduce degradacion medible (KL 0,0503); no es equivalente al modelo base en calidad.
- La model card declara solo ingles; el rendimiento en otros idiomas no esta validado.
- El adaptador `install_prefix_rebuild` es necesario para generacion con cache por encima de 4.096 tokens; sin el, el comportamiento a contexto largo es incorrecto.
- Requiere Transformers 5.23.0; otras versiones pueden fallar al cargar el formato.
- Riesgo de alucinacion heredado del modelo base, agravado por la cuantizacion.
- Sesgos del modelo base no documentados en esta ficha.
- El repositorio incluye 8,9 GB (varios formatos); hay que descargar solo `bfp4/*` para el uso previsto.
- La licencia MIT permite uso comercial, pero el adaptador y las herramientas son Apache 2.0 y deben citarse segun `NOTICE`.
- No hay garantia de soporte de tool calling tras la cuantizacion; conviene validarlo en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
