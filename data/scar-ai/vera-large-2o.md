# scar-ai/vera-large-2o

## Resumen

vera-large-2o es un modelo de decisión no autorregresivo desarrollado por scar-ai, construido sobre la arquitectura del Qwen3.8-27B y publicado bajo licencia Apache 2.0. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe un estado (texto, correo, ticket, JSON, más imágenes opcionales) junto con preguntas tipadas y devuelve respuestas tipadas acompañadas de probabilidades calibradas. Esto elimina por completo el parseo de salidas y reduce drásticamente el riesgo de alucinación, ya que el modelo nunca inventa contenido nuevo.

Se trata de la segunda versión de vera-large: mantiene la misma arquitectura de decisión del Qwen3.8-27B pero incorpora la torre de visión original de Qwen3.8, lo que permite responder preguntas sobre imágenes con el mismo checkpoint. El modelo se presenta como un "System 1 decision model", es decir, un componente de razonamiento rápido y de una sola pasada orientado a clasificación, scoring y decisiones binarias, no a generación de cadenas de razonamiento.

Con 25.628 millones de parámetros y un tamaño de repositorio de 52,2 GB, vera-large-2o se posiciona en la frontera de tamaño de los rankings Jev Decision Index, tanto en el tablero de texto (66,26 Full) como en el de visión (71,48 Full), superando en eficiencia a modelos de mayor tamaño como Qwen3.5-397B en la evaluación visual. Es relevante ahora porque ofrece una alternativa determinista y calibrada a los LLM generativos en tareas de enrutamiento, moderación y extracción de decisiones estructuradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo de decisión (basado en Qwen3.8-27B con torre de visión Qwen3.8) |
| Parámetros totales | 25.628.527.110 (25,6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (custom_code) |

## Arquitectura y entrenamiento

vera-large-2o emplea una arquitectura de decisión no autorregresiva derivada del Qwen3.8-27B. En lugar de generar tokens secuencialmente, el modelo procesa el estado de entrada y las preguntas tipadas en una sola pasada y emite respuestas tipadas (`choice`, `score`, `noul`) con probabilidades calibradas. La integración de la torre de visión original de Qwen3.8 permite procesar imágenes junto al texto en todas las rutas de inferencia (transformers, pipeline `decision`, motor vLLM y servidor HTTP).

El modelo se distribuye con código personalizado (`custom_code`) y requiere el paquete `vera-s1` versión 0.1.8 o superior. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La calibración es un aspecto central del diseño: el error de calibración esperado (ECE) reportado en el tablero de texto es de 0,023, notablemente inferior al de modelos comparables como vLLM-SR d3 (0,043) o Jev 1.14 (0,080). El formato de comunicación es compatible con Jev (`POST /v1/systemone`).

## Capacidades

- Decisión estructurada no generativa: responde preguntas tipadas sin producir texto libre, lo que elimina el parseo y la alucinación de contenido.
- Tipos de pregunta soportados: `choice` (de 2 a 255 opciones), `score` (de 2 a 10 niveles ordenados) y `noul` (probabilidad sí/no).
- Procesamiento conjunto de múltiples preguntas en una sola llamada, sin truncamiento de peticiones.
- Comprensión de imágenes: responde preguntas sobre imágenes en todas las rutas de inferencia (archivos, URIs `data:` o imágenes PIL en Python).
- Probabilidades calibradas: salidas con ECE de 0,023 en el tablero de texto.
- Capacidades de visión evaluadas en once benchmarks: CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE (CORD+FUNSD), Hateful Memes, R-Bench-M y MMMU-Pro vision.
- Soporte de tool calling evaluado en el subconjunto `tools` del Jev Decision Index (puntuación 87,5).
- Capacidades de recuperación (retrieval) y conocimiento evaluadas en los subconjuntos correspondientes del índice.
- Soporte multilingüe limitado al inglés.
- No soporta generación de texto, razonamiento multi-step generativo ni modo thinking.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica el departamento adecuado (`billing`, `technical`, `other`) y estima la urgencia mediante preguntas `choice` y `score`, con probabilidades calibradas que permiten fijar umbrales de derivación automática.
- Detección de riesgo de churn: mediante preguntas `noul`, identifica si un cliente amenaza con cancelar o abandonar el servicio, lo que permite activar flujos de retención con una probabilidad cuantificable en lugar de una salida textual ambigua.
- Moderación de memes e imágenes: con la torre de visión y el benchmark Hateful Memes, clasifica contenido visual potencialmente dañino en pipelines de moderación.
- Verificación documental: comprueba si el total de un recibo coincide con una cifra esperada (`noul` sobre imagen), útil en procesos de gastos, auditoría o reclamaciones.
- Extracción de decisiones sobre formularios e infografías: los resultados en InfographicVQA (98,9) y KIE con CORD+FUNSD lo hacen adecuado para validar campos extraídos de documentos estructurados.
- Automatización de agentes web: con Mind2Web (93,3), puede decidir la siguiente acción o validar el estado de una página en flujos de automatización de interfaz.
- Clasificación de correos entrantes: procesa el cuerpo del correo y devuelve etiquetas tipadas con probabilidad, integrable en un servidor HTTP (`POST /v1/systemone`) para sistemas de triaje.
- Validación de respuestas en pipelines RAG: evalúa si un fragmento recuperado responde a una pregunta concreta mediante preguntas `noul` o `score`, actuando como verificador calibrado.

## Benchmarks y rendimiento

Jev Decision Index 0.4.1, tablero de texto (mayor es mejor):

| Modelo | Params | Full | Public | knowledge | language | retrieval | tools | arts | ECE |
|---|---|---|---|---|---|---|---|---|---|
| vera-large-2o (este repo) | 25,6B | 66,26 | 69,35 | 53,5 | 75,7 | 69,8 | 87,5 | 59,9 | 0,023 |
| vLLM-SR d3 | 26,1B | 67,15 | 65,45 | 55,3 | 68,0 | 66,9 | 82,6 | 51,0 | 0,043 |
| vera-large | 25,6B | 65,26 | 67,75 | 51,2 | 75,7 | 69,5 | 83,0 | 58,5 | 0,051 |
| Jev 1.14 (referencia) | – | 60,24 | 60,70 | 57,1 | 61,2 | 63,5 | 73,8 | 39,2 | 0,080 |

Jev Decision Index vision board 0.4 (mayor es mejor):

| Modelo | Params | Full | Public | Private |
|---|---|---|---|---|
| vera-large-2o (este repo) | 25,6B | 71,48 | 76,74 | 66,21 |
| vLLM-SR d3-ultra | 26,1B | 70,59 | 75,46 | 65,73 |
| Qwen3.5-397B (VLM, referencia stock) | 397B | 63,44 | 68,52 | 58,37 |

Latencia mediana por petición: 150 ms en una RTX PRO 6000. vera-large-2o ocupa el puesto =8 de 300 entradas en el tablero de texto y el 14 de 85 en el de visión. Sus mejores resultados públicos en visión son InfographicVQA (98,9), Mind2Web (93,3) y Winoground (87,8). El siguiente escalón en la frontera de tamaño es GLiDE 27B (26,1B, 73,4) en texto y JDI-Decision-V1 (26,1B, 75,1) en visión.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 51,3 GB solo para pesos, más overhead de activaciones y caché; se recomienda GPU de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 (usada en el tablero de benchmarks con 150 ms de latencia mediana).
- Consumer GPU: no cabe en GPUs de consumo de 24 GB en BF16; se requeriría cuantización, cuyos formatos no están documentados en la información disponible.
- Opciones de despliegue: paquete `vera-s1` (con extra `[fast]`), motor vLLM (`vera-serve --engine vllm`), servidor HTTP `vera-serve --port 8200`, carga con `AutoModel` de transformers (`trust_remote_code=True`) y pipeline `decision`.
- Latencia y throughput: 150 ms de latencia mediana por petición en RTX PRO 6000 según el tablero; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Full texto | Full visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vera-large-2o | 25,6B | No disponible | 66,26 | 71,48 | Apache 2.0 | Hugging Face |
| vLLM-SR d3 | 26,1B | No disponible | 67,15 | – | No disponible | No disponible |
| vLLM-SR d3-ultra | 26,1B | No disponible | – | 70,59 | No disponible | No disponible |
| vera-large | 25,6B | No disponible | 65,26 | – | Apache 2.0 | Hugging Face |
| Qwen3.5-397B | 397B | No disponible | – | 63,44 | No disponible | No disponible |

vera-large-2o se sitúa en la frontera de tamaño de ambos tableros: ningún modelo de su tamaño o inferior obtiene puntuaciones superiores. vLLM-SR d3 lo supera ligeramente en Full de texto (67,15 frente a 66,26) pero con peor calibración (ECE 0,043 frente a 0,023) y menor puntuación en `tools` (82,6 frente a 87,5). Frente a Qwen3.5-397B, vera-large-2o obtiene 71,48 frente a 63,44 en visión con quince veces menos parámetros.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no se documenta soporte de otros idiomas.
- No genera texto libre: no es adecuado para tareas de generación, resumen o conversación abierta.
- La longitud de contexto no está especificada en la información disponible, lo que impide planificar estados de entrada largos con garantías.
- Los tipos de cuantización no están documentados; el despliegue en hardware limitado requiere validación propia.
- Requiere el paquete `vera-s1` 0.1.8 o superior y código personalizado (`trust_remote_code=True`), lo que añade dependencia de un ecosistema específico.
- Las puntuaciones de benchmarks provienen del Jev Decision Index, un tablero mantenido por el propio ecosistema Jev; conviene contrastarlas con evaluaciones independientes.
- Riesgo de alucinación estructuralmente bajo al no generar texto, pero las probabilidades calibradas pueden desviarse en dominios alejados de la distribución de entrenamiento.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos en dominios sensibles como moderación.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de información sobre el entrenamiento y sobre el modelo base Qwen3.8-27B (no verificado en la información disponible) aconseja revisar las condiciones del modelo base antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scar-ai/vera-large-2o
- Versión anterior vera-large: https://huggingface.co/scar-ai/vera-large
- Sección de uso con transformers de vera-large: https://huggingface.co/scar-ai/vera-large#use-with-transformers
- Jev Decision Index (space público): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
