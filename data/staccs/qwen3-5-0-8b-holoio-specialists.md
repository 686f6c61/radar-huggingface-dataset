# staccs/Qwen3.5-0.8B-HoloIO-Specialists

## Resumen

Qwen3.5-0.8B-HoloIO-Specialists es un conjunto de 15 adaptadores LoRA de baja graduacion (rank 8) entrenados sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario staccs dentro del proyecto HoloIO Lab. Cada adaptador especializa al modelo base en una categoria concreta (agent-harness, coding, finance, legal, structured-output, etc.) y se distribuye en un formato propio de MultiLoRA denominado HoloIO, con ficheros `adapter.safetensors` acompanados de un `manifest.json` por categoria.

El objetivo del proyecto es ofrecer un enrutador ("Arrow router") que despache cada consulta al especialista adecuado, de modo que un modelo de 0,8B parametros pueda alcanzar precisiones cercanas al 100% en tareas acotadas sin necesidad de un modelo mayor. El autor reporta mejoras en 14 de las 15 categorias frente al modelo base, aunque con evaluaciones auto-ejecutadas de 60 items por categoria y sin verificador independiente.

Es relevante ahora porque ejemplifica una tendencia practica: especializacion mediante adaptadores de bajo rango sobre modelos pequenos, con enrutado dinamico, para despliegues de bajo coste en GPU de consumo. No obstante, la ausencia de benchmarks independientes y el uso de un formato de adaptador no estandar limitan su adopcion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B) + 15 adaptadores LoRA de rango 8 sobre 114 modulos objetivo (q/k/v/o/out/gate/up/down) |
| Parametros totales | 0,8B en el modelo base; parametros de cada adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter.safetensors` en formato HoloIO MultiLoRA (no compatible con PEFT `adapter_model.safetensors`) + `manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y anade 15 adaptadores LoRA independientes, uno por categoria. Cada adaptador tiene rango 8, alpha 16 y escala 2,0, y afecta a 114 modulos objetivo repartidos en 8 tipos de proyeccion (q, k, v, o, out, gate, up y down). Los tensores se almacenan con la nomenclatura `<module>.a` y `<module>.b` en un fichero `adapter.safetensors` propio del proyecto HoloIO, que no es legible directamente por `PeftModel` de PEFT.

El entrenamiento de cada categoria se realizo con 260 items generados mediante plantillas (`train_hfindex_specialists.gen_example`), 60 items reservados para evaluacion, semilla 8401, 220 pasos de optimizador, batch 4, learning rate 2e-4, rango 8, alpha 16 y escala 2,0. No se documenta el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor proporciona los scripts `scripts/train_hfindex_specialists.py` (entrenador) y `scripts/serve_holoio_ladder.py` (enrutador y servidor) en el repositorio de GitHub del proyecto.

## Capacidades

- Generacion de texto especializada por categoria mediante adaptadores LoRA independientes.
- Enrutado automatico ("Arrow router") que selecciona el especialista adecuado segun la categoria de la consulta.
- Categorias cubiertas: agent-harness, alignment-research, coding, creative-style, crypto, finance, knowledge-citation, language, legal, multimodal, reasoning-decision, retrieval-embedding, science-medical, security y structured-output.
- Soporte de salida estructurada (categoria structured-output con 60/60 en la evaluacion auto-ejecutada).
- Razonamiento y toma de decisiones (categoria reasoning-decision con 60/60).
- Citas y conocimiento (categoria knowledge-citation con 60/60).
- Capacidades multilingues: no disponibles de forma explicita; la categoria "language" reporta 60/60 en la evaluacion del autor.
- No se documenta soporte de tool calling, function calling ni modo thinking.

## Casos de uso

- Enrutado de consultas por dominio en un asistente unico: el Arrow router despacha cada peticion al adaptador de la categoria correspondiente (finance, legal, coding, etc.) sobre un unico modelo base de 0,8B, reduciendo el coste frente a desplegar varios modelos especializados.
- Generacion de salida estructurada: el adaptador structured-output (60/60 en evaluacion auto-ejecutada) puede emplearse para producir JSON u otros formatos validos en pipelines de extraccion de datos, aunque requiere verificacion posterior por la ausencia de benchmarks independientes.
- Clasificacion y decision en flujos de agentes: el adaptador agent-harness (60/60) y reasoning-decision (60/60) permiten construir bucles de decision multi-paso en entornos de bajo presupuesto de computo.
- Analisis financiero basico: el adaptador finance (55/60) puede usarse para resumir o interpretar documentos financieros en un entorno controlado, siempre con supervision humana por la naturaleza del dominio.
- Filtrado de seguridad en contenidos: el adaptador security (60/60) puede integrarse como capa de moderacion o comprobacion de politicas antes de servir respuestas.
- Generacion creativa y de estilo: el adaptador creative-style (60/60) es adecuado para tareas de redaccion con tono controlado en aplicaciones de bajo coste.
- Recuperacion y embeddings: el adaptador retrieval-embedding (51/60) puede emplearse como componente auxiliar en pipelines RAG, aunque su precision es inferior a la de los adaptadores mejor evaluados.

