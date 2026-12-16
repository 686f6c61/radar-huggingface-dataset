# zha-chicken/yanwai-v11-tiny

## Resumen

Yanwai v11 Tiny (`zha-chicken/yanwai-v11-tiny`) es un modelo de clasificación de texto en chino de 14,6 millones de parámetros, desarrollado por el usuario zha-chicken sobre el modelo base preentrenado `hfl/minirbt-h256` de HFL. Su propósito es la detección de pragmática hostil en conversaciones en chino: sarcasmo, hostilidad implícita, hostilidad superficial y emoción subyacente, en un único pase end-to-end sin reglas regex.

El modelo está diseñado específicamente para despliegue en el borde (edge AI): relojes inteligentes infantiles, demos en navegador vía WASM y moderación en tiempo real de comunidades juveniles. Su relevancia radica en que combina una licencia Apache-2.0 limpia para uso comercial (sin datos de entrenamiento `CC BY-NC`), un tamaño reducido (16,09 MB en ONNX INT8) y una arquitectura que integra codificadores de fonología mandarina y de componentes IDS de glifos, lo que le permite detectar ofuscaciones visuales y homófonas.

La arquitectura emplea 6 capas con dimensión oculta 256 y una modulación FiLM condicionada por contexto para desambiguar expresiones ambiguas según el contexto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (6 capas, h=256) con modulación Context-Gated FiLM y codificador de glifos IDS |
| Parametros totales | 14.753.448 (14,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QUInt8 por canal (ONNX); safetensors en precisión completa |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del backbone `hfl/minirbt-h256` (6 capas, dimensión 256) y añade cabezas de clasificación desacopladas para cuatro dimensiones pragmáticas: emoción subyacente de 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), sarcasmo/ironía, hostilidad implícita y hostilidad superficial. La desambiguación contextual se realiza mediante una modulación FiLM condicionada por el contexto, que evita falsos positivos por prior léxico en expresiones benignas.

Integra de forma nativa buffers de fonología mandarina y de componentes IDS (Ideographic Description Sequences) de BabelStone en dominio público, lo que permite detectar sustituciones de glifos visualmente similares, caracteres partidos, homófonos y camuflaje con emojis sin dependencias externas en inferencia. El entrenamiento combina destilación de conocimiento de tres profesores (3-Teacher TAKD) y destilación cross-view limpio-a-ofuscado en 4 vistas, con `feature_version=12`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de emoción subyacente en 7 clases, distinguiendo la actitud real del hablante frente a la superficie sarcástica.
- Detección de sarcasmo e ironía contextual en respuestas, hilos sociales, eventos narrativos y sarcasmo de internet chino.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming, cumplidos con segundas intenciones, agresión pasiva, gaslighting/DARVO y exclusión.
- Detección de hostilidad superficial: insultos directos, amenazas, abreviaturas ASCII/pinyin (`cnm`, `nmsl`, `sb`), sustituciones de glifos visualmente similares, caracteres partidos, homófonos y camuflaje con emojis.
- Discriminación entre diminutivos afectuosos y ataques reales, así como entre contranarrativa contra sesgos y ataques directos a grupos.
- Procesamiento en dominios: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Inferencia local sin subida de datos a la nube (0 bytes subidos en la demo WASM).

## Casos de uso

