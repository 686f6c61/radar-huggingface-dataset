# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP es una version cuantizada del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y optimizada especificamente para su ejecucion en aceleradores NPU de Tenstorrent basados en la arquitectura Tensix. El modelo conserva los 4.450.618.368 parametros del original y aplica cuantizacion en bloque de coma flotante (block floating point, BFP) sobre las capas MLP y de atencion, dejando el resto de pesos en bf16.

El objetivo del artefacto no es mejorar la calidad del modelo base, sino reducir su huella en memoria y adaptar el formato de pesos al pipeline de compilacion de tt-metal y ttnn, de modo que el modelo pueda desplegarse sobre hardware Tensix sin necesidad de reconvertir pesos en tiempo de ejecucion. El paquete cuantizado ocupa 3,444 GB en disco, frente a los aproximadamente 8,9 GB del repositorio completo con todos los formatos.

La relevancia de esta ficha radica en que ilustra un patron creciente: modelos abiertos de tamano medio (4B) reempaquetados para silicios de inferencia alternativos a GPU. La licencia MIT del modelo base y del paquete facilita su uso comercial, aunque el modelo esta etiquetado unicamente en ingles y su ventana de contexto efectiva en este empaquetado requiere un adaptador especifico para generacion larga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Phi-4-mini-instruct) con cuantizacion block floating point para Tensix |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens nativos; el empaquetado incluye un adaptador (`install_prefix_rebuild`) que reconstruye el prefijo al cruzar los 4.096 tokens en generacion con cache |
| Tipos de cuantizacion | MLP en bfloat4_b (BFP4); atencion en bfloat8_b (BFP8); resto en bf16 |
| Idiomas soportados | en (ingles; la evaluacion KL usa referencia ingles/coreano, pero la etiqueta oficial es solo en) |
| Licencia | MIT (pesos); adaptador y herramientas bajo Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con metadatos `quant4.json` y `model.safetensors.index.json` para el packing en ttnn |

## Arquitectura y entrenamiento

El modelo base Phi-4-mini-instruct es un transformer decoder-only de aproximadamente 3.800 millones de parametros (el recuento safetensors de 4.450 millones incluye embeddings y cabezas). Xylolabs no reentrena ni hace fine-tuning: aplica un esquema de cuantizacion post-entrenamiento denominado tensix-bfp-gptq, que convierte las matrices de las capas MLP a formato bfloat4_b y las de atencion a bfloat8_b, manteniendo el resto en bf16. El formato BFP agrupa bloques de valores con un exponente compartido, lo que encaja con la unidad de computo Tensix y permite empaquetar matrices directamente en ttnn mediante `ttnn.as_tensor` con layout TILE_LAYOUT y memoria DRAM.

La innovacion tecnica destacable no esta en el modelo sino en el empaquetado: se incluye un adaptador (`phi3_longrope_generation.install_prefix_rebuild`) que reconstruye el prefijo de atencion cuando la generacion supera los 4.096 tokens con cache activa, y dos herramientas (`pack_tensix.py` y `verify_grid.py`) que permiten empaquetar y verificar la ida y vuelta de los pesos en hardware Tensix. La calidad de la cuantizacion se mide con divergencia KL frente a BF16 sobre 16.312 posiciones en 16 secuencias de referencia: 0,0503 para BFP4, frente a 0,0670 de un Q4_K_M equivalente, lo que sugiere una perdida algo menor que la cuantizacion GGUF de 4 bits.

## Capacidades

