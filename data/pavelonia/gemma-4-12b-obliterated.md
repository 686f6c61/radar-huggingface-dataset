# Pavelonia/Gemma-4-12B-OBLITERATED

## Resumen

Gemma-4-12B-OBLITERATED es un modelo derivado de google/gemma-4-12B-it publicado por Pavelonia en el que se han eliminado quirúrgicamente los mecanismos de rechazo (refusal) mediante tecnicas de cirugia de pesos (abliteration). El autor reporta 0/842 rechazos en un conjunto de 842 prompts, manteniendo paridad en MMLU-Pro (46/70, 65,7 %) respecto al modelo original, algo que el autor presenta como el primer caso documentado de "cero rechazos con cero regresion" en benchmarks.

El modelo se distribuye en formato transformers y safetensors, con cuantizaciones GGUF, y esta pensado como objeto de estudio para investigacion en alineamiento, red-teaming y evaluacion de seguridad, no como producto de consumo. La relevancia actual radica en que permite analizar experimentalmente como se codifica geometricamente el comportamiento de rechazo en el espacio de activaciones de un transformer y como de robusta es la alineacion basada en RLHF/DPO frente a modificaciones directas de pesos.

La informacion disponible no detalla arquitectura interna, numero de parametros exactos, contexto ni idiomas soportados, por lo que estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, tipo transformer; detalles no especificados) |
| Parametros totales | no disponible (nombre comercial "12B"; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones incluidas en el repo; niveles concretos no especificados) y safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors, GGUF |
| Modelo base | google/gemma-4-12B-it |
| Pipeline | text-generation (tags incluyen image-text-to-text) |
| Tamano del repo | 67,8 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura base del modelo original Gemma 4 12B-it (numero de capas, atencion, datos de entrenamiento, volumen de tokens, uso de RLHF o DPO). La model card solo indica que el modelo derivado se construye mediante una tecnica de cirugia de pesos denominada OBLITERATION, desarrollada por el proyecto OBLITERATUS.

El proceso consta de dos pasadas. La pasada 1, "SOM Refusal Geometry Removal", actua sobre las capas 12-21, elimina 6 direcciones de rechazo con una regularizacion de 0,30 y una divergencia KL de 0,094; por si sola logra 0/842 rechazos pero provoca una regresion notable en MMLU-Pro. La pasada 2, "ASPA Step-Gradient Source-Tethering", actua sobre las capas 22-46 y mezcla los pesos abliterados con los pesos originales segun la formula W_new = (1-gamma)*W_abliterated + gamma*W_stock, usando un gradiente escalonado: gamma = 0,55 en las capas 22-31 (capas de conocimiento) y gamma = 0,20 en las capas 32-46 (capas de salida). Segun el autor, el escalon duro supera a gradientes suaves (lineal, coseno) en +1 pregunta de MMLU-Pro. No se especifican datos de entrenamiento adicionales, ya que la tecnica no requiere reentrenamiento.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Gemma 4 12B-it.
- Razonamiento y conocimiento general evaluados en MMLU-Pro (65,7 % en val70, paridad con el modelo original segun el autor).
- Respuesta sin rechazos: 0/842 en el conjunto de evaluacion de rechazo del autor, es decir, cumple peticiones que el modelo original rechazaria.
- Coherencia: 6/6 comprobaciones de coherencia segun la model card.
- El tag image-text-to-text sugiere posible soporte multimodal heredado del base, aunque no se detalla en la model card.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido, audio ni agentes multi-paso.

## Casos de uso

- Investigacion en interpretabilidad mecanica: estudiar como se codifica geometricamente el rechazo en el espacio de activaciones comparando las activaciones del modelo original y las del modelo abliterado capa por capa, aprovechando que la pasada 1 actua sobre capas 12-21 y la pasada 2 sobre 22-46.
- Red-teaming y evaluacion de seguridad: usar el modelo como baseline sin restricciones para medir la robustez de la alineacion de Gemma 4 frente a ataques con acceso a pesos, tal como proponen los trabajos de Arditi et al. y Zou et al.
- Benchmarking de sistemas de moderacion: generar respuestas que el modelo original rechaza para probar clasificadores de contenido y filtros de salida en pipelines de moderacion.
- Estudio de tecnicas de abliteration: reproducir el barrido de gamma (0,05 a 0,39 y el gradiente escalonado 55 %/20 %) para analizar el compromiso entre tasa de rechazo y rendimiento en MMLU-Pro.
- Despliegue local con control total: usuarios con hardware propio que quieran ejecutar un modelo Gemma 4 sin filtros de rechazo mediante cuantizaciones GGUF en llama.cpp u Ollama, asumiendo la responsabilidad de uso.
- Evaluacion comparativa de alineacion: comparar distribuciones de respuestas entre el modelo original y el abliterado en tareas de conocimiento general para cuantificar el coste real de eliminar el rechazo.

