# trackbench/sys1-9b-v8-post-fp8

## Resumen
sys1-9b-v8-post-fp8 es un checkpoint cuantizado en FP8 del modelo Qwen/Qwen3.5-9B, publicado por el usuario trackbench. Se trata de un ajuste fino orientado a una tarea muy concreta: la extraccion estructurada de documentos a JSON. El modelo parte de la arquitectura Qwen3.5 (familia de transformers, variante de texto `qwen3_5_text`) y conserva aproximadamente 8.950 millones de parametros, con la cabeza de salida (`lm_head`) sin cuantizar para preservar la fidelidad en la generacion de tokens de estructura.

La relevancia de este checkpoint es practica: ofrece un modelo de 9B listo para servir con vLLM en FP8, lo que reduce el uso de VRAM frente al BF16 original y mantiene la compatibilidad con el parser de razonamiento de Qwen3. Su enfoque declarado es la extraccion de documentos a JSON con salida estructurada, un caso de uso frecuente en pipelines de ingestion de datos, RPA y automatizacion documental.

No obstante, la informacion publica es muy escasa: el repositorio no incluye detalles sobre el dataset de ajuste, los resultados de evaluacion ni los idiomas soportados. La ficha siguiente recoge lo disponible y marca explicitamente como "no disponible" todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, variante `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens segun el comando de servicio recomendado (`--max-model-len 65536`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | FP8 dinamico (`FP8_DYNAMIC`) via `compressed-tensors`; `lm_head` sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuantizacion FP8 con `compressed-tensors`), libreria transformers |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de la familia Qwen3.5, en su variante de texto (`qwen3_5_text`), con cerca de 8,95 mil millones de parametros. Sobre el checkpoint base Qwen/Qwen3.5-9B se ha aplicado un ajuste fino (version "v8" segun el identificador) orientado a extraccion estructurada de documentos a JSON, y posteriormente una cuantizacion a FP8 dinamico mediante `compressed-tensors`. La cabeza de salida queda sin cuantizar, decision habitual para no degradar la distribucion de probabilidad sobre tokens de sintaxis JSON.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF, DPO o similares durante el ajuste. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion FP8 y la integracion con el parser de razonamiento de Qwen3 en vLLM.

## Capacidades
- Generacion de texto y razonamiento conversacional heredados del modelo base Qwen3.5-9B.
- Extraccion estructurada de documentos a JSON, proposito declarado del ajuste.
- Salida con formato estructurado (etiquetas de razonamiento compatibles con `--reasoning-parser qwen3` en vLLM).
- Generacion de codigo y matematicas: capacidad esperable del base Qwen3.5, aunque no verificada en este checkpoint.
- Soporte de tool calling / function calling: no documentado especificamente para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles (el autor no lista idiomas).

## Casos de uso
- Extraccion de datos de facturas y albaranes: el modelo convierte documentos no estructurados en JSON con campos definidos, aprovechando su ajuste especifico para structured extraction.
- Procesamiento de contratos y documentos legales: dado su contexto de hasta 65.536 tokens, puede ingerir documentos largos y devolver campos clave en formato JSON para su validacion posterior.
- Pipelines de ingestion de datos (ETL): integrado via vLLM, genera registros JSON normalizados que alimentan bases de datos o colas de mensajes.
- Automatizacion RPA documental: extrae entidades de formularios y tickets para alimentar sistemas de gestion, reduciendo el trabajo manual de transcripcion.
- Enriquecimiento de metadatos en repositorios documentales: clasifica y extrae campos de PDFs convertidos a texto para indexacion y busqueda.
- Servicio de extraccion estructurada de bajo coste: al estar cuantizado en FP8 y ocupar un repo de 11 GB, permite desplegar un endpoint dedicado con menor huella de VRAM que el modelo en BF16.
- Prototipado de asistentes que requieren salida JSON estricta: util en entornos donde se necesita que la respuesta sea parseable sin postprocesado complejo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP8: en torno a 9-11 GB solo para pesos, mas overhead de cache KV; con contexto de 65.536 tokens el consumo de cache KV puede ser considerable y conviene dimensionar segun el numero de secuencias concurrentes.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), L40S (48 GB) para despliegues con contexto largo y concurrencia alta.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080/4090, RTX 5080/5090) para contextos moderados; en 24 GB hay margen para mayor longitud de contexto.
- Opciones de despliegue: vLLM es la via documentada por el autor (`vllm serve ... --max-model-len 65536 --reasoning-parser qwen3`). El formato FP8 con `compressed-tensors` esta pensado para vLLM; otros motores como llama.cpp u Ollama requeririan conversion a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| trackbench/sys1-9b-v8-post-fp8 | ~8,95B | hasta 65.536 (config. de servicio) | FP8 dinamico | Apache 2.0 | Extraccion estructurada a JSON |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible en esta ficha | BF16 (tipico) | Apache 2.0 (segun base) | Proposito general |
| Alternativas de extraccion estructurada de ~7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos especializados en structured extraction no puede completarse con los datos proporcionados; se indica "no disponible" para no inventar cifras.

## Limitaciones y advertencias
- El repositorio no documenta el dataset de ajuste ni los criterios de evaluacion, por lo que el rendimiento real en extraccion JSON no esta verificado de forma independiente.
- Riesgo de alucinacion inherente a los modelos generativos: puede inventar campos o valores cuando el documento de entrada es ambiguo o incompleto; se recomienda validacion de esquema posterior.
- Idiomas soportados no declarados; el comportamiento multilingue no esta garantizado.
- La cuantizacion FP8 puede introducir degradaciones menores frente al checkpoint en BF16, especialmente en tareas sensibles a la precision numerica.
- El contexto maximo de 65.536 tokens es una configuracion de servicio recomendada, no necesariamente el limite nativo del modelo base.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen3.5-9B.
- Repositorio con cero descargas y cero likes en el momento de la consulta: sin validacion de la comunidad, tratar como experimental en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/trackbench/sys1-9b-v8-post-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentacion de vLLM (servicio y parser de razonamiento): https://docs.vllm.ai
- Documentacion de compressed-tensors: https://github.com/neuralmagic/compressed-tensors
