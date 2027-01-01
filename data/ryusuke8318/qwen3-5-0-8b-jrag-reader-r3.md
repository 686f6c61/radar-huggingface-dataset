# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r3

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r3 es un ajuste fino (LoRA mergeado) de Qwen/Qwen3.5-0.8B orientado a tareas de lectura extractiva en un pipeline de RAG sobre Wikipedia en japonés. Lo publica el usuario ryusuke8318 en Hugging Face y responde, dado un contexto de documentos recuperados y una pregunta, con un JSON que contiene la respuesta y el identificador del fragmento (`{"answer", "chunk_id"}`).

El modelo tiene 873.438.784 parámetros (aproximadamente 0,87 mil millones), se distribuye en formato safetensors bajo licencia Apache 2.0 y está etiquetado únicamente para japonés. Su propuesta diferencial no es la capacidad generalista, sino la especialización: se entrenó con 5.480 ejemplos construidos a partir de los conjuntos de entrenamiento de JSQuAD (JGLUE) y JEMHopQA, dos benchmarks de QA sobre Wikipedia japonesa, y devuelve siempre una respuesta estructurada que referencia el chunk utilizado.

Es relevante porque ejemplifica el patrón de modelos pequeños y especializados ("readers") que se integran como componente de recuperación-lectura en sistemas RAG, donde el coste de inferencia y la trazabilidad de la cita importan más que el conocimiento paramétrico. La ficha se apoya solo en los metadatos del Hub y la model card; no se dispone de información sobre la arquitectura interna ni de resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-0.8B, tag `qwen3_5`) |
| Parámetros totales | 873.438.784 (aproximadamente 0,87B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene safetensors en bf16 según el entrenamiento) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Metadatos adicionales del Hub: tamaño del repositorio 1,8 GB; pipeline `text-generation`; creado el 2026-11-07 y actualizado el 2026-12-27; 104 descargas y 0 likes.

## Arquitectura y entrenamiento

No se detalla la arquitectura del modelo subyacente en la model card; únicamente se indica que el modelo base es Qwen/Qwen3.5-0.8B, que se aplicó un ajuste con LoRA de rango 32 y que posteriormente se fusionaron los pesos (merge). Los hiperparámetros declarados son tasa de aprendizaje 1e-4, 2 épocas de entrenamiento y precisión bf16. No consta interés por técnicas como RLHF, DPO, decodificación especulativa o atención lineal, ni se informe del número de tokens vistos durante el entrenamiento.

El dataset de entrenamiento combina ejemplos con contexto recuperado construidos a partir de los splits de entrenamiento de JSQuAD (JGLUE) y JEMHopQA, ambos liberados bajo CC BY-SA 4.0 y centrados en Wikipedia en japonés, hasta un total de 5.480 ejemplos. El autor indica que la transformación consistió en convertir pregunta y respuesta al formato de aprendizaje y combinarlas con el contexto de los resultados de recuperación, sin revisión manual del contenido. El formato de entrada sigue el `answer_prompt` del notebook de envío y la salida esperada es el JSON `{"answer", "chunk_id"}`. Los chunks distribuidos, derivados de Wikipedia japonesa, también tienen licencia CC BY-SA 4.0.

## Capacidades

