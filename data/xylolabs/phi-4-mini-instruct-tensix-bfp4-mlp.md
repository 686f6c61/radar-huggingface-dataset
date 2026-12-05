# Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-mini-instruct realizada por Xylolabs, optimizada especificamente para su ejecucion en aceleradores Tenstorrent Tensix mediante el stack tt-metal y ttnn. No se trata de un modelo nuevo: los pesos originales se han recomprimido en formatos de coma flotante por bloques (block floating point) propietarios del hardware Tensix, concretamente bfloat4_b para las capas MLP y bfloat8_b para la atencion, manteniendo el resto en bf16.

El modelo base Phi-4-mini-instruct es un transformer decoder-only denso de 3.800 millones de parametros (4.450 millones contando embeddings y cabezas segun el recuento de safetensors), con una ventana de contexto de 128.000 tokens y entrenado por Microsoft con enfasis en razonamiento, matematicas y codigo. Esta version cuantizada reduce el peso empaquetado a 3,444 GB, lo que la hace atractiva para despliegues en NPU con memoria DRAM limitada.

La relevancia de esta ficha radica en que es uno de los pocos artefactos publicos que demuestra un pipeline completo de cuantizacion GPTQ adaptado a formatos Tensix (bfloat4_b/bfloat8_b), con verificacion de round-trip contra PyTorch y una metrica de divergencia KL reportada frente al BF16 original. La licencia MIT y la disponibilidad del codigo de herramientas en GitHub facilitan su inspeccion y reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Phi-4-mini-instruct) |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (base Phi-4-mini-instruct); el adaptador reconstruye el prefijo al cruzar 4.096 tokens en generacion con cache |
| Tipos de cuantizacion | MLP en bfloat4_b (BFP4), atencion en bfloat8_b (BFP8), resto en bf16; formato block floating point de Tensix |
| Idiomas soportados | en (segun model card); el modelo base soporta mas idiomas, pero la evaluacion KL de esta cuantizacion se hizo sobre referencia ingles/coreano |
| Licencia | MIT (pesos); adaptador Apache 2.0; herramientas pack_tensix.py y verify_grid.py Apache 2.0 |
| Formato de pesos | safetensors (carpeta bfp4/), con index JSON y quant4.json de metadatos de formato |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Phi-4-mini-instruct: un transformer decoder-only denso con atencion multi-cabeza, RoPE de largo alcance (longrope) y 3.800 millones de parametros. Microsoft entreno el modelo base con un corpus orientado a calidad (filtrado de datos web, libros y datos sinteticos de razonamiento y matematicas), seguido de fases de ajuste supervisado y preferencia (DPO) para alineamiento instruct. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento tipo GPTQ con granularidad por bloques adaptada al formato block floating point de Tensix.

La innovacion tecnica clave es el mapeo de pesos a bfloat4_b (bloque de 4 bits con exponente compartido por bloque) para las proyecciones MLP y bfloat8_b para las proyecciones de atencion, dejando el resto en bf16. El autor reporta una divergencia KL media de 0,0503 frente al BF16 original sobre 16.312 posiciones en una referencia ingles/coreano, mejor que la de un Q4_K_M emparejado (0,0670). Ademas, se incluye un adaptador `install_prefix_rebuild` que reconstruye el prefijo de cache cuando la generacion cruza los 4.096 tokens, necesario por la forma en que se empaquetan los tensores en Tensix. El pipeline de herramientas (`pack_tensix.py`, `verify_grid.py`) permite empaquetar matrices y verificar el round-trip bit a bit contra PyTorch.

## Capacidades

