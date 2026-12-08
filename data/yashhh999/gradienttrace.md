# Yashhh999/gradientTrace

## Resumen

gradientTrace es un detector binario de texto generado por IA desarrollado por el usuario Yashhh999. Se construye sobre el encoder `microsoft/deberta-v3-large` (434 millones de parámetros) al que se añade una cabeza lineal de clasificación, y se entrena con pares de texto humano/modelo emparejados por prompt y con particiones disjuntas por generador. El repositorio es la release canónica del proyecto e incluye, además de los pesos del detector, una fusión estilométrica desplegada (`fusions/stylo-ext/`) que combina el logit del transformer con 30 columnas estilométricas.

El modelo resuelve un problema acotado y muy específico: clasificar un pasaje de texto corto como humano o generado por un modelo de lenguaje. No es un modelo generativo ni un asistente: es un clasificador de secuencia que devuelve una probabilidad calibrada. Su relevancia actual radica en la trazabilidad de su evaluación: publica gates congelados, separa el rendimiento por familia y escala del generador, y documenta explícitamente sus fallos (ensayos humanos y textos largos), algo poco habitual en detectores de IA.

La licencia y los idiomas soportados no están declarados en la información disponible. El repositorio ocupa 98,5 GB, un tamaño desproporcionado para 434 millones de parámetros, lo que sugiere que contiene artefactos de benchmark, checkpoints y datos congelados además de los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large) con cabeza lineal de clasificación |
| Parámetros totales | 434.013.185 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana; textos más largos se trocean y se hace mean-pooling |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El detector es un `DeBERTa-v3-large` fine-tuneado con una cabeza lineal de una sola salida; la sigmoide sobre ese logit da una probabilidad en [0, 1] que se multiplica por 100 para obtener el porcentaje que muestra la interfaz web. El modelo se entrena con pares de texto humano y de modelo emparejados por prompt y con particiones disjuntas por generador, de modo que los generadores de evaluación no aparecen en entrenamiento. El repositorio incluye además una fusión estilométrica desplegada (`stylo-ext`) que combina 1 logit del detector con 30 columnas estilométricas y aplica un umbral de corte de 0,8809608438437703 (88,10 %). Existe también un refit sensible a la longitud (`stylo-len-v3`, con 32 columnas estáticas que añaden `log_words`) publicado solo a efectos de registro y no desplegado.

El pipeline de evaluación está congelado en el propio repositorio (`colab/external_gate.py`), y todas las cifras de las tablas se obtienen con la misma celda de scoring. Los textos de más de 512 tokens se trocean y se agregan por media, lo que introduce una dependencia de longitud que el autor documenta explícitamente. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplica a un clasificador, pero no se confirma el esquema de ajuste).

## Capacidades

- Clasificación binaria humano/IA de pasajes de texto corto, con salida de probabilidad calibrada en porcentaje.
- Scoring por fusión: combina el logit del transformer con 30 columnas estilométricas para la decisión desplegada.
- Salida estructurada con `fused`, `detector` y `flagged` (booleano según el umbral 0,88096).
- Troceado y mean-pooling automático para entradas de más de 512 tokens.
- Evaluación por familia y escala de generador (Qwen2.5-3B, Qwen2.5-7B, Mistral-7B) con particiones disjuntas.
- Detección de texto parafraseado con métricas de supervivencia (qué porcentaje de originales detectados escapa tras la reescritura).
- Compatible con text-embeddings-inference y endpoints (según tags del repositorio).
- No soporta tool calling, agentes, visión, audio ni modo thinking: es un clasificador, no un modelo generativo.

## Casos de uso

- Moderación de contenido en plataformas de publicación: clasificar envíos cortos (reseñas, comentarios, titulares) con el detector crudo y usar el umbral de 88,10 % como señal de revisión manual, dado su FPR de 1,00 % en el conjunto agrupado de 800 pares.
- Verificación editorial de noticias breves: el slice de noticias alcanza AUROC 0,9491 con TPR 84,00 % y FPR 1,50 % al corte, adecuado para priorizar colas de revisión en redacciones.
- Auditoría de tareas académicas de formato corto: útil solo en pasajes breves y con advertencia explícita; el propio autor documenta que en ensayos humanos de 150 muestras la fusión marca el 58,67 % como IA, por lo que no debe usarse como veredicto automático en essays.
- Detección de reseñas generadas en comercio electrónico: el slice de reviews da AUROC 0,9498 con FPR 0,50 %, aunque el autor advierte que la fuente humana (Yelp) está vista en entrenamiento, lo que infla la métrica.
- Filtrado de datos sintéticos en pipelines de entrenamiento: usar el detector como filtro de calidad para descartar texto generado por Qwen2.5 o Mistral en corpus mixtos, con la cautela de que la captura cae en textos largos.
- Investigación en detección de IA: el repositorio publica gates congelados, informes y checkpoints v1, lo que permite reproducir las tablas y comparar variantes de fusión sin reentrenar.
- Señal auxiliar en APIs de confianza de contenido: integrar `HybridScorer` como componente de scoring, devolviendo `flag_reliable: false` por encima de 200 palabras tal como hace la interfaz web.

## Benchmarks y rendimiento

Gate externo de formato corto, 800 pares humano/IA, Qwen2.5-3B reservado:

