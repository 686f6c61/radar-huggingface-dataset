# Safwat89/ai-lab-smollm2-135m

## Resumen

`Safwat89/ai-lab-smollm2-135m` es una exportación a ONNX de SmolLM2-135M, el modelo de lenguaje compacto de HuggingFaceTB con 135 millones de parámetros. El autor, Safwat89, publica esta conversión con un propósito muy concreto: servir de motor para una página web que visualiza el funcionamiento interno de un transformer en el navegador. No es un modelo nuevo ni un fine-tuning, sino el mismo SmolLM2-135M con los pesos linealizados cuantizados a 8 bits (bloque de 64) y la tabla de embeddings atados cuantizada a int8 por fila.

La diferencia clave respecto al original es que el grafo ONNX no solo devuelve los logits de siguiente token, sino también los pesos de atención, queries, keys, values, el flujo residual y las activaciones MLP de cada capa. Esa instrumentación lo hace adecuado para fines educativos, depuración de mecanismos de atención y experimentación sobre interpretabilidad, pero no para despliegues de producción que requieran máxima fidelidad numérica.

El modelo se distribuye bajo licencia Apache-2.0, ocupa unos 0,1 GB en el repositorio y se carga con `onnxruntime`. Al estar orientado a ejecución en navegador y a la inspección de capas, su público objetivo son desarrolladores que quieran entender cómo funciona un transformer por dentro más que quienes busquen el mejor rendimiento por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-135M) |
| Parametros totales | 135 millones (modelo base SmolLM2-135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 con bloque de 64 en pesos lineales; int8 por fila en embeddings atados |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (exportado para onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M, un transformer decoder-only denso de 135 millones de parámetros desarrollado por HuggingFaceTB. Esta ficha no aporta detalles propios sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO); esa información corresponde a la model card de `HuggingFaceTB/SmolLM2-135M`, no a esta exportación.

La innovación técnica de esta versión concreta está en la exportación ONNX: el grafo expone, además de los logits, las matrices de atención y las activaciones intermedias (queries, keys, values, flujo residual y salida de cada MLP) de todas las capas. Para reducir el tamaño del artefacto, los pesos lineales se cuantizan a int8 con bloques de 64 y la tabla de embeddings atados se cuantiza a int8 por fila. El script de generación es `tools/explorer-export/export.py`, según la model card. No se menciona decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto autorregresiva propia de un modelo de 135 millones de parámetros.
- Inspección de internals: el grafo ONNX devuelve pesos de atención, queries, keys, values, flujo residual y activaciones MLP por capa.
- Ejecución en navegador mediante `onnxruntime` (web), que es el caso de uso declarado por el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Visualización educativa de un transformer en el navegador: el grafo ONNX expone atención, Q/K/V, flujo residual y activaciones MLP por capa, lo que permite renderizar diagramas interactivos del funcionamiento interno sin backend.
- Enseñanza de mecanismos de atención: los pesos de atención por capa y cabeza se pueden extraer directamente del grafo para ilustrar cómo un modelo pequeño distribuye la atención sobre el contexto.
- Depuración de interpretabilidad: investigadores pueden analizar el flujo residual y las activaciones MLP de un modelo de 135M con coste computacional muy bajo.
- Prototipado de demos web sin servidor: al ejecutarse con `onnxruntime` en el navegador y ocupar 0,1 GB, encaja en aplicaciones estáticas que quieran mostrar generación de texto en cliente.
- Experimentos de cuantización: sirve como caso de estudio de cuantización int8 por bloques en pesos lineales y por fila en embeddings, comparando la salida frente al modelo original en fp32.
- Test de pipelines ONNX: útil para validar herramientas de exportación, carga y ejecución de grafos ONNX con múltiples salidas intermedias antes de aplicarlas a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB en ONNX int8; la inferencia cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente es suficiente, e incluso CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en CPU; el caso de uso declarado es ejecución en navegador.
- Opciones de despliegue: `onnxruntime` (Python y web) es la librería declarada; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Safwat89/ai-lab-smollm2-135m | 135M | no disponible | ONNX int8 con salidas intermedias | apache-2.0 | Exportación instrumentada para visualización |
| HuggingFaceTB/SmolLM2-135M | 135M | no disponible en esta ficha | safetensors (original) | apache-2.0 | Modelo base sin instrumentación |
| SmolLM2-360M | 360M | no disponible en esta ficha | safetensors | apache-2.0 | Variante mayor de la misma familia |

La comparativa se limita a la familia SmolLM2 porque la información disponible no incluye datos de contexto ni benchmarks de los modelos alternativos; no se dispone de cifras de rendimiento para contrastar.

## Limitaciones y advertencias

- Al derivar de un modelo de 135 millones de parámetros, la calidad de generación y el conocimiento factual son limitados frente a modelos de mayor tamaño.
- La cuantización int8 por bloques y por fila introduce error numérico respecto al SmolLM2-135M original; no es adecuada para tareas que exijan máxima fidelidad.
- El propósito declarado es la visualización de internals en navegador; no hay evidencia de validación para uso en producción.
- No se documentan idiomas soportados ni longitud de contexto en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones específicas para esta exportación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y esta exportación no incluyen garantías ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay señales de uso comunitario ni mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Safwat89/ai-lab-smollm2-135m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