## Benchmarks y rendimiento

Resultados auto-evaluados por el autor (60 items reservados por categoria, generados con plantillas, sin verificador independiente; `canonical: false`):

| Categoria | Precision base | Precision tras adaptador | Mejora |
|---|---|---|---|
| agent-harness | 0,750 | 1,000 (60/60) | si |
| alignment-research | 0,683 | 1,000 (60/60) | si |
| coding | 0,017 | 0,567 (34/60) | si |
| creative-style | 0,617 | 1,000 (60/60) | si |
| crypto | 0,000 | 0,050 (3/60) | si |
| finance | 0,017 | 0,917 (55/60) | si |
| knowledge-citation | 0,000 | 1,000 (60/60) | si |
| language | 0,433 | 1,000 (60/60) | si |
| legal | 1,000 | 1,000 (60/60) | no |
| multimodal | 0,533 | 0,983 (59/60) | si |
| reasoning-decision | 0,433 | 1,000 (60/60) | si |
| retrieval-embedding | 0,517 | 0,850 (51/60) | si |
| science-medical | 0,000 | 0,617 (37/60) | si |
| security | 0,517 | 1,000 (60/60) | si |
| structured-output | 0,000 | 1,000 (60/60) | si |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 0,8B parametros, la inferencia en precision completa (fp16/bf16) requiere del orden de 1,6-2 GB de VRAM, y en cuantizacion de 4 bits aproximadamente 0,5-0,7 GB, aunque estos valores son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: no disponibles en la documentacion; por tamano, el modelo cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se documenta soporte de cuantizacion.
- Opciones de despliegue: el autor proporciona `scripts/serve_holoio_ladder.py` como servidor y enrutador; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El formato de adaptador HoloIO no es compatible con PEFT, por lo que no puede cargarse con las herramientas estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-HoloIO-Specialists | 0,8B base + 15 LoRA | no disponible | Auto-evaluado, 60 items/categoria, sin verificador | Apache-2.0 | Hugging Face (staccs) |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | no disponible | Referencia base del proyecto | Apache-2.0 (segun el autor) | Hugging Face |
| Qwen4-35B-A3B-HoloIO-Specialists | 35B totales (A3B) | no disponible | Auto-evaluado por el mismo autor | Apache-2.0 (segun el autor) | Hugging Face (staccs) |

No se dispone de datos suficientes para comparar con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Evaluacion auto-ejecutada: 60 items por categoria generados con plantillas (`train_hfindex_specialists.gen_example`), no son benchmarks independientes; el autor marca explicitamente `canonical: false` y la ausencia de verificador externo.
- Categorias debiles: crypto 0,05 (3/60), coding 0,567 (34/60) y science-medical 0,617 (37/60); no son fiables para uso en produccion sin supervision.
- Legal no mejoro (1,0 -> 1,0) y esta excluida del enrutado automatico Arrow; solo funciona mediante llamada explicita.
- Formato de adaptador propietario: `adapter.safetensors` no se carga con `PeftModel` de PEFT; es necesario usar los scripts de HoloIO.
- Riesgo de alucinacion: no cuantificado en la documentacion; al tratarse de un modelo de 0,8B, el riesgo es alto en tareas abiertas.
- Sesgos conocidos: no documentados.
- Longitud de contexto e idiomas soportados: no disponibles.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la ausencia de verificacion independiente y las debilidades de evaluacion recomiendan validacion propia antes de produccion.
- Dependencia de un servicio en vivo del autor (`rpc.holosol.xyz` y proxy en RunPod) para el enrutado Arrow, lo que introduce un punto unico de fallo externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-HoloIO-Specialists
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion HoloIO Lab: https://huggingface.co/collections/staccs/holoio-lab-6b23317ef521ad6f1d8c5e5e
- Repositorio de codigo y evidencia: https://github.com/staccDOTsol/holoio
- Registro de modelos en vivo: https://rpc.holosol.xyz/v1/models
- Proxy de servicio (Arrow router): https://n3vx92vid6irhx-19123.proxy.runpod.net
- Modelos relacionados del mismo autor: HoloIO-1, HoloIO-2, HoloIO-3, HoloIO-4 y Qwen4-35B-A3B-HoloIO-Specialists (enlaces en el encabezado de la model card)
