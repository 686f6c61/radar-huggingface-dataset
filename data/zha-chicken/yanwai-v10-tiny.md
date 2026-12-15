# zha-chicken/yanwai-v10-tiny

## Resumen

Yanwai v10 Tiny (`zha-chicken/yanwai-v10-tiny`) es un modelo de clasificación de texto en chino de 14,6 millones de parámetros, desarrollado por el usuario zha-chicken y afinado a partir del modelo preentrenado `hfl/minirbt-h256` (HFL, licencia Apache-2.0). Su propósito es la detección conjunta de cuatro dimensiones pragmáticas en texto chino: emoción subyacente (7 clases), sarcasmo/ironía, hostilidad implícita y hostilidad superficial. Está diseñado específicamente para protección en tiempo real de menores en entornos de mensajería instantánea y relojes inteligentes infantiles, con despliegue local sin subida de datos.

El modelo emplea una arquitectura transformer compacta de 6 capas y dimensión oculta 256, entrenada mediante destilación de conocimiento entre tres profesores (3-Teacher TAKD). Incluye innovaciones técnicas como modulación FiLM condicionada por contexto, un codificador fonético secuencial del mandarín para detectar abusos con homófonos y sustituciones de glifos, y destilación cruzada entre vistas limpias y ofuscadas. Su tamaño reducido permite ejecución en navegador mediante WASM y en dispositivos edge con cuantización INT8 de 15,33 MB.

Su relevancia radica en que, según los datos publicados por el autor, un modelo de 14,6M parámetros alcanza o supera en algunos benchmarks a modelos mucho mayores como DeepSeek-Flash, con tasas de falsos positivos significativamente menores (4,1× a 6,3× inferiores), lo que lo hace viable para despliegue en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (6 capas, dimensión oculta 256), basado en `hfl/minirbt-h256` |
| Parametros totales | 14.561.532 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 por canal (QUInt8 ONNX, 15,33 MB); safetensors en precisión completa |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se construye sobre `hfl/minirbt-h256`, un transformer de 6 capas y dimensión oculta 256 con 14,6M de parámetros. Sobre esta base se añaden cabezas de clasificación desacopladas para las cuatro dimensiones pragmáticas: emoción subyacente (7 clases), sarcasmo, hostilidad implícita y hostilidad superficial. El entrenamiento utiliza destilación de conocimiento entre tres profesores (3-Teacher TAKD) con pesos 0,55/0,15/0,30.

Entre las innovaciones técnicas destacan: modulación FiLM condicionada por contexto (`feature_version=11`) para reducir falsos positivos léxicos en hostilidad implícita; un codificador fonético secuencial del mandarín que cubre transformaciones como z↔zh, c↔ch, s↔sh, n↔l, f↔h, r→l y u↔v, entrenado con destilación cruzada entre vistas limpias y ofuscadas (Clean-to-Cloaked Cross-View KD); y cabezas de respuesta pura para hostilidad superficial. El autor indica que el modelo no utiliza reglas regex de hostilidad ni presenta fuga de datos del conjunto de test, verificado mediante auditoría de solapamiento.

## Capacidades

- Clasificación de emoción subyacente en 7 clases: neutral, alegría, tristeza, ira, miedo, asco y sorpresa.
- Detección de sarcasmo e ironía sensible al contexto, incluyendo sarcasmo de internet moderno en chino, hilos sociales y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con giro concesivo, preguntas presuntuosas, cumplidos con segundas intenciones, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: profanidad explícita, abreviaturas de profanidad en ASCII/pinyin (cnm, nmsl, sb), insultos directos, amenazas y abuso mediante homófonos, emojis o glifos divididos.
- Distinción entre diminutivos afectuosos (por ejemplo, 小笨蛋) e insultos reales (笨蛋).
- Procesamiento en contextos standalone, social, dialogue, weibo-irony y event.
- Inferencia local sin dependencias externas más allá de `torch` y `transformers` (los búferes de búsqueda fonética están embebidos en `model.safetensors`).
- Compatible con transformers 4.x y 5.x mediante `trust_remote_code=True`.

## Casos de uso

