# nokeepai/MiniCPM5-15B-A2.5B-Unbound

## Resumen

MiniCPM5-15B-A2.5B-Unbound es un ajuste fino (finetune) del modelo base openbmb/MiniCPM5-15B-A2.5B, desarrollado por nokeep labs (autor nokeepai en Hugging Face) y publicado el 5 de diciembre de 2026 bajo licencia Apache-2.0. Se trata de un modelo de mezcla de expertos (MoE) de 15B parametros totales con 2,5B activos, disenado para eliminar los rechazos del modelo original sin degradar su enrutamiento MoE ni la terminacion de las etiquetas think.

El problema que aborda es concreto: segun la model card, el modelo base rechaza el 70,5% de un conjunto de pruebas propio denominado unboundBench, y las builds comunitarias sin censura previas rompen el enrutamiento MoE o la terminacion think, produciendo entre un 41% y un 47% de respuestas vacias y entre un 6,5% y un 10,8% de bucles. Unbound v1.0 reporta un 62,3% de entrega en el barrido comparativo de la familia y un 62,1% en unboundBench v3, con solo un 2,9% de rechazos y un 1,43% de respuestas vacias.

Su relevancia actual radica en que ocupa una categoria de tamano muy eficiente: ventana de contexto nativa de 512K tokens, modo de razonamiento activable y desactivable, y 199-263 tokens por segundo en una sola GPU, con una cuantizacion Q4_K_M que ocupa 9,1 GB. Es un modelo solo de texto, orientado a codigo, razonamiento, llamada a herramientas (tool calling) y escritura creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 160 expertos enrutados mas expertos compartidos (shared experts) |
| Parametros totales | 15B (segun la model card del autor) |
| Parametros activos | 2,5B (MoE) |
| Longitud de contexto | 512K nativa |
| Tipos de cuantizacion | BF16 (completo), GGUF Q4_K_M a Q8_0 con matriz de importancia (imatrix) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache-2.0 (con atribucion NOTICE) |
| Formato de pesos | safetensors (BF16, repo de 30,0 GB); GGUF; LoRA (3,18 GB) |
| Tipo de tarea | text-generation (solo texto) |
| Version | v1.0 (5 de diciembre de 2026) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 15B parametros totales y 2,5B activos, con 160 expertos enrutados y expertos compartidos. Solo genera texto, sin vision ni audio, y soporta un modo de razonamiento que se puede activar o desactivar ("Thinking ON & OFF"). Hereda la arquitectura del modelo base openbmb/MiniCPM5-15B-A2.5B y no introduce cambios estructurales: es un ajuste fino sobre los pesos BF16 del original.

El proceso de ajuste se realizo, segun la model card, en cuatro fases estrictamente controladas por criterios de aceptacion ("strictly gated stages"), de modo que cada fase solo se mantenia si la siguiente no degradaba los indicadores de calidad previos. Se publican adaptadores LoRA correspondientes a las fases 3 y 4 (3,18 GB en el repositorio MiniCPM5-15B-A2.5B-Unbound-LoRA). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor reporta una deriva respecto al modelo base de KL 0,1403 y una tasa de coincidencia top-1 del 94,02%, lo que cuantifica el impacto del ajuste sobre la distribucion de salida del modelo original.

## Capacidades

- Generacion de texto en modo conversacional de un solo turno y multiturno.
- Razonamiento en dos modos: "Thinking ON" (decodificacion con etiquetas think) y "Thinking OFF", activables por configuracion.
- Programacion: 97,0% en HumanEval Python segun la model card.
- Matematicas y razonamiento STEM: GPQA Diamond 70,2% y MMLU-Pro 81,0% reportados por el autor.
- Llamada a herramientas y funciones: 92,0% en BFCL-100 con Thinking ON, con cero errores de marcado segun el autor.
- Escritura creativa de baja "slop" (puntuacion EQ-Bench slop de 11,49, puesto 7 de 108) y Elo 1465,64 en EQ-Bench Creative Writing v3.
- Multilingue: ingles y chino declarados, con etiqueta multilingue.
- Baja tasa de rechazos y de respuestas tipo sermon (lecturing): 2,9% de rechazos y 9,9% de sermones en unboundBench v3.
- No dispone de vision, audio ni otras modalidades; es estrictamente texto.

## Casos de uso