- Protección de menores en relojes inteligentes: el modelo clasifica mensajes entrantes en tiempo real con una latencia de 1,74 ms (p50) en CPU de 4 hilos y 16,09 MB de tamaño, lo que permite ejecutarlo íntegramente en dispositivo y bloquear contenido hostil sin enviar conversaciones a servidores externos.
- Moderación de comunidades juveniles en aplicaciones de mensajería: detecta hostilidad implícita y encubierta (agresión pasiva, exclusión, victim blaming) que los filtros léxicos convencionales no capturan, con una tasa de falsos positivos balanceada del 2,0 % en SCCD.
- Moderación de chats en plataformas de vídeo (por ejemplo, comentarios de Bilibili): el modelo está entrenado para contextos de ironía de internet china y detecta sarcasmo y hostilidad en hilos sociales con AUC irónico de 0,990.
- Demo en navegador vía WASM: el modelo se distribuye como ONNX INT8 de 16,09 MB y puede ejecutarse en el navegador del usuario sin backend, útil para herramientas de seguridad infantil de uso doméstico.
- Detección de evasión de filtros (anti-cloaking): identifica sustituciones de glifos, caracteres partidos, homófonos y camuflaje con emojis (por ejemplo, `傻福`, `父巴女马`, `天🐶`) que esquivan los filtros basados en listas de palabras, con un rendimiento de 0,98 a 1,00 en esos casos.
- Análisis de toxicidad en investigación sobre pragmática china: el modelo separa hostilidad implícita de hostilidad superficial y de emoción subyacente, lo que permite estudiar fenómenos como el sarcasmo o la agresión pasiva en corpus de redes sociales.
- Sistemas de seguridad en el borde sin conexión: al no requerir dependencias externas más allá de `torch` y `transformers` (los buffers de fonología e IDS están embebidos en `model.safetensors`), puede integrarse en dispositivos con recursos limitados y sin acceso a red.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| IM (conjunto interno) | 8/8 TP, 0 FP | Tasa de falsos positivos nula en este conjunto |
| Suite H | 22/22 TP, 22/22 victorias | ROC AUC 0,977; Ironic AUC 0,990 |
| COLD test | Bal FPR 6,3 % (other_safe 2,1 %) | Modo conservador: 2,4 % / other_safe 0,7 % |
| SCCD | Bal FPR 2,0 % | Modo conservador: 0,9 %; corte seed=2026: 0,7 % (36× menor que DeepSeek-Flash, 25,3 %) |
| ToxiCloakCN (0-shot estricto) | 0,7729 | Sin ajuste previo |
| Casos de cloaking (glifos, split, emoji, ASCII) | 0,98–1,00 | Frente a 0,98–1,00 en benignos correctamente liberados |
| Diferencia de logits tras cuantización | 0,018–0,059 | QUInt8 por canal |
| Latencia p50 (CPU 4 hilos) | 1,74 / 4,04 / 5,51 ms | Según longitud de entrada |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (14,6 M de parámetros); aproximadamente 16 MB en ONNX INT8.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) es sobrada, pero no necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en dispositivos embebidos (relojes inteligentes, navegador vía WASM).
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), ONNX Runtime (incluido WASM en navegador), y despliegue en dispositivos de borde.
- Latencia y throughput estimados: 1,74 ms p50 para frases cortas, 4,04 ms y 5,51 ms para entradas más largas, en CPU de 4 hilos con el modelo ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanwai v11 Tiny | 14,6 M | No disponible | Clasificación pragmática en chino (sarcasmo, hostilidad implícita/superficial, emoción) | Apache-2.0 | Hugging Face, ONNX, WASM |
| DeepSeek-Flash (referencia en la model card) | No disponible | No disponible | LLM generalista usado como línea base en detección de toxicidad | No disponible | No disponible |
| `hfl/minirbt-h256` (modelo base) | No disponible | No disponible | Modelo preentrenado en chino de HFL | Apache-2.0 | Hugging Face |

La model card cita una comparación con DeepSeek-Flash en el corte `seed=2026` de SCCD: Yanwai v11 Tiny obtiene un FPR de 0,7 % frente al 25,3 % de DeepSeek-Flash (36× menor). No se dispone de más comparativas detalladas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta chino (`zh`); no está entrenado ni validado para otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas en producción.
- Al ser un clasificador de 14,6 M de parámetros, su capacidad de razonamiento general es limitada; está especializado en las cuatro dimensiones pragmáticas declaradas y no debe usarse como modelo generativo.
- Los benchmarks presentados (IM, Suite H, COLD, SCCD, ToxiCloakCN) proceden de la model card del autor; no se han verificado de forma independiente en la información disponible.
- Aunque la licencia es Apache-2.0 y el autor declara ausencia de datos `CC BY-NC`, la procedencia exacta del dataset de entrenamiento no se detalla, lo que puede requerir auditoría propia antes de uso comercial en producción.
- Riesgo de sesgo: al estar orientado a contextos de internet china y comunidades juveniles, puede presentar sesgos hacia expresiones coloquiales o dialectales no representadas en el entrenamiento.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de clasificación errónea en expresiones ambiguas o contextos culturales no cubiertos.
- El modelo requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar código del autor; conviene revisar el código antes de desplegarlo en entornos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v11-tiny
- Modelo base: https://huggingface.co/hfl/minirbt-h256
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Colección oficial yanwai-v11 (5 niveles): https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
