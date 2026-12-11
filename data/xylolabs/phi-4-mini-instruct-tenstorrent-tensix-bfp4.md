# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 es una cuantización del modelo microsoft/Phi-4-mini-instruct realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal y la librería ttnn. El modelo base es un transformer denso de 4.450.618.368 parámetros (aproximadamente 3.800 millones efectivos en su variante original), orientado a generación de texto e instrucciones en inglés. Esta versión no modifica la arquitectura: aplica cuantización de punto flotante en bloque (block floating point, BFP) a los pesos para adaptarlos al formato de tiles de los NPU Tensix.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de la familia Phi-4 en hardware alternativo a GPU (Tenstorrent), reduciendo el tamaño de los pesos de aproximadamente 8-9 GB en BF16 a 3,444 GB empaquetados en el formato BFP4 (MLP en bfloat4_b, atención en bfloat8_b, resto en bf16). Por otro lado, sirve como ejemplo práctico de cuantización hardware-aware: el autor publica métricas de divergencia (KL medio de 0,0503 frente a BF16 sobre 16.312 posiciones) en lugar de benchmarks de tarea, lo que permite evaluar la pérdida de calidad de forma controlada.

El modelo se distribuye con licencia MIT, está etiquetado únicamente para inglés y requiere Transformers 5.23.0 junto con un adaptador específico (`install_prefix_rebuild`) para generación con caché que supere los 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-instruct), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el adaptador gestiona reconstruccion de prefijo al superar 4.096 tokens) |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atención en bfloat8_b, resto en bf16; tambien disponible copia empaquetada en tiles Tensix (`bfp4-packed/`) |
| Idiomas soportados | en |
| Licencia | MIT (pesos); adaptador y herramientas bajo Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp4-packed/`), con metadatos `quant4.json` e indice `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo microsoft/Phi-4-mini-instruct, un transformer denso de la familia Phi-4. Esta publicacion no entrena ni afina el modelo: aplica una cuantizacion post-entrenamiento de tipo block floating point (BFP) sobre los pesos, preservando la atencion en mayor precision (bfloat8_b) y comprimiendo las capas MLP a bfloat4_b. El resto de tensores (embeddings, normalizaciones y otros) se mantienen en bf16. La cuantizacion se realiza mediante las herramientas `pack_tensix.py` y `verify_grid.py` del repositorio tensix-bfp-gptq v0.1.0, que empaquetan las matrices en el formato de tiles que consumen los NPU Tensix a traves de ttnn.

El autor documenta un proceso de verificacion tensor a tensor entre la carpeta `bfp4/` y `bfp4-packed/`, confirmando que los valores son identicos salvo el signo del cero (-0.0 se carga como +0.0). La metrica de calidad publicada es la divergencia KL media frente a BF16 (0,0502733368136) medida sobre 16.312 posiciones en una referencia bilingue inglés/coreano. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original de Phi-4-mini-instruct, ni sobre RLHF/DPO, ni sobre innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de texto e instrucciones en inglés, heredadas del modelo base Phi-4-mini-instruct.
- Razonamiento y matematicas de nivel medio, segun las capacidades del modelo base (no se aportan benchmarks especificos en esta publicacion).
- Generacion de codigo, sujeta a la calidad del modelo base y a la perdida introducida por la cuantizacion BFP4.
- Ejecucion sobre NPU Tenstorrent Tensix mediante ttnn, con conversion de pesos a tiles y memoria DRAM del dispositivo.
- Compatibilidad con el pipeline `text-generation` de Transformers 5.23.0 mediante el adaptador `install_prefix_rebuild`.
- Soporte de generacion con caché de prefijo largo gracias a la reconstruccion automatica al cruzar los 4.096 tokens.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Tensix con ttnn, lo que permite servir generacion de texto en aceleradores alternativos a GPU sin reescribir el pipeline de inferencia.
- Evaluacion de cuantizacion BFP4: util para investigadores que quieran medir la perdida de calidad (KL 0,0503 frente a BF16) de una cuantizacion block floating point en un modelo de ~4.400 millones de parametros.
- Prototipado de asistentes conversacionales en inglés: el modelo base esta orientado a instrucciones, por lo que puede usarse para dialogos multi-turno en entornos de desarrollo y pruebas.
- Generacion de codigo en pipelines internos: integrable en flujos de autocompletado o generacion de snippets, siempre que se valide la salida por la cuantizacion agresiva en MLP.
- Experimentacion con decodificacion de contexto largo: el adaptador `install_prefix_rebuild` permite probar generacion con caché que supere los 4.096 tokens en hardware Tensix.
- Docencia y formacion en cuantizacion hardware-aware: el repositorio incluye scripts (`pack_tensix.py`, `verify_grid.py`) que sirven como material didactico para entender el empaquetado en tiles y la verificacion tensor a tensor.
- Benchmarking de stacks alternativos: comparable frente a versiones GGUF/AWQ/GPTQ del mismo modelo base para estudiar el compromiso entre tamano (3,444 GB empaquetados) y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la divergencia KL frente a BF16:

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,0502733368136 |
| Posiciones evaluadas | 16.312 |
| Referencia | 16 secuencias en inglés/coreano |
| Tamano empaquetado `bfp4/` | 3,444 GB |
| Tamano empaquetado `bfp4-packed/` | 4,689 GB |

