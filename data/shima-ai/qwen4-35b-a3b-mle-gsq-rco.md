# shima-ai/Qwen4-35B-A3B-MLE-GSQ-RCO

## Resumen

Qwen4-35B-A3B-MLE-GSQ-RCO es una distribucion de pesos GGUF publicada por el usuario shima-ai que combina dos elementos: el modelo base Qwen4-35B-A3B de Alibaba (familia Qwen4, arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token) y un adaptador LoRA de rango 8 entrenado sobre el mismo (denominado MLE, orientado a tareas de machine learning engineering y ciencia de datos). El resultado se fusiona sobre la cuantizacion GSQ-RCO del laboratorio ISTA-DASLab, que preserva los expertos MoE en precision original.

La relevancia de esta ficha reside en su estrategia de fusion: el LoRA modifica unicamente 40 tensores de proyeccion de atencion completa (q_proj, k_proj, v_proj y o_proj en las capas 3, 7, ..., 39), que se desquantizan a FP32, se fusionan y se reescriben en BF16, mientras los 871 tensores restantes (incluidos todos los expertos MoE de GSQ-RCO) se copian byte a byte sin recuantizacion. Esto permite incorporar la mejora del LoRA sin degradar la calidad de los expertos cuantizados.

El modelo se distribuye en dos variantes de cuantizacion (IQ2_S de 12,80 GiB e IQ3_XXS de 14,80 GiB) pensadas para ejecutarse en GPU de consumo con 16 GB de VRAM, con soporte de contexto largo (hasta 256K en la variante IQ2_S) y una tabla n-gram PLE externa que actua como segundo shard. El repositorio ocupa 29,6 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas de atencion completa en posiciones 3, 7, ..., 39 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 256K en IQ2_S; 128K-512K en IQ3_XXS (segun model card) |
| Tipos de cuantizacion | IQ2_S (12,80 GiB) e IQ3_XXS (14,80 GiB); atencion fusionada en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp), con shard PLE n-gram en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. La model card identifica 40 tensores de proyeccion de atencion completa distribuidos en las capas 3, 7, ..., 39, lo que sugiere un patron de atencion intercalada con capas MoE. Sobre esta base, el autor entrena un adaptador LoRA de rango r=8 (denominado MLE) orientado a tareas de machine learning engineering, usando el soporte de entrenamiento LoRA sobre GGUF empaquetado de Unsloth (gguf_packed=True).

La fusion se realiza de forma selectiva: los 40 tensores de atencion se desquantizan a FP32, se combinan con la actualizacion (alpha / r) * (B @ A) y se escriben en BF16, mientras los 871 tensores restantes, incluidos todos los expertos MoE de la cuantizacion GSQ-RCO de ISTA-DASLab, se copian sin modificacion ni recuantizacion. El resultado es una perdida nula en la calidad de los expertos y la incorporacion integra del ajuste del LoRA. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento activable (indicado en la model card como "reasoning ON").
- Generacion de codigo y resolucion de tareas de ciencia de datos: el LoRA MLE se evaluo especificamente en DS-1000 (NumPy, Pandas, PyTorch, SciPy, Scikit-Learn) y en un conjunto propio de tareas de machine learning engineering.
- Capacidad de ejecucion de codigo en sandbox y validacion AST, segun las metricas del conjunto de evaluacion held-out.
- Soporte de contexto largo (hasta 256K tokens en la variante IQ2_S), adecuado para documentos extensos y conversaciones multi-turno.
- Integracion con llama.cpp mediante llama-server, con flags para Jinja, atencion flash (--jinja -fa on) y razonamiento (--reasoning on).
- Capacidades multilingues limitadas al ingles segun los metadatos del repositorio.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia en ciencia de datos: el modelo puede generar y depurar scripts de NumPy, Pandas, PyTorch, SciPy y Scikit-Learn; su evaluacion en DS-1000 con 86,67% de Pass@1 de ejecucion lo hace adecuado para tareas de analisis exploratorio y pipelines de datos.
- Generacion de codigo para machine learning engineering: el conjunto held-out de 27 tareas en 9 dominios muestra una mejora de 11,11% a 28,40% en sandbox passed, lo que lo hace util para automatizar la escritura de scripts de entrenamiento y evaluacion.
- Despliegue en GPU de consumo: con 12,80 GiB (IQ2_S) cabe en una GPU de 16 GB de VRAM, lo que permite ejecutar un modelo de 35B en estaciones de trabajo sin aceleradores de datacenter.
- Procesamiento de documentos largos: la ventana de contexto de hasta 256K tokens permite resumir, extraer informacion y responder preguntas sobre corpus extensos en una sola pasada.
- Prototipado rapido de agentes de codigo: la integracion con llama-server y el modo de razonamiento permiten construir asistentes de programacion que razonan paso a paso antes de emitir codigo.
- Educacion y experimentacion en cuantizacion: el repositorio sirve como caso de estudio de fusion LoRA sobre GGUF empaquetado y de preservacion de expertos MoE, util para investigadores que estudian tecnicas de cuantizacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (presupuesto de 16K sin podar, razonamiento activado, 3 semillas: 42, 1337, 2026).

