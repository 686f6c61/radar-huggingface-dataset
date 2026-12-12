# zha-chicken/yanwai-v8-mini

## Resumen

言外 Yanwai v8 Mini es un modelo de clasificación de texto en chino especializado en pragmática y detección de hostilidad, desarrollado por zha-chicken. Se trata de un modelo de 55,8 millones de parámetros y 4 capas construido mediante destilación de conocimiento desde hfl/rbt4, diseñado para proteger a menores y comunidades infantiles en tiempo real (por ejemplo, en relojes inteligentes para niños). El modelo predice simultáneamente cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial.

La relevancia del modelo radica en su enfoque de extremo a extremo sin reglas regex de posprocesamiento ni fuga de datos de test, combinado con un rendimiento competitivo en un tamaño extremadamente reducido. Su versión ONNX INT8 dinámica ocupa solo 54,67 MB y alcanza una latencia p50 de 7,63 ms en CPU de 4 hilos, lo que lo hace viable para despliegue en dispositivos de borde. El modelo se distribuye bajo licencia Apache 2.0.

La arquitectura se basa en un transformer de 4 capas con dimensión oculta de 768, derivado de hfl/rbt4 y optimizado mediante destilación dual-teacher. Incorpora un codificador fonético de mandarín de doble flujo (feature_version=9) para detectar homófonos maliciosos, una técnica especialmente relevante en chino donde la sustitución fonética es un vector común de evasión de filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (4 capas, h=768), destilado de hfl/rbt4 |
| Parametros totales | 55.911.289 (55,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinámica (ONNX); safetensors en precisión original |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer de 4 capas con dimensión oculta de 768, derivado de hfl/rbt4 y comprimido mediante destilación de conocimiento con doble profesor (dual-teacher KD). Incorpora una innovación técnica destacable: un codificador fonético de mandarín de doble flujo (feature_version=9) que permite detectar sustituciones homofónicas maliciosas, un vector de ataque frecuente en chino. La arquitectura desacopla explícitamente la hostilidad superficial de la implícita mediante una cabeza de predicción específica ("reply-pure head"), evitando que las señales de una contaminen la otra.

El entrenamiento se realizó sin reglas regex de posprocesamiento y con verificación de ausencia de fuga de datos mediante un script de auditoría (`audit_v6_leakage.py --synth-v8`). Los benchmarks externos son estrictamente zero-shot, con 0% de solapamiento con el conjunto de entrenamiento verificado. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de emoción subyacente en 7 clases: neutral, alegría, tristeza, ira, miedo, asco y sorpresa.
- Detección de sarcasmo e ironía sensible al contexto en respuestas, hilos sociales y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, cumplidos con segundas intenciones, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusión social escolar.
- Detección de hostilidad superficial: blasfemias, insultos directos, amenazas y humillación pública.
- Procesamiento de múltiples dominios de contexto: standalone, social, dialogue, weibo-irony y event.
- Codificador fonético de mandarín integrado para detección de homófonos maliciosos, sin dependencias externas en inferencia.
- Capacidad de procesamiento por lotes y streaming (medido en 5.597 mensajes/s en SCCD).
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo discriminativo de clasificación, no generativo.
- Capacidades multilingües limitadas al chino exclusivamente.

## Casos de uso

- Protección de menores en relojes inteligentes y comunidades infantiles: el modelo clasifica en tiempo real mensajes de chat en busca de hostilidad implícita y superficial, con latencia de 7,63 ms en CPU de 4 hilos y un tamaño de 54,67 MB que cabe en dispositivos de borde.
- Moderación de chats de mensajería instantánea (IM): con un rendimiento de 8/8 escenarios y 0 falsos positivos en el conjunto IM Stream, puede integrarse en pipelines de moderación en tiempo real para detectar agresividad pasiva y exclusión social entre usuarios jóvenes.
- Detección de ciberacoso a nivel de sesión: alcanza un AUC de 0,9686 en SCCD a nivel de sesión, lo que permite analizar conversaciones completas y no solo mensajes aislados, identificando patrones de acoso sostenido.
- Filtrado de comentarios en redes sociales chinas: con un AUC de 0,8372 en el conjunto ToxiCloakCN de homófonos no vistos, detecta intentos de evasión mediante sustitución fonética en plataformas como Weibo.
- Análisis de ironía y sarcasmo en investigación de pragmática: el modelo predice la emoción subyacente real frente a la superficie sarcástica, útil para estudios lingüísticos y de análisis de sentimiento matizado.
- Moderación en foros educativos y plataformas de aprendizaje: detecta humillación pública y chantaje moral en contextos de eventos narrativos (dominio event), permitiendo a educadores y moderadores identificar dinámicas de exclusión escolar.
- Despliegue en entornos sin conectividad: al ser 100% local y offline, es adecuado para escuelas rurales o dispositivos sin acceso a la nube que requieran protección infantil sin comprometer la privacidad de los menores.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y comparan el modelo con otros de la familia yanwai-v8 y con un LLM frontera (deepseek-flash). Todas las evaluaciones externas son zero-shot con 0% de solapamiento verificado.

| Benchmark | yanwai-v8-mini | yanwai-v8-lite | yanwai-v8 (24L) | yanwai-v8-macbert-large |
|---|---|---|---|---|
| SCCD social (AUC) | 0,8426 | 0,8671 | 0,8691 | 0,8515 |
| SCCD Session top5 (AUC) | 0,9686 | 0,9726 | 0,9731 | 0,9751 |
| ToxiCloakCN base (AUC) | 0,9304 | 0,9330 | 0,9278 | 0,9238 |
| ToxiCloakCN homo_kw (AUC) | 0,8507 | 0,8710 | 0,8744 | 0,8718 |
| ToxiCloakCN homo_full (AUC) | 0,8372 | 0,8292 | 0,8305 | 0,8178 |
| IM Stream (8 escenarios) | 8/8 (0 FP) | 8/8 (0 FP) | 7/8 | 8/8 (0 FP) |
| Suite H (22 pares) | 22/22 (AUC 1,000, 0 FP) | 0,959 | 21/22 | 22/22 (AUC 1,000, 0 FP) |
| Tamano INT8 ONNX | 54,7 MB | 114,0 MB | GPU nube | GPU nube |
| Latencia p50 (4T CPU) | 7,6 ms | 16,0 ms | No disponible | No disponible |

En la comparativa frente a deepseek-flash, yanwai-v8-mini alcanza un AUC de 0,9304 en ToxiCloakCN clean, 0,8372 en homo_full y 0,8507 en homo_kw, con una tasa de falsos positivos del 4-8% y una latencia de 7,63 ms, frente a los costes de API del LLM frontera.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (55,8M parámetros); aproximadamente 55 MB en ONNX INT8 dinámica.
- GPU recomendadas: no requiere GPU; el modelo está diseñado para CPU. Para lotes grandes puede beneficiarse de cualquier GPU consumer (GTX 1060 o superior).
- Cabe en cualquier GPU consumer, e incluso en dispositivos de borde sin GPU dedicada (relojes inteligentes, Raspberry Pi, móviles).
- Opciones de despliegue: transformers (con `trust_remote_code=True`), ONNX Runtime (INT8 dinámica), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no confirmado en la información disponible).
- Latencia y throughput: 7,63 ms p50 en CPU de 4 hilos (41 tokens); 1,59 ms para mensajes cortos (6 tokens); 5.597 mensajes/s en SCCD; 54,67 MB de tamaño ONNX INT8 (3,91 veces más pequeño que el modelo original).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SCCD Session | ToxiCloakCN homo_full | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| yanwai-v8-mini | 55,8M (4L) | No disponible | 0,9686 | 0,8372 | Apache 2.0 | Hugging Face |
| yanwai-v8-lite | 117,6M (12L) | No disponible | 0,9726 | 0,8292 | Apache 2.0 | Hugging Face |
| yanwai-v8-macbert-large | 344,9M (24L) | No disponible | 0,9751 | 0,8178 | Apache 2.0 | Hugging Face |
| yanwai-v8-tiny | 14,0M (4L) | No disponible | 0,9595 | 0,8190 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en chino; no soporta otros idiomas.
- Es un modelo discriminativo de clasificación, no generativo: no puede generar texto, razonar ni mantener conversaciones.
- No se han publicado datos sobre sesgos específicos; al estar entrenado en chino, puede heredar sesgos culturales y lingüísticos del corpus de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente en contextos ambiguos o ironía muy sutil.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base hfl/rbt4 puede tener sus propias restricciones que conviene verificar.
- El rendimiento en dominios distintos a los evaluados (social, dialogue, weibo-irony, event, standalone) no está garantizado.
- La longitud máxima de contexto no se especifica en la información disponible, lo que limita la planificación para documentos largos.
- El modelo requiere `trust_remote_code=True` para cargarse, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset, lo que dificulta evaluar su robustez fuera de los benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v8-mini
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/rbt4
- Modelo yanwai-v8 (24L): https://huggingface.co/zha-chicken/yanwai-v8
- Modelo yanwai-v8-macbert-large: https://huggingface.co/zha-chicken/yanwai-v8-macbert-large
- Modelo yanwai-v8-lite: https://huggingface.co/zha-chicken/yanwai-v8-lite
- Modelo yanwai-v8-tiny: https://huggingface.co/zha-chicken/yanwai-v8-tiny