## Requisitos de hardware

- VRAM/DRAM: los pesos empaquetados ocupan 3,444 GB (`bfp4/`) o 4,689 GB (`bfp4-packed/`); el modelo se carga en bf16 en el host (`dtype="bfloat16"`) y se convierte a tiles en el dispositivo Tensix.
- Hardware objetivo: NPU Tenstorrent Tensix (stack tt-metal y ttnn). No es un formato pensado para GPU convencional.
- GPU consumer: no aplica como destino principal; en GPU podria cargarse en bf16 con Transformers, pero se perderia la ventaja de la cuantizacion BFP4.
- Opciones de despliegue: Transformers 5.23.0 con el adaptador `install_prefix_rebuild`; `tensix-runner` (commit 1cd8d64 o posterior) para la carpeta `bfp4-packed/`; scripts `pack_tensix.py` y `verify_grid.py` del repositorio tensix-bfp-gptq v0.1.0.
- vLLM, llama.cpp, Ollama, TGI: no disponibles para este formato en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 | 4.450.618.368 | no disponible | safetensors BFP4 (Tensix) | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct | ~3.800 millones (modelo base) | no disponible en esta ficha | safetensors bf16 | MIT | Hugging Face |
| Versiones GGUF/AWQ/GPTQ de Phi-4-mini-instruct | ~3.800 millones | segun variante | GGUF, AWQ, GPTQ | MIT (heredada) | Hugging Face (comunidad) |

La comparativa se limita al mismo modelo base y a sus variantes de cuantizacion, ya que no se dispone de datos de rendimiento de tarea para esta publicacion. La diferencia clave frente a las variantes GGUF/AWQ/GPTQ es el destino de ejecucion (NPU Tensix) y el esquema de cuantizacion (block floating point con atencion en bfloat8_b).

## Limitaciones y advertencias

- La cuantizacion BFP4 en MLP introduce una divergencia medible (KL 0,0503 frente a BF16); no es una copia sin perdida y puede degradar tareas sensibles a precision numerica, como matematicas o generacion de codigo.
- El modelo esta etiquetado solo para inglés; no se garantiza calidad en castellano ni en otros idiomas.
- La longitud de contexto efectiva no se documenta en la informacion disponible; el adaptador reconstruye el prefijo al superar 4.096 tokens, lo que sugiere un manejo especial de contextos largos que conviene validar.
- El formato esta atado al stack Tenstorrent (tt-metal/ttnn); no es portable directamente a GPU sin reconvertir los pesos.
- Requiere Transformers 5.23.0 y el adaptador de Xylolabs; versiones distintas pueden no cargar correctamente.
- Riesgo de alucinacion y sesgos: heredados del modelo base Phi-4-mini-instruct; no se documentan evaluaciones de sesgo especificas en esta publicacion.
- Licencia MIT para los pesos, pero el adaptador y las herramientas (`pack_tensix.py`, `verify_grid.py`) estan bajo Apache 2.0; revisar `NOTICE` para los cambios documentados.
- El autor recomienda citar el modelo original microsoft/Phi-4-mini-instruct en publicaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio tensix-bfp-gptq (v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
