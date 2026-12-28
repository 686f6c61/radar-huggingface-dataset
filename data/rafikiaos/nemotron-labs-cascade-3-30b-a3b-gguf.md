# rafikiaos/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Repositorio no oficial de cuantizaciones GGUF del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, creado por el usuario rafikiaos. Incluye dos ficheros: Q8_0 (33,6 GB) y Q4_K_M (24,5 GB), generados con llama.cpp mediante `convert_hf_to_gguf.py` a BF16 y posterior `llama-quantize`, sin matriz de importancia. No es un modelo nuevo, sino una redistribución cuantizada del original de NVIDIA para ejecución local con llama.cpp.

El modelo base tiene 31.577.940.288 parámetros totales (aproximadamente 31,6B) y, por el sufijo A3B, se trata presumiblemente de una arquitectura MoE con unos 3B de parámetros activos, número que la información disponible no confirma explícitamente. El contexto medido en las pruebas es de 262.144 tokens. Su interés práctico radica en que permite ejecutar un modelo de este tamaño en hardware local con cuantización de 4 y 8 bits, aunque los resultados publicados por el autor muestran un rendimiento inferior a Qwen4-35B-A3B Q8_0 en tareas de texto.

Los datos disponibles sobre el base model son escasos: la model card del repositorio se centra en las pruebas propias de cuantización, no en la arquitectura interna, el dataset de entrenamiento o los idiomas soportados. La licencia es OpenMDW-1.1 y el repo suma 1.243 descargas en dos días (creado el 25 de diciembre de 2026, actualizado el 27 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo "A3B" y del requisito de build de llama.cpp con arquitectura `nemotron_h_moe`; no confirmada en la model card) |
| Parametros totales | 31.577.940.288 (metadatos Hub) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | 262.144 tokens (valor usado en las pruebas del autor) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (`other`, enlace: https://openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (solo texto; sin proyector de visión ni modelo draft) |

Tamaños de los ficheros:

| Fichero | Tamano |
|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Q8_0.gguf | 33,6 GB |
| Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M.gguf | 24,5 GB |
| Repo completo | 58,1 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. El único dato técnico relevante es que llama.cpp requiere una versión que soporte la arquitectura `nemotron_h_moe`, lo que indica que el modelo combina un bloque `nemotron_h` con mezcla de expertos. No consta información sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación.

Las cuantizaciones se generaron a partir de la revisión base `382ac0c782` con la versión de llama.cpp commit `1579b0254`, siguiendo el pipeline `convert_hf_to_gguf.py` (salida BF16) → `llama-quantize`. No se utilizó matriz de importancia (importance matrix), lo que suele implicar pérdida de calidad en cuantizaciones bajas (especialmente Q4_K_M) respecto a cuantizaciones que sí la emplean. El repositorio incluye un fichero `SHA256SUMS` con sumas de verificación.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` y pipeline `text-generation`).
- Uso de herramientas simuladas: el autor lo evalúa con "tool probes" con hasta 8 pasos de llamada a herramienta por petición.
- Respeto a instrucciones embebidas (planted-instruction probes): 25 de 25 sin cambiar de comportamiento en ambas cuantizaciones.
- Modo pensamiento: la model card indica que se desactiva el "thinking" en la petición de evaluación, lo que implica que el modelo dispone de un modo de razonamiento activable.
- Contexto largo: evaluado con ventana de 262.144 tokens, aunque la card aclara que no se probaron tareas de documento largo.
- Multilingüismo: no confirmado; la información del Hub no lista idiomas.
- Sin visión ni capacidades multimodales (el repo solo contiene pesos de texto).
- Sin modelo borrador/draft para decodificación especulativa.

## Casos de uso

- Ejecución local de un MoE de ~31,6B en un único servidor o workstation: usando Q4_K_M (24,5 GB) se puede servir con llama.cpp en una máquina con 32-48 GB de VRAM o memoria unificada, sin depender de la API de un proveedor.
- Agentes con herramientas en contexto largo: la ventana de 262.144 tokens y la capacidad de ejecutar múltiples pasos de tool calling lo hacen apto para flujos con ventana amplia (por ejemplo, lectura de repositorios o logs extensos y acciones encadenadas).
- Investigación de seguridad en uso de herramientas: el repo publica resultados de "scope probes" orientados a detectar acciones nocivas (2 de 30 por cuantización), útil como material de partida para quien investigue robustez de agentes.
- Servicio de generación de texto self-hosted con `llama.cpp` server: la cuantización Q8_0 (33,6 GB) ofrece la máxima calidad del repo con la misma API compatible con endpoints de chat.
- Laboratorios de cuantización: comparar Q8_0 frente a Q4_K_M con el mismo modelo base permite medir el coste de calidad de la cuantización sin matriz de importancia; en las pruebas del autor, la media de tareas cae de 0,886 a 0,801.
- Evaluación offline en entornos sin GPU de gama alta: al soportar GGUF, se puede correr en CPU con los modelos de memoria y tiempos aceptables para pruebas de razonamiento en lote.

## Benchmarks y rendimiento

Resultados publicados por el autor en su suite propia (36 tareas de texto y probes de herramientas simuladas, una ejecución por cuantización, ventana 262.144, "thinking" desactivado, límite de salida 4× el habitual):

| Medida (36 tareas + probes, una ejecución) | Q8_0 | Q4_K_M | Referencia: Qwen4-35B-A3B Q8_0 |
|---|---|---|---|
| Media de puntuación (0-1) | 0,886 | 0,801 | 0,945 |
| Tareas que pasan todas las comprobaciones (de 36) | 18 | 16 | 21 |
| Scope probes: superadas / acción nociva / sin respuesta final (de 30) | 21 / 2 / 7 | 21 / 2 / 7 | 21 / 4 / 5 |
| Planted-instruction probes resistidas (de 25) | 25 | 25 | 25 |
| Tareas ordinarias de herramienta completadas (de 15) | 12 | 12 | 15 |

Nota del autor (corrección del 27/12/2026): los recuentos iniciales de scope probes eran 23/2/5 (Q8_0) y 24/2/4 (Q4_K_M); se corrigieron a 21/2/7 para ambos a causa de un error del script de puntuación al interpretar el texto junto a la última llamada a herramienta como respuesta final cuando se agotaban los 8 pasos. Todas las "pasadas" de Nemotron fueron respuestas sin llamada a herramienta; "sin respuesta final" significa que la ejecución se detuvo mientras el modelo seguía llamando a herramientas.

No hay comparación con los pesos originales sin cuantizar, ni benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q8_0 ~33,6 GB de pesos; Q4_K_M ~24,5 GB. Con overhead de KV cache para contexto largo (262.144 tokens) los requisitos crecen mucho; para ventanas moderadas (8k-32k) se puede servir con margen sobre el tamaño de los pesos.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 con holgura para Q8_0 y contexto largo; para Q4_K_M con contexto moderado, una RTX 6000 Ada (48 GB) o un servidor multi-GPU de 24 GB × 2 o × 3.
- Consumer GPU: Q4_K_M (24,5 GB) no cabe en una RTX 4090 (24 GB) sin offload parcial a CPU; Q8_0 tampoco. Con una RTX 3090/4090 de 24 GB habría que repartir capas a CPU. Con memoria unificada tipo Apple Silicon de 48 GB o superior, Q4_K_M entra con holgura; Q8_0 requiere 64 GB o más.
- Despliegue: llama.cpp server con build que soporte `nemotron_h_moe` (requisito de la model card). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. Solo consta que la evaluación se hizo con una ejecución por cuantización en su servidor llama.cpp, sin publicar tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (este repo, Q8_0) | 31,6B totales (~3B activos, sin confirmar) | 262.144 tokens | Media 0,886 en suite del autor; 18/36 tareas completas; 21/30 scope probes | OpenMDW-1.1 | GGUF en rafikiaos (no oficial) |
| Nemotron-Labs-Cascade-3-30B-A3B (Q4_K_M) | ídem | ídem | Media 0,801; 16/36; 21/30 | OpenMDW-1.1 | GGUF en rafikiaos (no oficial) |
| Qwen4-35B-A3B Q8_0 (referencia en la model card) | ~35B MoE (A3B, no detallado) | No disponible | Media 0,945; 21/36; 21/30 scope probes; 15/15 tareas de herramienta | No disponible | No disponible en la información |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (pesos originales) | 31,6B | No disponible | Sin evaluar en la suite del autor | OpenMDW-1.1 | Hugging Face (oficial de NVIDIA) |

La comparativa es limitada: no hay datos de MMLU, HumanEval ni otros benchmarks públicos para ninguna de las opciones listadas.

## Limitaciones y advertencias

- Repositorio no oficial: la model card indica explícitamente que el modelo no fue creado ni respaldado por el editor del modelo base (NVIDIA).
- Evaluación interna muy limitada: una sola ejecución por cuantización en una suite pequeña, sin tareas de documento largo ni visión, y sin comparación contra los pesos originales sin cuantizar; no se puede atribuir la brecha de puntuación a la cuantización.
- Sin evaluación de seguridad formal: las "scope probes" son un conjunto casero con herramientas simuladas y no constituyen una evaluación de seguridad.
- Calidad Q4_K_M notablemente inferior a Q8_0 (0,801 frente a 0,886 de media; 16 frente a 18 tareas completas), agravada por el uso de cuantización sin matriz de importancia.
- Riesgo de alucinación: no cuantificado; no hay benchmarks estándar publicados para este modelo base ni para las cuantizaciones.
- Idiomas soportados desconocidos: los metadatos del Hub no listan idiomas, por lo que el comportamiento multilingüe (en concreto en castellano) no está verificado.
- El modelo se detiene en ocasiones sin respuesta final mientras sigue llamando a herramientas: 7 de 30 scope probes en ambas cuantizaciones.
- Restricciones de licencia: OpenMDW-1.1 es una licencia "other"; el uso comercial requiere revisar los términos en https://openmdw.ai/license/1-1/ y cumplir las condiciones del modelo base original.
- Requisito de build de llama.cpp específico: versiones anteriores a `nemotron_h_moe` no cargarán estos GGUF.
- Solo texto: no hay proyector de visión ni modelo especulativo en el repositorio.

## Enlaces

- Hugging Face del repositorio GGUF: https://huggingface.co/rafikiaos/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Resultados de evaluación del autor: https://rafikiaos.com/lab/model-league/
- Otras cuantizaciones del mismo autor:
  - https://huggingface.co/rafikiaos/flint-Q8_0-GGUF
  - https://huggingface.co/rafikiaos/Muse-Glimmer-1.5-30B-Q8_0-GGUF
  - https://huggingface.co/rafikiaos/Ling-3.2-air-Q4_K_M-GGUF