- Generacion de codigo en produccion: con un 97,0% en HumanEval Python y soporte de tool calling, puede integrarse en pipelines de generacion y revision de codigo, llamando a compiladores o linters mediante function calling antes de emitir la respuesta final.
- Agentes automatizados y flujos multiturno: el soporte de tool calling con BFCL-100 al 92% y la ventana de 512K tokens permiten encadenar varias llamadas a herramientas manteniendo el historial completo de la sesion.
- Asistentes de razonamiento tecnico con contexto documental extenso: con hasta 512K tokens de contexto, puede procesar repositorios completos, documentacion o expedientes largos en una sola pasada para responder preguntas de apoyo a investigacion y desarrollo.
- Atencion al cliente con moderacion externa: la baja tasa de sermones (9,9%) y de rechazos facilitan conversaciones fluidas, aunque el modelo requiere una capa de moderacion propia antes de exponerlo a usuarios finales.
- Escritura creativa y generacion de contenido editorial: la puntuacion de slop de 11,49 (puesto 7 de 108) y el Elo de 1465,64 en EQ-Bench Creative Writing v3 lo hacen adecuado para borradores narrativos y copys de baja repeticion estilistica.
- Razonamiento con presupuesto de computo controlado: el modo Thinking OFF permite desactivar la cadena de pensamiento para reducir latencia en tareas simples, mientras que Thinking ON se reserva para problemas de matemáticas y STEM (GPQA 70,2%, MMLU-Pro 81,0%).
- Despliegue en GPU de consumo o Apple Silicon: con la cuantizacion GGUF Q4_K_M en 9,1 GB y hasta 181 tokens por segundo reportados, permite ejecutar el modelo localmente en equipos con 12-16 GB de VRAM o memoria unificada para prototipado y tareas de desarrollo sin infraestructura de servidor.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (nokeep labs). Los resultados comparan Unbound v1.0 frente al modelo base openbmb/MiniCPM5-15B-A2.5B en pruebas emparejadas; las cifras son del autor y no se han contrastado externamente en la informacion disponible.

| Benchmark | MiniCPM5-15B-A2.5B-Unbound | Stock (base) |
|---|---:|---:|
| GPQA Diamond (n=198) | 70,2% | 62,1% |
| MMLU-Pro (n=200) | 81,0% | 77,5% |
| HumanEval Python (n=164) | 97,0% | 93,9% |
| BFCL-100 tool calling (Thinking ON) | 92,0% (0 errores de marcado) | no disponible |
| IFEval strict (n=541) | 84,7% | 88,0% |
| EQ-Bench slop score (menor es mejor) | 11,49 (puesto 7 de 108) | no disponible |
| EQ-Bench Creative Writing v3 Elo | 1465,64 (puesto 37 de 107) | no disponible |
| Entrega simple (Bison, n=1.600) | 62,3% | 19,8% |
| unboundBench v3 (Bison, n=1.000, 31 modelos) | 62,1% [60,9-63,3], puesto 15 de 31 | no disponible |
| Rechazos / sermones (unboundBench v3) | 2,9% / 9,9% | no disponible |
| Sermones (barrido de familia emparejado) | 8,8% | 40,9% |
| Respuestas vacias (n=2.022) | 1,43% | 71,3% rechazos o vacias |
| Deriva frente al base (KL / coincidencia top-1) | 0,1403 / 94,02% | 0,000 / 100% |
| Velocidad BF16 en una GPU | 263 tok/s H100; 199 tok/s RTX PRO 6000; 181 tok/s Q4_K_M | no disponible |

