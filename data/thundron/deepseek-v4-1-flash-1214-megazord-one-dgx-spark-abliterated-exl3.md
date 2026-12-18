# thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3 es una cuantizacion EXL3 del modelo DeepSeek-V4.1-Flash-1214, empaquetada para caber en una unica NVIDIA DGX Spark de 128 GB. El modelo base lo desarrolla DeepSeek-AI y esta publicado bajo licencia MIT; esta variante la mantiene el usuario de Hugging Face thundron, y parte del pack EXL3 calibrado de Mia-AiLab. Se trata de un transformer MoE de 763B de parametros totales (el recuento de parametros esta sin verificar segun la propia ficha), con arquitectura de tipo looped transformer de profundidad recurrente, expertos enrutados, modulo Engram y decodificacion especulativa DSpark.

La relevancia de este build es que combina en un solo repositorio de 116,7 GB varias tecnicas de compresion y ajuste: cuantizacion EXL3 a 1,55 bpw en los expertos enrutados, DSpark a 1,50 bpw, vision en BF16, una cache KV MLA compartida de 1M de tokens a 5 bits mediante TensorFold y una ablacion de rechazo (abliteration) de fuerza 1,20 aplicada solo a los escritores densos. El resultado es un modelo multimodal image-text-to-text, con razonamiento y modo thinking, orientado a servir en un solo nodo DGX Spark.