- Generacion de texto en ingles con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del modelo base Phi-4-mini-instruct.
- Generacion de codigo y matematicas basicas (capacidades del base, no reentrenadas).
- Soporte de tool calling / function calling heredado del modelo base (no validado en este empaquetado).
- Generacion con cache de atencion de hasta 4.096 tokens sin adaptador; mas alla, requiere `install_prefix_rebuild`.
- Capacidades multilingues limitadas: la etiqueta oficial es solo `en`, aunque la evaluacion KL incluye coreano.
- Sin vision, audio ni modo thinking explicito en este empaquetado.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el paquete esta pensado para cargarse en NPU Tensix mediante ttnn, con pesos ya empaquetados en bfloat4_b/bfloat8_b y sin conversion en runtime.
- Inferencia de bajo consumo en edge: los 3,444 GB del paquete BFP4 permiten ejecutar un modelo de 4B en dispositivos con memoria limitada, reduciendo el ancho de banda frente a bf16.
- Evaluacion de cuantizacion BFP: util para investigadores que quieran comparar la perdida KL de BFP4 frente a Q4_K_M en un mismo modelo base.
- Chatbot de dominio en ingles: el modelo puede gestionar conversaciones multi-turno con plantilla de chat y contexto de 4.096 tokens, adecuado para asistentes de documentacion tecnica.
- Generacion asistida de codigo en pipelines internos: hereda la capacidad de codigo del base y puede integrarse en herramientas de autocompletado o revision, siempre que se valide el tool calling en este empaquetado.
- Prototipado en hardware no-GPU: sirve como banco de pruebas para portar modelos abiertos a silicios alternativos (Tensix) antes de invertir en un despliegue mayor.
- Reproducibilidad de artefactos cuantizados: las herramientas `pack_tensix.py` y `verify_grid.py` permiten verificar bit a bit la ida y vuelta de pesos, util en auditorias de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de calidad publicado es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4/ (MLP BFP4, atencion BFP8, resto bf16) | 3,444 | 0,0502733368136 |
| BF16 original | no disponible | 0 |
| Q4_K_M equivalente | no disponible | 0,067000 |

La KL se calcula sobre 16.312 posiciones en 16 secuencias de referencia en ingles y coreano.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5 GB para el paquete BFP4 en memoria, mas overhead de activaciones y cache KV.
- GPU recomendadas: no aplica de forma nativa; el paquete esta orientado a NPU Tensix de Tenstorrent. Para ejecucion en GPU via Transformers se usaria el modelo base en bf16 (unos 9 GB).
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas si se ejecuta el base en bf16; el paquete BFP4 requiere ttnn y hardware Tensix para aprovechar el formato.
- Opciones de despliegue: Transformers 5.23.0 (con `install_prefix_rebuild`), ttnn/tt-metal sobre Tensix. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este empaquetado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP (este) | 4,45 B | 4.096 (con adaptador para prefijo largo) | BFP4/BFP8 + bf16 | MIT | Hugging Face, orientado a Tensix |
| microsoft/Phi-4-mini-instruct (base) | ~3,8 B | 4.096 (base) | bf16 | MIT | Hugging Face, amplio soporte |
| Q4_K_M equivalente del base | ~3,8 B | 4.096 | GGUF Q4_K_M | MIT | llama.cpp, Ollama |

La comparativa se limita al modelo base y a su cuantizacion GGUF porque no se dispone de datos de otros empaquetados Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Solo etiquetado en ingles; el rendimiento en castellano no esta validado y la evaluacion KL incluye coreano pero no espanol.
- La generacion con cache mas alla de 4.096 tokens requiere el adaptador `install_prefix_rebuild`; sin el, el comportamiento puede degradarse.
- El paquete esta atado a Transformers 5.23.0 y a ttnn/tt-metal; no es portable a otros runtimes sin reconversion.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La cuantizacion BFP4 introduce una divergencia KL de 0,0503 frente a BF16; aceptable para muchas tareas, pero conviene validar en dominios sensibles.
- El tool calling y las capacidades de agente no estan validadas en este empaquetado concreto.
- La licencia MIT cubre los pesos; el adaptador y las herramientas estan bajo Apache 2.0, con obligaciones de atribucion en `NOTICE`.
- El modelo fue creado y actualizado en fechas futuras respecto a la informacion disponible (2026), lo que sugiere que los datos de la ficha pueden estar incompletos o desactualizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de packing: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix/blob/main/LICENSE
