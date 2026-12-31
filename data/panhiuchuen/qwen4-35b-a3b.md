# panhiuchuen/Qwen4-35B-A3B

## Resumen
Qwen4-35B-A3B es un modelo multimodal de tipo causal language model con codificador de vision, desarrollado dentro de la serie abierta Qwen4. Combina un Mixture of Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos, a los que se suman un modulo de embeddings de n-gramas de 20.000 millones de parametros y un modulo MTP de 2.000 millones. Su distribucion en el Hub corresponde a `panhiuchuen/Qwen4-35B-A3B`, con licencia Apache 2.0.

El modelo resuelve el problema de desplegar capacidades de razonamiento y agenticas de largo horizonte con un coste de inferencia bajo, gracias a una arquitectura hibrida que alterna Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, y a una ventana de contexto nativa de 1.048.576 tokens. Ademas incorpora codificador de vision y un pipeline `image-text-to-text`, por lo que admite entradas de imagen y texto.

Es relevante ahora porque la serie Qwen4 se presenta como la continuacion de la arquitectura Qwen4 tras Qwen3.8-Flash-Next y Qwen4-Max, orientada a cargas agenticas de larga duracion, desarrollo frontend, modelado 3D y videojuegos, con enfasis declarado en eficiencia de tokens y reduccion de la huella de cache en secuencias largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, Mixture of Experts, embeddings de n-gramas, Gated Residual y modulo MTP; incluye codificador de vision |
| Parametros totales | 35B en el modelo de lenguaje (3B activados), mas 20B de embeddings de n-gramas y 2B de MTP. Metadatos del Hub: 56.823.261.843 parametros en pesos completos |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido, de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens de forma nativa |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers); repo de 113,7 GB |

## Arquitectura y entrenamiento
El modelo emplea 40 capas con un diseno de 10 bloques compuestos por 3 repeticiones de (Gated DeltaNet seguido de bloque MoE) y 1 repeticion de (Qwen Sparse Attention seguido de bloque MoE). La dimension oculta es 2048, con 248.320 tokens de embedding (con padding). Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida de dimension 128, con un presupuesto de 512 bloques o 2048 tokens.

El bloque MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512 por experto. Ademas hay un Gated Residual de 4 ramas con rango de cuello de botella 256, un modulo de embeddings de n-gramas de 10.000.000 entradas (bigramas y trigramas en la capa 2) y un MTP de 1 capa entrenado con multi-steps, actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin cambios en los pesos principales. El entrenamiento abarca las fases de pre-entrenamiento y post-entrenamiento; la model card no detalla el numero de tokens, la composicion del dataset ni el uso concreto de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento en tareas de largo horizonte.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante codificador de vision.
- Capacidades agenticas para flujos de trabajo multi-paso y tareas de larga duracion.
- Programacion orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Ventana de contexto nativa de 1.048.576 tokens con cache reducida gracias a la atencion lineal.
- Decodificacion especulativa mediante modulo MTP de 1 capa.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso, con niveles de esfuerzo claramente separados.
- Compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y funcion calling: no disponible de forma explicita en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso
- Asistentes agenticos de larga duracion: el modelo puede mantener objetivos a lo largo de muchas interacciones gracias a su contexto nativo de 1.048.576 tokens, reduciendo la perdida de informacion en tareas prolongadas.
- Desarrollo frontend asistido: la combinacion de codigo y vision permite analizar capturas de interfaz y generar o corregir componentes con coherencia visual.
- Modelado 3D y prototipado de videojuegos: el modelo esta orientado a entregables creativos en herramientas profesionales, por lo que puede apoyar la generacion de scripts y activos integrados en pipelines de produccion.
- Analisis de documentos extensos con imagenes: informes, planos o capturas junto a texto largo pueden procesarse en una sola ventana, util para auditoria tecnica y revision de contratos.
- Automatizacion de flujos de conocimiento profesional: la model card menciona Work360 como benchmark interno de flujos industriales y profesionales, escenario donde el modelo actua como asistente de trabajo.
- Servicio de inferencia de alto rendimiento: con solo 3B de parametros activos y soporte de SGLang, vLLM y TokenSpeed, puede desplegarse en produccion para aplicaciones concurrentes con coste controlado.
- Atencion al cliente multimodal: permite recibir imagenes del usuario junto con texto en conversaciones de varios turnos, manteniendo el historial dentro de una ventana de mas de un millon de tokens.
- Analisis de codigo en repositorios grandes: la ventana de 1.048.576 tokens facilita cargar varios ficheros y su contexto en una unica pasada para revision o refactorizacion.

## Benchmarks y rendimiento
La model card incluye una imagen con resultados de benchmarks (`score.png`) y notas que citan puntuaciones de Artificial Analysis, el leaderboard de Mercor (APEX-Agents v1.1) y benchmarks internos como Work360 y ChartoGraphy. Sin embargo, en la informacion proporcionada no aparecen los valores numericos de esas puntuaciones, por lo que no se presentan tablas comparativas.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware
- Repositorio de pesos de 113,7 GB en safetensors, lo que condiciona el almacenamiento y la VRAM en funcion de la cuantizacion elegida.
- VRAM estimada para inferencia: no disponible de forma oficial; con 35B totales y 3B activos, el peso completo en bf16 supera ampliamente las GPU de consumo, mientras que cuantizaciones de 8 o 4 bits reducen la huella aunque no hay datos publicados en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card recomienda motores de servicio como SGLang, vLLM y TokenSpeed para produccion y alto rendimiento.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput estimados: no disponibles; la model card indica que varian significativamente entre frameworks y recomienda usar las versiones mas recientes.
- El modulo MTP de 1 capa se actualizo para mejorar la velocidad de generacion, pero sin cifras publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales, 3B activos (mas 20B de n-gramas y 2B de MTP) | 1.048.576 tokens | Apache 2.0 | Pesos en Hugging Face y servicio en Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | Referenciado en el blog de Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Referenciado en la model card |

No se dispone de datos numericos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a los datos de arquitectura, contexto, licencia y disponibilidad citados.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma especifica; como modelo generativo de lenguaje mantiene el riesgo habitual en tareas de conocimiento, especialmente con contextos muy largos.
- Limitaciones de contexto o idioma: la ventana nativa es de 1.048.576 tokens, pero la lista de idiomas soportados no esta publicada, por lo que no puede garantizarse cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribucion y aviso de licencia del texto legal.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta y fue creado el 31 de diciembre de 2026, por lo que no hay evidencia publica de validacion comunitaria.
- El identificador del repositorio pertenece al usuario `panhiuchuen`, no a la organizacion oficial Qwen; conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- La cuantizacion disponible no esta documentada y el tamano del repo (113,7 GB) obliga a planificar almacenamiento y ancho de banda.
- El modulo MTP se actualizo para acelerar la generacion; la model card afirma que la calidad de salida no se ve afectada, pero no aporta mediciones.

## Enlaces
- Hugging Face: https://huggingface.co/panhiuchuen/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la informacion proporcionada)
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