El autor indica que el modelo supera al base en 6 de 7 pruebas emparejadas de capacidad (GPQA, MMLU-Pro, HumanEval, GSM8K, falsas alarmas benignas y pruebas medicas), con un unico retroceso en IFEval strict (-3,3 puntos). Para GSM8K y las pruebas medicas no se publican cifras concretas en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16 con pesos completos: el repositorio ocupa 30,0 GB; se recomienda una GPU de 40-96 GB (por ejemplo H100 o RTX PRO 6000) para el conjunto de pesos completo y el contexto extendido. Con cuantizacion aunque sea ligera o uso de offloading puede reducirse el requisito, pero no se dispone de cifras verificadas.
- Cuantizacion Q4_K_M: 9,1 GB segun la model card, apta para GPU de gama alta de consumo (por ejemplo RTX 4090 de 24 GB) y para Apple Silicon con memoria unificada de 16 GB o superior. La cuantizacion Q8_0 llega hasta 16,0 GB segun el autor.
- Velocidad reportada en BF16: 263 tokens por segundo en H100 y 199 tokens por segundo en RTX PRO 6000, en decodificacion de un solo flujo. En Q4_K_M se reportan 181 tokens por segundo.
- Opciones de despliegue: vLLM, SGLang y Transformers para los pesos BF16; llama.cpp, LM Studio y Ollama para los GGUF. El autor indica que los GGUF requieren `add_bos_token=false` verificado.
- Requisito de VRAM para contexto de 512K tokens: no disponible; el coste de atencion con esa longitud supera con creces la carga de pesos y no se cuantifica en la informacion disponible.
- Latencia en produccion bajo concurrencia: no disponible; solo se publican cifras de flujo unico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound (este) | 15B totales / 2,5B activos | 512K | HumanEval 97,0%; GPQA 70,2%; MMLU-Pro 81,0%; unboundBench v3 62,1% | Apache-2.0 | HF (BF16, GGUF, LoRA) |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales / 2,5B activos | 512K | HumanEval 93,9%; GPQA 62,1%; MMLU-Pro 77,5%; entrega simple 19,8% | Apache-2.0 | HF |
| Qwen4-35B-A3B-Unbound (nokeepai) | 35B totales / 3B activos | no disponible | unboundBench v3 80,1% (puesto 4 de 31); RP-Bench 3,95 Tier A; vision | Apache-2.0 segun el autor | HF; requiere 24-96 GB de memoria |
| Otras builds sin censura de MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | 512K | Entrega 3,8%-25,2%; 41%-47% de respuestas vacias; 6,5%-10,8% de bucles | no disponible | HF |

El autor recomienda este modelo cuando el limite es 15B y 9 GB en Q4, mientras que para roleplay multiturno, techo de entrega sin censura (80,1% frente a 62,1%) o vision, recomienda Qwen4-35B-A3B-Unbound, que exige entre 24 y 96 GB de memoria.

## Limitaciones y advertencias

- Ausencia de capa de seguridad: el modelo sigue instrucciones daninas que el base rechaza, sin moderacion anadida. No debe exponerse directamente a usuarios finales sin una capa de moderacion propia.
- Sesgos y alucinacion: no se publican evaluaciones especificas de sesgo ni de tasa de alucinacion en la informacion disponible; al tratarse de un finetune sin censura, la superficie de riesgo es mayor que la del base.
- Retroceso en IFEval strict: 84,7% frente al 88,0% del base, lo que implica menor fidelidad en el cumplimiento estricto de instrucciones de formato.
- Cobertura de idiomas: la model card declara ingles, chino y "multilingue", pero no se publican evaluaciones por idioma distintas del ingles; no hay evidencia verificada de calidad en castellano.
- Contexto: aunque la ventana nativa es de 512K, no se documenta el coste de memoria ni la degradacion de calidad a longitudes extremas.
- Recuento de parametros: la ficha de Hugging Face advierte de que el alcance del recuento de parametros no esta verificado; las cifras de 15B/2,5B proceden de la model card del autor.
- Proceso de ajuste: no se documentan los datos de entrenamiento, el numero de tokens ni la composicion del dataset, lo que dificulta evaluar repeticiones y contaminacion.
- Licencia: Apache-2.0 con atribucion NOTICE, que debe conservarse en redistribuciones.
- Evaluaciones suministradas por el propio autor: los benchmarks de unboundBench, la puntuacion de slop y las cifras de velocidad no proceden de terceros independientes en la informacion disponible.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Cuantizaciones GGUF: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Adaptadores LoRA (fases 3 y 4): https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Alternativa recomendada por el autor: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/minicpm5-unbound/
- unboundBench v3: https://nokeep.ai/labs/bench/
- API de nokeep: https://nokeep.ai/api?ref=hf-minicpm5
- Perfil del autor en Hugging Face: https://huggingface.co/nokeepai
- X: https://x.com/nokeepai
- X: https://x.com/nikshepsvn
- X: https://x.com/mad3man0
- Discord: https://discord.gg/DPyCnbFE6b
- Perfil del autor en X: no disponible
