# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix

## Resumen

Xylolabs/granite-4.2-30b-Tenstorrent-Tensix es una cuantización del modelo ibm-granite/granite-4.2-30b, desarrollada por Xylolabs, optimizada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de los pesos del modelo base de IBM Granite, reempaquetados en un formato de coma flotante en bloque de 4 bits denominado bfloat4_b (BFP4), pensado para aprovechar las unidades de cómputo matricial de los aceleradores Tensix mediante las pilas software tt-metal, ttnn y tt-forge.

El modelo base, granite-4.2-30b, es un transformer denso de aproximadamente 30 000 millones de parámetros desarrollado por IBM dentro de la familia Granite, con licencia Apache 2.0 y soporte para doce idiomas, incluido el castellano. Esta versión cuantizada conserva la licencia Apache 2.0 del modelo original y reduce el peso del repositorio hasta 17,651 GB empaquetados en el directorio `bfp4/`, frente a los 58,55 GB del checkpoint BF16 de referencia, lo que supone una compresión aproximada de 3,3 veces.

La relevancia de esta ficha radica en que documenta una ruta de despliegue alternativa para modelos de gran tamaño sobre hardware no convencional (NPU en lugar de GPU), con una métrica de degradación explícita: una divergencia KL media de 0,09391 respecto a BF16 sobre 16 216 posiciones de texto en inglés y coreano. Esta cifra es ligeramente superior a la del cuantizado Q4_K_M de llama.cpp (0,07629), pero se mantiene por debajo del límite declarado de 1,5 veces esa referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base granite-4.2-30b de IBM); pesos cuantizados en formato block floating point bfloat4_b para Tensix |
| Parametros totales | Aproximadamente 30 000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atención y MLP; resto de tensores en BF16. Referencia comparativa Q4_K_M de llama.cpp |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado BFP4 propio (directorio `bfp4/`, índices `quant4.json` y `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

Esta publicación no entrena ningún modelo: es una cuantización post-entrenamiento (PTQ) del checkpoint ibm-granite/granite-4.2-30b. El proceso aplica cuantización en coma flotante en bloque de 4 bits (bfloat4_b) a las matrices de atención y de las capas MLP, mientras que el resto de tensores (embeddings, normalizaciones, cabezas, etc.) se mantienen en BF16. El empaquetado se realiza con herramientas propias de Xylolabs (`pack_tensix.py`, `verify_grid.py`, del repositorio tensix-bfp-gptq) que reorganizan los tensores en el layout TILE_LAYOUT requerido por ttnn y verifican la ida y vuelta de los valores empaquetados contra el tensor original en PyTorch.

La innovación técnica principal es el uso de bfloat4_b, un formato de bloque con exponente compartido por grupo de valores, que se mapea directamente a las operaciones matriciales nativas de las NPU Tensix. La model card reporta una validación de calidad mediante divergencia KL sobre 16 216 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat, con un límite de KL media fijado en 1,5 veces la del cuantizado Q4_K_M de llama.cpp. No se proporcionan detalles sobre el dataset de calibración empleado en la cuantización, ni sobre el proceso de entrenamiento original del modelo base.

## Capacidades

- Generación de texto en doce idiomas, incluidos castellano, inglés, alemán, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Conversación multi-turno mediante plantilla de chat (la model card demuestra `apply_chat_template` con `add_generation_prompt`).
- Ejecución de inferencia en PyTorch/Transformers estándar cargando los pesos BFP4 con `dtype="bfloat16"` (desempaquetado a bf16 en memoria).
- Ejecución nativa sobre NPU Tensix (Wormhole, Blackhole) mediante ttnn, con conversión de tensores a `ttnn.bfloat4_b` y layout TILE_LAYOUT.
- Capacidades heredadas del modelo base Granite 4.2 (razonamiento, código, matemáticas, tool calling) no documentadas explícitamente en esta model card: no disponible en la información proporcionada.
- No se documentan modos de pensamiento (etiquetas think), visión ni audio en esta publicación.

## Casos de uso

- Despliegue en hardware Tenstorrent: equipos con aceleradores Wormhole o Blackhole pueden servir el modelo de 30B en aproximadamente 17,65 GB de pesos empaquetados, lo que permite ejecutar un modelo de gran tamaño sin depender de GPU NVIDIA.
- Inferencia en entornos con restricciones de memoria: el formato BFP4 reduce el espacio de pesos un 70 % respecto a BF16, útil en nodos con DRAM limitada en la NPU o en escenarios de múltiples instancias por dispositivo.
- Investigación en cuantización de bajo bit: la métrica de KL publicada y los scripts de empaquetado/verificación permiten reproducir y auditar el proceso de cuantización para estudiar el impacto de BFP4 frente a Q4_K_M.
- Servicio de chat multilingüe: con soporte para doce idiomas, puede atender conversaciones en castellano, inglés, coreano, japonés o árabe usando la plantilla de chat del modelo base.
- Validación de pipelines tt-metal/tt-forge: sirve como carga de trabajo de referencia para verificar la correcta integración de operaciones BFP4 en la pila software de Tenstorrent antes de pasar a producción.
- Prototipado de asistentes sobre aceleradores de bajo consumo: al no requerir GPU, encaja en prototipos de generación de texto en entornos edge o en laboratorios con hardware Tensix disponible.
- Evaluación comparativa de calidad de cuantización: el par (BFP4, Q4_K_M) con KL medida permite decidir qué formato usar según el presupuesto de error aceptable en una aplicación concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica cuantitativa publicada es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| `bfp4/` (atención y MLP bfloat4_b, resto bf16) | 17,651 | 0,09391 |
| Q4_K_M (llama.cpp, referencia) | 17,721 | 0,07629 |
| BF16 (modelo base) | 58,55 | 0 |

La KL se calcula sobre 16 216 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano), en texto plano y con plantilla de chat. El límite de aceptación declarado es 1,5 veces la KL de Q4_K_M.

## Requisitos de hardware

- VRAM/DRAM estimada: 17,651 GB de pesos empaquetados en BFP4; al cargar en PyTorch con `dtype="bfloat16"` el consumo en memoria se aproxima al del modelo en BF16 (unos 58,55 GB), por lo que el ahorro real solo se materializa en la ruta ttnn/Tensix.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante tt-metal, ttnn y tt-forge.
- GPU consumer: no es el objetivo de esta publicación; la carga en GPU requeriría aproximadamente 58 GB en BF16, fuera del alcance de tarjetas de 24 GB como la RTX 4090. No se documenta una ruta de ejecución en GPU con los pesos empaquetados.
- Opciones de despliegue: Transformers (desempaquetado a bf16), ttnn sobre Tensix, scripts `pack_tensix.py` y `verify_grid.py` del repositorio tensix-bfp-gptq. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tenstorrent-Tensix | ~30B | no disponible | BFP4 (safetensors empaquetado) | Apache 2.0 | Hugging Face, 166 descargas |
| ibm-granite/granite-4.2-30b (BF16) | ~30B | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face (modelo base) |
| granite-4.2-30b en Q4_K_M (llama.cpp) | ~30B | no disponible | GGUF Q4_K_M | Apache 2.0 | Referencia de cuantización citada en la model card |

La comparativa se limita al propio modelo base y a su cuantización GGUF de referencia, ya que la información proporcionada no incluye otros modelos de la misma categoría con datos verificables. No se dispone de comparación de rendimiento en tareas frente a alternativas.

## Limitaciones y advertencias

- Es una cuantización de 4 bits: la KL media de 0,09391 frente a BF16 implica una degradación medible, superior a la de Q4_K_M (0,07629), aunque dentro del límite declarado por el autor.
- La calidad solo se ha validado en inglés y coreano; el comportamiento en castellano, árabe, japonés u otros idiomas declarados no está cuantificado.
- El checkpoint está empaquetado para Tensix; cargarlo en PyTorch requiere desempaquetar a bf16 y pierde la ventaja de memoria. No hay ruta documentada para GPU convencional.
- Depende de la pila software de Tenstorrent (tt-metal, ttnn, tt-forge), cuyo soporte de operadores y madurez puede limitar el despliegue completo del modelo.
- Riesgo de alucinación y sesgos: no documentados específicamente en esta model card; deben evaluarse a partir del modelo base granite-4.2-30b.
- Longitud de contexto: no disponible en la información proporcionada; conviene consultar la model card del modelo base antes de diseñar aplicaciones con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE debe conservarse y las modificaciones de Xylolabs deben atribuirse según lo indicado.
- La fecha de creación del repositorio (2026-11-12) y la actualización (2026-12-04) son posteriores a la fecha de esta ficha; verificar la vigencia de los archivos antes de integrar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix/blob/main/LICENSE
