# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4 es una cuantización del modelo Ministral-3-14B-Instruct-2512 de Mistral AI, adaptada específicamente para su ejecución en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs, que publica los pesos en formato block floating point (BFP4 y BFP8) junto con las herramientas de empaquetado y verificación necesarias para desplegarlos sobre las NPU de Tenstorrent mediante tt-metal y ttnn.

El modelo base es un transformer denso de aproximadamente 13.500 millones de parámetros (13,506 mil millones según los safetensors), orientado a generación de texto e instrucciones, con soporte para once idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe). La versión de Xylolabs elimina la torre de visión y su proyector, por lo que el resultado es un modelo exclusivamente de texto.

La relevancia de esta ficha radica en que demuestra un flujo de cuantización no convencional: en lugar de GGUF o GPTQ/AWQ estándar, emplea block floating point nativo de Tensix, con dos variantes (BFP4 y BFP8) que ocupan 10,576 GB y 15,609 GB respectivamente, y con métricas de divergencia KL frente al modelo BF16 original. La licencia Apache 2.0 facilita su uso comercial, aunque con la restricción adicional heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Ministral-3-14B-Instruct-2512) |
| Parametros totales | 13.506.073.600 (13,5 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix; requiere ttnn para despliegue en NPU) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Mistral AI, afinado para instrucciones (Instruct) en su versión 2512. La contribución de Xylolabs no es un reentrenamiento, sino una cuantización post-entrenamiento orientada a hardware Tensix: se aplica block floating point a las matrices de atención y MLP, dejando el resto de pesos en bf16. La variante BFP4 usa bfloat4_b en las capas MLP y bfloat8_b en atención, mientras que BFP8 usa bfloat8_b en ambas. La torre de visión y el proyector multimodal del modelo original se eliminan explícitamente, por lo que el resultado es un modelo solo de texto.

La validación de la cuantización se realizó midiendo la divergencia KL frente al modelo BF16 original sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. Los valores reportados son 0,01849 de KL medio para BFP4 y 0,00046 para BFP8, con un límite establecido en 1,5 veces la referencia Q4_K_M. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en la NPU, y la ejecución en Tensix requiere tt-metal v0.81.1 con la opción `--use_hf_rope`.

## Capacidades

- Generación de texto e instrucciones en once idiomas, incluyendo español, inglés, francés, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe.
- Razonamiento multi-turno y seguimiento de instrucciones complejas, heredado del ajuste Instruct del modelo base.
- Generación de código y tareas de matemáticas (capacidad esperable del modelo base, aunque no se detallan métricas específicas en la información disponible).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones estructuradas.
- Ejecución en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn, con formatos BFP4 y BFP8.
- Compatibilidad con `transformers` para inferencia en GPU convencional usando los pesos cuantizados (con `dtype="bfloat16"` y `device_map="auto"`).
- No incluye capacidades de visión: la torre de visión y el proyector fueron eliminados en esta exportación.
- No se documenta soporte explícito de tool calling o function calling en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo está empaquetado para NPU Wormhole y Blackhole, por lo que encaja en entornos que ya operan hardware Tensix y buscan un modelo de 13,5B en BFP4 con 10,576 GB de pesos.
- Inferencia de texto multilingüe en producción: con once idiomas soportados y licencia Apache 2.0, sirve para asistentes y generación de contenido en inglés, español, francés, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe.
- Evaluación de cuantización block floating point: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y la verificación de pesos, útil para investigadores que estudian BFP4/BFP8 frente a BF16.
- Chat multi-turno con plantilla de chat: el modelo se puede integrar en aplicaciones conversacionales usando `apply_chat_template` y generación con `max_new_tokens` configurable.
- Sustitución de modelos BF16 en pipelines con restricciones de memoria: la variante BFP4 reduce el peso a 10,576 GB frente a los 15,609 GB de BFP8, lo que permite ajustar el presupuesto de DRAM en la NPU.
- Investigación en divergencia KL de cuantizaciones: los valores reportados (0,01849 para BFP4 y 0,00046 para BFP8) permiten comparar el impacto de la cuantización en inglés y coreano sobre WikiText-2 y Wikipedia coreana.
- Prototipado en `transformers`: aunque el objetivo es Tensix, los pesos también se cargan con `AutoModelForCausalLM` en bf16, lo que facilita pruebas rápidas antes de desplegar en NPU.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia |
|---|---|---|---|
| Tamano empaquetado (GB) | 10,576 | 15,609 | No disponible |
| KL medio frente a BF16 | 0,01849 | 0,00046 | Limite: 1,5x Q4_K_M |
| Posiciones evaluadas | 12.104 | 12.104 | WikiText-2 test + Wikipedia coreano |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en memoria: BFP4 ocupa 10,576 GB empaquetados; BFP8 ocupa 15,609 GB. En `transformers` con `dtype="bfloat16"` el consumo será mayor que el empaquetado, por lo que se recomienda GPU con al menos 24-32 GB para BFP4 y 32-48 GB para BFP8.
- GPU recomendadas para la ruta `transformers`: A100 40/80 GB, H100 80 GB, RTX 4090 24 GB (ajustado para BFP4), RTX A6000 48 GB.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole, con tt-metal v0.81.1 y ttnn.
- Cabe en GPU de consumo: BFP4 es viable en RTX 4090 24 GB con `device_map="auto"`; BFP8 requiere GPUs de 32 GB o más.
- Opciones de despliegue: `transformers` (AutoModelForCausalLM), tt-metal/ttnn para Tensix, tt-transformers para demos de rendimiento. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el repositorio incluye un demo de rendimiento (`simple_text_demo.py -k "performance and batch-1"`) pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4 (este) | 13,5B | No disponible | BFP4 / BFP8 | Apache 2.0 | Hugging Face (Xylolabs) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 (base) | 13,5B | No disponible | BF16 | Apache 2.0 | Hugging Face (Mistral AI) |
| Q4_K_M (referencia de cuantizacion citada) | 13,5B (equivalente) | No disponible | GGUF Q4_K_M | Depende del empaquetado | Comunidad GGUF |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo de texto: la torre de visión y el proyector fueron eliminados, por lo que no admite entradas de imagen.
- La cuantización BFP4 introduce una divergencia KL media de 0,01849 frente a BF16, superior a la de BFP8 (0,00046); puede degradar tareas sensibles a precisión.
- La licencia Apache 2.0 hereda la restricción del modelo base: no se debe usar el modelo de forma que infrinja, se apropie indebidamente o vulnere derechos de terceros, incluidos derechos de propiedad intelectual.
- El despliegue en Tensix exige tt-metal v0.81.1 y la opción `--use_hf_rope`; no es un modelo listo para vLLM, llama.cpp u Ollama según la información disponible.
- La longitud de contexto no se documenta en la información proporcionada, por lo que no se puede garantizar su comportamiento en ventanas largas.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas de sesgo o alucinación en la información disponible; se recomienda validación en producción.
- Los pesos están empaquetados para Tensix; su uso en `transformers` requiere cargar los safetensors y puede no reproducir el rendimiento óptimo del hardware original.
- El repositorio tiene 210 descargas y 0 likes en el momento de la consulta, lo que indica adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks del autor: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4/blob/main/LICENSE
