# zha-chicken/yanwai-v9-mini

## Resumen

Yanwai v9 Mini (`zha-chicken/yanwai-v9-mini`) es un modelo de clasificación de texto en chino especializado en pragmática y detección de hostilidad, desarrollado por el autor de Hugging Face `zha-chicken` como parte de la familia Yanwai v9. Se construye sobre `hfl/rbt4` (RBT4, un transformer de 4 capas con dimensión oculta 768) y se distribuye con 58,27 millones de parámetros en pesos completos. Su objetivo es detectar sarcasmo, ciberacoso, hostilidad implícita y hostilidad superficial en conversaciones de mensajería instantánea y comunidades infantiles o juveniles, sin depender de reglas regex.

El modelo predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases, sarcasmo o ironía, hostilidad implícita (manipulación encubierta, victim blaming con falso apoyo, cumplidos con doble filo, agresión pasiva, gaslighting, chantaje moral) y hostilidad superficial (insultos directos, amenazas, abreviaturas de insultos en pinyin como `cnm` o `nmsl`, abuso camuflado con homófonos o emojis). Está pensado para despliegue en el borde (edge) y en CPU: la versión ONNX con cuantización INT8 mixta por canal ocupa 109,45 MB y alcanza una latencia p50 de entre 2,75 y 9,84 ms en una CPU de 4 hilos.

Su relevancia actual radica en que cubre un nicho concreto —moderación en tiempo real de comunidades juveniles y dispositivos como relojes inteligentes infantiles— con un modelo pequeño, rápido y con licencia no comercial, mientras la propia familia ofrece variantes posteriores (v11+, santa, nextgen, v16) con licencias permisivas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 4 capas, dimensión oculta 768, base `hfl/rbt4` (RBT4) con cabeceras de clasificación personalizadas (`custom_code`) |
| Parametros totales | 58.274.428 (metadatos del Hub); la model card indica 56,6 M (4L, h=768) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX INT8 mixto por canal (per-channel mixed INT8, descrito como "zero-drop"); pesos safetensors en precisión completa |
| Idiomas soportados | Chino (`zh`) |
| Licencia | CC BY-NC 4.0 (pesos); el código y SDK del proyecto Yanwai son Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Pipeline | text-classification |
| Tarea y etiquetas | Detección de sarcasmo, ciberacoso, hostilidad implícita y superficial, clasificación de emociones, pragmática, seguridad juvenil, edge-ai |
| Dominios de inferencia | `standalone`, `social`, `dialogue`, `weibo-irony`, `event` |
| Tamano del repositorio | 0,3 GB |
| Descargas / likes | 40 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-12 / 2026-12-30 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 4 capas y dimensión oculta 768 derivado de `hfl/rbt4`, destilado con doble profesor (dual-teacher knowledge distillation, pesos 0,45/0,55) para comprimir un modelo de la familia en un tamaño de borde. Sobre la base se montan cabeceras que predicen las cuatro dimensiones pragmáticas de forma desacoplada: una cabecera "reply-pure" para separar la hostilidad de la respuesta del contexto, y un codificador de secuencia fonética del mandarín de doble flujo con invariancia a la confusión `f↔h` del mandarín del sur, que permite detectar insultos escritos con homófonos o abreviaturas en pinyin.

El entrenamiento se apoya en conjuntos como `ToxiCN`, `CMMA` y `Comment1000` (cuyas condiciones no comerciales arrastran la licencia de los pesos) y, según la model card, se valida sin solapamiento con los benchmarks externos: `STAIR-BUPT/SCCD`, `Social-AI-Studio/ToxiCloakCN` y el conjunto anotado por humanos `COLD test` de Tsinghua, con una auditoría de fuga (`scripts/audit_v6_leakage.py --synth-v9`) que verifica 0 % de solapamiento. La model card destaca que el modelo no usa reglas regex de hostilidad (`feature_version=10`), y que los búferes de búsqueda fonética del mandarín están incrustados nativamente en `model.safetensors`, de modo que la inferencia no requiere `pypinyin` ni el repositorio de entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Clasificación conjunta y desacoplada de cuatro dimensiones pragmáticas: emoción subyacente (7 clases: `neutral`, `joy`, `sadness`, `anger`, `fear`, `disgust`, `surprise`), sarcasmo/ironía, hostilidad implícita y hostilidad superficial.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con falso apoyo y giro concesivo, cumplidos con doble filo, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión encubierta en entornos escolares.
- Detección de hostilidad superficial: insultos directos, amenazas, abreviaturas de insultos en pinyin (`cnm`, `nmsl`, `sb`) y abuso camuflado con homófonos o emojis.
- Razonamiento sensible al contexto en cinco dominios: texto aislado (`standalone`), hilo social (`social`), respuesta de diálogo (`dialogue`), ironía de Weibo (`weibo-irony`) y evento narrativo (`event`).
- Invariancia fonética del mandarín del sur (`f↔h`) gracias al codificador fonético de doble flujo.
- Inferencia en navegador mediante demo WASM 100 % local (0 bytes subidos).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni agentes multi-paso; el modelo es exclusivamente de extracción de características y clasificación.

