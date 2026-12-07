# QWERTY787909765/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF derivada del modelo Qwen4-35B-A3B de Alibaba (publicado originalmente en `Qwen/Qwen4-35B-A3B` y cuantizado por Unsloth en `unsloth/Qwen4-35B-A3B-GGUF`). El autor de esta variante, identificado en Hugging Face como QWERTY787909765 (y referido en la model card como SC117), aplica una "abliteracion" mediante trasplante de tensores sobre las proyecciones de escritura del flujo residual, con el objetivo de eliminar los mecanismos de rechazo aprendidos durante el alineamiento. El resultado es un modelo multimodal (image-text-to-text) sin censura, orientado a tareas de red-teaming y evaluacion de seguridad.

Arquitectura y escala: se trata de un transformer de mezcla de expertos (MoE) con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, complementado con un modulo de embeddings n-gram por capa (PLE) de 20 500 millones de parametros, vision y decodificacion especulativa multi-token (MTP). El contexto es largo y el modelo soporta razonamiento y tool calling, segun los tags de la model card.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de modificacion de pesos (abliteracion quirurgica sobre 78 de 912 tensores) que preserva la estructura GGML original byte a byte; por otro, sirve como referencia de las cautelas que exige desplegar modelos "uncensored" en produccion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con PLE (n-gram per-layer embeddings), vision y MTP |
| Parametros totales | 35B (MoE); 20,5B adicionales en PLE; dato safetensors reportado: 34.531.328 |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (tag "long-context", sin cifra) |
| Tipos de cuantizacion | GGUF dinamico Unsloth (UD), 9 tiers; tipos GGML por capa identicos al original (referencia Q5_K) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y ~3B activos, al que se anade un modulo de embeddings n-gram por capa (PLE) de 20,5B parametros, vision (pipeline image-text-to-text) y multi-token prediction (MTP) para decodificacion especulativa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta variante es el metodo de abliteracion: se identifican exactamente 78 proyecciones de escritura del flujo residual en las capas intermedias L8-L33 (26 capas x 3 escritores) y se modifican directamente desde BF16 sin perdida, recuantizando despues con la imatrix oficial de Unsloth al mismo tipo GGML por capa del original. Los otros 834 de 912 tensores permanecen byte-identicos, la cabecera y los tipos no cambian (delta de tamano de 0 B) y una auditoria BLAKE2b reporta 0 errores. El autor declara una "decay" de cuantizacion inferior a 0,0011 en Q5_K con alpha_off = 1,75. Ademas se menciona una LoRA de rango 2 ("rank-2 LoRA") activa junto con los 9 tiers.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento segun los tags "reasoning" y "long-context".
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada multimodal con salida de texto.
- Generacion de codigo y matematicas (capacidad heredada del base Qwen4, sin cifras publicadas).
- Tool calling / function calling y uso en agentes, segun los tags del modelo base.
- Multilingue limitado a ingles y chino (en, zh).
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Comportamiento "uncensored" por la abliteracion: reduce los rechazos, no los elimina de forma garantizada.
- No se documentan capacidades de audio en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para generar respuestas que un modelo alineado rechazaria, lo que permite a los equipos de seguridad probar filtros, clasificadores y politicas de moderacion antes de desplegarlas.
- Investigacion sobre alineamiento y abliteracion: comparar las respuestas del modelo abliterado con las del base Qwen4-35B-A3B permite medir que comportamientos dependen de las proyecciones del flujo residual modificadas en L8-L33.
- Analisis de documentos largos en ingles o chino: el contexto largo y la ventana extendida permiten resumir y extraer informacion de contratos o informes multi-pagina.
- Procesamiento de imagenes con descripcion textual: extraccion de texto de capturas, diagramas o documentos escaneados y conversion a Markdown o JSON estructurado.
- Generacion de codigo en pipelines internos: con tool calling y MTP, puede integrarse en flujos de CI/CD para autocompletar tests o parchear errores, siempre en entornos controlados.
- Asistente de investigacion offline: al ser GGUF y ejecutable con llama.cpp u Ollama, puede desplegarse en estaciones de trabajo sin conexion para tareas de analisis y sintesis.
- Generacion de datos sinteticos para entrenamiento: util para producir corpus diversos, incluidos casos limite que un modelo censurado evitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo pesa 265,8 GB; los tiers GGUF dinamicos van desde aproximadamente 12-16 GB (variante GSQ-RCO citada en la model card) hasta el tier completo en BF16/alta precision. Con ~3B parametros activos, la VRAM necesaria en inferencia es menor que la del peso total, pero el modelo debe caber entero en memoria o en RAM mapeada.
- GPU recomendadas: A100 80 GB o H100 para los tiers altos; RTX 4090 (24 GB) solo para los tiers mas pequenos (12-16 GB) o con offload a RAM.
- Cabe en GPU de consumo: si, en los tiers de 12-16 GB, con posible degradacion de velocidad por offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP deberia mejorar el throughput respecto a un MoE equivalente sin MTP, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B MoE / ~3B activos + 20,5B PLE | no disponible | apache-2.0 | GGUF | Abliterado, multimodal, sin benchmarks publicados |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE / ~3B activos | no disponible | apache-2.0 | safetensors, GGUF | Modelo original alineado; referencia de comportamiento |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE | no disponible | apache-2.0 | GGUF | Cuantizacion oficial de Unsloth, sin abliterar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos aprendidos, pero no garantiza la ausencia de contenido danino; el modelo puede generar respuestas ofensivas, ilegales o peligrosas.
- Riesgo elevado de alucinacion: no hay benchmarks publicados que validen la calidad tras la modificacion de pesos.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia apache-2.0 permite uso comercial, pero el despliegue de un modelo sin censura exige revision legal y de cumplimiento (por ejemplo, AI Act, politicas de contenido).
- El repositorio tiene 0 descargas y 0 likes, y no hay auditoria independiente de los pesos: verificar hashes antes de usar en produccion.
- El tamano del repo (265,8 GB) complica el almacenamiento y la distribucion; conviene usar solo el tier necesario.
- La model card mezcla identificadores (QWERTY787909765 y SC117) y enlaces a variantes externas; conviene confirmar la procedencia de cada artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/QWERTY787909765/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
