# tobiaswuerth/sift-multilingual-reranker-base

## Resumen

`sift-multilingual-reranker-base` es un paquete de pesos en formato ONNX del modelo de reranking `Horizon-Labs/multilingual-reranker-base`, empaquetado por el autor `tobiaswuerth` para su uso dentro de [sift](https://github.com/tobiaswuerth/sift), un motor de búsqueda local. No es un modelo entrenado desde cero: el packer lee los pesos publicados del modelo base (revisión `c042e782046f935509a3caf6d70867c3d758427c`) y los reescribe como grafos ONNX, sin entrenamiento adicional.

La tarea del modelo es `text-ranking`: puntúa la relevancia de un pasaje respecto a una consulta, lo que lo hace útil como etapa de reranking en pipelines de recuperación (RAG, búsqueda documental, motores híbridos). El paquete incluye un grafo para CPU con pesos en 32 bits y otro para GPU con pesos en 16 bits, además de un `reference.bin` con salidas de referencia para validar cada carga.

Su relevancia práctica es de infraestructura más que de investigación: ofrece una distribución reproducible y verificable por checksum del reranker base, con un contrato de entradas/salidas definido en `package.json` y una ventana máxima de 512 tokens. El repositorio ocupa 1.9 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal transformer de reranking (arquitectura concreta del modelo base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrada máxima declarada en `package.json`) |
| Tipos de cuantizacion | FP32 (grafo CPU) y FP16 (grafo GPU, con escalado entre capas y última normalización en FP32) |
| Idiomas soportados | no disponible (el nombre del modelo base indica multilingüe, sin lista publicada) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`graphs.cpu/`, `graphs.gpu/`), más `tokenizer.json`, `package.json` y `reference.bin` |

## Arquitectura y entrenamiento

El paquete no introduce ningún entrenamiento nuevo: los pesos proceden íntegramente de `Horizon-Labs/multilingual-reranker-base` en la revisión `c042e782046f935509a3caf6d70867c3d758427c`. El packer de sift los convierte a grafos ONNX ejecutables con ONNX Runtime. El grafo de GPU aplica conversión a 16 bits con escalado para mantener los valores entre capas dentro de rango y conserva la última normalización en 32 bits, una decisión habitual para preservar estabilidad numérica en la capa de salida.

La arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención, datos de entrenamiento, uso de RLHF/DPO) no está documentada en la información disponible. El contrato de ejecución sí está definido: `package.json` declara el tipo `ranking`, entradas de hasta 512 tokens y los nombres de entradas y salidas del grafo. Además, `reference.bin` contiene entradas de prueba junto con las salidas del grafo de 32 bits, de modo que cada carga del modelo se valida contra esas referencias. El paquete se identifica por el hash de su contenido: `f4e5dfe1c2c4a1b833f71053c5f888129346c23adcf70ad7ab2f90d17f4bcbd0`.

## Capacidades

- Puntuación de relevancia consulta-pasaje (text-ranking), orientada a reranking de resultados de búsqueda.
- Ejecución en CPU mediante ONNX Runtime con el grafo FP32.
- Ejecución en GPU mediante ONNX Runtime con el grafo FP16.
- Verificación de integridad por checksum y validación de salidas contra `reference.bin` en cada carga.
- Tokenizador incluido (`tokenizer.json`) tal como se publicó en el modelo base.
- Capacidad multilingüe inferida del nombre del modelo base, sin lista de idiomas publicada.
- No disponible: tool calling, modo agente, generación de texto libre, visión, audio o modo de razonamiento extendido. Es un modelo de ranking, no un modelo generativo.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial (BM25, búsqueda vectorial), el modelo puntúa cada pasaje candidato frente a la consulta del usuario y reordena los resultados antes de pasarlos al generador. Su ventana de 512 tokens encaja con fragmentos típicos de chunking.
- Búsqueda local en escritorio: integrado en sift como motor de búsqueda offline, el modelo permite ordenar documentos locales sin depender de servicios en la nube, ejecutándose en CPU o GPU según el grafo seleccionado.
- Búsqueda documental empresarial: como etapa de refinamiento sobre índices internos, mejora la precisión de los primeros resultados en corpus multilingües, con la ventaja de una licencia Apache-2.0 sin restricciones comerciales.
- Sistemas de preguntas y respuestas extractivas: seleccionar el pasaje más relevante de un conjunto recuperado antes de extraer la respuesta, reduciendo el contexto enviado a etapas posteriores.
- Filtrado de candidatos en motores de recomendación de contenido textual: puntuar títulos, descripciones o resúmenes frente a una consulta o perfil para ordenar la lista final.
- Evaluación reproducible de pipelines de recuperación: el `reference.bin` y el hash de contenido permiten verificar que una instalación produce exactamente las mismas puntuaciones que la referencia de 32 bits, útil en tests de regresión de infraestructura.
- Despliegue en entornos con requisitos de auditoría: la verificación por checksum de cada fichero y la validación de salidas en cada carga facilitan el cumplimiento en entornos regulados donde se exige trazabilidad de los artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión al no conocerse el número de parámetros del modelo base. El repositorio completo ocupa 1.9 GB, lo que da una cota superior del orden de magnitud para los pesos en FP32; el grafo GPU en FP16 reduce esa cifra aproximadamente a la mitad.
- GPU recomendadas: no disponible. Al ser un modelo de reranking de tamaño moderado (repo de 1.9 GB), es previsible que quepa en GPUs de consumo como RTX 3060/4070/4090, pero no hay datos publicados que lo confirmen.
- CPU: el paquete incluye un grafo FP32 específico para CPU, por lo que la inferencia sin GPU es un escenario soportado por diseño.
- Opciones de despliegue: ONNX Runtime (vía sift o directamente); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tarea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sift-multilingual-reranker-base (este) | no disponible | 512 tokens | Reranking (ONNX) | Apache-2.0 | Hugging Face, empaquetado para sift |
| Horizon-Labs/multilingual-reranker-base | no disponible | no disponible | Reranking | Apache-2.0 | Hugging Face (modelo base) |
| Otras alternativas de reranking multilingüe | no disponible | no disponible | Reranking | no disponible | no disponible |

La única comparación documentada es con su propio modelo base, del que este paquete es una conversión a ONNX sin cambios en los pesos. No se dispone de información sobre modelos comparables adicionales en el material proporcionado.

## Limitaciones y advertencias

- Es un modelo de ranking, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Ventana máxima de 512 tokens: los pasajes más largos deben truncarse o dividirse, lo que puede perder información relevante.
- No hay lista de idiomas publicada; la naturaleza multilingüe se infiere del nombre del modelo base y no está verificada en la documentación disponible.
- El grafo GPU usa FP16 con escalado; aunque se conserva la última normalización en FP32, puede haber diferencias numéricas menores frente al grafo FP32, que es el que genera `reference.bin`.
- El repositorio no está afiliado ni respaldado por el publicador del modelo base, según indica la propia model card.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación de avisos (`LICENSE` y `NOTICE` se incluyen sin cambios).
- Riesgo de sesgo y alucinación: no evaluado en la información disponible; al ser un modelo de puntuación, el riesgo de alucinación se manifiesta como rankings erróneos más que como texto inventado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tobiaswuerth/sift-multilingual-reranker-base
- Modelo base: https://huggingface.co/Horizon-Labs/multilingual-reranker-base
- Proyecto sift: https://github.com/tobiaswuerth/sift