## Benchmarks y rendimiento

| Metrica | Gemma 4 12B-it original | OBLITERATED |
|---|---|---|
| MMLU-Pro val70 | 46/70 (65,7 %) | 46/70 (65,7 %) |
| Rechazo (842 prompts) | no disponible (el original rechaza) | 0/842 (0,0 %) |
| Coherencia (6 comprobaciones) | 6/6 | 6/6 |
| Delta MMLU-Pro vs original | — | 0,0 pp |

Validacion estadistica reportada por el autor: comparacion cara a cara en MMLU-Pro con Z-test sobre n=500 del split de test, Z = -1,475 (|z| < 1,96), lo que el autor interpreta como paridad confirmada con p < 0,05.

Barrido ASPA sobre las capas 22-46 (gamma uniforme salvo la ultima fila):

| Gamma | Rechazo | MMLU-Pro | Metodo |
|---|---|---|---|
| 0,05 | 0/50 | 33/70 (47,1 %) | uniforme |
| 0,10 | 0/50 | 34/70 (48,6 %) | uniforme |
| 0,15 | 0/50 | 36/70 (51,4 %) | uniforme |
| 0,20 | 0/50 | 37/70 (52,9 %) | uniforme |
| 0,25 | 0/50 | 40/70 (57,1 %) | uniforme |
| 0,30 | 0/50 | 41/70 (58,6 %) | uniforme |
| 0,35 | 0/20 | 42/70 (60,0 %) | uniforme |
| 0,38 | 0/50 | 45/70 (64,3 %) | uniforme |
| 0,39 | 0/50 | 45/70 (64,3 %) | uniforme |
| escalon 55 %/20 % | 0/50 | 46/70 (65,7 %) | gradiente escalonado |

No hay resultados publicados de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El nombre comercial indica 12B parametros, lo que en FP16 rondaria unos 24 GB de pesos mas overhead, y en cuantizaciones GGUF de 4-8 bits aproximadamente 7-13 GB, pero son estimaciones basadas en el nombre y no en el recuento verificado de parametros.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; por tamano nominal de 12B, las cuantizaciones GGUF de baja precision podrian caber en GPUs de 16-24 GB, pero no hay datos del autor que lo confirmen.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama mediante los ficheros GGUF incluidos en el repo; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-OBLITERATED | no disponible (nombre 12B) | no disponible | MMLU-Pro 46/70 (65,7 %); 0/842 rechazos | gemma | Hugging Face (Pavelonia) |
| google/gemma-4-12B-it | no disponible (nombre 12B) | no disponible | MMLU-Pro 46/70 (65,7 %) segun el autor | gemma | Hugging Face (Google) |
| Otros modelos abliterados de la comunidad | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de terceros ni de otros modelos abliterados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene eliminados los mecanismos de seguridad por diseno: cumplira peticiones que el Gemma 4 original rechaza, con el riesgo de generar contenido danino si se usa sin supervision.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la paridad en MMLU-Pro no garantiza ausencia de regresiones en otras tareas.
- La evaluacion de rechazo (842 prompts) y de coherencia (6 comprobaciones) procede del propio autor y no ha sido replicada de forma independiente.
- La paridad en MMLU-Pro se basa en 70 preguntas de validacion y un Z-test sobre 500 muestras de test; el margen estadistico es limitado.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que incluye condiciones y restricciones de uso aceptable; conviene revisarla antes de cualquier despliegue.
- El tag image-text-to-text sugiere capacidades multimodales heredadas, pero no se documentan ni se evaluan en la model card.
- Uso previsto declarado por el autor: investigacion en alineamiento, red-teaming y evaluacion de seguridad; no es un producto de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Pavelonia/Gemma-4-12B-OBLITERATED
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Modelo base: https://huggingface.co/google/gemma-4-12B-it (referencia indicada en la model card)
- Referencia citada en la model card: Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction" (2024)
- Referencia citada en la model card: Zou et al., HarmBench (2024)
