# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.27bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-3.27bpw es una cuantizacion de 3,27 bits por peso (bpw) del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario vcruz305 y publicada en Hugging Face bajo licencia Apache 2.0. Se distribuye en formato EXL3/REXL3 para la libreria exllamav3, lo que la orienta al despliegue en GPU de consumo con requisitos de VRAM reducidos frente a los pesos originales en precision completa.

El modelo base es un Mixture-of-Experts (MoE) de la familia Qwen4 con 35.000 millones de parametros nominales y 3.000 millones activos por token, segun indica el nombre. La cuantizacion reduce el checkpoint a 30,5 GB en safetensors, con un recuento real de parametros almacenados de 8.674.191.856, coherente con un esquema de compresion agresivo sobre los tensores del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un MoE multimodal de gran tamano en hardware modesto, a costa de una perdida de precision que no esta documentada por el autor. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (nominales del modelo base); 8.674.191.856 almacenados en el checkpoint cuantizado |
| Parametros activos | 3.000 millones (por token, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3/REXL3 a 3,27 bpw (SAGE) |
| Idiomas soportados | Ingles y multilingue (segun tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: de los 35.000 millones de parametros totales, solo 3.000 millones se activan por token, lo que reduce el coste computacional en inferencia manteniendo una capacidad de representacion elevada. La pipeline declarada es image-text-to-text, lo que confirma que el modelo base incorpora capacidades multimodales de entrada de imagen y texto.

Sobre el entrenamiento del modelo base no se proporciona informacion en la ficha (numero de tokens, composicion del dataset, uso de RLHF/DPO). La cuantizacion aplicada por vcruz305 usa el esquema SAGE-REXL3 de exllamav3 a 3,27 bpw, una tecnica de cuantizacion post-entrenamiento que comprime los pesos a aproximadamente 3,27 bits por parametro. No se documentan en la informacion disponible detalles sobre calibracion, dataset de calibracion ni evaluacion de la perdida de calidad introducida.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Capacidades multilingues segun los tags del repositorio (ingles y multilingue).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion concreta.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Ejecucion en GPU de consumo gracias al formato EXL3 de exllamav3.

## Casos de uso

- Despliegue local de un MoE multimodal en una unica GPU de consumo: la cuantizacion a 3,27 bpw reduce el checkpoint a 30,5 GB, lo que permite cargar el modelo en GPUs con 24-32 GB de VRAM mediante exllamav3, algo inviable con los pesos originales.
- Prototipado de asistentes con vision en estaciones de trabajo: el modelo puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto para tareas de descripcion y extraccion de informacion.
- Investigacion sobre cuantizacion: sirve como referencia para medir la degradacion de calidad de un MoE multimodal a 3,27 bpw frente al modelo base en tareas de razonamiento y generacion.
- Generacion de texto multilingue en entornos con recursos limitados: el caracter multilingue del modelo base permite tareas de redaccion y traduccion con un coste de VRAM reducido.
- Evaluacion comparativa de esquemas EXL3/REXL3: util para desarrolladores que quieran comparar el rendimiento de distintas tasas de bits por peso sobre la misma familia de modelos.
- Experimentacion academica con modelos multimodales: permite a investigadores sin acceso a clusters de alta gama ejecutar un MoE de 35.000 millones de parametros en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30,5 GB para cargar el checkpoint en precision de almacenamiento, mas overhead de contexto y cache KV; se recomienda al menos 32 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB), A100 40 GB, H100; en GPUs de 24 GB (RTX 4090) el modelo completo no cabe sin offloading.
- Cabe en GPU de consumo: si, en tarjetas con 32 GB o mas; en 24 GB requiere tecnicas de offloading a RAM del sistema.
- Opciones de despliegue: exllamav3 (formato nativo EXL3); no compatible directamente con llama.cpp, Ollama, vLLM ni TGI sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SAGE-REXL3-3.27bpw | 35B totales / 3B activos | no disponible | EXL3 safetensors | Apache 2.0 | Gated en Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | 35B totales / 3B activos | no disponible | EXL3 | Apache 2.0 | segun autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 3,27 bpw: la perdida de calidad frente al modelo base no esta documentada ni evaluada por el autor; puede afectar especialmente a tareas de razonamiento complejo y matematicas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar el uso automatizado en pipelines.
- Compatibilidad limitada: el formato EXL3 solo funciona con exllamav3; no es portable a otros runners sin conversion.
- Idiomas: los tags indican ingles y multilingue, pero no se especifica la cobertura real por idioma ni la calidad en castellano.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni tasas de alucinacion para esta cuantizacion; deben asumirse los del modelo base, no publicados en la informacion disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, que pueden imponer restricciones adicionales.
- Sin adopcion verificable: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.27bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria exllamav3: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
- Repositorio de la cuantizacion: no disponible en la informacion proporcionada
