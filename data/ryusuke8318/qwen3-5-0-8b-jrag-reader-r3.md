# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r3

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r3 es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318 y publicado en Hugging Face. Su propósito es actuar como "lector" (reader) dentro de un pipeline de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés: recibe una pregunta junto con el contexto recuperado y devuelve una respuesta estructurada en JSON con los campos `answer` y `chunk_id`. El modelo está orientado exclusivamente al idioma japonés y se distribuye bajo licencia Apache 2.0.

Se trata de un modelo compacto de aproximadamente 873 millones de parámetros (según los pesos en safetensors), lo que lo sitúa en la gama de modelos pequeños desplegables en hardware de consumo. El ajuste se realizó sobre 5.480 ejemplos construidos a partir de los conjuntos de entrenamiento de JSQuAD y JEMHopQA, combinando preguntas y respuestas con el contexto de recuperación en el mismo formato que el prompt de envío de un cuaderno de competición. No se utilizaron los ficheros de preguntas de la competición para el entrenamiento.

Su relevancia radica en dos factores: por un lado, demuestra un patrón de especialización muy concreto (lectura extractiva con citación de fragmento) sobre un modelo base pequeño y abierto; por otro, la salida JSON con identificador de fragmento facilita la integración en sistemas RAG que necesitan trazabilidad de la fuente. El número de descargas (56) y la ausencia de "likes" indican que es un modelo de nicho, orientado a un caso de uso específico más que a adopción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino LoRA con fusión de pesos |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 con aproximadamente 873 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA de rango 32, tasa de aprendizaje 1e-4, dos épocas y precisión bf16, tras lo cual los pesos del adaptador se fusionaron en el modelo final. No se especifican en la información disponible detalles sobre la arquitectura interna del base (número de capas, dimensiones ocultas, mecanismo de atención) ni sobre si incorpora innovaciones como decodificación especulativa o atención lineal.

El conjunto de entrenamiento consta de 5.480 ejemplos generados a partir de los splits de entrenamiento de JSQuAD (JGLUE) y JEMHopQA, ambos bajo licencia CC BY-SA 4.0. Cada ejemplo combina una pregunta y su respuesta con el contexto de recuperación, en el mismo formato que el `answer_prompt` del cuaderno de envío. El autor indica que la transformación fue mecánica (filtrado y reformateo) sin corrección manual del contenido, y que no se emplearon los ficheros de preguntas de la competición. No se menciona el uso de RLHF, DPO ni otras fases de alineación posteriores al ajuste supervisado.

## Capacidades

- Generación de respuestas extractivas en japonés a partir de un contexto recuperado, en formato JSON con los campos `answer` y `chunk_id`.
- Citación del fragmento fuente mediante `chunk_id`, lo que permite trazabilidad dentro de un pipeline RAG.
- Comprensión lectora sobre pasajes de Wikipedia en japonés, incluyendo preguntas de tipo extractivo (JSQuAD) y preguntas multi-salto (JEMHopQA).
- Seguimiento de un formato de prompt específico (`answer_prompt`) definido por el autor para el envío.
- Generación de texto conversacional heredada del modelo base (pipeline `text-generation`, tag `conversational`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso agéntico, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Lectura extractiva en pipelines RAG sobre Wikipedia japonesa: el modelo recibe la pregunta y los fragmentos recuperados y devuelve la respuesta junto con el `chunk_id` del fragmento utilizado, lo que permite auditar la fuente de cada respuesta.
- Sistemas de preguntas y respuestas documentales en japonés: adecuado para corpus con estructura de pasajes, donde se necesita una respuesta corta y localizada en lugar de una síntesis libre.
- Preguntas multi-salto sobre entidades japonesas: el ajuste con JEMHopQA lo orienta a preguntas que requieren combinar información de varios fragmentos recuperados.
- Prototipado rápido de asistentes de consulta interna: su tamaño (menos de 1.000 millones de parámetros) permite desplegarlo en una sola GPU de consumo para pruebas y demos.
- Evaluación de pipelines de recuperación: al devolver el `chunk_id` seleccionado, sirve para medir si el retriever aporta el fragmento correcto y para depurar la fase de recuperación de forma aislada.
- Filtrado y verificación de respuestas en un sistema mayor: puede usarse como componente de lectura dentro de una arquitectura con un modelo generador más grande, encargándose de la extracción y citación mientras otro modelo redacta.
- Experimentación académica sobre ajuste LoRA en modelos pequeños para tareas de comprensión lectora en japonés: la configuración (rango 32, 1e-4, 2 épocas, bf16) está documentada y es reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,8 GB solo para pesos (873 millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 2-3 GB en función de la longitud de contexto.
- En cuantización de 8 bits, la huella de pesos se reduce a menos de 1 GB; en 4 bits, a unos 0,5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o más de VRAM debería poder ejecutarlo en bf16 para contextos moderados; GPU de datacenter (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, así como en GPUs integradas con suficiente memoria compartida, aunque no se aportan medidas verificadas.
- Opciones de despliegue: al estar en safetensors, es compatible con Transformers, vLLM y TGI; para llama.cpp u Ollama sería necesario convertir los pesos a GGUF, conversión que no se distribuye en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r3 | 873 M | no disponible | ja | apache-2.0 | Lector RAG especializado en japonés |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingüe (no detallado) | apache-2.0 | Modelo generalista |
| Modelos lectores RAG en japonés de tamaño similar | no disponible | no disponible | ja | no disponible | no disponible |

La comparación más directa es con el propio modelo base Qwen/Qwen3.5-0.8B: el ajuste sacrifica generalidad a cambio de un formato de salida JSON específico y de un sesgo hacia la lectura extractiva en japonés. No se dispone de datos de benchmarks que permitan comparar su rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para un formato de prompt concreto (`answer_prompt`) y una tarea concreta (lectura RAG en japonés); su uso fuera de ese esquema puede degradar la calidad de forma notable.
- Idiomas: solo se declara japonés; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas no sustentadas en el contexto recuperado o asignar un `chunk_id` incorrecto; el campo de citación no garantiza por sí mismo la fidelidad.
- Datos de entrenamiento: construidos a partir de JSQuAD y JEMHopQA (CC BY-SA 4.0); aunque el modelo se distribuye como Apache 2.0, conviene revisar las obligaciones de atribución y compartir-igual de las fuentes de datos si se redistribuye o se usa comercialmente.
- Sin benchmarks publicados: no hay métricas verificables de exactitud, F1 ni latencia, lo que dificulta estimar su calidad en producción.
- Longitud de contexto no documentada: se desconoce cuántos tokens de contexto recuperado admite de forma fiable.
- Ausencia de datos sobre sesgos: no se documentan evaluaciones de sesgo, toxicidad ni robustez.
- Adopción muy baja (56 descargas, 0 likes) y fecha de creación reciente en el momento de la consulta: no hay retroalimentación de la comunidad que valide su comportamiento.
- No se distribuyen cuantizaciones GGUF ni otros formatos optimizados, lo que añade trabajo de conversión para despliegues en CPU o en llama.cpp/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
