# r0b0tlab/Qwen4-35B-A3B-EXL3-5.89bpw-SAGE-REXL3

## Resumen

Qwen4-35B-A3B-EXL3-5.89bpw-SAGE-REXL3 es una cuantizacion en formato EXL3 del modelo Qwen/Qwen4-35B-A3B, desarrollada por el usuario r0b0tlab mediante su propio cuantizador REXL3. El objetivo es permitir servir el modelo en un unico NVIDIA DGX Spark (GB10), un equipo con memoria unificada de gama workstation, reduciendo el peso de los pesos lineales a una media de 5,89 bits por peso. No se trata de un modelo nuevo ni de un fine-tuning: los pesos cuantizados aproximan los del modelo fuente y no se ha reentrenado ningun parametro.

El modelo base pertenece a la familia Qwen4 del equipo Qwen (Alibaba Cloud) y es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, con atencion dispersa y capas Gated DeltaNet (arquitectura hibrida), ademas de una torre de vision y una cabeza de prediccion multi-token. Esta version cuantizada conserva la torre de vision, las normas, los embeddings de token y los pesos del router sin cuantizar, mientras que las proyecciones lineales del cuerpo y la cabeza de salida se almacenan en trellis EXL3 con anchos por capa de 4 a 8 bits.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion mixta propietaria (SAGE) aplicada a un MoE grande con el objetivo de desplegarlo en hardware de un solo nodo; por otro, advierte de que el metodo no esta publicado y de que el runtime necesario (REXL3, rama de desarrollo) y el formato del pack son especificos del autor, lo que limita su reproducibilidad y su uso fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion dispersa y capas Gated DeltaNet (arquitectura del modelo base Qwen4-35B-A3B) |
| Parametros totales | 14.421.543.408 (segun safetensors del repo cuantizado); el modelo base declara 35B totales |
| Parametros activos | 3B por token (segun el nombre del modelo base, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 trellis con codebook `mul1`, anchos mixtos de 4 a 8 bits por capa y tipo de lineal; media de 5,89 bits por peso (5,94 incluyendo la cabeza MTP) |
| Idiomas soportados | no disponible (la calibracion incluye ingles, chino y multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pack EXL3 con `rexl3-pack.json`); tabla n-gram en `ngram_rows.safetensors` (bf16, 40,96 GB) o `ngram_embedding.safetensors` (8 bits, 20,80 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos por token. La model card del pack describe la presencia de expertos enrutados (256 por capa, almacenados un experto por tensor), un experto compartido, proyecciones de entrada y salida de capas Gated DeltaNet, atencion dispersa con indexador, una cabeza de prediccion multi-token (MTP, 778 lineales) y una tabla de embeddings n-gram de 160.003.584 filas de 128 dimensiones. Tambien incluye torre de vision, hiper-conexiones y pesos de router. Esta combinacion sugiere una arquitectura hibrida que mezcla atencion dispersa con capas de estado recurrente lineal (Gated DeltaNet), orientada a eficiencia en inferencia.

El proceso de cuantizacion lo realizo el autor con su cuantizador REXL3 y su metodo SAGE, no publicado, que asigna anchos de bits distintos por capa y por tipo de lineal (por ejemplo, expertos enrutados con proyecciones gate/up entre 5 y 8 bits, down entre 4 y 7 bits; proyecciones de salida de Gated DeltaNet mayoritariamente a 4 bits; indexador de atencion dispersa a 8 bits). La calibracion utilizo 524.288 tokens (256 filas de 2.048) de texto enciclopedico en ingles, chino y multilingue, libros, codigo, texto estructurado y conversaciones de chat y tool-calls renderizadas con la plantilla del propio modelo. No hubo fine-tuning ni RLHF/DPO adicional: los pesos cuantizados son una aproximacion de los del modelo fuente. El pack incluye ademas una version codificada a 8 bits de la tabla n-gram con error cuadratico relativo de 1,9e-5 frente a la original.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento y matematicas: el modelo base esta orientado a tareas de razonamiento; el pack conserva esas capacidades con la divergencia medida en la evaluacion.
- Generacion de codigo: la evaluacion del pack muestra la menor divergencia en filas de codigo (KL medio 0,0145, top-1 97,6%), lo que sugiere buena fidelidad en este dominio.
- Tool calling y function calling: la plantilla de chat del modelo fuente se conserva; la evaluacion reporta mayor divergencia en tool calls (KL 0,4615, top-1 81,8%), por lo que la fidelidad es menor en este caso.
- Vision: la torre de vision se conserva sin cuantizar (bf16/f16), por lo que el modelo mantiene capacidad multimodal de entrada de imagen.
- Prediccion multi-token (MTP): cabeza cuantizada a 8 bits, no incluida en la evaluacion.
- Capacidades multilingues: la calibracion incluye ingles, chino y multilingue; no se detalla la lista de idiomas soportados.
- Etiquetas think: la model card del pack no las menciona; no disponible su soporte explicito en esta version.

## Casos de uso

- Despliegue en un unico DGX Spark (GB10): el pack esta disenado para servirse con el runtime REXL3 en esa maquina, con shards de 28,86 GB en disco y la tabla n-gram en una de sus dos formas, lo que permite ejecutar un MoE de 35B en hardware de un solo nodo.
- Generacion de codigo en pipelines internos: dado el bajo KL en filas de codigo (0,0145) y top-1 del 97,6%, es adecuado para autocompletado, generacion de tests o refactorizacion en entornos donde se acepte una ligera divergencia respecto al modelo original.
- Procesamiento de documentacion tecnica y texto estructurado: la fidelidad en texto estructurado (KL 0,0114) y enciclopedico en ingles (KL 0,0208) lo hace util para resumen, extraccion y normalizacion de documentos.
- Asistente conversacional con contexto largo: el modelo base soporta conversacion multi-turno y el pack conserva la plantilla de chat; la divergencia en chat (KL 0,1251) es mayor que en codigo, por lo que conviene validar respuestas en produccion.
- Analisis multimodal de documentos con imagen: la torre de vision se mantiene sin cuantizar, permitiendo tareas de descripcion de imagenes o extraccion de informacion visual junto con texto.
- Experimentacion e investigacion en cuantizacion: el pack sirve como referencia para estudiar el impacto de anchos mixtos EXL3 en un MoE grande, con metricas de divergencia por dominio publicadas.
- Servicio de tool calling con validacion: aunque la fidelidad en tool calls es la mas baja (top-1 81,8%), puede usarse en agentes internos con comprobacion de esquema y reintentos.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Publica una evaluacion de divergencia respecto al modelo fuente en fp32, con 32 filas de 2.048 tokens (4 por tipo), midiendo KL por posicion sobre el top-64 de tokens mas una cola y coincidencia top-1:

| Filas | KL medio | KL p50 | Top-1 |
|---|---|---|---|
| Todas (32 filas) | 0,0972 | 0,0045 | 91,2% |
| Enciclopedia en ingles | 0,0208 | 0,0035 | 95,0% |
| Enciclopedia en chino | 0,0323 | 0,0090 | 92,5% |
| Enciclopedia multilingue | 0,0259 | 0,0077 | 93,5% |
| Libros | 0,0865 | 0,0091 | 91,1% |
| Codigo | 0,0145 | 0,0001 | 97,6% |
| Texto estructurado | 0,0114 | 0,0005 | 88,7% |
| Chat | 0,1251 | 0,0128 | 89,7% |
| Tool calls | 0,4615 | 0,0449 | 81,8% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los shards del modelo ocupan 28,86 GB en disco; con la tabla n-gram en 8 bits (20,80 GB) el total ronda 49,7 GB, y con la tabla en bf16 (40,96 GB) ronda 69,8 GB. El repo completo ocupa 90,6 GB.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el objetivo declarado por el autor, con memoria unificada; no se documentan otras GPU.
- Cabe en GPU de consumo: no disponible como dato verificado; el tamano total del pack (28,86 GB de shards mas tabla n-gram) excede la VRAM de la mayoria de GPU consumer, aunque la variante con tabla n-gram en 8 bits podria aproximarse a 48 GB.
- Opciones de despliegue: runtime REXL3 (`qwen4_moe`, rama de desarrollo) segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | safetensors | Referencia de calidad; requiere hardware mayor para servir |
| Qwen4-35B-A3B-EXL3-5.89bpw-SAGE-REXL3 | 35B (14,42B en safetensors del pack) | 3B | no disponible | Apache-2.0 | safetensors EXL3 | Cuantizacion mixta 4-8 bits; runtime REXL3; divergencia medida |
| Otras cuantizaciones del mismo base (GGUF, EXL3 estandar) | 35B | 3B | no disponible | Apache-2.0 | GGUF / EXL3 | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks estandar para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE no esta publicado, lo que impide reproducir el proceso o auditar la asignacion de bits.
- El pack requiere el runtime REXL3 en su rama de desarrollo, con un loader especifico; no es portable a otros motores de inferencia sin conversion.
- La fidelidad respecto al modelo fuente varia por dominio: tool calls (top-1 81,8%) y chat (top-1 89,7%) presentan la mayor divergencia, por lo que no es recomendable para produccion en esos casos sin validacion.
- La tabla n-gram codificada a 8 bits es una codificacion con perdida (error cuadratico relativo 1,9e-5); la version exacta en bf16 ocupa 40,96 GB adicionales.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se aplican las limitaciones y el descargo de la model card del modelo fuente.
- Licencia Apache-2.0 permite uso comercial, pero el aviso de cambios de la seccion 4(b) obliga a mantener la atribucion al modelo fuente y a documentar las modificaciones.
- El modelo base declara 35B parametros totales, mientras que los safetensors del pack suman 14,42B; esta discrepancia no se explica en la model card y debe tenerse en cuenta al planificar memoria.
- Idiomas soportados no documentados; la calibracion cubre ingles, chino y multilingue, pero no se garantiza cobertura completa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face del pack: https://huggingface.co/r0b0tlab/Qwen4-35B-A3B-EXL3-5.89bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime REXL3: https://github.com/REXL3/REXL3
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
