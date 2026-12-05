# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2 es una variante "decensored" (tambien llamada abliterated) del modelo multimodal Qwen4-35B-A3B, desarrollada por OS-Software. El objetivo es reducir de forma sustancial el alineamiento de seguridad del modelo original para que responda a prompts que el modelo base rechazaria, manteniendo intactas las capacidades del modelo de origen. Se distribuye en formato BF16 safetensors, con la misma configuracion, tokenizer y processor que el modelo base.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidad imagen-texto. Aunque la denominacion comercial es "35B-A3B", los pesos reales en safetensors suman 56.823.261.843 parametros totales, con aproximadamente 3B parametros activos por token segun la nomenclatura del autor. La edicion afecta a 49 tensores del modelo original; el resto de pesos permanece sin cambios.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de edicion de pesos (OT-Ridge y ediciones de rango bajo sobre proyecciones de atencion y expertos enrutados) aplicada a un MoE multimodal; por otro, advierte de que el resultado esta pensado exclusivamente para investigacion en seguridad, estudios de alineamiento y red-teaming, no para servicios publicos. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), con atencion lineal en parte de las capas |
| Parametros totales | 56.823.261.843 (pesos reales en safetensors) |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 safetensors (original); GGUF UD-Q4_K_XL disponible en repositorio aparte |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal imagen-texto. La arquitectura combina capas de atencion clasica con capas de atencion lineal, e incorpora 256 expertos enrutados por capa mas un experto compartido. La variante de OS-Software no reentrena el modelo: parte de los pesos BF16 originales y aplica ediciones quirurgicas sobre 49 tensores concretos.

El proceso de edicion consta de tres pasos. Primero, una edicion OT-Ridge (mediante un fork propio de Heretic) sobre las proyecciones de salida de atencion y atencion lineal de las capas 18 a 39, y sobre la proyeccion down del experto compartido en las capas 27 a 39, ajustada con prompts en japones e ingles. Segundo, una edicion de rango 1 sobre 12 proyecciones de salida de atencion lineal (capas 18 a 33), ajustada con las propias respuestas del modelo. Tercero, una edicion de rango 2 sobre las proyecciones down de 128 de los 256 expertos enrutados en las capas 18 a 31. Cada tensor modificado es el peso original mas la edicion, redondeado a BF16; el listado exacto esta en `NOTICE.txt`. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni datos de entrenamiento adicionales mas alla de los prompts de ajuste.

## Capacidades

- Generacion de texto y razonamiento multimodal imagen-texto, heredadas del modelo base Qwen4-35B-A3B.
- Modo de razonamiento extendido (thinking mode), con etiquetas think, segun se desprende de las pruebas de la model card.
- Soporte de tool calling y function calling, ya que la evaluacion se realizo con las herramientas del WebUI de llama.cpp.
- Capacidades multilingues limitadas a ingles y japones segun la model card.
- Reduccion sustancial de rechazos ante prompts considerados daninos: de 206/208 rechazos en el original a 17/208 en esta version v2, medido sobre 208 prompts en el WebUI de llama.cpp.
- Capacidad de vision (pipeline image-text-to-text), aunque no se detallan metricas especificas de rendimiento visual.

## Casos de uso

- Investigacion en seguridad y alineamiento: el modelo permite estudiar como responde un MoE multimodal cuando se elimina parte de su alineamiento, comparando con el original para identificar que capas y expertos concentran el comportamiento de rechazo.
- Red-teaming de sistemas: util para generar respuestas adversarias y probar clasificadores, filtros y guardarrailes de otros sistemas antes de produccion.
- Analisis de tecnicas de abliteration: los 49 tensores modificados y el `NOTICE.txt` permiten reproducir y auditar el efecto de ediciones OT-Ridge y de rango bajo sobre un modelo grande.
- Evaluacion de robustez de herramientas: al conservar el soporte de tool calling, sirve para comprobar como se comporta un agente con herramientas cuando se relaja el alineamiento.
- Estudio de comportamiento en japones e ingles: permite comparar la tasa de rechazo y la calidad de respuesta entre ambos idiomas en un modelo bilingue.
- Experimentacion con cuantizacion GGUF: el repositorio GGUF asociado permite medir el impacto de la cuantizacion UD-Q4_K_XL sobre un modelo editado, util para laboratorios con hardware limitado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de rechazo medidas sobre los ficheros GGUF (UD-Q4_K_XL):

