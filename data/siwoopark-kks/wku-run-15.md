# SiwooPark-kks/wku-run-15

## Resumen

wku-run-15 es un ajuste fino (LoRA) de Qwen/Qwen2.5-0.5B-Instruct desarrollado por el usuario SiwooPark-kks, orientado a responder preguntas sobre la Universidad Wonkwang (Corea del Sur) en un formato JSON estricto con tres claves (`answers`, `sources`, `abstain`). El modelo no es un asistente conversacional general: está diseñado para funcionar dentro de un arnés específico (`src/student_bot`) que envía una instrucción de sistema y documentos de referencia recuperados, y el modelo debe devolver respuestas breves basadas en esos documentos.

El ajuste se realizó mediante LoRA (rank 16 sobre 7 capas lineales) sobre el modelo base Qwen2.5-0.5B-Instruct, con 92 ejemplos de entrenamiento (51 de tipo fact, 19 composite y 22 unknown) durante 3 épocas (69 pasos), con una tasa de aprendizaje de 0.0002 y una pérdida media de 0.0800. Tras el entrenamiento, el adaptador se fusionó con el modelo base y se convirtió a GGUF en precisión f16, con un tamaño de archivo de 994 MB.

Su relevancia es limitada y muy específica: se trata de un artefacto académico (un trabajo de fin de curso) que demuestra un pipeline completo de ajuste fino con LoRA, evaluación con un grader propio (83.00/100 en validación, 93.50/100 en el conjunto público de 20 preguntas) y despliegue en Ollama (versión 0.40.22). No está pensado para uso general ni para producción fuera de su dominio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct; no se detalla en la model card) |
| Parámetros totales | No disponible (el modelo base Qwen2.5-0.5B-Instruct tiene 0.5B, pero la model card no lo confirma para este ajuste) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF en f16 (994 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Coreano (`ko`) según la model card; el modelo base soporta más idiomas, pero el ajuste está orientado al coreano |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`wku-run-15.gguf`, sha256 `85d71632635805e64f4d2c85b9d294581842a7b190232d0c88dadfe176df3249`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct (revisión `7ae557604adf67be50417f59c2c2f167def9a775`) y aplica un ajuste LoRA con rank 16 sobre 7 capas lineales. El adaptador se fusiona con el modelo base y se exporta a GGUF en f16. El entrenamiento se realizó durante 3 épocas (69 pasos) con tasa de aprendizaje 0.0002 en GPU CUDA, con una duración total de 356.6 segundos y una pérdida media de 0.0800.

El conjunto de entrenamiento consta de 92 preguntas (51 de tipo fact, 19 composite y 22 unknown), con 92 ejemplos utilizados y 0 excluidos. Las preguntas de validación y las 20 preguntas públicas se excluyen explícitamente del entrenamiento mediante comprobaciones en `uv run check` y `uv run train`. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación más allá del ajuste supervisado con LoRA. La innovación técnica destacable es el contrato de salida JSON con tres claves (`answers`, `sources`, `abstain`) y la capacidad de abstenerse cuando la respuesta no está en los documentos de referencia.

## Capacidades

- Generación de texto en coreano orientada a preguntas sobre la Universidad Wonkwang.
- Respuesta en formato JSON estricto con las claves `answers`, `sources` y `abstain`.
- Recuperación de fuentes: el modelo indica qué documentos de referencia respaldan cada respuesta.
- Abstención: el modelo está entrenado para responder "답변 불가" (no se puede responder) cuando la información no está en los documentos proporcionados.
- Manejo de preguntas de tipo fact (dato único), composite (varias respuestas) y unknown (sin respuesta en las fuentes).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).
- No es un modelo conversacional general: requiere la instrucción de sistema y los documentos de referencia del arnés para funcionar correctamente.

## Casos de uso