| Slice | n_h / n_ai | AUROC | TPR@cut | FPR@cut |
|---|---|---|---|---|
| news | 400 / 400 | 0,9491 | 84,00 % | 1,50 % |
| reviews | 400 / 400 | 0,9498 | 32,00 % | 0,50 % |
| pooled | 800 / 800 | 0,9421 | 58,00 % | 1,00 % |

AUROC por pares sobre los 400 pares con el mismo prompt: 0,9600 en todos los slices.

Familias reservadas en longitud corta (detector crudo):

| Generador | AUROC agrupado | TPR@1% |
|---|---|---|
| Qwen2.5-3B-Instruct (generador del gate) | 0,9421 | 58,63 % |
| Mistral-7B-Instruct-v0.3 (no visto) | 0,9812 | 82,67 % |
| Qwen2.5-7B-Instruct (no visto) | 0,9519 | 70,00 % |

Ensayos humanos (registro de fallo): al corte desplegado de 88,10 % la fusión marca 88 de 150 ensayos humanos genuinos (58,67 %) con TPR 1,000; en su propio corte al 1 % (0,99095) solo alcanza TPR 0,4067, peor que el detector crudo (0,5533 y 0,44 en dos bancos independientes de 150 ensayos, AUROC 0,9824 y 0,9820).

Noticias de longitud de artículo (Qwen2.5-3B contra CNN/DailyMail, truncado a 343 palabras):

| Ruta | AUROC | TPR@cut | FPR@cut | Corte propio al 1 % |
|---|---|---|---|---|
| Detector crudo, una ventana | 1,0000 | 100,00 % | 3,33 % | 100,00 % / 0,67 % |
| Fusión desplegada, troceada | 0,9998 | 100,00 % | 13,33 % | 99,33 % / 0,67 % |

Mistral-7B-Instruct-v0.3 sobre 150 artículos completos de CNN (media 581 palabras): detector crudo AUROC 1,0000 y 100,00 % TPR (con 86 % FPR a umbral 0,5); fusión desplegada AUROC 0,9994, TPR 99,33 %, FPR 3,33 %.

Paráfrasis: los dos slices medidos superan el TPR limpio agrupado (0,5800): 0,6162 (Qwen, misma familia) y 0,6175 (Mistral, distinta familia). La supervivencia es del 10,6 % y 12,1 % de los originales detectados que escapan.

Refit sensible a la longitud (`stylo-len-v3`, publicado, no por defecto): en su corte propio al 1 % (0,9647) marca 0,0 % de ensayos humanos y 0,0 % de artículos humanos reservados, pero solo captura 74,5 % de noticias IA y 4,7 % de IA de longitud de artículo.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 434 millones de parámetros en fp16 el peso ronda 0,9 GB, pero es una estimación, no un dato del autor.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería alojar el detector en fp16.
- Cabe en GPU de consumo: sí por tamaño de parámetros, aunque no hay confirmación oficial ni cifras de latencia.
- Opciones de despliegue: `transformers` (vía `AutoModelForSequenceClassification`), `gradienttrace.hybrid.HybridScorer`, y compatibilidad declarada con text-embeddings-inference y endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros detectores en la información disponible. Como referencia estructural, el modelo se apoya en `microsoft/deberta-v3-large` (mismo backbone, 434 millones de parámetros, licencia MIT según el modelo base, aunque la licencia de este fine-tune no está declarada). No hay datos de otros detectores de texto IA (por ejemplo, clasificadores basados en RoBERTa o sistemas comerciales) en la información proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- El detector responde al registro, no a la autoría: un párrafo llano de 27 palabras puntuó 8,33 % (no marcado) y uno de 171 palabras 0,09 %, mientras que un texto formulario tipo "In today's fast-paced world…" puntuó 99,19 % (marcado).
- Ensayos y textos de longitud de artículo están fuera de calibración: la fusión marca el 58,67 % de ensayos humanos genuinos al corte desplegado; a umbral 0,5 marca el 88,0 %.
- No se emite veredicto por encima de 200 palabras (`CALIBRATED_MAX_WORDS`); la interfaz web devuelve `flag_reliable: false`.
- La fusión no es estable en longitud: el 3,3 % de artículos humanos completos y el 13,3 % de prefijos de 343 palabras se marcan al mismo corte.
- El texto humanizado o parafraseado sigue siendo el modo de fallo duro: entre el 10,6 % y el 12,1 % de los originales detectados escapan tras la reescritura.
- El slice de reviews usa humanos de Yelp, fuente vista en entrenamiento, lo que puede inflar la métrica de ese slice.
- Un único corte global no mantiene el 1 % de FPR en todos los slices (1,5 % en noticias, 0,5 % en reviews).
- Licencia no declarada: no hay confirmación de permisos para uso comercial; verificar antes de desplegar en producción.
- Idiomas soportados no declarados; el entrenamiento y la evaluación documentados parecen centrados en inglés, pero no se confirma.
- Las puntuaciones son evidencia, no prueba: el propio autor lo indica explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yashhh999/gradientTrace
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Fusión desplegada: https://huggingface.co/Yashhh999/gradientTrace/tree/main/fusions/stylo-ext
- Refit sensible a la longitud: https://huggingface.co/Yashhh999/gradientTrace/tree/main/fusions/stylo-len-v3
- Checkpoint v1 (rama): https://huggingface.co/Yashhh999/gradientTrace/tree/v1
