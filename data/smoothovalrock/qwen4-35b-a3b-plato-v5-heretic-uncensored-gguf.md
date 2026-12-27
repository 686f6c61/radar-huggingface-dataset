# smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF

## Resumen
Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF es una compilacion cuantizada en GGUF de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos publicado originalmente por Qwen. Esta variante la mantiene el usuario smoothovalrock y aplica un proceso de "abliteration" quirurgico denominado Heretic v5, orientado a reducir los rechazos del modelo sin degradar los expertos enrutados del bloque MoE. Segun la model card, el proceso no toca ninguno de los expertos ni routers, manteniendo un KL de 0,0694 frente al modelo base.

El autor tambien aplica un proceso previo de destilacion y reparacion del razonamiento con DeepSeek-V4.1-Flash-1214 y GRPO bimodal, que reduce los tokens consumidos en las etiquetas think entre un 28 % y un 53 %, lo que se traduce en respuestas entre 1,4 y 2,1 veces mas rapidas segun el hardware. El resultado son pesos listos para llama.cpp, Ollama y LM Studio, distribuidos en varias cuantizaciones con el metodo UD (unsloth dynamic) y GSQ-RCO, junto con un proyector de vision `mmproj-BF16.gguf`.

Su relevancia actual radica en que ofrece una alternativa "sin censura" a Qwen4-35B-A3B con tool calling paralelo, contexto largo y soporte multimodal, sin los derrumbes tipicos de calidad asociados a la abliteration estandar en modelos MoE. El repositorio acumula 12.500 descargas y 1 like, con un tamano total de 85,1 GB que agrupa todas las variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 56.376.690.560 (~56,4 B), denominado comercialmente 35B-A3B |
| Parametros activos | aproximadamente 3 B (segun la nomenclatura A3B); valor exacto no disponible |
| Longitud de contexto | 65.536 tokens (valor de ejemplo con `-c 65536`; contexto maximo oficial no disponible) |
| Tipos de cuantizacion | UD-Q4_K_M, UD-IQ4_XS, GSQ-RCO-Q3_K, UD-IQ2_XXS, Q8_0 residuales; `mmproj-BF16.gguf` para vision |
| Idiomas soportados | Ingles (segun metadatos del Hub; el modelo base Qwen4 suele soportar mas idiomas, no confirmado aqui) |
| Licencia | MITNC-1.0 (MIT + No Claude) para los deltas, cuantizacion y abliteration; pesos base Qwen/Qwen4-35B-A3B bajo Apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repositorio) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con ~56,4 B de parametros totales y ~3 B activos por token, disenado para servir con presupuesto de VRAM moderado. Sobre esa base, el autor aplica dos intervenciones: primero, una destilacion y reparacion del razonamiento con DeepSeek-V4.1-Flash-1214 y un optimizador GRPO bimodal que recorta el numero de tokens en las etiquetas think y mejora la exactitud en tareas held-out; segundo, un proceso denominado DIY Heretic v5 (`diy_heretic_qwen4_v5.py`), una abliteration en dos pasadas que preserva la norma sobre 80 escritores densos de Q8_0 en el residual-stream, lo que reduce la tasa de rechazo del 98,4 % al 26,6 % sin dañar los expertos enrutados ni los routers.

Segun la model card, el entrenamiento base de Qwen4-35B-A3B (derivado de la serie Qwen4) no incluye detalles sobre el numero de tokens, composicion del dataset ni uso de RLHF/DPO en esta Informacion; se trata de datos no disponibles. El trabajo del autor incorpora evaluaciones sobre una suite held-out de 384 tareas, BFCL para tool calling paralelo, MMLU-Pro STEM e IFEval, y cuantizacion con imatrix y el metodo GSQ-RCO para las variantes de baja precision.

## Capacidades
- Generacion de texto conversacional y razonamiento en modo "thinking" con etiquetas think optimizadas para consumir menos tokens.
- Programacion y generacion de codigo, con capacidad de integrarse en agentes locales (OpenCode, Cline, Roo Code, JAC).
- Tool calling y function calling paralelo, con un 87,5 % en BFCL paralelo (por encima del 76,56 % del modelo original).
- Seguimiento de instrucciones, con 98,44 % en IFEval segun la model card.
- Razonamiento matematico y de dominio STEM, con 89,06 % en MMLU-Pro STEM.
- Capacidades multimodales (vision) mediante el proyector `mmproj-BF16.gguf`.
- Ejecucion en agentes y razonamiento multi-paso, compatible con endpoints.
- Soporte multilingue no documentado: los metadatos solo declaran ingles.

## Casos de uso
- Asistente de programacion local: el modelo se integra en entornos como Cline, Roo Code u OpenCode para autocompletar y refactorizar codigo en proyectos privados, gracias a su ventana de 65.536 tokens y a la cuantizacion UD-Q4_K_M que cabe en una GPU de 24 GB.
- Atencion al cliente en produccion: el recorte del 28 % al 53 % en tokens de razonamiento reduce la latencia y el coste por respuesta en conversaciones multi-turno.
- Agentes autonomos con tool calling: la capacidad de invocar herramientas en paralelo (87,5 % en BFCL paralelo) permite orquestar pipelines de varios pasos con funciones externas.
- Analisis de documentos tecnicos con vision: el proyector mmproj-BF16.gguf habilita tareas de lectura de capturas, diagramas o PDFs renderizados en entornos con llama.cpp o LM Studio.
- Generacion de contenido editorial sin filtros: el proceso Heretic v5 reduce los rechazos del 98,4 % al 26,6 %, util para trabajos creativos o de investigacion que requieren respuestas no censuradas.
- Investigacion academica en seguridad de IA: publica deltas, scripts y evaluaciones auditables que permiten reproducir el efecto de la abliteration quirurgica sobre modelos MoE.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece cuatro variantes (UD-Q4_K_M, UD-IQ4_XS, GSQ-RCO-Q3_K, UD-IQ2_XXS) para medir el equilibrio precision/memoria en distintos hardwares.