DS-1000 (30 tareas estratificadas x 3 semillas = 90 evaluaciones por modelo):

| Modelo | Pass@1 ejecucion | NumPy | Pandas | PyTorch | SciPy | Scikit-Learn |
|---|---:|---:|---:|---:|---:|---:|
| Base (IQ2_S) | 75,55% ± 5,66% (68/90) | 77,8% | 72,2% | 88,9% | 55,6% | 83,3% |
| Qwen4-35B-A3B-MLE (v3) | 86,67% ± 2,72% (78/90) | 100,0% | 72,2% | 100,0% | 72,2% | 88,9% |

Suite MLE held-out aislada por grupos (corpus_test, 27 tareas / 9 dominios x 3 semillas = 81 evaluaciones por modelo):

| Modelo | Sandbox passed | AST valido | Sin fuga | Tokens medios | Tiempo medio de evaluacion |
|---|---:|---:|---:|---:|---:|
| Base (IQ2_S) | 11,11% ± 3,02% (9/81) | 79,01% | 96,30% | 8.394 | 57,8 s |
| Qwen4-35B-A3B-MLE (v3) | 28,40% ± 3,49% (23/81) | 87,66% | 98,77% | 2.317 | 13,0 s (4,4x mas rapido) |

## Requisitos de hardware

- VRAM estimada: 12,80 GiB para IQ2_S y 14,80 GiB para IQ3_XXS, mas el shard PLE n-gram en BF16 que se carga por separado.
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM para la variante IQ2_S; la model card menciona explicitamente que cabe en 16 GB con contexto de hasta 256K.
- GPU de consumo compatibles: RTX 4080, RTX 4090, RTX 5070 Ti, RTX 5080 y modelos con 16 GB o mas; no se especifican requisitos para A100 o H100, aunque por capacidad de memoria son compatibles.
- Opciones de despliegue: llama.cpp mediante llama-server, con soporte de atencion flash y modo de razonamiento. No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no se publican cifras de latencia ni tokens por segundo; la unica metrica temporal es el tiempo medio de evaluacion en sandbox (13,0 s para la variante MLE frente a 57,8 s del base en el conjunto held-out).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLE-GSQ-RCO | 35B | 3B | hasta 256K (IQ2_S) | no disponible | GGUF | Hugging Face |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | safetensors / GGUF | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | 3B | no disponible | no disponible | GGUF | Hugging Face |
| shima-ai/Qwen4-35B-A3B-MLE-GGUF | 35B | 3B | no disponible | no disponible | GGUF | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de otros desarrolladores en la informacion proporcionada, por lo que la comparativa se limita a las variantes derivadas del mismo modelo base.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- La licencia no esta disponible en los metadatos del repositorio, lo que impide confirmar si se permite uso comercial; es imprescindible verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- El repositorio no registra descargas ni valoraciones, y fue creado y actualizado el mismo dia (13 de diciembre de 2026), por lo que no existe validacion independiente de los resultados publicados.
- Los benchmarks presentados en la model card han sido generados por el propio autor; no se han replicado de forma externa.
- El modelo requiere un segundo shard PLE n-gram en BF16 que debe descargarse por separado desde el repositorio de ISTA-DASLab y pasarse mediante --ple o un enlace simbolico; sin el, la carga falla.
- No se documentan capacidades de tool calling, function calling, vision ni audio, lo que limita su uso en pipelines de agentes que dependan de estas funciones.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- La cuantizacion IQ2_S, aunque preserva los expertos MoE sin recuantizar, puede degradar la calidad de la atencion fusionada en comparacion con los pesos BF16 completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GSQ-RCO
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Adaptador LoRA MLE: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-LoRA
- Modelo fusionado en BF16 safetensors: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE
- Cuantizaciones GGUF estandar: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GGUF
- Dataset DS-1000: https://huggingface.co/datasets/xlangai/DS-1000
- Repositorio Unsloth: https://github.com/unslothai/unsloth