- Chatbot de información universitaria: el modelo responde preguntas sobre historia, ubicación, símbolos y servicios de la Universidad Wonkwang, devolviendo JSON con respuestas y fuentes. Es adecuado porque el ajuste LoRA está entrenado específicamente sobre 92 preguntas de este dominio y el contrato JSON permite integrarlo en un pipeline de recuperación aumentada (RAG).
- Evaluación académica de pipelines de ajuste fino: sirve como ejemplo reproducible de un flujo completo (LoRA, fusión, conversión a GGUF, despliegue en Ollama y evaluación con grader propio) para cursos de IA.
- Integración en arneses RAG: el modelo consume documentos recuperados (`wku-history`, `wku-location`, `wku-services`, `wku-symbols`, `wku-values`) y devuelve las fuentes utilizadas, lo que facilita la trazabilidad en sistemas de preguntas y respuestas.
- Despliegue ligero en local: al ser un GGUF f16 de 994 MB, puede ejecutarse en Ollama (versión 0.40.22 documentada) en equipos con recursos modestos, útil para demos y prototipos.
- Detección de preguntas sin respuesta: la clave `abstain` permite filtrar consultas fuera del corpus documental, aunque el modelo falla en algunos casos (por ejemplo, `valid-20` y `public-18`, donde respondió en lugar de abstenerse).
- Pruebas de robustez de contratos JSON: el modelo puede usarse para validar que un arnés de evaluación detecta correctamente errores de formato, fuentes incorrectas o respuestas inventadas.

## Benchmarks y rendimiento

La model card incluye resultados de evaluación con un grader propio de 100 puntos (semana 14). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Conjunto | Preguntas | Total | fact | composite | unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 83.00 | 83.33 | 90.00 | 75.00 |
| public | 20 | 93.50 | 98.33 | 97.50 | 75.00 |

Desglose de fallos en validación: 1 respuesta dada cuando debía abstenerse (`valid-20`, -5.00 en la media), 3 omisiones o respuestas innecesarias (`valid-06`, `valid-09`, `valid-15`, -11.33), y 2 fuentes omitidas o innecesarias (`valid-13`, `valid-15`, -0.67). En el conjunto público: 1 respuesta dada cuando debía abstenerse (`public-18`, -5.00) y 2 fuentes omitidas o innecesarias (`public-09`, `public-14`, -1.50). No hubo tiempos agotados, errores de ejecución ni errores de formato en ninguno de los dos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF f16 ocupa 994 MB; se necesita aproximadamente 1-2 GB de VRAM o RAM para cargar el modelo, más el espacio para el contexto y los documentos de referencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo base de 0.5B es muy ligero. No se documentan GPU específicas en la model card.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (por ejemplo, GTX 1060 6 GB, RTX 3060, RTX 4090) y también en CPU.
- Opciones de despliegue: Ollama (versión 0.40.22 documentada en la model card); al ser GGUF, también es compatible con llama.cpp y otros runners de GGUF. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo base Qwen2.5-0.5B-Instruct es un transformer de 0.5B parámetros con licencia Apache-2.0 y soporte multilingüe; wku-run-15 hereda esa arquitectura y licencia, pero está especializado en un dominio muy concreto (Universidad Wonkwang) y en un contrato JSON específico, por lo que no es directamente comparable con modelos de propósito general del mismo tamaño.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wku-run-15 | No disponible (base 0.5B) | No disponible | 83.00 valid / 93.50 public (grader propio) | Apache-2.0 | Hugging Face (GGUF) |
| Qwen2.5-0.5B-Instruct | 0.5B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Alternativas de 0.5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo conversacional general: requiere la instrucción de sistema y los documentos de referencia del arnés (`src/student_bot`) para responder en el formato JSON esperado.
- Riesgo de alucinación: el modelo respondió con datos inventados en preguntas de tipo unknown (`valid-20` respondió "1967" y `public-18` respondió "1946" cuando la respuesta correcta era abstenerse).
- Errores factuales documentados: en `valid-06` respondió "1953" en lugar de "1951"; en `valid-09` respondió "1971" en lugar de "1971년 12월 31일".
- Errores de fuentes: en `valid-13`, `valid-15`, `public-09` y `public-14` omitió o incluyó fuentes incorrectas.
- Limitación de idioma: el ajuste está orientado al coreano; no se documenta rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, permite uso comercial con las obligaciones de la licencia (incluir aviso de copyright y licencia).
- Caveat para producción: el modelo está entrenado sobre solo 92 preguntas de un dominio muy estrecho; no se recomienda su uso fuera de ese dominio sin un nuevo ajuste o evaluación.
- El tamaño del repositorio es de 1.0 GB y el archivo GGUF es de 994 MB; no se documentan cuantizaciones más pequeñas (Q4, Q8, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/SiwooPark-kks/wku-run-15
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
