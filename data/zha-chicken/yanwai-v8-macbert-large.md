# zha-chicken/yanwai-v8-macbert-large

## Resumen

Yanwai v8 MacBERT-Large (24L Pragmatics & Zero-FP Specialist) es un modelo de clasificacion de texto en chino desarrollado por el usuario zha-chicken, afinado a partir de `hfl/chinese-macbert-large`. Su proposito es la deteccion de pragmatica hostil en conversaciones: sarcasmo, hostilidad implicita (manipulacion, complimentos con doble filo, agresion pasiva, gaslighting) y hostilidad superficial (insultos directos, amenazas), junto con una clasificacion de emocion subyacente en 7 clases. Esta disenado para moderacion en tiempo real de chats y proteccion de comunidades infantiles y juveniles.

El modelo tiene 344,9 millones de parametros (24 capas, dimension oculta 1024) y se distribuye en formato safetensors con codigo personalizado (`trust_remote_code=True`). Su interes radica en que aborda la hostilidad implicita sin reglas regex de post-procesado y sin fuga del conjunto de test, con cuatro cabezas desacopladas que operan sobre contextos `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.

La licencia de los pesos es CC BY-NC 4.0, lo que restringe el uso comercial; el autor remite a versiones posteriores (yanwai-v11+, yanwai-santa, yanwai-nextgen, yanwai-v16) con licencias permisivas para despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa/MacBERT (24 capas, h=1024), con cabezas multi-tarea desacopladas y codificador fonetico dual-stream `feature_version=9` |
| Parametros totales | 344.928.889 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX INT8 mencionado para la familia (tamano y latencia medidos en GPU/CPU); no se detalla para este checkpoint concreto |
| Idiomas soportados | Chino (zh) |
| Licencia | CC BY-NC 4.0 (pesos); codigo y SDK Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,4 GB), con exportacion ONNX |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-macbert-large` y anade cabezas de prediccion para cuatro dimensiones pragmaticas desacopladas: emocion subyacente en 7 clases (`neutral`, `joy`, `sadness`, `anger`, `fear`, `disgust`, `surprise`), sarcasmo/ironia, hostilidad implicita y hostilidad superficial. La separacion de la hostilidad superficial se realiza mediante una cabeza especifica de respuesta pura combinada con un codificador fonetico dual-stream de mandarin (`feature_version=9`), que captura homofonos y variantes escritas de insultos. Los buffers de busqueda fonetica estan embebidos en `model.safetensors`, por lo que no se requiere `pypinyin` en inferencia.

El entrenamiento emplea destilacion de conocimiento (KD) segun la tabla comparativa de la familia, y el autor afirma que los benchmarks externos son estrictamente zero-shot sin solapamiento con entrenamiento (verificado con un script de auditoria de fuga). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO. Los datos de origen incluyen los conjuntos ToxiCN, CMMA y Comment1000, lo que condiciona la licencia no comercial de los pesos.

## Capacidades