## Casos de uso

- Moderación en tiempo real de chats infantiles y juveniles: el modelo clasifica mensajes entrantes en milisegundos (2,75–9,84 ms p50 en CPU de 4 hilos) para marcar sarcasmo, hostilidad implícita o insultos camuflados, lo que lo hace adecuado para relojes inteligentes y foros escolares.
- Detección de exclusión encubierta y acoso escolar en hilos sociales: el dominio `social` y la cabecera de hostilidad implícita permiten identificar comentarios como "yo, que tú ni iría" en conversaciones de grupo sin reglas léxicas explícitas.
- Filtrado de insultos con abreviaturas o homófonos en comunidades de mensajería: el codificador fonético detecta `cnm`, `nmsl` y variantes homofónicas (`f`/`h`) que los filtros basados en diccionario pasan por alto.
- Análisis de ironía y sarcasmo en redes sociales chinas: el dominio `weibo-irony` permite etiquetar respuestas irónicas para estudios de opinión o moderación de comunidades.
- Investigación en pragmática computacional: el modelo sirve como referencia de borde para comparar métodos de detección de implícitos en chino, con benchmarks públicos y reproducibles (`SCCD`, `ToxiCloakCN`, `COLD test`).
- Clasificación de emociones subyacentes en encuestas o feedback de usuarios: la salida de 7 clases distingue la actitud real del hablante frente al contenido literal sarcástico, útil para análisis de sentimiento en productos juveniles.
- Despliegue offline en el navegador: la demo WASM y el ONNX INT8 permiten moderar contenido localmente sin enviar texto a servidores, relevante para privacidad de menores.
- Detección de victim blaming y manipulación en foros de apoyo: el dominio `event` identifica mensajes con falso apoyo y giro concesivo que resultan hostiles pese a un tono amable.

## Benchmarks y rendimiento

La model card reporta resultados de la familia Yanwai v9; para `yanwai-v9-mini` los datos parciales disponibles son:

| Benchmark | Resultado de `yanwai-v9-mini` |
|---|---|
| SCCD `social_thread` | 0,8495 (+0,69 pt frente a `v8-mini`) |
| COLD test (Tsinghua) | +2,87 pt (valor absoluto no disponible) |
| `replies-v7` | 65/74 (+3) |
| Prueba de 62 preguntas | 93,5 % (+8,0 %) |
| Suite H (22 pares) | 22/22, ROC AUC = 1,000, 0/22 falsos positivos (21/22 TP en INT8) |
| IM 8 escenarios | 8/8, 0 falsos positivos |
| Insultos cortos | 14/15 (detecta `cnm` y `nmsl` en zero-shot) |
| ToxiCloakCN `homo_kw` (conjunto no visto) | 0,8614 (+1,07 pt) |
| ToxiCloakCN `homo_full` (conjunto no visto) | 0,8378 |

La model card incluye además una tabla comparativa de la familia v9 que se truncó en la información disponible; las filas completas de `yanwai-v9-lite` y `yanwai-v9-tiny` aparecen parcialmente y no se reproducen valores no confirmados.

## Requisitos de hardware

