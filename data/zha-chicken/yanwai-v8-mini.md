# zha-chicken/yanwai-v8-mini

## Resumen

言外 Yanwai v8 Mini (4L Mobile & Ultra-Fast CPU Edge) es un modelo neuronal de pragmática y hostilidad en chino desarrollado por el usuario zha-chicken. Se trata de la variante más ligera de la familia yanwai-v8, construida mediante destilación de conocimiento de dos profesores sobre el modelo base hfl/rbt4 (RoBERTa chino de 4 capas y 768 dimensiones de ocultación). Con 55,8 millones de parámetros, resuelve un problema concreto: detectar sarcasmo, hostilidad implícita, hostilidad superficial y emoción subyacente en texto chino, sin reglas regex de posprocesado y sin fuga de conjunto de pruebas.

El modelo predice de forma conjunta cuatro dimensiones pragmáticas desacopladas (emoción de 7 clases, sarcasmo, hostilidad implícita y hostilidad superficial) en cinco contextos: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`. Está orientado a la protección en tiempo real en mensajería instantánea y comunidades infantiles y juveniles, como relojes inteligentes para niños. Su relevancia actual radica en que ofrece una huella de 54,67 MB en ONNX INT8 dinámico y una latencia p50 de 7,63 ms en CPU de 4 hilos, lo que permite clasificación pragmática en dispositivos de borde sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (RoBERTa chino de 4 capas, h=768), destilación twin-teacher |
| Parámetros totales | 55,8 millones (55.911.289 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 dinámico (ONNX); pesos safetensors en precisión nativa |
| Idiomas soportados | chino (zh) |
| Licencia | CC BY-NC 4.0 (pesos); código y SDK Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint hfl/rbt4 (4 capas, 768 dimensiones) y se entrena mediante destilación twin-teacher (dos profesores) hacia una arquitectura de 4 capas. Incorpora un codificador dual-stream de secuencias fonéticas en mandarín (`feature_version=9`) y una cabeza de respuesta pura que desacopla la hostilidad superficial de la implícita. Los búferes de consulta fonética del mandarín están incrustados de forma nativa en `model.safetensors`, de modo que la inferencia no requiere `pypinyin` ni el repositorio de entrenamiento. No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. Según la model card, los benchmarks externos son estrictamente zero-shot sin solapamiento de entrenamiento, verificado mediante `scripts/audit_v6_leakage.py --synth-v8`.

## Capacidades

- Clasificación pragmática en cinco dominios de contexto: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Predicción conjunta de cuatro dimensiones: emoción de 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), sarcasmo, hostilidad implícita y hostilidad superficial.
- Detección de hostilidad implícita: manipulación encubierta, cumplidos con segundas intenciones, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusión social escolar.
- Detección de hostilidad superficial: profanidad explícita, insultos personales directos, amenazas y escarnio público.
- Reconocimiento de interferencias homofónicas a nivel de frase completa (ToxiCloakCN).
- Capacidad de cambio de contexto (context flips): la misma frase se clasifica de forma distinta según el contexto narrativo.
- No dispone de forcejeo de herramientas, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Detección de hostilidad implícita en mensajería instantánea: el modelo acepta `reply` y `previous` en dominio `dialogue` para señalar agresividad pasiva o manipulación en conversaciones de grupo en tiempo real, con latencia p50 de 7,63 ms en CPU de 4 hilos.
- Seguridad infantil en relojes inteligentes: la variante mini permite ejecutar la clasificación de hostilidad y emoción subyacente en el propio dispositivo, sin enviar el texto a la nube, gracias a su huella ONNX de 54,67 MB.
- Detección de acoso escolar en hilos sociales: con dominio `social`, el modelo obtiene 0,9686 en `SCCD` (sesión top-5), lo que permite filtrar mensajes de comunidades escolares con alta precisión.
- Moderación de comentarios con homófonos: en el conjunto `ToxiCloakCN` sin ver, alcanza un AUC de 0,8372 sobre frases con sustituciones homofónicas, útil para foros donde se evaden filtros léxicos.
- Análisis de ironía en Twitter/Weibo: el dominio `weibo-irony` permite detectar sarcasmo en publicaciones cortas para estudios de opinión o moderación de plataformas.
- Clasificación de emoción subyacente en atención al usuario: el modelo predice la emoción real por debajo de la superficie sarcástica, lo que ayuda a escalar conversaciones con clientes frustrados.
- Análisis forense de casos de acoso: el dominio `event` y los pares de contexto (`Suite H`, 22/22, 0 falsos positivos) permiten discriminar la misma frase según la situación, útil para revisar transcripciones con contexto narrativo.

## Benchmarks y rendimiento

Los datos proceden de la tabla de la familia yanwai-v8 incluida en la model card; todos los conjuntos externos son zero-shot sin solapamiento de entrenamiento.

| Modelo | Params / Arquitectura | Tamaño ONNX INT8 (CPU 4T p50) | `SCCD` social / Session top-5 | `ToxiCloakCN` sin ver (base / homo_kw / homo_full) | IM Stream (8 escenarios) | `Suite H` (22 pares) |
|---|---|---|---|---|---|---|
| yanwai-v8 | 344,9M (24L RoBERTa KD) | GPU en nube | 0,8691 / 0,9731 | 0,9278 / 0,8744 / 0,8305 | 7/8 | 21/22 |
| yanwai-v8-macbert-large | 344,9M (24L MacBERT) | GPU en nube | 0,8515 / 0,9751 | 0,9238 / 0,8718 / 0,8178 | 8/8 (0 FP) | 22/22 (1,000, 0 FP) |
| yanwai-v8-lite | 117,6M (12L MacBERT KD) | 114,0 MB (16,0 ms) | 0,8671 / 0,9726 | 0,9330 / 0,8710 / 0,8292 | 8/8 (0 FP) | 0,959 |
| **yanwai-v8-mini** | **55,8M (4L RBT4 KD)** | **54,7 MB (7,6 ms)** | **0,8426 / 0,9686** | **0,9304 / 0,8507 / 0,8372** | **8/8 (0 FP)** | **22/22 (1,000, 0 FP)** |
| yanwai-v8-tiny | 14,0M (4L MiniRBT KD) | 14,7 MB (2,8 ms) | 0,8147 / 0,9595 | 0,8916 / 0,8325 / 0,8190 | 8/8 (0 FP) | 22/22 (0,994) |

La model card también indica una latencia de 1,59 ms para entradas cortas de 6 tokens en CPU de 4 hilos y un throughput de 5.597 msg/s en `SCCD` (sesión).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 55,8M de parámetros en FP32 ocupa aproximadamente 224 MB, y en ONNX INT8 dinámico pesa 54,67 MB.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU de borde.
- Cabe en cualquier GPU de consumo, incluida RTX 4090, y en CPU de 4 hilos (p50 de 7,63 ms en 41 tokens).
- Opciones de despliegue: ONNX Runtime (INT8 dinámico), transformers con `trust_remote_code=True`.
- Latencia y throughput: 7,63 ms p50 (4T CPU, 41 tokens), 1,59 ms (6 tokens), 5.597 msg/s en `SCCD`.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño ONNX INT8 | `SCCD` social | `ToxiCloakCN` homo_full | `Suite H` | Licencia |
|---|---|---|---|---|---|---|
| yanwai-v8-mini | 55,8M (4L) | 54,7 MB | 0,8426 | 0,8372 | 22/22 (1,000) | CC BY-NC 4.0 |
| yanwai-v8-lite | 117,6M (12L) | 114,0 MB | 0,8671 | 0,8292 | 0,959 | CC BY-NC 4.0 |
| yanwai-v8 (24L) | 344,9M (24L) | no disponible | 0,8691 | 0,8305 | 21/22 | CC BY-NC 4.0 |

Frente a los modelos de la misma familia, v8-mini sacrifica algo de rendimiento en `SCCD` social (0,8426 frente a 0,8691 del 24L) a cambio de multiplicar por más de 6 la reducción de tamaño y latencia, y logra el mejor resultado de toda la familia en `ToxiCloakCN` homo_full (0,8372). No se dispone de otros modelos comparables de pragmática china en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0 en los pesos: prohibido el uso comercial. El autor indica que las versiones `yanwai-v11+`, `yanwai-santa`, `yanwai-nextgen` y `yanwai-v16` están libres de cláusulas non-commercial.
- La model card etiqueta esta versión como Legacy Academic Release; se recomienda no desplegarla en producción comercial.
- Riesgo de alucinación en clasificación: aunque los resultados en `ToxiCloakCN` y `Suite H` son altos, se trata de predicciones probabilísticas; los umbrales deben calibrarse por dominio.
- Soporte exclusivo de chino: no se ha validado su rendimiento en otros idiomas.
- Sesgos no documentados en la información proporcionada.
- Longitud máxima de contexto no documentada, lo que puede afectar a textos narrativos o conversaciones muy largas.
- Requiere `trust_remote_code=True` en transformers por código personalizado, lo que implica revisar el código antes de ejecutarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v8-mini
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Colección yanwai-v11+: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Colección yanwai-santa: https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Release yanwai-nextgen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release yanwai-v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
- Variantes de la familia: https://huggingface.co/zha-chicken/yanwai-v8, https://huggingface.co/zha-chicken/yanwai-v8-macbert-large, https://huggingface.co/zha-chicken/yanwai-v8-lite, https://huggingface.co/zha-chicken/yanwai-v8-tiny