- Generacion de texto instructiva con plantilla de chat (`apply_chat_template`).
- Razonamiento multi-paso y resolucion de problemas matematicos (heredado de Phi-4-mini-instruct).
- Generacion y explicacion de codigo en lenguajes habituales.
- Respuestas a preguntas factuales y resumen de documentos.
- Soporte de conversaciones multi-turno con contexto largo (hasta 128k tokens en el modelo base, con adaptador de reconstruccion de prefijo).
- Capacidad multilingue limitada: la model card declara solo `en`, aunque el modelo base soporta varios idiomas; la evaluacion KL uso referencia ingles/coreano.
- Inferencia en hardware Tenstorrent Tensix mediante ttnn (bfloat4_b/bfloat8_b) y en GPU/CPU via Transformers con `dtype="bfloat16"`.
- No se documenta soporte explicito de tool calling o function calling en esta model card; debe validarse contra el modelo base.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el formato bfloat4_b/bfloat8_b esta pensado para ejecutarse en NPU Tensix con ttnn, lo que permite servir el modelo en hardware de bajo consumo sin GPU dedicada.
- Asistente de codigo en IDE: el modelo base destaca en generacion de codigo; esta version cuantizada reduce el peso a 3,4 GB, lo que facilita su integracion en entornos con memoria limitada.
- Chatbot de atencion al cliente multi-turno: con 128k tokens de contexto en el modelo base y el adaptador de reconstruccion de prefijo, puede mantener conversaciones largas con historial extenso.
- Resumen de documentos tecnicos: la ventana de contexto permite procesar manuales o articulos largos en una sola pasada.
- Generacion de respuestas educativas y tutoria: adecuado para explicar conceptos de matematicas y programacion paso a paso.
- Prototipado en investigacion de cuantizacion: el repo incluye metadatos (`quant4.json`), scripts de empaquetado y verificacion, lo que lo convierte en una referencia para estudiar BFP4/BFP8 en Tensix.
- Evaluacion comparativa de precision: la metrica KL reportada permite medir el impacto de la cuantizacion frente a BF16 y Q4_K_M en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de calidad reportado es la divergencia KL frente al BF16 original:

| Metrica | bfp4/ (esta version) | Q4_K_M emparejado | BF16 original |
|---|---|---|---|
| KL media a BF16 | 0,0502733368136 | 0,067000 | 0 |
| Tamano empaquetado (GB) | 3,444 | no disponible | no disponible |
| Posiciones evaluadas | 16.312 (16 secuencias, referencia ingles/coreano) | 16.312 | 16.312 |

## Requisitos de hardware

- VRAM estimada en GPU: al cargarse en Transformers con `dtype="bfloat16"`, el modelo ocupa aproximadamente 8-9 GB (pesos bf16 mas cache); en la practica el repo pesa 8,9 GB.
- GPU recomendadas para ejecucion via Transformers: RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB). Cabe en GPUs consumer con 12 GB o mas si se usa cuantizacion adicional, aunque la ruta principal es Tensix.
- Hardware objetivo: aceleradores Tenstorrent Tensix (por ejemplo, Wormhole o Grayskull segun el stack tt-metal); el formato bfloat4_b/bfloat8_b solo es nativo en ttnn.
- Despliegue: Transformers 5.23.0 o superior con el adaptador `phi3_longrope_generation`; en Tensix, mediante ttnn y los scripts `pack_tensix.py` y `verify_grid.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP | 4.450 M | 128k (base) | safetensors BFP4/BFP8 para Tensix | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct | 3.800 M | 128k | safetensors bf16, GPU/CPU | MIT | Hugging Face |
| Qwen2.5-3B-Instruct | 3.090 M | 32k | safetensors, GGUF, AWQ | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3.210 M | 128k | safetensors, GGUF | Llama 3.2 Community License | Hugging Face |

La comparativa directa en rendimiento no esta disponible porque no se han publicado benchmarks para esta cuantizacion. Frente al modelo base, la diferencia principal es el formato de pesos y el hardware objetivo; frente a Qwen2.5-3B y Llama-3.2-3B, la ventaja es la licencia MIT y el soporte nativo de Tensix, mientras que la desventaja es la ausencia de ecosistema de despliegue estandar (vLLM, llama.cpp).

## Limitaciones y advertencias

- La cuantizacion BFP4/BFP8 introduce perdida de precision (KL 0,0503 frente a BF16); puede degradar tareas sensibles como matematicas complejas o generacion de codigo largo.
- El adaptador `install_prefix_rebuild` es necesario para generacion con cache que cruce 4.096 tokens; omitirlo puede producir resultados incorrectos en contextos largos.
- La model card declara solo ingles; el rendimiento en castellano no esta evaluado y puede ser inferior al del modelo base.
- No se documenta soporte de tool calling ni function calling en esta version; verificar contra el modelo base antes de usarlo en agentes.
- El formato de pesos esta disenado para Tensix; en GPU/CPU se carga como bf16, perdiendo la ventaja de tamano y velocidad del formato original.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La licencia MIT permite uso comercial, pero el adaptador y las herramientas tienen licencia Apache 2.0; revisar `NOTICE` para cambios documentados.
- El repo se renombro el 2026-11-27 (antes `Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4`); enlaces antiguos pueden fallar.
- Requiere Transformers 5.23.0 o superior; versiones anteriores pueden no cargar el formato correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de codigo (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix/blob/main/LICENSE
