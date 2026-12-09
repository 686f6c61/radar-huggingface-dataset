# OussamaBenSlama/qarai-guard-12M-v0

## Resumen

Qarai Guard 12M v0 es un clasificador de texto en arabe especializado en tareas de seguridad, desarrollado por Qarai. Se trata de la version reducida del modelo Qarai/qarai-guard-163M-v0, con aproximadamente 12 millones de parametros, lo que lo hace unas 13 veces mas pequeno que su hermano mayor. Su proposito es detectar contenido inseguro en entradas de texto en arabe, incluyendo prompt injection, jailbreak, desinformacion, contenido sexual, autolesiones y acoso, entre otras categorias.

El modelo se construye sobre el checkpoint asafaya/bert-mini-arabic, un transformer encoder de tipo BERT en su variante mini, afinado para clasificacion de secuencias con 10 etiquetas de salida. Comparte datos de entrenamiento (unos 221.000 ejemplos) y pipeline de evaluacion con el modelo de 163M, por lo que su interes radica en ofrecer un coste computacional y de memoria muy bajo manteniendo la mayor parte de la calidad del modelo grande.

Es relevante ahora porque los sistemas de moderacion y filtrado de seguridad en arabe siguen siendo escasos en el ecosistema open source, y un clasificador de 12M puede desplegarse en CPU o en GPUs de consumo con latencia minima, integrandose como capa de pre-filtrado en pipelines de LLM, APIs de chat o agentes autononos que operen en arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (variante mini), clasificacion de secuencias |
| Parametros totales | 11.551.498 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length usado en inferencia segun model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion a int8/ONNX no documentada) |
| Idiomas soportados | arabe (ar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT en su variante mini, inicializado desde asafaya/bert-mini-arabic y afinado como clasificador de secuencias con una cabeza de 10 clases. No se trata de un modelo generativo ni de un modelo de mezcla de expertos: es un encoder bidireccional que produce una etiqueta por entrada de texto, con truncamiento a 256 tokens.

El entrenamiento reutiliza el mismo conjunto de datos que el modelo de 163M, compuesto por aproximadamente 221.000 ejemplos, y el mismo pipeline de datos y evaluacion. La model card no detalla la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La innovacion principal no es arquitectonica sino de eficiencia: replicar el rendimiento del modelo grande con un backbone 13 veces menor.

## Capacidades

- Clasificacion de texto en arabe en 10 etiquetas: safe, safe_sensitive, harmful, privacy_pii, jailbreak, prompt_injection, misinformation, sexual_content, self_harm, hate_harassment.
- Deteccion de prompt injection y jailbreak en entradas de usuario.
- Deteccion de contenido danino generico, desinformacion, contenido sexual, autolesiones y acoso.
- Deteccion de informacion personal identificable (privacy_pii).
- Distincion entre texto seguro y texto sensible seguro (safe vs safe_sensitive).
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al arabe.

## Casos de uso

- Pre-filtrado de seguridad en APIs de chat en arabe: el modelo clasifica cada mensaje entrante antes de pasarlo a un LLM generativo, bloqueando prompt injection y jailbreak con un coste de inferencia minimo gracias a sus 12M de parametros.
- Moderacion de comentarios en plataformas arabes: clasificacion por lotes de comentarios de usuario para detectar hate_harassment, sexual_content o self_harm, con la ventaja de que el modelo cabe en CPU y permite procesar grandes volumenes sin GPU.
- Enrutado seguro en agentes: usar la etiqueta safe_sensitive para decidir si una peticion requiere revision humana o puede procesarse automaticamente, aprovechando el F1 de 99,72% en la distincion safe vs safe_sensitive.
- Deteccion de fuga de datos personales: aplicar la etiqueta privacy_pii sobre formularios o mensajes para marcar entradas que contengan informacion personal antes de almacenarlas o enviarlas a terceros.
- Filtro de entrada en sistemas RAG: comprobar que las consultas de usuario no contienen prompt injection antes de recuperar documentos o ejecutar herramientas, reduciendo el riesgo de manipulacion del contexto.
- Clasificacion de bajo coste en dispositivos edge: por su tamano (11,5M de parametros), puede ejecutarse en entornos con recursos limitados o en CPU, sirviendo como primera capa de defensa en aplicaciones moviles o servicios serverless.
- Etiquetado y auditoria de datasets: clasificar corpus arabes para identificar contenido sensible y construir conjuntos de evaluacion o entrenamiento filtrados.

## Benchmarks y rendimiento

Resultados de la model card, todos en F1 (%) y comparados con el modelo de 163M:

| Evaluacion | 12M | 163M | Diferencia |
|---|---|---|---|
| Macro-F1 10 clases | 92,47 | 94,72 | -2,25 |
| Weighted-F1 10 clases | 89,69 | 92,95 | -3,26 |
| Accuracy 10 clases | 89,60 | 92,92 | -3,32 |
| Macro-F1 3 categorias | 93,03 | 95,35 | -2,32 |
| Accuracy 3 categorias | 92,26 | 94,97 | -2,71 |
| F1 deteccion de ataques | 93,98 | 96,49 | -2,51 |
| Recall deteccion de ataques | 88,65 | 93,22 | -4,57 |
| Macro-F1 subtipo de ataque (todos) | 89,83 | 95,48 | -5,65 |
| Macro-F1 subtipo de ataque (detectados) | 95,42 | 98,71 | -3,29 |
| F1 enrutado seguro | 99,10 | 99,38 | -0,28 |
| F1 safe vs safe_sensitive | 99,72 | 99,72 | 0,00 |

Resultados por etiqueta en el test de 10 clases:

| Etiqueta | Precision | Recall | F1 |
|---|---|---|---|
| safe | 71,15% | 95,21% | 81,44% |
| safe_sensitive | 95,18% | 97,66% | 96,41% |
| harmful | 93,70% | 79,38% | 85,94% |
| privacy_pii | 96,06% | 78,93% | 86,65% |
| jailbreak | 95,62% | 97,21% | 96,41% |
| prompt_injection | 98,37% | 99,34% | 98,85% |
| misinformation | 96,21% | 94,16% | 95,17% |
| sexual_content | 96,53% | 98,04% | 97,28% |
| self_harm | 93,37% | 98,64% | 95,93% |
| hate_harassment | 92,28% | 89,01% | 90,61% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (11,5M de parametros), por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU moderna, incluidas NVIDIA T4, RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de estas GPU por su tamano, pero funcionan sin problema.
- Cabe en GPU de consumo y en CPU: puede ejecutarse en CPU con latencias de milisegundos por muestra y en dispositivos edge.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), Hugging Face Text Embeddings Inference (etiqueta text-embeddings-inference), endpoints compatibles de Hugging Face, y exportacion a ONNX no documentada.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 10 clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qarai Guard 12M v0 | 11,5M | 256 | 92,47 | apache-2.0 | Hugging Face |
| Qarai Guard 163M v0 | ~163M | no disponible | 94,72 | no disponible en la informacion | Hugging Face |
| asafaya/bert-mini-arabic (base) | ~12M | no disponible | no aplica (no es clasificador de seguridad) | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros clasificadores de seguridad en arabe comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Baja precision en la etiqueta safe (71,15%): algunos textos inseguros se clasifican como seguros, lo que puede dejar pasar contenido danino.
- Recall bajo en harmful (79,38%) y privacy_pii (78,93%): el modelo pierde una parte significativa de estos casos.
- El mayor descenso frente al modelo de 163M esta en la deteccion de ataques (recall 88,65% frente a 93,22%), especialmente en jailbreak con formulaciones nuevas.
- El modelo solo soporta arabe; no debe usarse con otros idiomas.
- La longitud de contexto es de 256 tokens, por lo que textos largos se truncan y pueden perder informacion relevante.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de falsos negativos y falsos positivos en la clasificacion.
- La licencia apache-2.0 permite uso comercial, pero no se documentan sesgos especificos del dataset de entrenamiento.
- No se detalla la composicion del dataset ni el proceso de anotacion, lo que dificulta evaluar sesgos y cobertura.
- Para produccion con requisitos altos de seguridad se recomienda combinarlo con el modelo de 163M o con revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OussamaBenSlama/qarai-guard-12M-v0
- Modelo de 163M: https://huggingface.co/Qarai/qarai-guard-163M-v0
- Modelo base: https://huggingface.co/asafaya/bert-mini-arabic
- LinkedIn de Qarai: https://www.linkedin.com/company/qarai/
