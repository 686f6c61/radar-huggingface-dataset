# Z3NN001/Opal-decision-1-GGUF

## Resumen

Opal-decision-1 es un modelo de decisión multimodal de pequeño tamaño (aproximadamente 271 millones de parámetros según los metadatos del Hub, aunque la model card cita unos 440 M) desarrollado por Z3NN001 (zen-ai). Su función no es generar texto libre, sino elegir entre un conjunto de opciones que el usuario proporciona —una respuesta, un nivel en una escala o "ninguna de estas"— a partir de una imagen o un vídeo, devolviendo además una probabilidad por opción. Está pensado para tareas de clasificación y visual question answering sobre vídeo e imagen.

La relevancia actual del modelo radica en su enfoque: en lugar de un VLM generativo que puede divagar, ofrece una salida restringida al conjunto de opciones, con confianza calibrada y latencia baja (unos 0,5 s por pregunta en GPU en un Mac mini M4). Se distribuye en varios formatos (PyTorch bf16, MLX bf16 y GGUF para llama.cpp) y está orientado a ejecución local y privada, sin API ni conexión a internet.

Esta ficha corresponde a la variante GGUF (bf16 y Q8_0), pensada para llama.cpp en Windows, Linux y macOS, con o sin GPU. Incluye un script de Python (`opal_decision_gguf.py`) y un fichero `head.safetensors` que forman parte del modelo; abrir los GGUF en otra aplicación no produce decisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal de decisión; la model card menciona el tag `embeddinggemma` y un componente de cabecera `head.safetensors`) |
| Parametros totales | 271.002.648 según metadatos del Hub (la model card indica "about 440 M parameters") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 y Q8_0 (GGUF); existen variantes bf16 en PyTorch y MLX |
| Idiomas soportados | Inglés y español (producción de respuestas); comprensión de preguntas también en francés, italiano y alemán |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Opal-decision-1-bf16.gguf`, `Opal-decision-1-Q8_0.gguf`), proyector multimodal `mmproj-*.gguf` y `head.safetensors` |

## Arquitectura y entrenamiento

No se dispone de detalles publicados sobre la arquitectura interna más allá de lo que indican los metadatos: un modelo multimodal con un componente de proyección (`mmproj`) y una cabecera (`head.safetensors`) que convierte representaciones en probabilidades sobre las opciones dadas. El tag `embeddinggemma` sugiere el uso de un backbone de tipo embedding de la familia Gemma como base para las representaciones visuales/textuales, pero la model card no lo confirma explícitamente ni describe capas, atención o mecanismo de fusión multimodal.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí indica que los clips de test se mantuvieron separados de los datos de entrenamiento (ningún clip aparece en ambos conjuntos), lo que sugiere una evaluación con partición estricta. No se mencionan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Elección entre opciones definidas por el usuario: qué ocurre, dónde, con qué objeto, quién, de qué color, qué viene después.
- Puntuación en escalas ordenadas (peligro, esfuerzo, velocidad u otras definidas por el usuario).
- Respuesta a varias preguntas sobre el mismo clip en una sola llamada.
- Detección de "ninguna de estas" cuando la respuesta correcta no está entre las opciones.
- Lectura de texto en pantalla: títulos, subtítulos, carteles y fechas, eligiendo entre opciones dadas.
- Localización temporal en vídeos largos: repetir la misma pregunta a lo largo del vídeo para detectar dónde cambia la respuesta.
- Confianza calibrada: una probabilidad (porcentaje) por cada opción.
- Multilingüe: responde en inglés y español; comprende preguntas en francés, italiano y alemán.
- Ejecución local y privada, sin API ni conexión a internet.
- No genera texto libre, por lo que no hay riesgo de divagación en la salida.

## Casos de uso

- Clasificación y etiquetado automático de vídeos o fotos: el modelo permite etiquetar un archivo con preguntas propias (por ejemplo, "¿dónde ocurre?" con opciones "cocina", "parque", "tienda") sin reentrenar, usando la probabilidad devuelta para fijar umbrales de confianza.
- Enrutado y filtrado de contenido: en un pipeline de ingestión de vídeo, se puede decidir a qué categoría va cada clip o si debe descartarse, aprovechando la salida probabilística para aplicar un umbral y derivar los casos ambiguos a revisión humana.
- Localización de momentos en grabaciones largas: repetir una pregunta a lo largo de un vídeo de 15 minutos (caso mostrado en la model card) permite saltar al instante en que cambia la respuesta, útil en clases grabadas, partidos o reuniones.
- Verificación de texto en pantalla: comprobar si un cartel, título o subtítulo coincide con una lista de valores esperados, por ejemplo para control de calidad de emisiones o extracción de fechas y rótulos.
- Percepción para agentes y aplicaciones: un agente puede formular preguntas cerradas sobre una imagen o vídeo y recibir una opción con su confianza, lo que simplifica la integración frente a un VLM generativo que requiere parsear texto libre.
- Evaluación de riesgo o esfuerzo en vídeo: con escalas de cinco niveles (por ejemplo, "sin riesgo" a "riesgo muy alto"), el modelo puntúa clips para triaje preliminar en entornos de seguridad o análisis deportivo, con la cautela de que la concordancia con un modelo mayor baja al 74 % en esfuerzo y al 65 % en velocidad.
- Asistencia multimodal sin conexión: al ejecutarse en local con llama.cpp, encaja en escenarios con requisitos de privacidad donde los vídeos no pueden salir de la máquina.

## Benchmarks y rendimiento

Resultados publicados en la model card (clips de test separados del entrenamiento):

| Prueba | Resultado |
|---|---|
| Preguntas en español sobre 24 vídeos aleatorios, 4 opciones cada una | 75 de 80 |
| Texto en pantalla con opciones parecidas (un vídeo) | 19 de 19 |
| Las mismas 15 preguntas en italiano, francés y alemán | 15, 14 y 14 de 15 |
| Nombrar la acción, 10 opciones, inglés | 86 % |
| Nombrar la acción, 10 opciones, español | 88 % |

Concordancia con un modelo de visión mucho mayor en unos 590 clips de test, en inglés y español:

| Pregunta | Concordancia |
|---|---|
| ¿Dónde está? | 96 % |
| ¿Qué objeto aparece? | 91 % |
| ¿Cuántas personas? | 86 % |
| Cualquier pregunta sobre el clip | 85 % |
| ¿Qué tan cercano es el plano? | 85 % |
| ¿Cuánto esfuerzo? (5 niveles) | 74 %, y 99 % a un nivel de distancia |
| ¿Qué velocidad? (5 niveles) | 65 %, y 98 % a un nivel de distancia |

Fidelidad de las cuantizaciones GGUF frente al original: bf16 coincide en 166 de 166 respuestas; Q8_0 en 164 de 166.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de fichero, bf16 ocupa 926 MB (pesos más proyector) y Q8_0 536 MB, por lo que cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: no se especifican modelos concretos; la model card cita pruebas en un Mac mini M4 (unos 0,5 s por pregunta en GPU) y ejecución en CPU (unos 3 s por pregunta).
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido de los pesos; la model card solo confirma pruebas en macOS, y pide feedback para Windows y Linux.
- Opciones de despliegue: llama.cpp 0.8.0 o superior con `llama-server` en el PATH; el script `opal_decision_gguf.py` arranca y detiene el servidor. Existen además variantes PyTorch bf16 (NVIDIA GPU, Apple MPS o CPU) y MLX bf16 (GPU de Apple).
- Latencia y throughput: aproximadamente 0,5 s por pregunta en GPU y 3 s en CPU en un Mac mini M4; no hay datos de throughput para otras plataformas.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la información disponible. Como referencia estructural, el modelo se sitúa en la categoría de clasificadores multimodales pequeños (271 M de parámetros según el Hub) con salida restringida a opciones, frente a VLMs generativos de mayor tamaño; sin embargo, no hay datos de benchmarks comparativos con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Opal-decision-1-GGUF | 271 M (Hub) / ~440 M (model card) | No disponible | Apache 2.0 | GGUF, PyTorch bf16, MLX bf16 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No genera texto libre: solo puede responder con las opciones proporcionadas; si la respuesta correcta no está en la lista, debe incluirse "ninguna de estas" para que el modelo pueda indicarlo.
- La concordancia con un modelo de visión mayor cae en escalas finas: 74 % en esfuerzo y 65 % en velocidad con cinco niveles, aunque el 98-99 % queda a un nivel de distancia.
- Idiomas: responde en inglés y español; en francés, italiano y alemán solo se ha evaluado la comprensión de preguntas (15, 14 y 14 de 15 aciertos en la prueba publicada), no la generación.
- Los ficheros GGUF por sí solos no producen decisiones: requieren el script `opal_decision_gguf.py` y `head.safetensors`.
- Solo se ha probado en macOS según la model card; el soporte en Windows y Linux con llama.cpp está declarado pero no verificado por el autor.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de elegir una opción incorrecta con confianza alta; se recomienda usar la probabilidad devuelta para fijar umbrales.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar sesgos de género, raza o cultura.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Z3NN001/Opal-decision-1-GGUF
- Modelo base (PyTorch bf16): https://huggingface.co/Z3NN001/Opal-decision-1-bf16
- Variante MLX bf16: https://huggingface.co/Z3NN001/Opal-decision-1-MLX-bf16
- llama.cpp: https://github.com/ggml-org/llama.cpp