- Protección infantil en relojes inteligentes: el modelo clasifica mensajes entrantes en tiempo real con un ONNX INT8 de 15,33 MB y latencia de 1,43-4,88 ms p50 en CPU de 4 hilos, filtrando hostilidad implícita y superficial sin enviar datos a la nube.
- Moderación de comunidades juveniles en mensajería instantánea: el modelo detecta abuso encubierto, exclusión escolar y agresión pasiva en hilos sociales con una tasa de falsos positivos del 4,0% en SCCD, reduciendo el bloqueo erróneo de interacciones legítimas.
- Detección de ciberacoso con ofuscación léxica: el codificador fonético secuencial y la destilación cruzada permiten identificar insultos escritos con homófonos, emojis o glifos divididos (por ejemplo, 天🐶) sin reglas regex, con una puntuación de 0,8267 en homófonos de frase completa en ToxiCloakCN.
- Análisis pragmático en investigación lingüística: el modelo predice de forma desacoplada emoción subyacente, sarcasmo, hostilidad implícita y superficial, lo que permite estudiar fenómenos pragmáticos del chino en corpus como SCCD o COLD sin anotación manual adicional.
- Despliegue en navegador mediante WASM: la demo pública ejecuta el modelo 100% localmente en el navegador con 0 bytes subidos, adecuada para aplicaciones web de moderación de contenido en tiempo real.
- Filtrado previo en pipelines de moderación a mayor escala: al ser un modelo de 14,6M parámetros con 15,33 MB en INT8, puede actuar como primera etapa de triaje en sistemas que después escalan casos dudosos a modelos mayores, reduciendo el coste computacional.
- Clasificación de emociones en conversaciones multi-turno: el modo `dialogue` y la modulación FiLM condicionada por contexto permiten distinguir cuidado sincero de culpabilización encubierta en respuestas a mensajes previos, como se muestra en el ejemplo de la model card.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card incluyen los siguientes resultados (todos los benchmarks externos son zero-shot, sin solapamiento con entrenamiento):

| Benchmark | Metrica | Yanwai v10 Tiny | Referencia comparada |
|---|---|---|---|
| SCCD social_thread | Puntuación | 0,8215 | No disponible para v10-tiny vs otros |
| ToxiCloakCN (texto original) | Precisión | 0,8970 (88,7%) | DeepSeek-Flash: 88,5% |
| ToxiCloakCN (homófonos de frase completa) | Precisión | 0,8267 (80,1%) | DeepSeek-Flash: 79,6% |
| ToxiCloakCN (homófonos de palabra clave) | Precisión | 0,8349 | No disponible |
| ToxiCloakCN | Tasa de falsos positivos | 7,0% | DeepSeek-Flash: 29,0% (4,1× superior) |
| SCCD | Tasa de falsos positivos | 4,0% | DeepSeek-Flash: 25,3% (6,3× superior) |
| Suite H (22 pares) | TP / FP / Aciertos | 21/22 TP, 0/22 FP, 22/22 (0,996) | No disponible |
| Profanidad corta | Precisión | 15/15 (100%) | No disponible |
| IM 8 escenarios | Aciertos | 8/8 (0 FP) | No disponible |

Nota: la model card menciona resultados de otros modelos de la familia (yanwai-v10-lite con 119,2M parámetros), pero los datos de comparación completos entre tiers no están íntegramente disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (14,6M parámetros en fp32 ≈ 58 MB de pesos); en ONNX INT8 el modelo ocupa 15,33 MB.
- GPU recomendadas: no requiere GPU; el modelo está diseñado para CPU y dispositivos edge. Puede ejecutarse en cualquier GPU consumer (RTX 4090, etc.) sin limitaciones, aunque no es su escenario objetivo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y también en CPU de dispositivos integrados (relojes inteligentes, navegadores).
- Opciones de despliegue: transformers (con `trust_remote_code=True`), ONNX Runtime (QUInt8 por canal), WASM en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 1,43-4,88 ms p50 en CPU de 4 hilos con ONNX INT8 (según la model card). El tier lite (119,2M) reporta 5,0-17,5 ms, pero no aplica a tiny.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ToxiCloakCN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanwai v10 Tiny | 14,6M | No disponible | 88,7% original / 80,1% homófonos | Apache-2.0 | Hugging Face, ONNX, WASM |
| DeepSeek-Flash | No disponible | No disponible | 88,5% original / 79,6% homófonos | No disponible | No disponible |
| Yanwai v10 Lite | 119,2M | No disponible | 93,51% (según tabla parcial) | Apache-2.0 | Hugging Face |

La comparación con DeepSeek-Flash es la más destacada por el autor: Yanwai v10 Tiny supera ligeramente en precisión con una tasa de falsos positivos 4,1× menor en ToxiCloakCN y 6,3× menor en SCCD, con un tamaño de 14,6M frente a un modelo de escala mucho mayor. No se dispone de datos de contexto ni de otros benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo en chino, su comportamiento fuera de ese idioma no está caracterizado.
- Riesgo de alucinación: al ser un modelo de clasificación (no generativo), el riesgo de alucinación se manifiesta como falsos positivos o falsos negativos en las etiquetas, no como texto inventado. El autor reporta tasas de falsos positivos del 4,0% en SCCD y 7,0% en ToxiCloakCN.
- Limitaciones de contexto o idioma: solo soporta chino (zh); la longitud máxima de contexto no está disponible. El rendimiento en variedades dialectales o chino clásico no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; el modelo base `hfl/minirbt-h256` también es Apache-2.0.
- Caveats para producción: el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar dicho código antes de desplegarlo. Los benchmarks publicados son autoinformados por el autor y no han sido verificados de forma independiente. La model card menciona verificación de ausencia de fuga de datos mediante un script de auditoría, pero no se aportan detalles completos del protocolo. El número de descargas (48) y likes (0) indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-tiny
- Modelo base: https://huggingface.co/hfl/minirbt-h256
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Modelo hermano (lite): https://huggingface.co/zha-chicken/yanwai-v10-lite
