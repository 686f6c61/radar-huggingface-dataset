# philipjohnbasile/Nonian-1.0

## Resumen

Nonian-1.0 es un artefacto de inferencia publicado por el desarrollador independiente philipjohnbasile bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de un ensamblaje de inferencia construido sobre Qwen/Qwen4-35B-A3B como modelo base, combinando una escala principal (el modelo base cuantizado en Q4_K_M), un editor de reflejos de 1.5B en 8 bits para MLX orientado a rellenos de código en línea, y una cabeza de borrador EAGLE3 de una capa para decodificación especulativa. Todo ello se sirve de forma co-residente en un único proceso de servidor nativo sobre Apple Silicon.

El objetivo declarado es ofrecer un runtime auditado para edición de código y asistencia de programación en hardware de Apple, con énfasis en paridad determinista de resultados (gates de paridad congelados) y en el rendimiento de decodificación especulativa. El repositorio incluye pesos en safetensors y GGUF, y la librería declarada es MLX.

La relevancia del artefacto es acotada: se trata de una publicación con cero descargas y un único "like" en el momento de la consulta, con benchmarks declarados por el autor y no verificados, medidos sobre un corpus privado no disjunto del entrenamiento. Debe evaluarse como una propuesta de empaquetado y despliegue, no como un avance de modelado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) heredada de Qwen4-35B-A3B, con cabeza de borrador EAGLE3 de una capa y editor de reflejos de 1.5B |
| Parámetros totales | 55.518.065.792 (según safetensors del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (escala principal), 8 bits (editor de reflejos MLX), GGUF e imatrix mencionados en tags |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen4-35B-A3B, que según los tags es una mezcla de expertos (mixture-of-experts). Sobre esa base, Nonian-1.0 añade dos componentes: un editor de reflejos de 1.5B en 8 bits ejecutado con MLX para rellenos de código en línea, y una cabeza de borrador EAGLE3 de una capa para decodificación especulativa. El conjunto se sirve co-residentemente en un único proceso nativo en Apple Silicon, con la escala principal cuantizada en Q4_K_M.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si hubo etapas de RLHF o DPO. La model card menciona un "Nonian Private Reserve Corpus" de solo Python, descrito como "reserve redraw, not train-disjoint", lo que implica que los datos de evaluación no son disjuntos del entrenamiento y que los resultados de paridad no constituyen una medida de generalización. La innovación técnica destacable es la integración de decodificación especulativa mediante EAGLE3 junto con un editor de reflejos separado, todo dentro de un mismo runtime.

## Capacidades

- Generación de texto y asistencia conversacional, heredadas del modelo base.
- Edición de código y rellenos en línea mediante el editor de reflejos de 1.5B.
- Asistencia de programación (coding-assistant) y edición de código (code-editing).
- Decodificación especulativa con cabeza EAGLE3 para acelerar la generación.
- Ejecución nativa en Apple Silicon mediante MLX, con soporte de llama.cpp y GGUF.
- Soporte de endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: el artefacto está diseñado para servirse en Apple Silicon con MLX, de modo que un desarrollador puede ejecutar el editor de reflejos y la escala principal en una sola máquina sin depender de la nube.
- Rellenos de código en línea en un IDE: el editor de reflejos de 1.5B en 8 bits está pensado para inserciones rápidas dentro de un editor, aprovechando su tamaño reducido para baja latencia.
- Aceleración de generación con decodificación especulativa: la cabeza EAGLE3 permite proponer tokens candidatos que la escala principal verifica, reduciendo el coste por token en flujos de autocompletado.
- Despliegue con llama.cpp y GGUF: los pesos en GGUF permiten integrar el modelo en pipelines existentes basados en llama.cpp para generación de texto en inglés.
- Servicio compatible con endpoints: el tag endpoints_compatible sugiere que puede exponerse tras una API compatible con clientes habituales, útil para prototipado de asistentes de código.
- Evaluación de paridad determinista: los gates de paridad congelados permiten usar el artefacto como banco de pruebas para verificar que una configuración de servidor reproduce resultados exactos sobre tareas de Python.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index, todos marcados como no verificados y medidos sobre un corpus privado de solo Python no disjunto del entrenamiento.

| Tarea | Métrica | Valor |
|---|---|---|
| Frozen Reserve Parity (Standard & Concurrent) | Exact Gaps Parity (fill, n=1000) | 100 |
| Frozen Reserve Parity (Standard & Concurrent) | Long-Prefix Pairs Parity (n=400 pares, 359 con donante distinto) | 100 |
| Frozen Reserve Parity (Standard & Concurrent) | Wiring Pairs Parity (n=418 pares, 389 con sufijo distinto) | 100 |
| Frozen Reserve Parity (Standard & Concurrent) | Stateful Cache Parity (n=1410 filas, 406 secuencias) | 100 |
| Frozen Reserve Parity (Standard & Concurrent) | Nonian Standard Frozen Parity Gates Passed (19/19) | 100 |
| Frozen Reserve Parity (Standard & Concurrent) | Nonian Concurrent Frozen Parity Gates Passed (21/21) | 100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card declara además un rendimiento de decodificación de 96,3 tok/s en modo cold-serve sobre Apple M5 Max de 128 GB.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 37,8 GB y la referencia de ejecución es un Apple M5 Max de 128 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max con 128 GB según la model card); no se documentan GPU NVIDIA.
- Cabe en GPU de consumo: no hay datos para GPU discretas; en Apple Silicon se apunta a equipos con memoria unificada amplia.
- Opciones de despliegue: MLX (librería declarada), llama.cpp y GGUF; endpoints compatibles.
- Latencia y throughput: 96,3 tok/s en decodificación cold-serve sobre M5 Max, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nonian-1.0 | 55.518.065.792 totales | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales (A3B) | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base es la más informativa: Nonian-1.0 declara 55.518.065.792 parámetros en safetensors frente a los 35B del nombre del base, diferencia atribuible al empaquetado de los componentes adicionales (editor de reflejos y cabeza EAGLE3) y a la cuantización. No se dispone de datos de rendimiento del base en la información proporcionada para comparar.

## Limitaciones y advertencias

- Los benchmarks declarados no están verificados y se midieron sobre un corpus privado no disjunto del entrenamiento, por lo que no miden generalización.
- El artefacto tiene cero descargas y un único "like": no hay evidencia de uso en producción ni validación independiente.
- El soporte de idiomas se limita al inglés según el campo de idiomas de la model card.
- No se documentan sesgos conocidos, riesgo de alucinación ni comportamiento fuera del corpus de Python.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B, no disponible en la información proporcionada.
- El diseño está orientado a Apple Silicon; el rendimiento en otras plataformas no está documentado.
- La documentación de la model card es fundamentalmente promocional y con formato HTML extenso, lo que dificulta extraer especificaciones técnicas verificables.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