- Generación de texto orientada a respuestas extractivas sobre un contexto suministrado.
- Salida estructurada en JSON con dos campos: `answer` (texto de la respuesta) y `chunk_id` (referencia al fragmento del contexto).
- Lectura de contexto RAG: asume que el prompt incluye documentos o chunks recuperados y una pregunta del usuario.
- Capacidades conversacionales básicas: la etiqueta de pipeline en el Hub es `text-generation` y el tag `conversational` figura en los metadatos del repositorio.
- Idioma: japonés (etiqueta `ja`); no se declara soporte para otros idiomas.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Búsqueda de respuestas sobre Wikipedia japonesa: el modelo recibe los chunks recuperados por un buscador (por ejemplo, BM25 o búsqueda densa) y devuelve la respuesta junto con el `chunk_id` que la sustenta, lo que permite integrarlo como eslabón final de un pipeline RAG de dominio enciclopédico.
- Trazabilidad de citas en asistentes documentales: al emitir siempre `chunk_id`, la aplicación puede enlazar la respuesta a la fuente original y mostrar al usuario el fragmento exacto consultado, facilitando la verificación.
- Evaluación automática de sistemas de recuperación: usando JSQuAD o JEMHopQA como banco de pruebas, el `chunk_id` devuelto permite medir métricas de recuperación y de lectura de forma conjunta.
- Atención interna sobre documentación corporativa en japonés: si se sustituye la colección de fichas por documentos propios en formato compatible con el `answer_prompt`, el modelo puede extraer respuestas concretas a preguntas factibles dentro de la organización.
- Prototipado de bajo coste en hardware modesto: con menos de 900 millones de parámetros y pesos en bf16, un lector de este tamaño puede desplegarse en una única GPU consumer para pruebas de concepto o servicios internos de bajo tráfico.
- Integración como submódulo en agentes de pregunta-respuesta: el formato JSON determinista facilita que un orquestador parsee la respuesta y la combine con otras herramientas, por ejemplo para construir un asistente que cite fuentes Japonesas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de exactitud, F1 ni comparaciones numéricas frente al modelo base u otras alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de pesos en bf16 (873 millones de parámetros), el peso del modelo ronda los 1,7 GB y el repositorio completo los 1,8 GB, por lo que la VRAM necesaria para bf16 será aproximadamente 2 GB más el estado de la caché KV.
- GPU recomendadas: no se especifican oficialmente. Por tamaño, cabe en cualquier GPU consumer con 4-6 GB de VRAM o más, como una RTX 3060, RTX 4060, RTX 4090, y también en GPUs de datacenter de gama media (A10, L4) o superior (A100, H100) si se despliega como componente de un servicio más amplio.
- Cabe en GPU consumer: sí, razonablemente, en cualquier tarjeta con al menos 4 GB de VRAM en bf16 o 8 bits (cuantización estimada, no declarada por el autor).
- Opciones de despliegue: no están listadas por el autor. Dado el formato safetensors y la arquitectura del modelo base, serían candidatos los servidores compatibles con ese tipo de modelo, pero la información disponible no confirma cuáles están probados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información de benchmarks ni de una lista de modelos comparables establecida por el autor. Se indica a continuación lo que puede deducirse de los metadatos, sin datos de rendimiento:

| Modelo | Parámetros | Contexto | Idioma principal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r3 | 0,87B | no disponible | ja | Apache 2.0 | Ajuste LoRA del modelo base para lectura extractiva RAG |
| Qwen/Qwen3.5-0.8B (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Base declarada por el autor |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | No consta comparativa en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero el entrenamiento con datasets deribados de Wikipedia japonesa hereda el sesgo de cobertura y de enfoque de esa fuente.
- Riesgo de alucinación: el modelo no está verificado frente a errores de extracción; al entrenarse con 5.480 ejemplos y 2 épocas, la fidelidad a la evidencia puede degradarse con preguntas fuera de distribución o contextos muy largos. No se ha evaluado su tasa de respuestas incorrectas.
- Limitaciones de idioma: la etiqueta de idioma es únicamente japonés. No hay garantías de comportamiento en castellano ni en otros idiomas; el modelo base podría contener capacidades multilingües, pero el ajuste no ha sido verificado en esas lenguas.
- Formalismo de salida: el modelo se entrenó para devolver un JSON con `answer` y `chunk_id`; en usos fuera de ese formato los resultados pueden no seguir la convención.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0, pero los datos de entrenamiento (JSQuAD y JEMHopQA) y los chunks de Wikipedia japonesa están bajo CC BY-SA 4.0. Si se reutiliza el modelo de forma derivada, debe valorarse el cumplimiento de las obligaciones de atribución y compartición equivalente exigidas por esa licencia sobre los datos de origen; el autor no ofrece asesoramiento jurídico al respecto.
- Longitud de contexto: no se declara la ventana máxima, por lo que el despliegue tiene que fijarla manualmente; no se han publicado pruebas sobre el efecto de truncar chunk largos.
- Calidad del modelo pequeño: es previsible que un modelo de 0,87B tenga menor cobertura de razonamiento que alternativas de mayor tamaño; no hay métricas que lo cuantifiquen.
- Advertencia de uso en producción: no se documentan pruebas de estrés, evaluaciones adversarias ni mediciones de latencia; conviene validar el comportamiento frente a casos reales antes de exponerlo a usuarios.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r3
- Modelo base Qwen/Qwen3.5-0.8B: no se ha proporcionado enlace directo en la información disponible (referencia en la model card: `Qwen/Qwen3.5-0.8B`).
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia Apache 2.0: no se ha proporcionado enlace directo en la información disponible.
