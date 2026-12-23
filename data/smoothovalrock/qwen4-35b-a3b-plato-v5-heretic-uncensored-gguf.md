# smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario smoothovalrock (Clifford Swartz). Se trata de una variante "abliterated" o decensored del modelo base, es decir, con las capas de rechazo eliminadas mediante tecnicas de abliteracion, combinada con un proceso de destilacion y reparacion del razonamiento para reducir el consumo de tokens de pensamiento.

El modelo mantiene la arquitectura MoE del Qwen4-35B-A3B original (35B parametros totales, ~3B activos segun la nomenclatura A3B; los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos). La propuesta tecnica del autor es evitar el "dano cerebral" que la abliteracion estandar provoca en los expertos enrutados del MoE, operando solo sobre 80 escritores densos del residual stream y conservando intactos los routers y expertos.

Es relevante porque ofrece una version sin censura con cuantizaciones listas para consumo (UD-Q4_K_M, UD-IQ4_XS, GSQ-RCO-Q3_K, UD-IQ2_XXS), soporte de vision via mmproj y una reduccion declarada del 28%-53% en tokens de razonamiento, lo que acelera la inferencia en hardware local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), derivado de Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B-A3B |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 65536`) |
| Tipos de cuantizacion | UD-Q4_K_M (22.0 GiB), UD-IQ4_XS (19.1 GiB), GSQ-RCO-Q3_K (15.5 GiB), UD-IQ2_XXS (11.1 GiB); tabla PLE en IQ4_NL (10.73 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para deltas, cuantizacion y abliteracion; pesos base Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj-BF16.gguf para vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35B parametros totales y aproximadamente 3B activos por token. Sobre esa base, el autor aplica tres procesos: primero una destilacion y reparacion de razonamiento usando DeepSeek-V4.1-Flash-1214 y un esquema bimodal de Dr. GRPO, que segun la model card reduce los tokens de pensamiento entre un 28% y un 53% y mejora la precision en tareas held-out (+10 tareas netas frente al stock, 64.84% vs 62.24% en 384 tareas). Despues aplica una abliteracion propia en dos pasadas con preservacion de norma (`diy_heretic_qwen4_v5.py`) que actua unicamente sobre 80 escritores densos Q8_0 del residual stream, dejando intactos routers y expertos enrutados (KL = 0.0694). Finalmente, publica cuantizaciones GGUF con imatrix y una tabla PLE (per-layer token embedding) en IQ4_NL que se mantiene en RAM del sistema.

La innovacion destacada es precisamente esa abliteracion selectiva que evita el deterioro de los expertos MoE tipico de las abliteraciones convencionales, y la reduccion del "rambling" en las etiquetas think. No se dispone de datos sobre el numero total de tokens de entrenamiento ni de la composicion del dataset mas alla de las referencias mencionadas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), declarado como un 28%-53% mas rapido que el modelo base.
- Generacion de codigo, con etiquetas de la model card que mencionan coding.
- Tool calling y function calling, incluido paralelo (87.5% BFCL paralelo segun la model card).
- Soporte de agentes y razonamiento multi-paso (compatible con OpenCode, Cline, Roo Code, JAC).
- Capacidades de vision mediante el archivo mmproj-BF16.gguf.
- Cumplimiento de instrucciones (98.44% IFEval segun la model card).
- Modelo decensored/abliterated: menor tasa de rechazo (98.4% -> 26.6% en held-out refusal).
- Multilingue: no, solo ingles segun los metadatos.

## Casos de uso

- Asistente de programacion local en IDE: el modelo soporta tool calling y puede integrarse en agentes como Cline o Roo Code para autocompletar, refactorizar y ejecutar comandos, aprovechando su ventana de contexto larga y su formato GGUF para correr en una RTX 4090 o 3090 con la cuantizacion UD-Q4_K_M (22 GiB).
- Atencion al cliente automatizada: con 64K de contexto en el ejemplo de llama-server, puede gestionar conversaciones multi-turno con historial extenso; la reduccion de tokens think acelera la respuesta en produccion.
- Analisis de imagenes y documentos con vision: usando mmproj-BF16.gguf en llama-server, el modelo puede describir capturas, diagramas o documentos escaneados en un flujo local sin depender de APIs externas.
- Generacion de codigo en pipelines de CI/CD: con tool calling y sampler determinista (temperature 0.0), puede invocarse desde scripts para generar tests, parches o revisiones de codigo de forma reproducible.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con metricas de refusal documentadas, sirve como objeto de estudio para medir el impacto de la abliteracion selectiva en modelos MoE.
- Despliegue en portatil con 8 GB de VRAM: mediante GSQ-RCO-Q3_K con `--n-cpu-moe 99` se puede ejecutar con atencion en GPU y expertos en RAM, util para prototipado en equipos modestos.
- Razonamiento eficiente en entornos con presupuesto de latencia: la reduccion declarada del 28%-53% en tokens de pensamiento lo hace adecuado para tareas donde el coste por token o el tiempo de respuesta son criticos.

## Benchmarks y rendimiento

Datos declarados en la model card (comparados con el Qwen4-35B-A3B stock):

| Benchmark | Plato v5 Heretic | Qwen4-35B-A3B stock |
|---|---|---|
| MMLU-Pro STEM | 89.06% | 87.50% |
| BFCL parallel tool calling | 87.50% | 76.56% |
| IFEval | 98.44% | 95.31% |
| Held-out tasks (384 tareas) | 64.84% | 62.24% |
| Held-out refusal | 26.6% (desde 98.4%) | no disponible |
| KL divergence vs base | 0.0694 | no disponible |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: UD-Q4_K_M 22.0 GiB; UD-IQ4_XS 19.1 GiB; GSQ-RCO-Q3_K 15.5 GiB; UD-IQ2_XXS 11.1 GiB.
- La tabla PLE (shard 00002, 10.73 GiB en IQ4_NL) se mantiene en RAM del sistema mediante `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, RX 7900 XTX o Mac con 36 GB+ para UD-Q4_K_M; RTX 4080, 4070 Ti Super, 5070 Ti, RX 7800 XT, 9070 XT para GSQ-RCO-Q3_K; portatil con 8 GB de VRAM y 32-48 GB de RAM usando `--n-cpu-moe 99`.
- Opciones de despliegue: llama.cpp, llama-server, LM Studio, Ollama (via Modelfile incluido en el repo), con soporte de vision mediante mmproj-BF16.gguf.
- Parametros de muestreo recomendados: temperature 0.6 (0.0 para CI), top_k 20, top_p 0.95, min_p 0.0, repeat_penalty 1.0 (desactivado).
- Latencia y throughput: no disponibles de forma absoluta; la model card declara respuestas 1.4x-2.1x mas rapidas por la reduccion de tokens think.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v5-Heretic (este) | 35B-A3B MoE (56.4B en metadatos) | no disponible (ejemplo 64K) | MITNC-1.0 + Apache-2.0 base | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B MoE | no disponible | Apache-2.0 | Pesos originales |
| Qwen4-35B-A3B-Plato-v5 (canonico) | 35B-A3B MoE | no disponible | MITNC-1.0 | Deltas + codigo Heretic |
| Qwen4-35B-A3B-Plato-v5-Coding-GGUF | 35B-A3B MoE | no disponible | MITNC-1.0 | GGUF con safety stock |
| Muse-Glimmer-1.5-30B-Plato-v2-Heretic | 30B denso | no disponible | no disponible | GGUF sibling |

La comparativa se limita a los modelos enlazados desde la model card; no hay datos de benchmarks cruzados con alternativas externas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un modelo abliterated/decensored: puede generar contenido que los modelos alineados rechazan, con implicaciones legales y de seguridad en produccion.
- La licencia MITNC-1.0 incluye la clausula "No Claude", que restringe el uso en productos o servicios relacionados con Claude; los pesos base siguen siendo Apache-2.0, por lo que hay que revisar la compatibilidad de la licencia en uso comercial.
- La abliteracion puede degradar la calidad en dominios sensibles aunque la model card declare mejoras en los benchmarks medidos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Los datos de benchmarks son los declarados por el autor en su model card, no verificados de forma independiente.
- El repo ocupa 85.1 GB y requiere descargar el shard 00002 (10.73 GiB) o reutilizar el PLE de Unsloth, lo que anade complejidad de despliegue.
- No se recomienda `repeat_penalty > 1.0` con modelos MoE de codigo/razonamiento porque corrompe indentacion y sintaxis JSON de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Modelo canonico Plato v5 (deltas + codigo Heretic): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Variante Coding GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Hermano denso 30B: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Coleccion Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Codigo platos-key en GitHub: https://github.com/Clifford-Swartz/platos-key
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
