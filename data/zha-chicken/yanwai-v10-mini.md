# zha-chicken/yanwai-v10-mini

## Resumen

Yanwai v10 Mini es un modelo de clasificación de texto en chino desarrollado por el usuario zha-chicken, orientado a la detección de sarcasmo, hostilidad implícita y explícita, y clasificación emocional en contextos de mensajería instantánea y comunidades juveniles. Se construye sobre el modelo base hfl/rbt4 (HFL, licencia Apache-2.0) y se distribuye con licencia Apache-2.0, con pesos en safetensors y una versión ONNX cuantizada en INT8 mixto por canal.

El modelo resuelve un problema concreto: la moderación de contenido en chino que requiere distinguir entre agresión real y expresiones benignas (diminutivos afectuosos, sarcasmo inocuo, preguntas retóricas), incluyendo ofuscaciones como homófonos, emojis y separación de glifos. Su diseño prioriza despliegue en edge (relojes inteligentes infantiles, CPU de 4 hilos) con latencias de 2,8 a 11,3 ms p50 y un tamaño ONNX de 105,18 MB.

La arquitectura es un transformer de 4 capas con dimensión oculta 768 y 57,1 millones de parámetros (59.063.164 según metadatos del Hub), entrenado mediante destilación de tres profesores (3-Teacher Super-TAKD con pesos 0,55/0,15/0,30). Predice cuatro dimensiones desacopladas: emoción subyacente de 7 clases, sarcasmo, hostilidad implícita y hostilidad superficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas, dimensión oculta 768 (base hfl/rbt4) |
| Parametros totales | 57,1 M (59.063.164 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 mixto por canal (ONNX); safetensors en precisión original |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de hfl/rbt4, un transformer encoder de 4 capas y dimensión 768, y añade cabezas de predicción para cuatro dimensiones pragmáticas desacopladas: emoción subyacente (7 clases: neutral, joy, sadness, anger, fear, disgust, surprise), sarcasmo/ironía, hostilidad implícita y hostilidad superficial. Incorpora dos innovaciones técnicas destacadas: modulación FiLM condicionada por contexto (feature_version=11) para evitar falsos positivos por prior léxico benigno, y un codificador de secuencia fonética del mandarín de doble flujo (mapea z↔zh, c↔ch, s↔sh, n↔l, f↔h, r→l, u↔v) entrenado con destilación entre vistas limpia y ofuscada (Clean-to-Cloaked Cross-View KD).

El entrenamiento emplea destilación de conocimiento de tres profesores (3-Teacher Super-TAKD) con pesos 0,55/0,15/0,30. El modelo declara cero reglas regex de hostilidad y cero fuga de datos de test (verificado con scripts/audit_v6_leakage.py --synth-v10). Los buffers de búsqueda fonética del mandarín están embebidos en model.safetensors, por lo que no requiere dependencias externas como pypinyin en inferencia.

## Capacidades

- Clasificación de emoción subyacente en 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), distinguiendo la actitud real del hablante frente a la superficie sarcástica.
- Detección de sarcasmo e ironía contextual en respuestas, hilos sociales, humor de internet chino y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con pivote concesivo, preguntas presuntuosas de fracaso, cumplidos con doble filo, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, blasfemias en ASCII o pinyin (cnm, nmsl, sb), amenazas, homófonos, emojis y separación de glifos.
- Separación entre insultos reales y diminutivos afectuosos (por ejemplo, 小笨蛋 frente a 你个笨蛋).
- Procesamiento en cinco dominios de contexto: standalone, social, dialogue, weibo-irony y event.
- Compatibilidad con transformers 4.x y 5.x mediante trust_remote_code.
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Moderación en relojes inteligentes infantiles: el modelo clasifica en edge con latencia de 2,8 a 11,3 ms en CPU de 4 hilos y 105 MB en ONNX, lo que permite filtrar mensajes hostiles en tiempo real sin enviar datos a la nube.
- Protección de comunidades juveniles en aplicaciones de mensajería: la detección de hostilidad implícita (chantaje moral, exclusión escolar, victim blaming) cubre formas de acoso que las listas de palabras soez no capturan.
- Filtrado de ciberacoso ofuscado: el codificador fonético y la destilación entre vistas detectan blasfemias escritas con homófonos, pinyin, emojis o glifos separados sin depender de reglas regex.
- Análisis de sentimiento pragmático en redes sociales chinas: la clasificación de sarcasmo y emoción subyacente permite medir la actitud real en hilos de Weibo y foros, separando ironía de agresión.
- Sistemas de alerta temprana en plataformas educativas: el modelo puede puntuar conversaciones multi-turno (dominio dialogue) y marcar hilos con hostilidad implícita creciente para revisión humana.
- Demostración local en navegador vía WASM: el Space asociado ejecuta inferencia 100 % local sin subir datos, útil para auditoría de privacidad y pruebas de integración.
- Clasificación por lotes en pipelines de moderación: la versión ONNX INT8 permite procesar volúmenes altos en CPU de servidor sin GPU.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluaciones zero-shot sobre tres benchmarks externos (SCCD de STAIR-BUPT, ToxiCloakCN de Social-AI-Studio y COLD test de Tsinghua) y a conjuntos internos (Suite H, IM 8, replies-v7).

