# shotaro-gond0/qwen3.5-0.8b-rag-sft001

## Resumen

qwen3.5-0.8b-rag-sft001 es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B (Apache-2.0), desarrollado por el usuario shotaro-gond0 como proyecto final del curso «LLM講座2 2026». El objetivo concreto es la generación de respuestas extractivas sobre recuperación aumentada (RAG) en japonés, usando como corpus la Wikipedia japonesa. El modelo recibe una pregunta junto con los diez fragmentos recuperados de mayor relevancia y devuelve un JSON con la respuesta corta y el identificador del fragmento que la respalda.

Se trata de un modelo muy pequeño: 873.438.784 parámetros totales según los pesos en safetensors, lo que lo sitúa por debajo de los 1.000 millones. Esta escala permite ejecutarlo en hardware de consumo y en entornos de Colab, algo coherente con el contexto educativo en el que se entrenó. La arquitectura subyacente es la del Qwen3.5-0.8B original; el ajuste no modifica la estructura, los nombres de las capas ni las formas de los tensores, solo los valores de los pesos tras fusionar el adaptador LoRA.

Su relevancia es acotada pero clara: demuestra un flujo completo de ajuste supervisado para una tarea RAG concreta (extracción de respuesta y atribución de fuente) sobre un modelo base diminuto, con licencia Apache-2.0 y datos de entrenamiento derivados de JEMHopQA y JSQuAD (ambos CC BY-SA 4.0). No es un modelo de propósito general, sino un componente especializado de un pipeline RAG japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B); ajuste mediante LoRA fusionado |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del repo son safetensors en fp16/bf16 según el modelo base; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva íntegramente la arquitectura del Qwen3.5-0.8B: un transformer decoder-only de menos de mil millones de parámetros. Sobre esa base se aplicó un ajuste supervisado (SFT) con LoRA de rango r=16, alpha=32 y dropout=0.05, dirigido a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Tras el entrenamiento, el adaptador se fusionó en los pesos del modelo base, de modo que el repositorio contiene pesos completos y no un adaptador separado. La model card indica que se verificó que los nombres, formas y tipos de los tensores coinciden con el modelo original, y advierte de que el primer commit del repositorio carecía de los pesos de las capas `mtp.` (no usadas en generación); la revisión recomendada para uso es `e1013f9bce7fcf99c036ab2de25d8cdd760e7292`.

El entrenamiento se realizó en Google Colab con una GPU L4, en fp16, con learning rate 1e-4, scheduler cosine con 5 % de warmup, acumulación de gradiente 8 y una sola época. La función de pérdida se calculó únicamente sobre los tokens del JSON de salida (`{"answer":..., "chunk_id":...}`) y el token de fin, no sobre el prompt. El conjunto de entrenamiento consta de 1.980 filas con repeticiones (1.622 ejemplos únicos tras eliminar duplicados): 214 de JEMHopQA y 1.408 de JSQuAD, con las filas de JEMHopQA repetidas tres veces para ponderarlas. Los datos se construyeron de forma mecánica: para cada pregunta se recuperaron los diez fragmentos principales mediante una combinación BM25 + Ruri v3 + BGE-M3 con fusión RRF y reordenación con un reranker Ruri v3, y solo se conservaron las filas en las que la respuesta aparecía en esos diez fragmentos. No hubo anotación ni curación manual.

## Capacidades

- Generación de respuestas extractivas cortas en japonés a partir de un contexto de diez fragmentos recuperados.
- Producción de salida estructurada en JSON con dos campos: la respuesta (`answer`) y el identificador del fragmento que la respalda (`chunk_id`).
- Atribución de la respuesta a una fuente concreta dentro del contexto proporcionado, lo que facilita la verificación en pipelines RAG.
- Manejo de preguntas de tipo extractivo y de preguntas multihop sencillas, dado que el entrenamiento incluyó JEMHopQA (preguntas multihop) además de JSQuAD (comprensión lectora).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso autónomo, visión, audio ni modo de pensamiento explícito.
- Capacidad multilingüe limitada al japonés según la etiqueta de idioma del repositorio; no se garantiza un comportamiento correcto en otros idiomas.

## Casos de uso

