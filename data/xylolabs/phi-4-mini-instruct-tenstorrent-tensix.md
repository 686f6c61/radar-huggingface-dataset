# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix es una cuantizacion del modelo microsoft/Phi-4-mini-instruct realizada por Xylolabs, optimizada especificamente para su ejecucion en aceleradores NPU de Tenstorrent basados en la arquitectura Tensix. El modelo conserva la arquitectura y capacidades del Phi-4-mini original de Microsoft (un transformer decoder-only de aproximadamente 3.800 millones de parametros con ventana de contexto de 128.000 tokens), pero redistribuye los pesos en formatos de coma flotante por bloques (block floating point) que el hardware Tensix puede procesar de forma nativa: bfloat4_b para las capas MLP y bfloat8_b para las capas de atencion.

La relevancia de esta ficha no reside en un nuevo modelo de lenguaje, sino en el proceso de cuantizacion y empaquetado para un backend de hardware concreto. La model card reporta una divergencia KL media de 0,050 respecto al modelo BF16 original, inferior a la de una cuantizacion Q4_K_M comparable (0,067), lo que sugiere que el esquema BFP4/BFP8 preserva mejor la distribucion de salida que una cuantizacion de 4 bits convencional.

El repositorio ocupa 8,9 GB e incluye los pesos empaquetados en la carpeta `bfp4/` (3,444 GB), utilidades de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) y un adaptador (`phi3_longrope_generation`) que reconstruye el prefijo de cache cuando la generacion supera los 4.096 tokens. La licencia es MIT tanto para los pesos como para el codigo auxiliar (Apache 2.0 para el adaptador y las herramientas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Phi-4-mini-instruct) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base Phi-4-mini-instruct ronda los 3.800 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el adaptador reconstruye el prefijo al superar 4.096 tokens |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion en bfloat8_b; resto en bf16 (esquema BFP propietario de Tensix) |
| Idiomas soportados | en (segun metadatos del repo; la referencia KL incluye texto en ingles y coreano) |
| Licencia | MIT (pesos); Apache 2.0 (adaptador y herramientas) |
| Formato de pesos | safetensors (empaquetados en `bfp4/`), con index `model.safetensors.index.json` y metadatos `quant4.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-4-mini-instruct de Microsoft, un transformer decoder-only denso entrenado por Microsoft con datos sinteticos y filtrados de alta calidad, seguido de un proceso de alineacion (SFT y preferencias) para instrucciones. Esta version no reentrena el modelo: aplica un proceso de cuantizacion post-entrenamiento (GPTQ con esquema de coma flotante por bloques, segun el repositorio `tensix-bfp-gptq` v0.1.0) que convierte las matrices lineales a formatos bfloat4_b y bfloat8_b compatibles con las unidades matriciales Tensix.

La innovacion tecnica principal es el uso de block floating point (BFP), un formato en el que un bloque de valores comparte un exponente comun y cada elemento conserva una mantisa reducida. Esto permite que el hardware Tensix opere directamente sobre los pesos cuantizados sin descomprimir a bf16, reduciendo el ancho de banda de memoria y el coste energetico. El repositorio incluye utilidades para empaquetar una matriz en `ttnn.bfloat4_b`/`ttnn.bfloat8_b` y verificar el round-trip contra la representacion en torch, ademas de un adaptador `install_prefix_rebuild` que gestiona la reconstruccion del KV cache en generaciones largas.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas del modelo base Phi-4-mini-instruct.
- Razonamiento de varios pasos y resolucion de problemas matematicos basicos (capacidades del base, no verificadas de forma independiente en esta cuantizacion).
- Generacion de codigo y comprension de lenguajes de programacion (capacidad del base).
- Soporte de plantilla de chat (`apply_chat_template`) con roles user/assistant.
- Generacion con cache de clave-valor de largo alcance gracias al adaptador de reconstruccion de prefijo a partir de 4.096 tokens.
- Ejecucion en NPU Tenstorrent Tensix mediante `ttnn`, con verificacion de empaquetado incluida.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible para esta cuantizacion.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar un LLM de ~3.800 millones de parametros en aceleradores Tensix (por ejemplo, tarjetas Grayskull o Wormhole) aprovechando los formatos BFP4/BFP8 para reducir el footprint de memoria a 3,444 GB empaquetados, lo que permite servir el modelo en un unico dispositivo con DRAM limitada.
- Inferencia de borde en entornos con restricciones energeticas: al operar sobre formatos de coma flotante por bloques, el modelo evita la descompresion a bf16 en cada multiplicacion matricial, lo que reduce el consumo energetico por token en comparacion con una carga BF16 completa.
- Asistentes conversacionales de contexto largo: con la ventana de 128.000 tokens del base y el adaptador de reconstruccion de prefijo, es adecuado para resumir documentos extensos o mantener conversaciones multi-turno con historial amplio, siempre que se instale `install_prefix_rebuild` antes de generar.
- Generacion de codigo en pipelines internos: el modelo base soporta generacion de codigo; esta cuantizacion puede integrarse en flujos de autocompletado o revision de parches en entornos donde el hardware disponible sea Tensix y no GPU.
- Prototipado de cuantizacion para investigacion: el repositorio incluye scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) que sirven como referencia para estudiar el impacto de BFP4/BFP8 en la calidad de salida, con la metrica KL reportada frente a BF16 y Q4_K_M.
- Evaluacion comparativa de backends de hardware: util para equipos que comparan el rendimiento de un mismo modelo en GPU (vLLM, llama.cpp) frente a NPU Tensix, usando la divergencia KL como medida objetiva de degradacion.

## Benchmarks y rendimiento

La model card solo publica una metrica de fidelidad de cuantizacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KL media vs BF16 (16.312 posiciones, referencia EN/KO) | 0,0502733368136 |
| KL media de Q4_K_M comparable | 0,067000 |
| Tamano empaquetado `bfp4/` | 3,444 GB |
| Tamano del repo | 8,9 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: los pesos empaquetados ocupan 3,444 GB; se necesita memoria adicional para el KV cache (que crece con la longitud de contexto) y para activaciones.
- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix (soporte `ttnn` y `tt-metal`), no GPU convencional.
- GPU consumer: no aplica como destino principal; el modelo esta empaquetado en formatos BFP propietarios de Tensix. Para ejecucion en GPU habria que usar el modelo base o una cuantizacion GGUF/AWQ equivalente.
- Despliegue: `ttnn` (Tenstorrent) para inferencia nativa; Transformers 5.23.0 para carga en bf16 con el adaptador `phi3_longrope_generation`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix (este) | ~3,8 B (base) | 128.000 | BFP4/BFP8 para Tensix | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct | ~3,8 B | 128.000 | BF16, safetensors | MIT | Hugging Face |
| Cuantizacion Q4_K_M de Phi-4-mini | ~3,8 B | 128.000 | GGUF 4 bits | MIT (heredada) | Hugging Face / llama.cpp |
| Otros modelos ~3-4 B (p. ej. Llama-3.2-3B-Instruct) | ~3,2 B | 128.000 | BF16, GGUF, etc. | Llama 3.2 Community | Hugging Face |

La comparativa de rendimiento en tareas no esta disponible; la unica metrica objetiva publicada es la KL frente a BF16, donde este modelo (0,050) supera a Q4_K_M (0,067).

## Limitaciones y advertencias

- Solo documenta soporte de ingles (`language: en`), aunque la referencia KL incluye texto en coreano; el rendimiento multilingue no esta garantizado.
- La cuantizacion introduce degradacion respecto a BF16 (KL 0,050); no es equivalente al modelo original en tareas sensibles a precision.
- Los formatos BFP4/BFP8 son especificos de Tenstorrent Tensix; no son portables a GPU ni a CPU sin conversion previa.
- Requiere Transformers 5.23.0 y el adaptador `install_prefix_rebuild` para generaciones que superen 4.096 tokens; sin el, el KV cache puede quedar inconsistente.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de seguridad especificas para esta cuantizacion.
- La licencia MIT permite uso comercial, pero el adaptador y las herramientas (`pack_tensix.py`, `verify_grid.py`) estan bajo Apache 2.0 y deben citarse segun `NOTICE`.
- El repositorio se renombro el 2026-11-27 desde `Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4`; enlaces antiguos pueden redirigir.
- No se documentan capacidades de tool calling, agentes ni vision para esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia MIT del modelo: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix/blob/main/LICENSE
