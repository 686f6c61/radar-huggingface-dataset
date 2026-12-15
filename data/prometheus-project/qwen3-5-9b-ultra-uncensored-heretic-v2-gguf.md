# Prometheus-Project/Qwen3.5-9B-ultra-uncensored-heretic-v2-GGUF

## Resumen

Qwen3.5-9B-ultra-uncensored-heretic-v2-GGUF es una coleccion de cuantizaciones GGUF del modelo llmfan46/Qwen3.5-9B-ultra-uncensored-heretic, un derivado "abliterated" (sin mecanismos de rechazo) del Qwen3.5-9B de Alibaba. El repositorio lo publica Prometheus-Project y las cuantizaciones las genera mradermacher, una practica habitual en el ecosistema open source para facilitar el despliegue en hardware de consumo mediante llama.cpp y derivados.

El modelo conserva los 8.953.803.264 parametros del Qwen3.5-9B original, pero el proceso de "abliteration" elimina o modifica las direcciones de activacion asociadas al rechazo, de modo que el modelo no se niega a responder peticiones que el modelo base filtraria. Es relevante para desarrolladores que necesitan un modelo local sin restricciones de contenido para investigacion, generacion creativa o tareas de red teaming, siempre asumiendo las implicaciones legales y eticas de un modelo sin censura.

La ficha se centra en la variante GGUF, que incluye cuantizaciones desde Q2_K (3,9 GB) hasta f16 (18 GB), ademas de ficheros mmproj para el componente multimodal. La licencia declarada es Apache 2.0, heredada del Qwen3.5-9B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado del Qwen3.5-9B; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles); el tag del Hub incluye "ara" y "en" |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer denso de aproximadamente 8,95 mil millones de parametros. Sobre el se ha aplicado una tecnica de "abliteration" (tambien etiquetada como "heretic", "uncensored", "decensored"), que consiste en identificar las direcciones de activacion responsables del comportamiento de rechazo y proyectarlas fuera del espacio de activaciones, de forma que el modelo deja de negarse a responder. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base o en el derivado.

Las cuantizaciones GGUF se generan con llama.cpp y siguen el esquema estandar de cuantizacion K-quants e IQ-quants. El repositorio incluye tambien ficheros mmproj (multi-modal projection) en Q8_0 y f16, lo que indica que el modelo base tiene capacidad multimodal (vision) aunque la model card no detalla las capacidades. Existen cuantizaciones con imatrix (weighted) en el repositorio separado mradermacher/Qwen3.5-9B-ultra-uncensored-heretic-v2-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con el comportamiento "uncensored" que elimina los rechazos del modelo base.
- Capacidad multimodal (vision) indicada por la presencia de ficheros mmproj, aunque no se detallan las tareas concretas soportadas.
- Razonamiento y generacion de codigo heredados del Qwen3.5-9B, aunque no se documentan en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (tags "en" y "ara").
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA y red teaming: el modelo permite generar contenido que el modelo base rechazaria, util para estudiar comportamientos de modelos sin censura y evaluar riesgos de despliegue.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa adulta donde el modelo base aplicaria filtros de contenido.
- Evaluacion comparativa de "abliteration": comparar el rendimiento del modelo heretic frente al Qwen3.5-9B original para medir la degradacion introducida por el proceso de abliteration.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (5,5 GB) y Q4_K_M (5,7 GB) caben en GPUs de 8 GB de VRAM, lo que permite ejecutar el modelo en portatiles o estaciones de trabajo sin GPU dedicada de gama alta mediante llama.cpp u Ollama.
- Analisis de documentos e imagenes: el componente mmproj permite procesar imagenes junto con texto en entornos locales, aunque las capacidades exactas no estan documentadas.
- Prototipado de asistentes conversacionales en ingles: el modelo puede integrarse en aplicaciones de chat local mediante llama.cpp, sin dependencia de APIs externas ni costes por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (3,9 GB): aproximadamente 4-5 GB de VRAM.
  - Q3_K_S (4,4 GB): aproximadamente 5 GB.
  - Q4_K_S / Q4_K_M (5,5-5,7 GB): aproximadamente 6-7 GB, recomendado para GPUs de 8 GB.
  - Q5_K_M (6,6 GB): aproximadamente 7-8 GB.
  - Q6_K (7,5 GB): aproximadamente 8-9 GB.
  - Q8_0 (9,6 GB): aproximadamente 10-11 GB.
  - f16 (18,0 GB): aproximadamente 18-20 GB, requiere GPU de 24 GB o mas.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 (para Q8_0 y f16), A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o mas con cuantizaciones Q4_K_S/Q4_K_M; en GPUs de 6 GB solo con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Tambien es compatible con endpoints de Hugging Face (tag "endpoints_compatible").
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 8,95B | no disponible | Apache 2.0 | Hugging Face | Modelo original con censura activa |
| Qwen3.5-9B-ultra-uncensored-heretic (base del GGUF) | 8,95B | no disponible | Apache 2.0 | Hugging Face | Version abliterated en safetensors |
| Este modelo (GGUF) | 8,95B | no disponible | Apache 2.0 | Hugging Face | Cuantizaciones GGUF listas para llama.cpp |
| mradermacher/Qwen3.5-9B-ultra-uncensored-heretic-v2-i1-GGUF | 8,95B | no disponible | Apache 2.0 | Hugging Face | Cuantizaciones con imatrix (mayor calidad) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar capacidades del modelo base (razonamiento, coherencia, instrucciones) al eliminar direcciones de activacion; no hay benchmarks publicados que cuantifiquen esta degradacion.
- Riesgo elevado de generar contenido danino, ilegal o eticamente problematico al no tener mecanismos de rechazo; el despliegue en produccion requiere filtros externos.
- Sesgos conocidos: no documentados en la informacion proporcionada, pero heredados del modelo base y potencialmente amplificados por la falta de censura.
- Riesgo de alucinacion: no cuantificado; los modelos de 9B tienden a alucinar en tareas complejas.
- Limitaciones de idioma: el modelo esta orientado al ingles; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir leyes locales; la responsabilidad recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- La model card no documenta la longitud de contexto, el soporte de tool calling ni las capacidades multimodales concretas, lo que dificulta su evaluacion en produccion.
- El tamano del repo (81,4 GB) incluye todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Prometheus-Project/Qwen3.5-9B-ultra-uncensored-heretic-v2-GGUF
- Modelo base (safetensors): https://huggingface.co/llmfan46/Qwen3.5-9B-ultra-uncensored-heretic
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3.5-9B-ultra-uncensored-heretic-v2-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Qwen3.5-9B-ultra-uncensored-heretic-v2-GGUF
- Repositorio de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