| Benchmark | Resultado yanwai-v10-mini | Referencia comparada |
|---|---|---|
| SCCD social_thread (38.999) | 0,8517 (BestF1 0,6366; cabeza implícita 0,7549) | Supera el umbral 0,85 en un modelo de 4 capas |
| COLD test (5.323) FPR | 7,25 % (-1,61 pt) | No disponible el valor del modelo anterior |
| ToxiCloakCN base / homo_kw / homo_full / emoji_kw | 93,7 % / 86,1 % / 83,6 % / 89,8 % | DeepSeek-Flash: 88,5 % / 85,3 % / 79,6 % / 87,3 % |
| SCCD(300) | 85,2 % con FPR 4,0 % | DeepSeek-Flash: FPR 25,3 % (6,3× superior) |
| Suite H (22 pares) | 22/22 victorias (0,992; AUC de ironía 1,000; 0/22 falsos positivos de sarcasmo) | No disponible |
| IM 8 escenarios | 8/8 con 0 falsos positivos | No disponible |
| replies-v7 | 66/74 | No disponible |
| Pregunta retórica de fallo presuntuoso | 0,11 → 0,76 (True) | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 57,1 M de parámetros en FP32 ocupa aproximadamente 230 MB de pesos, y en ONNX INT8 el archivo pesa 105,18 MB.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU edge (4 hilos) y no requiere GPU.
- Cabe en cualquier GPU consumer y en CPU de bajo consumo; el objetivo declarado es edge (relojes inteligentes).
- Opciones de despliegue: transformers (4.x y 5.x) con trust_remote_code, ONNX Runtime con cuantización INT8 mixto por canal, y demo WASM en navegador.
- Latencia y throughput: 2,84 / 9,57 / 11,30 ms p50 en CPU de 4 hilos según la model card; diferencia numérica frente a FP32 de 0,017 a 0,068.

## Comparativa con modelos similares

| Modelo | Parámetros / arquitectura | ONNX INT8 (4T CPU) | SCCD social | ToxiCloakCN (base / homo_kw / homo_full / emoji_kw) | COLD test (surf / FPR / Anti-Bias) | Suite H | IM 8 |
|---|---|---|---|---|---|---|---|
| yanwai-v10-mini | 57,1 M (4L, h=768) | 105,18 MB (2,84–11,30 ms) | 0,8517 | 93,7 % / 86,1 % / 83,6 % / 89,8 % | no disponible completo / 7,25 % / no disponible | 22/22 (0,992) | 8/8 (0 FP) |
| yanwai-v10-lite | 119,2 M (12L) | 124,4 MB (5,0–17,5 ms) | 0,8698 | 93,51 % / 87,79 % / 83,26 % / 91,49 % | 0,8082 / 4,63 % / 5,39 % | 22/22 (0,986) | 8/8 (0 FP) |
| yanwai-v10-tiny | 14,6 M (6L) | 15,33 MB (1,43–4,88 ms) | 0,8215 | 89,70 % / 83,49 % / 82,67 % / 86,37 % | 0,7550 / 8,1 % / no disponible | no disponible | no disponible |
| DeepSeek-Flash | no disponible | no disponible | no disponible | 88,5 % / 85,3 % / 79,6 % / 87,3 % | no disponible | no disponible | no disponible |

La comparativa con DeepSeek-Flash aparece en la model card del autor; el resto de modelos de la familia yanwai-v10 comparten licencia Apache-2.0 y están publicados en el Hub.

## Limitaciones y advertencias

- El modelo solo soporta chino (zh); no se declaran capacidades multilingües.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con conversaciones largas sin validación previa.
- La evaluación se basa en benchmarks del propio autor y conjuntos internos (Suite H, IM 8, replies-v7) sin publicación independiente; los resultados de DeepSeek-Flash provienen de la model card del autor.
- Riesgo de alucinación en clasificación: los falsos positivos y negativos en hostilidad implícita dependen del contexto; la model card reporta FPR de 7,25 % en COLD test, que puede ser alto para moderación automática sin revisión humana.
- El uso de trust_remote_code implica ejecutar código del autor; conviene auditar el repositorio antes de desplegar en producción.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base hfl/rbt4 también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo no incluye tool calling, agentes ni otras capacidades fuera de la clasificación de texto.
- El número de descargas (42) y likes (0) indica una adopción muy limitada; no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-mini
- Demo WASM en el Space: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Modelo base hfl/rbt4: https://huggingface.co/hfl/rbt4
- Modelo hermano yanwai-v10-lite: https://huggingface.co/zha-chicken/yanwai-v10-lite
- Modelo hermano yanwai-v10-tiny: https://huggingface.co/zha-chicken/yanwai-v10-tiny