- VRAM estimada: el modelo en safetensors de precisión completa ocupa 58,27 M de parámetros (repo de 0,3 GB); en inferencia FP32 ocupa aproximadamente 0,23 GB de pesos y en FP16 o BF16 aproximadamente 0,12 GB, cifras estimadas a partir del número de parámetros, ya que no se publican requisitos de VRAM en la información disponible.
- ONNX INT8 mixto por canal: 109,45 MB, con latencia p50 de 2,75, 8,59 y 9,84 ms en CPU de 4 hilos según el escenario.
- CPU: el objetivo principal del modelo es la inferencia en CPU de borde; no se especifican modelos de GPU recomendados.
- GPU de consumo: por tamaño (58 M de parámetros) cabe con holgura en cualquier GPU de consumo, aunque no se reportan cifras de GPU concretas.
- Opciones de despliegue: `transformers` (4.x y 5.x, con `trust_remote_code=True`), ONNX Runtime para el paquete INT8 y ejecución WASM en el navegador mediante la demo de Hugging Face Spaces; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 2,75–9,84 ms en CPU de 4 hilos con el modelo ONNX INT8; no se reporta throughput en tokens por segundo ni latencia con GPU.

## Comparativa con modelos similares

Comparativa dentro de la familia Yanwai v9, con los datos parciales disponibles en la información proporcionada:

| Modelo | Parametros / arquitectura | ONNX INT8 (CPU 4T) | SCCD `social` | ToxiCloakCN `homo_kw` | Suite H | Insultos cortos / IM 8 |
|---|---|---|---|---|---|---|
| `yanwai-v9-mini` | 58,27 M (4L, h=768) | 109,45 MB (2,75–9,84 ms p50) | 0,8495 (`social_thread`) | 0,8614 | 22/22 (ROC AUC 1,000) | 14/15 / 8/8 (0 FP) |
| `yanwai-v9-lite` | 118,4 M (12L, MacBERT KD) | 123,6 MB (6,1–20,4 ms) | 0,8718 (ρ=0,8009) | 0,8829 | 22/22 (0,977) | 15/15 / 8/8 (0 FP) |
| `yanwai-v9-tiny` | 14,3 M (6L, MiniRBT KD) | 15,06 MB (1,17–2,83 ms) | 0,8172 | 0,894 (dato parcial) | No disponible | No disponible |

Las tres variantes comparten licencia CC BY-NC 4.0 en los pesos. La model card remite a `yanwai-v11+`, `yanwai-santa`, `yanwai-nextgen` y `yanwai-v16` como alternativas con licencia Apache-2.0 o MIT para uso comercial, pero no se incluyen sus especificaciones ni resultados en la información disponible. No se proporcionan modelos comparables externos a la familia.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0 en los pesos: prohíbe el uso comercial. La model card atribuye esta restricción a los conjuntos upstream `ToxiCN`, `CMMA` y `Comment1000`, y recomienda las variantes v11+, santa, nextgen o v16 para despliegues comerciales libres de CC BY-NC.
- Idioma único: solo chino; no hay soporte documentado para otros idiomas, y el codificador fonético está específicamente adaptado al mandarín (con invariancia `f↔h` del mandarín del sur).
- Longitud de contexto no documentada: la model card no publica el máximo de tokens de entrada ni el comportamiento para hilos muy largos.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero las probabilidades de las cabeceras pueden producir falsos positivos o negativos; la model card reporta 0 falsos positivos en Suite H e IM 8, pero no datos de falsos positivos en conjuntos externos amplios.
- Sesgos: no se documentan análisis de sesgo por género, edad o variante dialectal; el modelo está entrenado con datos de redes sociales chinas, lo que puede introducir sesgos propios de esas fuentes.
- Restricciones de uso en producción: los conjuntos de evaluación externa son zero-shot, pero el modelo no sustituye una revisión humana en moderación sensible (abuso de menores, amenazas graves); la model card no documenta calibración de umbrales.
- Dependencia de `trust_remote_code=True` y de código personalizado, lo que implica revisar y auditar el código antes de desplegarlo en entornos productivos.
- Compatibilidad: la model card indica compatibilidad con `transformers` 4.x y 5.x, pero no se documentan entornos de ONNX Runtime específicos ni requisitos de sistema operativo.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v9-mini
- Demo WASM en Hugging Face Spaces: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Colección Yanwai v11+: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Colección Yanwai Santa: https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Release Yanwai NextGen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release Yanwai v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
- Variantes de la familia: https://huggingface.co/zha-chicken/yanwai-v9-lite y https://huggingface.co/zha-chicken/yanwai-v9-tiny
- Modelo base: https://huggingface.co/hfl/rbt4