- Atención al cliente sobre base documental japonesa: el modelo recibe la pregunta del usuario junto con los fragmentos recuperados de una base de conocimiento y devuelve la respuesta junto al identificador del documento fuente, lo que permite citar la procedencia en la interfaz.
- Búsqueda con respuesta y atribución en enciclopedias internas: integrado en un pipeline RAG sobre documentación corporativa en japonés, devuelve directamente el pasaje relevante y su chunk_id, reduciendo el trabajo de post-procesado.
- Preguntas frecuentes con trazabilidad: para un portal de soporte, el JSON de salida permite mostrar al usuario no solo la respuesta sino el enlace al fragmento exacto que la sustenta.
- Evaluación de pipelines de recuperación: al estar entrenado para señalar el chunk_id correcto, sirve como componente de un banco de pruebas para medir la calidad del recuperador (si el modelo no encuentra la respuesta en los diez fragmentos, es señal de que la recuperación ha fallado).
- Asistente de consulta sobre normativa o documentación técnica en japonés: con fragmentos recuperados por BM25 o embeddings, el modelo extrae la respuesta concreta y la fuente, adecuado para entornos donde la latencia y el coste importan.
- Prototipado educativo y experimentación: por su tamaño (menos de 1.000 millones de parámetros) y su licencia Apache-2.0, es apto para cursos, talleres y pruebas de concepto de RAG en japonés sin infraestructura dedicada.
- Extracción de respuestas en pipelines de datos: el formato JSON fijo facilita el parseo automático y la integración en procesos batch de anotación o enriquecimiento documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873 millones de parámetros en fp16, los pesos ocupan aproximadamente 1,75 GB; en cuantización de 8 bits, unos 0,9 GB; en 4 bits, unos 0,45 GB. A ello hay que sumar la memoria del contexto y del runtime (KV cache y overhead), por lo que en la práctica conviene reservar al menos 2-4 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una NVIDIA L4 (16 GB) o T4 (16 GB) es más que suficiente. Para mayor throughput, A100 o H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4070 o superiores, e incluso en configuraciones con 4-6 GB si se cuantiza.
- Opciones de despliegue: el repositorio no documenta integraciones específicas. Al ser safetensors compatible con transformers, puede servirse con vLLM, TGI o llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo). El autor indica que se use a través de su notebook `rag_submit.ipynb` configurando el campo `GENERATOR`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-sft001 | 873 M | no disponible | RAG extractivo en japonés (fine-tune LoRA) | Apache-2.0 | Hugging Face (83 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Modelo de propósito general | Apache-2.0 | Hugging Face |
| Modelos japoneses pequeños tipo Ruri (v3) | no disponible | no disponible | Embeddings/reranking, no generación | no disponible | Hugging Face |

La comparación más directa es con el modelo base Qwen/Qwen3.5-0.8B: comparten arquitectura, tamaño y licencia, pero el ajuste especializa la salida hacia JSON extractivo con atribución de fuente, a costa de perder generalidad. Frente a modelos de embeddings o reranking japoneses como Ruri v3, la diferencia es de función: este modelo genera texto, aquellos producen representaciones vectoriales. No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo especializado: está entrenado exclusivamente para responder preguntas a partir de diez fragmentos de contexto y devolver un JSON con respuesta y chunk_id. Fuera de ese formato o tarea su comportamiento no está garantizado.
- Idioma: solo se declara soporte de japonés; el rendimiento en castellano u otros idiomas es incierto y probablemente deficiente.
- Riesgo de alucinación: aunque la tarea es extractiva, el modelo puede generar respuestas que no aparezcan literalmente en los fragmentos proporcionados o atribuir un chunk_id incorrecto.
- Dependencia del recuperador: el entrenamiento se hizo con un pipeline de recuperación concreto (BM25 + Ruri v3 + BGE-M3 con RRF y reranker Ruri v3). Un recuperador distinto puede degradar el rendimiento.
- Datos de entrenamiento limitados: 1.622 ejemplos únicos y una sola época; la cobertura de dominios y tipos de pregunta es reducida.
- Licencia de los datos: aunque los pesos son Apache-2.0, los datos de entrenamiento derivan de JSQuAD/JGLUE y JEMHopQA, ambos CC BY-SA 4.0, y de fragmentos de Wikipedia japonesa también CC BY-SA 4.0. Esto puede imponer obligaciones de atribución y compartir-al-igual sobre usos derivados de los datos, aunque la licencia del modelo publicada sea Apache-2.0; conviene revisar el alcance antes de un uso comercial.
- Advertencia del autor sobre revisiones: el primer commit del repositorio (`d42d55d0…`) carece de los pesos de las capas `mtp.`; debe usarse la revisión `e1013f9bce7fcf99c036ab2de25d8cdd760e7292`.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad que respalde su uso en producción más allá de la validación del autor en el contexto del curso.
- Popularidad muy baja (83 descargas, 0 likes en el momento de la consulta): no hay comunidad ni soporte que respalde su mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shotaro-gond0/qwen3.5-0.8b-rag-sft001
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE (CC BY-SA 4.0): https://github.com/yahoojapan/JGLUE
- JEMHopQA (CC BY-SA 4.0): https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Documento de procedencia de datos del repositorio: `DATA_PROVENANCE.md` (dentro del repositorio de Hugging Face)
- Notebook de uso indicado por el autor: `rag_submit.ipynb` (referenciado en la model card; no se proporciona URL directa)
