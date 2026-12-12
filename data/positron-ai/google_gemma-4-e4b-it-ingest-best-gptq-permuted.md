# positron-ai/google_gemma-4-E4B-it-ingest-best-gptq-permuted

## Resumen
Este repositorio contiene una compilación cuantizada de google/gemma-4-E4B-it, un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Google. La cuantización la firma Positron AI, que aplica GPTQ de 4 bits sobre los pesos del modelo base para reducir el espacio en disco y los requisitos de memoria durante la inferencia. El resultado es un artefacto de 13,0 GB con 7.941.100.874 parámetros almacenados, listo para cargarse con transformers.

El modelo base pertenece a la familia Gemma 4 en su variante E4B orientada a instrucciones, con soporte para generación de texto y procesamiento de imágenes junto a texto. Esta build concreta no añade capacidades nuevas: su interés es práctico, ya que permite desplegar el modelo en hardware más modesto que la versión original en precisión completa, manteniendo el mismo pipeline de generación de texto y conversación.

La relevancia de esta ficha radica en que la model card del autor es deliberadamente mínima: publica los parámetros de cuantización y el procedimiento, pero no ofrece métricas de calidad, idiomas ni detalles de arquitectura. Todo lo que se puede afirmar con rigor procede de los metadatos del repositorio y del modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (image-text-to-text) según el modelo base google/gemma-4-E4B-it; detalles internos no disponibles |
| Parametros totales | 7.941.100.874 (pesos almacenados en safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits, grupo de 64, simétrica, con desc_act activado, activaciones sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a los términos de Gemma 4 de Google) |
| Formato de pesos | safetensors (repo de 13,0 GB) |

## Arquitectura y entrenamiento
La arquitectura corresponde al modelo base google/gemma-4-E4B-it, un transformer multimodal de Google orientado a instrucciones y a tareas image-text-to-text. La model card de esta build no describe capas, atención, número de tokens de entrenamiento ni fases de alineación (RLHF/DPO), por lo que esos datos deben consultarse en la ficha del modelo original, no disponible en la información proporcionada.

La innovación técnica de este artefacto es exclusivamente la cuantización: GPTQ sobre pesos a 4 bits con grupo de 64, cuantización simétrica, orden de activaciones con desc_act y damp del 0,05 %. El calibrado se realizó con el dataset calib-gemma4-think-4096, aplicando la plantilla de chat a las filas de mensajes, con 128 muestras de 4096 tokens de longitud. La cadena de herramientas empleada fue GPTQModel 7.12.2, transformers 5.16.1, torch 2.10.0 y CUDA 12.8. No se documenta el origen de precisión ni el runtime objetivo.

## Capacidades
- Generación de texto conversacional y de instrucciones, heredadas del modelo base E4B-it.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), según los tags del repositorio.
- Integración con transformers como librería principal de carga.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento o thinking: la model card solo menciona el dataset de calibración con la etiqueta think; no se confirma una capacidad de thinking en esta build.

## Casos de uso
- Despliegue de un asistente conversacional multimodal en servidores con GPU de memoria limitada: la versión GPTQ de 4 bits reduce la huella de pesos frente al modelo original, lo que permite servir conversaciones de texto e imagen en una sola GPU de gama profesional.
- Prototipado de aplicaciones de visión y lenguaje: al cargarse con transformers y aceptar entradas image-text, sirve para validar flujos de descripción de imágenes, extracción de información de capturas o preguntas sobre documentos escaneados antes de invertir en infraestructura mayor.
- Evaluación comparativa de cuantizaciones: el repositorio está pensado explícitamente para compararse con el modelo original y con otros formatos cuantizados, de modo que resulta útil en un banco de pruebas interno que mida la degradación de calidad antes de adoptar GPTQ en producción.
- Generación de texto en pipelines por lotes: con 7.941 millones de parámetros almacenados y pesos de 4 bits, encaja en tareas de resumen, clasificación o redacción masiva donde el coste por token y la memoria importan más que la precisión absoluta.
- Base para ajuste fino ligero o destilación: al ser un artefacto cuantizado, se usaría como referencia de inferencia y no como punto de partida para entrenamiento, pero sirve para generar datos sintéticos o evaluar candidatos en un proceso de selección de modelos.
- Entornos de demostración y notebooks: el tamaño del repositorio (13,0 GB) y el formato safetensors facilitan su carga en instancias de GPU alquiladas para demos, sin necesidad de infraestructura de precisión completa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica expresamente que no reporta métricas de rendimiento ni de calidad (ni KL-divergence, ni exactitud, ni perplejidad) y que las validaciones se gestionan internamente en Positron AI.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 13,0 GB en pesos de 4 bits; con overhead de activaciones y caché KV, un despliegue realista requiere del orden de 14-18 GB de VRAM, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una GPU profesional de 24 GB o más es el punto de partida razonable.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas de 24 GB (por ejemplo, RTX 4090) si el runtime y el contexto lo permiten, pero no hay confirmación del autor.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/google_gemma-4-E4B-it-ingest-best-gptq-permuted | 7.941.100.874 | no disponible | GPTQ 4 bits | apache-2.0 | Hugging Face, 691 descargas |
| google/gemma-4-E4B-it (modelo base) | no disponible en esta ficha | no disponible | precisión original | términos Gemma 4 | Hugging Face |
| Otras builds cuantizadas de Gemma 4 E4B-it | no disponible | no disponible | no disponible | según autor | no disponible |

No se dispone de datos de rendimiento de ninguna de las alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias
- La model card no publica métricas de calidad: no hay evidencia de cuánto degrada la cuantización GPTQ 4 bits respecto al modelo original.
- Sesgos conocidos: no disponibles; deben evaluarse en el modelo base, ya que la cuantización no los corrige.
- Riesgo de alucinación: inherente al modelo base y no cuantificado en esta build.
- Idiomas y longitud de contexto: no documentados, lo que impide garantizar cobertura lingüística o ventanas largas en producción.
- Licencia: el repositorio declara apache-2.0, pero enlaza a los términos de Gemma 4 de Google; conviene verificar las restricciones de uso comercial del modelo base antes de desplegarlo.
- El autor indica que el artefacto debe compararse con el original y con otros formatos antes de su uso en producción; no se documenta el runtime ni el hardware objetivo.
- La fecha de creación del repositorio (2026-09-25) es anterior a la fecha de publicación declarada en la model card (2026-12-11), una inconsistencia menor a tener en cuenta al rastrear la procedencia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/positron-ai/google_gemma-4-E4B-it-ingest-best-gptq-permuted
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