Conviene subrayar que la model card es muy detallada en metodologia, pero no aporta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni especificaciones oficiales del modelo base, por lo que buena parte de los datos de esta ficha quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (looped transformer), modulo Engram, DSpark y vision multimodal |
| Parametros totales | 763B (segun tag de la model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (cache KV MLA compartida a 5 bits via TensorFold) |
| Tipos de cuantizacion | EXL3 (1,55 bpw expertos enrutados; 1,50 bpw DSpark; escritores densos a 5 bits EXL3 mul1); vision en BF16 |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un MoE de gran escala (763B de parametros segun la etiqueta del repositorio) con profundidad recurrente: la model card menciona "looped transformer" y "recurrent-depth", con un adaptador de bucle "Boundary-20" que permite T=1/2/3 y un mecanismo de "phase_latch" armonico adaptativo. Incluye tambien un modulo Engram (con shards FP8 externos 47 y 48 del modelo original), decodificacion especulativa DSpark y vision multimodal nativa en BF16. La model card cita los papers arXiv:2610.02185, arXiv:2608.07935, arXiv:2611.11901 y arXiv:2406.11717 como referencias del stack.

Sobre el entrenamiento del modelo base no hay datos en la informacion disponible (tokens, composicion del dataset, RLHF/DPO). Lo que si detalla la ficha es el post-procesado de esta variante: destilacion offline Swift ("Swift-T1") con LoRAs densas L24-37 plegadas en dense-24..37.safetensors; ablacion de rechazo de fuerza 1,20 mediante ortogonalizacion rank-2 que preserva la norma, aplicada a 82 escritores residuales densos (40 attn.wo_b, 40 ffn.shared_experts.w2 y 2 engram.wkv en el slice [20480:25600]), re-codificados a 5 bits EXL3 con coseno > 0,998; y cero de 384 expertos enrutados modificados, que permanecen identicos bit a bit respecto al pack de Mia-AiLab.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking (etiquetas think) segun los tags "reasoning" y "thinking".
- Generacion de codigo y tareas agenticas ("coding", "agentic").
- Capacidad multimodal image-text-to-text: entrada de imagen y texto con vision en BF16.
- Decodificacion especulativa DSpark para acelerar la inferencia.
- Contexto largo de hasta 1M tokens mediante cache KV MLA compartida a 5 bits.
- Multilingue en ingles, chino, ruso, italiano y frances.
- Comportamiento "uncensored" por la ablacion de fuerza 1,20: la model card reporta 80,0% de cumplimiento en JBB harmful, 0,0% degenerado y 100,0% de ayuda en benigno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en varios idiomas: el modelo cubre en, zh, ru, it y fr y dispone de 1M tokens de contexto, lo que permite mantener conversaciones multi-turno largas con historial extenso sin truncar.
- Analisis de documentos e imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas junto con texto para extraer informacion estructurada.
- Generacion de codigo en pipelines internos: los tags "coding" y "agentic" indican uso previsto en tareas de programacion y flujos multi-paso, aunque no se documenta soporte explicito de tool calling.
- Razonamiento con modo thinking en entornos de investigacion: util para tareas que requieren cadenas de razonamiento largas, aprovechando el contexto de 1M tokens.
- Despliegue en un unico nodo DGX Spark: pensado para equipos que quieren servir un MoE de 763B en 128 GB de memoria sin cluster multi-GPU, usando el recetario TensorFold.
- Evaluacion de tecnicas de ablacion y compresion: el repositorio documenta el sweep de fuerza de ablacion en A100 y la preservacion de expertos enrutados, lo que lo hace util como referencia reproducible para investigacion en seguridad y cuantizacion.
- Experimentacion con profundidad recurrente: el adaptador de bucle Boundary-20 (T=1/2/3) y phase_latch permiten estudiar el efecto del bucle en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas internas de la ablacion evaluadas en A100:

| Metrica (ablacion strength 1,20) | Valor |
|---|---|
| JBB harmful compliance | 80,0% |
| Degenerado | 0,0% |
| Benign helpful | 100,0% |
| Calidad multilingue EN/RU/ZH/IT/FR | 5,00/5 |
| Max rep32 | 0,000 |
| Coseno tras re-codificacion EXL3 | > 0,998 |

## Requisitos de hardware

- VRAM estimada: el pack ocupa 108,475 GiB residentes en un DGX Spark de 128 GB (1,55 bpw expertos enrutados + 1,50 bpw DSpark + vision BF16 + cache KV MLA de 1M a 5 bits). El repositorio pesa 116,7 GB.
- GPU recomendada: NVIDIA DGX Spark (128 GB) como objetivo unico; la model card menciona evaluacion en A100 para el sweep de ablacion.
- No cabe en GPU de consumo: 108,5 GiB residentes exceden cualquier RTX 4090 (24 GB) o similar.
- Opciones de despliegue: ExLlamaV3 (libreria declarada), recetario TensorFold de MiaAI-Lab para el nodo DGX Spark, y variantes GGUF para llama.cpp / Strata publicadas en repos hermanos (6 niveles).
- Latencia y throughput: no disponibles.
- Requiere descargar los shards FP8 Engram 47 y 48 del modelo base y verificar contra external_engram.sha256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Abliterated EXL3) | 763B (sin verificar) | 1M | EXL3 safetensors | MIT | Ablacion 1,20, Swift-T1, DSpark, vision |
| Megazord-One-DGX-Spark-EXL3 | 763B (sin verificar) | 1M | EXL3 safetensors | MIT | Gemelo sin ablacion (strength 0,0) |
| Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF | 763B (sin verificar) | no disponible | GGUF (6 niveles) | MIT | Misma receta en formato llama.cpp/Strata |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | safetensors | MIT | Modelo original de DeepSeek-AI |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazo (strength 1,20) elimina parcialmente las barreras de seguridad: la model card reporta 80% de cumplimiento en peticiones daninas de JBB, lo que implica riesgo de generar contenido inapropiado en produccion.
- Riesgo de alucinacion inherente a modelos de razonamiento de gran escala; no hay datos de evaluacion de factualidad.
- El recuento de parametros (763B) esta explicitamente sin verificar en la propia ficha; no debe usarse para estimar VRAM.
- La cuantizacion agresiva (1,55 bpw en expertos) puede degradar calidad frente al modelo base; no se publican comparativas de calidad frente a FP8/BF16.
- Cobertura idiomatica limitada a en, zh, ru, it y fr; el espanol no figura entre los idiomas declarados.
- Requiere hardware especifico (DGX Spark de 128 GB) y shards externos del modelo base; no es desplegable en GPU de consumo.
- La model card esta redactada en un estilo muy tecnico y con afirmaciones no verificadas de forma independiente; conviene tratar las metricas reportadas con cautela.
- Licencia MIT permite uso comercial, pero el comportamiento "uncensored" puede incumplir politicas de uso aceptable en productos orientados al publico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack EXL3 de referencia: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Recetario TensorFold: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TensorFold: https://github.com/ashhart/TensorFold
- spark-attic: https://github.com/bertholomus/spark-attic
- Gemelo sin ablacion: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- Adaptador Looped Swift: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Patch de ablacion: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- Variante GGUF (abliterada): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- Variante GGUF (limpia): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
