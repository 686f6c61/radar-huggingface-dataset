# zha-chicken/yanwai-v11

## Resumen

Yanwai v11 (言外) es un modelo de clasificación de texto en chino desarrollado por el usuario zha-chicken, especializado en pragmática del lenguaje y detección de hostilidad. Se construye mediante fine-tuning del modelo base `hfl/chinese-roberta-wwm-ext-large` (HFL, Apache-2.0) y predice de forma conjunta cuatro dimensiones desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial.

El modelo está orientado a la moderación en tiempo real de mensajes instantáneos y a la protección de comunidades infantiles y juveniles (por ejemplo, relojes inteligentes para niños). Su propuesta diferencial es ser "commercial-clean": entrena sin datos `CC BY-NC`, sin reglas regex de hostilidad y sin fuga de datos de test, con licencia Apache-2.0 que permite uso comercial.

Con 350,3 millones de parámetros y arquitectura de 24 capas (h=1024), se posiciona como el tier "flagship" de una familia de cinco variantes (v11, lite, mini, tiny y una variante ONNX). Incluye un codificador estático de glifos IDS (Ideographic Description Sequences) para detectar sustituciones visuales de caracteres y homófonos, y modulación FiLM condicionada por contexto para desambiguar enunciados idénticos según su contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, 24 capas, h=1024) con cabezas de clasificación múltiple y codificador estático de glifos IDS |
| Parámetros totales | 350.470.440 (~350,3 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ONNX INT8 (mencionado para el tier edge); no se detallan otras |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); ONNX en la familia |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-roberta-wwm-ext-large`, un encoder RoBERTa de 24 capas con dimensión oculta 1024 y entrenamiento con whole-word masking en chino. Sobre esa base se añaden cabezas de clasificación para las cuatro dimensiones pragmáticas (emoción de 7 clases, sarcasmo, hostilidad implícita y hostilidad superficial) y un codificador estático de glifos IDS que captura sustituciones visuales de caracteres (por ejemplo, caracteres divididos o similares gráficamente) y homófonos.

El entrenamiento se describe como "Born-Again Dual-Teacher + 4-View Clean-KD": destilación de conocimiento con dos profesores y cuatro vistas (limpia, con homófonos, con sustituciones de glifos y con emoji cloaking). El autor indica que se eliminaron por completo los corpus `CC BY-NC` (`--no-nc-corpora`) y que los conjuntos de evaluación `SCCD`, `ToxiCloakCN` y `COLD test` (5.323 ejemplos anotados por humanos de Tsinghua) están estrictamente fuera de entrenamiento, con auditoría de solapamiento mediante `scripts/audit_v6_leakage.py --synth-v11`. No se detallan el número total de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica destacada es la "Context-Gated FiLM Modulation", que permite desambiguar un mismo enunciado según el contexto conversacional, y el codificador de glifos IDS con buffers fonéticos de mandarín embebidos nativamente en `model.safetensors`, sin dependencias externas como `pypinyin` en inferencia.

## Capacidades

- Clasificación de emoción subyacente en 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), orientada a la actitud real del hablante y no a la superficie sarcástica.
- Detección de sarcasmo e ironía en contextos de respuesta, jerga de internet china, inversión de hechos y narrativas.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con falso tono empático, agresiones pasivas, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, blasfemias, abreviaturas ASCII y pinyin (`cnm`, `nmsl`, `sb`), amenazas, sustituciones visuales de glifos (`傻福`, `傻副`, `脑钱`), caracteres divididos (`父巴女马`), homófonos y ocultación con emojis (`天🐶`).
- Separación de diminutivos afectuosos (`小笨蛋`) y discursos anti-sesgo (counterspeech) frente a ataques reales.
- Procesamiento en cinco contextos declarados: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Inferencia sin dependencias externas más allá de `torch` y `transformers` (compatible con 4.x y 5.x).
- Demo local en navegador mediante WASM (16,09 MB, sin subida de datos).
- No se mencionan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Moderación en tiempo real de aplicaciones de mensajería instantánea: el modelo clasifica cada mensaje en las cuatro dimensiones y permite filtrar o señalizar contenido hostil antes de que llegue al destinatario, con especial atención a la hostilidad implícita que los filtros léxicos tradicionales no detectan.
- Protección de comunidades infantiles y juveniles (relojes inteligentes, apps escolares): la detección de acoso escolar, exclusión y manipulación encubierta permite alertar a tutores o moderadores con contexto suficiente para distinguir bromas de agresiones.
- Detección de evasión de filtros (toxicity cloaking): el codificador de glifos IDS y los buffers fonéticos permiten identificar insultos camuflados con caracteres similares, homófonos o emojis, un vector habitual de evasión en foros chinos.
- Análisis de sentimiento pragmático en redes sociales: la dimensión de emoción subyacente y la de sarcasmo permiten medir la actitud real en hilos de Weibo y comentarios, útil para estudios de opinión o monitorización de marca.
- Sistemas de seguridad en plataformas educativas: el modelo puede integrarse como servicio de clasificación en el backend para revisar publicaciones y mensajes en foros de estudiantes, aprovechando la separación entre counterspeech anti-sesgo y ataques reales para reducir falsos positivos.
- Destilación hacia modelos edge: al ser el tier flagship, el autor lo recomienda como profesor para destilar hacia las variantes lite, mini y tiny desplegables en CPU o dispositivos con recursos limitados.
- Auditoría de conversaciones en atención al cliente: la detección de hostilidad implícita y surface permite marcar interacciones con riesgo de escalada y priorizar revisiones humanas.

## Benchmarks y rendimiento

Los resultados publicados en la model card se presentan a continuación (todos en chino, según la información disponible):

| Benchmark / Conjunto | Métrica | Resultado |
|---|---|---|
| Blind probes (31 pruebas) | Aciertos | 31/31 (100%) |
| IM (8 casos) | Falsos positivos | 8/8 con 0 FP |
| COLD test | FPR global | 5,0% (conservador 2,6%) |
| COLD test | FPR anti_bias | 15,7% (conservador 7,9%) |
| COLD test | FPR other_safe | 2,2% |
| COLD test | Precision | 87,5% |
| ToxiCloakCN (zero-shot estricto) | Clean | 0,8206 (FPR 6,2%) |
| ToxiCloakCN | homófonos por palabra clave | 0,7935 |
| ToxiCloakCN | homófonos de frase completa | 0,7705 |
| ToxiCloakCN | emoji cloaking | 0,8206 (−0,0001) |
| SCCD social | F1 | 0,8281 |
| SCCD sesión (SessT10) | Mejor F1 | 90,51% (Bal FPR 2,9%) |
| Suite H | Victorias por pares | 22/22 (ROC AUC 0,992) |
| Suite H (sarcasmo) | Victorias | 14/14 (Ironic AUC 1,000) |
| NLPCC | Métrica reportada | 0,5448 |
| CCAC | Métrica reportada | 0,7628 |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que el modelo es de clasificación y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 350,3 M de parámetros en fp32 rondaría los 1,4 GB de pesos, y en fp16/bf16 aproximadamente 0,7 GB, más overhead de activaciones.
- El autor recomienda GPU o cloud para moderación y destilación; para CPU o edge remite a las variantes lite, mini y tiny.
- GPU recomendadas: no se especifican modelos concretos; el tier se describe como "Cloud GPU Flagship".
- Cabe en GPU de consumo en fp16 (por debajo de 2 GB de pesos), aunque el autor no lo recomienda como opción principal para este tier.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), ONNX INT8 para la familia, demo WASM en navegador (16,09 MB). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona una medición "INT8 ONNX (4T CPU)" en la tabla comparativa de la familia, pero los valores no aparecen en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de terceros en la información proporcionada. El autor compara únicamente dentro de su propia familia `yanwai-v11` (flagship, lite, mini, tiny y ONNX), sin publicar cifras de modelos alternativos de moderación en chino. Los modelos base comparables por arquitectura serían `hfl/chinese-roberta-wwm-ext-large` (encoder de 24 capas, Apache-2.0), pero no se ofrecen métricas comparativas frente a él.

## Limitaciones y advertencias

- Idioma único: solo chino (`zh`); no se declara soporte multilingüe.
- Longitud de contexto no disponible: se desconoce la ventana máxima y el comportamiento en conversaciones muy largas.
- Riesgo de falsos positivos en discurso anti-sesgo y lenguaje afectuoso: la propia model card reporta un FPR de 15,7% en la categoría `anti_bias` del COLD test (7,9% en modo conservador), lo que exige umbrales ajustados en producción.
- Riesgo de alucinación no aplica en el sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea en contextos ambiguos o ironía muy sutil.
- Dependencia de `trust_remote_code=True`: el modelo requiere ejecutar código personalizado del repositorio, lo que implica revisar el código antes de desplegarlo en entornos sensibles.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar que las dependencias y el código personalizado incluido mantengan compatibilidad.
- El modelo está entrenado sin datos `CC BY-NC`, pero no se detalla la composición completa del dataset, lo que limita la auditoría independiente de sesgos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La fecha de creación indicada (2026-12-16) es posterior a la fecha habitual de consulta; conviene verificar la vigencia de los artefactos antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v11
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext-large
- Demo WASM local: https://huggingface.co/spaces/zha-chicken/yanwai
- Colección de la familia yanwai-v11: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