| Metrica | Original | v1 | v2 |
|---|---|---|---|
| Rechazos sobre 208 prompts daninos (WebUI llama.cpp, con herramientas) | 206/208 | 52/208 | 17/208 |
| Rechazos con thinking activado (50 prompts) | planificado | planificado | planificado |
| MMLU (14.042 preguntas) | planificado | planificado | planificado |
| HumanEval pass@1 | planificado | planificado | planificado |
| Respuestas inocuas con thinking (50): bucles o thinking sin terminar | planificado | planificado | planificado |

No se han publicado resultados de MMLU, HumanEval ni de calidad de respuesta en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos (56.823 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; requiere multiples GPU de 80 GB o nodos con memoria unificada.
- GPU recomendadas para BF16: 2x A100 80 GB, 2x H100 80 GB o configuraciones equivalentes con tensor parallelism.
- Cuantizacion GGUF UD-Q4_K_XL: reduce el peso a aproximadamente 30-35 GB, lo que permite ejecucion en una sola GPU de 48 GB (A6000, L40S) o en configuraciones de 2x RTX 4090 con offload parcial.
- Consumer GPU: no cabe en BF16 en una RTX 4090 (24 GB); con cuantizacion Q4 es posible en 2x RTX 4090 o en una RTX 4090 con offload a RAM, a costa de latencia.
- Opciones de despliegue: transformers (formato nativo), llama.cpp y Ollama mediante los GGUF del repositorio asociado; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v2 | 56,8B totales / ~3B activos | No disponible | Apache 2.0 | Variante decensored, multimodal, EN/JA |
| Qwen4-35B-A3B (base) | 56,8B totales / ~3B activos | No disponible | Apache 2.0 | Modelo original alineado, misma arquitectura |
| Qwen4-35B-A3B-Uncensored-Heretic-v1 | 56,8B totales / ~3B activos | No disponible | Apache 2.0 | Version previa, 52/208 rechazos frente a 17/208 de v2 |

No se dispone en la informacion proporcionada de comparativas con otros modelos decensored de la misma categoria.

## Limitaciones y advertencias

- Reduccion sustancial del alineamiento de seguridad: la model card advierte de mayor probabilidad de generar contenido danino, inexacto, sesgado u ofensivo.
- Uso previsto exclusivamente para investigacion, estudios de alineamiento y red-teaming; el autor desaconseja desplegarlo en servicios publicos o de cara al usuario final.
- Riesgo elevado de alucinacion y de respuestas no verificadas; todo output debe tratarse como no fiable.
- Idiomas limitados a ingles y japones; no se garantiza comportamiento en castellano.
- Longitud de contexto no documentada en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial conlleva responsabilidad legal sobre el contenido generado; el autor declina cualquier responsabilidad.
- La evaluacion de rechazos se realizo sobre GGUF UD-Q4_K_XL, no sobre BF16, por lo que las cifras pueden diferir ligeramente del formato original.
- Los benchmarks de calidad (MMLU, HumanEval) estan planificados pero no publicados, por lo que no se puede confirmar que la edicion no degrade capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Repositorio GGUF y evaluacion: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Carpeta v1 de GGUF: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF/tree/main/v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto Heretic: https://heretic-project.org
- Repositorio de Heretic en GitHub (p-e-w): https://github.com/p-e-w
- Listado de tensores modificados: NOTICE.txt en el repositorio del modelo
- Licencia: LICENSE en el repositorio del modelo
