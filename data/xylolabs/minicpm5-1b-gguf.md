# Xylolabs/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es la version cuantizada en formato GGUF de MiniCPM5-1B, un modelo Transformer denso de aproximadamente 1.080 millones de parametros (1,08 B) desarrollado por OpenBMB y empaquetado por Xylolabs para su uso con llama.cpp. Forma parte de la serie MiniCPM5 y esta disenado para despliegue local en dispositivos y entornos con recursos limitados, donde aspira a ser el estado del arte dentro de la clase de 1 B de parametros en modelos abiertos.

El modelo destaca en uso de herramientas tipo agente, generacion de codigo y razonamiento complejo, y admite razonamiento hibrido mediante una plantilla de chat con etiquetas think que se activa o desactiva con el parametro `enable_thinking`. Esta distribucion GGUF incluye hasta 15 variantes de cuantizacion, desde Q8_0 (1,15 GB) hasta IQ2_XXS (388 MB), calibradas con imatrix y, en varios ficheros, reconstruidas con OBS/GPTQ.

Es relevante ahora porque permite ejecutar un modelo conversacional de 1 B con contexto de hasta 32.768 tokens en GPUs de consumo de 8 GB e incluso en equipos con mucha menos VRAM usando cuantizaciones de 4 bits o inferiores, con metricas de divergencia KL publicadas frente al checkpoint BF16 original. El repositorio acumula cerca de 30.000 descargas desde su publicacion el 6 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso |
| Parametros totales | 1.080.632.832 (aprox. 1,08 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de llama-cli con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, Q5_K_M, MIX-Q4_K_M, Q4_K_S, MIX-IQ4_NL, MIX-IQ4_XS, MIX-Q3_K_M, IQ3_M, IQ3_S, MIX-Q3_K_S, MIX-IQ3_XS, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS (17 ficheros) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

MiniCPM5-1B es un Transformer denso de 1,08 B de parametros, construido para inferencia en dispositivo y escenarios de recursos restringidos. El checkpoint publicado por OpenBMB es la version final BF16 tras un post-entrenamiento con RL y OPD (on-policy distillation); existen tambien checkpoints intermedios MiniCPM5-1B-SFT (solo SFT, antes de RL/OPD) y MiniCPM5-1B-Base (solo pre-entrenamiento). No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset, aunque se enlaza la plataforma UltraData de OpenBMB como fuente de datos.

La distribucion de Xylolabs anade cuantizacion para llama.cpp calibrada con un fichero `imatrix.gguf`, con variantes "MIX" reconstruidas el 7 de diciembre de 2026 mediante OBS/GPTQ. La model card reporta divergencia KL media frente a BF16 en tres particiones de texto de igual peso, lo que permite seleccionar la cuantizacion segun el presupuesto de memoria. Por ejemplo, MIX-Q4_K_M ocupa 688 MB con KL 0,0314, mientras que MIX-IQ4_NL ocupa 666 MB con KL 0,0425; Q8_0 ocupa 1,15 GB con KL 0,0013.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia.
- Razonamiento hibrido: modo rapido de asistente y modo de razonamiento deliberado mediante etiquetas think, conmutables con `enable_thinking`.
- Uso de herramientas tipo agente (agentic tool use), senalado como uno de sus puntos fuertes frente a modelos de su clase.
- Generacion de codigo, tambien destacada en la comparativa del autor.
- Razonamiento complejo y resolucion de problemas dificiles.
- Integracion con ecosistema llama.cpp: compatible con la CLI, servidor y endpoints compatibles (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Asistencia conversacional local: el modelo puede ejecutarse en portatiles o equipos de sobremesa sin GPU dedicada usando cuantizaciones IQ4 o Q3, atendiendo conversaciones multi-turno dentro de una ventana de hasta 32.768 tokens.
- Agentes de codigo en local: su enfasis en tool calling y razonamiento agente lo hace util para asistentes de programacion que ejecutan funciones locales dentro de pipelines de desarrollo, con la opcion de activar el modo think para tareas complejas.
- Automatizacion de tareas con herramientas: integrado en llama.cpp como servidor con API compatible con OpenAI, puede gestionar agentes multi-paso que consulten APIs o ejecuten comandos en entornos controlados.
- Prototipado rapido y evaluacion: con 1,08 B de parametros y cuantizaciones de 388 MB a 1,15 GB, es adecuado para demos, pruebas de concepto y experimentos academicos en entornos sin clústeres de GPU.
- Procesamiento de documentos largos: la ventana de 32 K tokens permite resumir o extraer informacion de documentos extensos sin fragmentacion agresiva, ejecutandose en una GPU de 8 GB con Q8_0.
- Despliegue en dispositivos perifericos: el proyecto MiniCPM Desk Pet de OpenBMB demuestra su uso como motor de LLM local para mascotas de escritorio y aplicaciones de escritorio interactivas.
- Clasificacion y anotacion de texto en lote: con cuantizaciones IQ3/IQ2 en menos de 600 MB de RAM se pueden ejecutar tareas de clasificacion sencilla en CPU, utiles para procesar volumenes grandes en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card de Xylolabs si aporta metricas de fidelidad de cuantizacion: divergencia KL media frente a BF16 por fichero.

| Cuantizacion | Bytes | KL media frente a BF16 |
|---|---|---|
| Q8_0 | 1.153.137.728 | 0,0013 |
| MIX-Q6_K | 891.833.408 | 0,0042 |
| Q5_K_M | 786.813.760 | 0,0225 |
| MIX-Q4_K_M | 688.061.504 | 0,0314 |
| Q4_K_S | 667.804.256 | 0,0910 |
| MIX-IQ4_NL | 666.133.568 | 0,0425 |
| MIX-IQ4_XS | 638.927.936 | 0,0469 |
| MIX-Q3_K_M | 582.894.400 | 0,1620 |
| IQ3_M | 562.176.832 | 0,3024 |
| IQ3_S | 549.329.728 | 0,3429 |
| MIX-Q3_K_S | 548.073.280 | 0,2695 |
| MIX-IQ3_XS | 533.401.408 | 0,2858 |
| IQ3_XXS | 489.517.888 | 0,6240 |
| IQ2_M | 459.989.824 | 1,0908 |
| IQ2_S | 442.073.920 | 1,7406 |
| IQ2_XS | 408.933.184 | 3,0157 |
| IQ2_XXS | 388.657.984 | 4,0619 |

Las cuantizaciones por debajo de 4,5 bits por peso estan marcadas en la model card como destinadas a configuraciones con memoria limitada. A 0,67 GB, MIX-IQ4_NL presenta menor KL que Q4_K_S.

## Requisitos de hardware

- VRAM estimada: Q8_0 (1,15 GB) cabe en una GPU de 8 GB con contexto de 32.768 tokens, segun la model card. MIX-Q4_K_M (688 MB) y MIX-IQ4_NL (666 MB) caben holgadamente en GPUs de 4 GB junto con el contexto. Las variantes IQ2 (388-460 MB) permiten ejecucion en CPU o en iGPU con poca memoria.
- GPU recomendadas: no se especifican modelos concretos. Por tamano, cualquier GPU consumer con 4-8 GB (por ejemplo RTX 3060, RTX 4060, RTX 4070) puede ejecutar las cuantizaciones de 4-8 bits; GPUs de datacenter no aportan ventaja significativa por lo reducido del modelo.
- Compatibilidad con GPU consumer: si, el modelo esta disenado explicitamente para despliegue local; Q8_0 cabe en 8 GB con 32 K de contexto y las cuantizaciones Q4/IQ4 caben en 4 GB.
- Opciones de despliegue: llama.cpp (version b12847 o posterior, con `--hf-file` y `-ngl 99`), Ollama, LM Studio, y servidor compatible con endpoints; tambien existe una version MLX en el repositorio de OpenBMB para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo de 1,08 B parametros y 688 MB en Q4 permite inferencia interactiva en CPU moderna y en GPUs de gama baja, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para contrastar con otros modelos de 1 B. La model card upstream afirma que MiniCPM5-1B alcanza SOTA dentro de la clase de 1 B en modelos abiertos, con ventaja en uso de herramientas, codigo y razonamiento, pero no incluye la tabla comparativa numerica. Como referencia estructural de modelos comparables de la misma clase:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| MiniCPM5-1B (este) | 1,08 B | 32.768 tokens | Apache 2.0 | Si (esta distribucion) |
| Llama 3.2 1B | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Si (no evaluado aqui) |
| Qwen2.5-1.5B | 1,54 B | 32.768 tokens | Apache 2.0 | Si (no evaluado aqui) |

Los datos de rendimiento de las alternativas no estan disponibles en la informacion proporcionada; la tabla solo compara caracteristicas estructurales conocidas de la categoria.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; como todo modelo entrenado con datos web, se esperan sesgos linguisticos y culturales no cuantificados.
- Alucinacion: no hay evaluaciones publicadas de tasas de alucinacion; un modelo de 1 B tiene capacidad reducida de verificacion factual, por lo que conviene supervisar la salida en usos sensibles.
- Idioma: los idiomas soportados no figuran en la informacion del Hub; la model card upstream esta en ingles y chino, sin detallar cobertura para espanol.
- Cuantizaciones agresivas: las variantes IQ2 e IQ3 presentan divergencias KL elevadas (1,09 a 4,06 y 0,30 a 0,62 respectivamente) y estan destinadas solo a entornos con memoria muy limitada; para produccion se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye ficheros LICENSE y NOTICE con avisos adicionales que deben revisarse antes de redistribuir.
- Version de llama.cpp: se requieren builds b12847 o posteriores; versiones antiguas pueden no cargar correctamente los ficheros MIX reconstruidos con OBS/GPTQ.
- El repo ocupa 10,5 GB por incluir todas las variantes; descargar solo el fichero deseado mediante `--hf-file`.
- No se documentan capacidades multimodales; el modelo es unicamente de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Version GGUF oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- Checkpoint SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Checkpoint Base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/minicpm5-1b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Documentacion y wiki de OpenBMB: https://openbmb.cn/docs/
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencias adicionales citadas en etiquetas (arXiv): 2602.09003, 2512.16649, 2604.13016