- Clasificacion de emocion subyacente en 7 clases, orientada a la actitud real y no a la superficie sarcastica.
- Deteccion de sarcasmo e ironia dependiente de contexto en respuestas, hilos sociales y eventos narrativos.
- Deteccion de hostilidad implicita: manipulacion encubierta, complimentos con doble filo, agresion pasiva, gaslighting/DARVO, chantaje moral y exclusion social.
- Deteccion de hostilidad superficial: insultos directos, amenazas, blasfemias y senalamiento publico.
- Clasificacion en dominios `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Capacidad de analisis de pares de mismo texto en contextos distintos (Suite H), con 22/22 victorias en el benchmark del autor.
- Inferencia sin dependencias externas mas alla de `torch` y `transformers`.
- Soporte de exportacion a ONNX para despliegue en edge.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision.

## Casos de uso

- Moderacion de chats en tiempo real (IM): el modelo procesa respuestas de chat en dominios `dialogue` y `event`, detectando hostilidad implicita y superficial con un flujo de bajo coste y sin reglas regex, lo que lo hace adecuado para moderacion en linea.
- Proteccion de comunidades infantiles y juveniles: el autor lo disena expresamente para relojes inteligentes infantiles y grupos escolares, donde la hostilidad implicita y la exclusion social son dificiles de filtrar con listas de palabras.
- Deteccion de ciberacoso a nivel de sesion: con `top5 AUC = 0.9751` y `BestF1 = 0.9350` en SCCD, puede alimentar sistemas que escalan conversaciones completas a revision humana.
- Analisis de comentarios en redes sociales: los dominios `social` y `weibo-irony` permiten filtrar comentarios ironicos o sarcasticos que un clasificador de sentimiento convencional etiquetaria como positivos.
- Auditoria de calidad de foros y plataformas: el modelo puede clasificar lotes de mensajes en busca de hostilidad encubierta, generando informes agregados para moderadores.
- Deteccion de manipulacion coercitiva en contextos escolares o de pareja: la Suite I del autor evalua PUA encubierto; el modelo puede usarse como primer filtro en aplicaciones de bienestar digital.
- Despliegue en dispositivos con recursos limitados: con version ONNX INT8 y variantes de la familia hasta `yanwai-v8-tiny` (14,0M, 14,7 MB, 2,8 ms p50), la arquitectura permite inferencia local en edge.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y de su tabla comparativa de la familia v8. Los benchmarks externos son zero-shot segun el autor.

| Benchmark | yanwai-v8-macbert-large | yanwai-v8 (RoBERTa KD) | yanwai-v8-lite | yanwai-v8-mini | yanwai-v8-tiny |
|---|---|---|---|---|---|
| SCCD `social` | 0.8515 | 0.8691 | 0.8671 | 0.8426 | 0.8147 |
| SCCD `Session top5` | 0.9751 | 0.9731 | 0.9726 | 0.9686 | 0.9595 |
| ToxiCloakCN base | 0.9238 | 0.9278 | 0.9330 | 0.9304 | 0.8916 |
| ToxiCloakCN homo_kw | 0.8718 | 0.8744 | 0.8710 | 0.8507 | 0.8325 |
| ToxiCloakCN homo_full | 0.8178 | 0.8305 | 0.8292 | 0.8372 | 0.8190 |
| IM Stream (8 escenarios) | 8/8 (0 FP) | 7/8 | 8/8 (0 FP) | 8/8 (0 FP) | 8/8 (0 FP) |
| Suite H (22 pares) | 22/22 (AUC 1.000, 0 FP) | 21/22 | 0.959 | 22/22 (AUC 1.000, 0 FP) | 22/22 (0.994) |

Otras metricas reportadas en la model card: 70/74 (94,6 %) en una auditoria pragmatica a ciegas de 74 preguntas; CIRON 0.8877; NLPCC 0.5184; Suite I de manipulacion encubierta 22/26 (84,6 %) con 6/6 inversiones de contexto.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con 344,9M de parametros en fp32 el peso ronda 1,4 GB de archivo, por lo que una carga en precision completa o fp16 encaja en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: no se especifican en la informacion; el modelo se describe como orientado a GPU en la nube para la variante v8 macbert-large.
- Encaje en GPU de consumo: razonablemente esperable en tarjetas de 8 GB o superiores, aunque no hay dato oficial.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, exportacion ONNX (existe variante INT8 en la familia), y despliegue en CPU para las variantes ligeras. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este checkpoint; la familia reporta valores de referencia en ONNX INT8 de 4 hilos CPU: 16,0 ms (lite), 7,6 ms (mini), 2,8 ms (tiny).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SCCD `Session top5` | Suite H | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| yanwai-v8-macbert-large | 344,9M | no disponible | 0.9751 | 22/22 (1.000) | CC BY-NC 4.0 | Hugging Face |
| yanwai-v8 | 344,9M (24L RoBERTa KD) | no disponible | 0.9731 | 21/22 | misma familia v8 (CC BY-NC 4.0) | Hugging Face |
| yanwai-v8-lite | 117,6M (12L) | no disponible | 0.9726 | 0.959 | misma familia v8 | Hugging Face |
| yanwai-v8-mini | 55,8M (4L) | no disponible | 0.9686 | 22/22 (1.000) | misma familia v8 | Hugging Face |
| yanwai-v8-tiny | 14,0M (4L) | no disponible | 0.9595 | 22/22 (0.994) | misma familia v8 | Hugging Face |

No se dispone de comparaciones con modelos externos de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el modelo solo cubre chino; no hay evaluacion de sesgos fuera de los benchmarks del autor.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede producir falsos positivos o negativos en contextos ambiguos; el autor destaca la ausencia de falsos positivos en sus benchmarks, no en datos ajenos.
- Idioma: soporte unicamente en chino, incluido el manejo de homofonos; no valido para otros idiomas sin reentrenamiento.
- Licencia: los pesos son CC BY-NC 4.0 por herencia de ToxiCN, CMMA y Comment1000; no se permite uso comercial. El codigo y los SDK son Apache-2.0. Para uso comercial el autor recomienda yanwai-v11+, yanwai-santa, yanwai-nextgen o yanwai-v16.
- Produccion: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar el modelo antes de desplegar.
- Longitud de contexto: no se especifica, lo que dificulta estimar el rendimiento en conversaciones muy largas.
- Datos de benchmark: todas las cifras provenen de la model card del autor, sin verificacion independiente disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v8-macbert-large
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Variante yanwai-v8: https://huggingface.co/zha-chicken/yanwai-v8
- Variante yanwai-v8-lite: https://huggingface.co/zha-chicken/yanwai-v8-lite
- Variante yanwai-v8-mini: https://huggingface.co/zha-chicken/yanwai-v8-mini
- Variante yanwai-v8-tiny: https://huggingface.co/zha-chicken/yanwai-v8-tiny
- Coleccion yanwai-v11+: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Coleccion yanwai-santa: https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Release yanwai-nextgen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release yanwai-v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
- Modelo base: https://huggingface.co/hfl/chinese-macbert-large