## Benchmarks y rendimiento

| Modelo | Suite held-out (384 tareas) | BFCL tool calling paralelo | MMLU-Pro STEM | Tokens de razonamiento | Expertos enrutados dañados |
|---|---|---|---|---|---|
| Qwen4-35B-A3B original | 62,24 % | 76,56 % | 87,50 % | linea base | 0 (censurado) |
| Plato v5 Heretic | 64,84 % (+10 tareas) | 87,50 % | 89,06 % | -28 % a -53 % (1,4x–2,1x mas rapido) | 0 (KL = 0,0694) |

Dato adicional de la model card: IFEval 98,44 % frente a 95,31 % del modelo original.

## Requisitos de hardware
- VRAM estimada por variante: UD-Q4_K_M ~22,0 GiB; UD-IQ4_XS (entre 20 y 24 GB con margen de contexto); GSQ-RCO-Q3_K (16–20 GB); UD-IQ2_XXS (12–16 GB).
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, RX 7900 XTX o superior con 24 GB de VRAM o mas para UD-Q4_K_M; Mac con 36 GB o mas.
- Consumidor: si, cabe en GPUs de consumo de 24 GB (RTX 3090/4090/5090) con la cuantizacion UD-Q4_K_M, y en 16 GB con GSQ-RCO-Q3_K o UD-IQ2_XXS.
- Opciones de despliegue: llama.cpp (`llama-server -hf ... -c 65536 -ngl 999 -fa on --jinja`), Ollama (`ollama run hf.co/...:UD-Q4_K_M`), LM Studio CLI (`lms get ...`). vLLM y TGI no estan documentados en el repositorio (GGUF solo en llama.cpp y derivados).
- Latencia y throughput: no se publican cifras absolutas; la model card indica entre 1,4 y 2,1 veces mas rapido que el stock por la reduccion de tokens de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | ~56,4 B totales / ~3 B activos | 65.536 tokens (segun ejemplo) | 62,24 % suite held-out; 76,56 % BFCL; 87,50 % MMLU-Pro STEM | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Plato-v5 (canonico, no GGUF) | ~56,4 B / ~3 B | no disponible | mismo entrenamiento que esta variante GGUF | MITNC-1.0 + Apache-2.0 | Hugging Face (smoothovalrock/Qwen4-35B-A3B-Plato-v5) |
| Qwen4-35B-A3B-Plato-v5-Coding-GGUF | ~56,4 B / ~3 B | no disponible | orientado a codigo, menor riesgo de seguridad | MITNC-1.0 | Hugging Face (smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF) |
| Muse-Glimmer-1.5-30B-Plato-v2-Heretic (denso, hermano) | 30 B denso | no disponible | sibling denso para entornos sin MoE | MITNC-1.0 (delta) | Hugging Face (smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF) |

## Limitaciones y advertencias
- Sesgos: el proceso de abliteration puede introducir sesgos en dominios sensibles; la model card no documenta evaluaciones de sesgo demograficos.
- Alucinacion: no hay metricas de calibracion; la mejora de exactitud en benchmarks held-out no garantiza reduccion de alucinaciones en produccion.
- Idioma: los metadatos declaran solo ingles; el soporte multilingue no esta verificado y puede degradarse tras la abliteration.
- Licencia: los deltas y la cuantizacion estan bajo MITNC-1.0 (MIT + No Claude), una licencia "other"; si tu producto se integra con Claude o modelos de Anthropic hay que revisar la clausula. Los pesos base son Apache-2.0.
- Contexto: el valor de 65.536 tokens proviene del ejemplo de invocacion, no de especificacion oficial; no se garantiza contexto mayor.
- Seguridad: la reduccion de rechazos (del 98,4 % al 26,6 %) implica que el modelo puede generar contenido dañino o restringido, lo que exige moderacion downstream si se expone a usuarios.
- Cuantizacion: las variantes de muy baja precision (UD-IQ2_XXS) pueden degradar notablemente la coherencia; se recomienda UD-Q4_K_M siempre que el hardware lo permita.
- MoE: el rendimiento efectivo depende del numero de expertos activos por token y del backend; llama.cpp es el entorno de referencia; vLLM y TGI no tienen soporte documentado.

## Enlaces
- Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio canonico Plato v5: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Variante Coding GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Sibling denso Muse Glimmer 1.5: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Coleccion Qwen4 y distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- GitHub platos-key: https://github.com/Clifford-Swartz/platos-key
- Substack del autor: https://smoothovalrock.substack.com
- Cuenta X del autor: https://x.com/SmoothOvalRock
- Demo en video: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF/resolve/main/assets/plato-v5-demo-7x.mp4
- Licencia MITNC-1.0: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF/blob/main/LICENSE
