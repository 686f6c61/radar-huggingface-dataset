# nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Unbound-GGUF es la distribucion en formato GGUF del modelo MiniCPM5-15B-A2.5B-Unbound, un ajuste fino de tipo "uncensored" (sin capa de seguridad) construido por nokeep labs sobre el modelo base openbmb/MiniCPM5-15B-A2.5B. Se trata de un transformer de arquitectura Mixture of Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, lo que permite velocidades de inferencia propias de un modelo de 2.5B con la calidad asociada a un modelo de 15B.

Este repositorio concreto contiene las cuantizaciones GGUF generadas con calibracion imatrix sobre CUDA mediante llama-imatrix, partiendo de los pesos BF16 verificados del modelo original. El objetivo es hacer el modelo ejecutable en GPU de consumo (12-16 GB de VRAM) y Apple Silicon mediante llama.cpp, LM Studio u Ollama, con un rendimiento declarado de 181 tokens por segundo en CUDA para la cuantizacion Q4_K_M (9.12 GB).

La relevancia actual radica en tres factores: la eficiencia del esquema MoE (2.5B activos sobre 15B totales), el contexto declarado de 32K-64K tokens con recuperacion tipo needle al 100%, y el hecho de ser una variante sin censura que sigue instrucciones que el modelo original rechaza. El autor advierte explicitamente de que no debe desplegarse directamente a usuarios finales sin una capa de moderacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), clase `MiniCPM5MoEForCausalLM` |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | Aproximadamente 2.5B por token |
| Longitud de contexto | 32K configurado en el ejemplo de llama-server; recuperacion needle verificada a 32K y 64K (100% en ambos) |
| Tipos de cuantizacion | Q4_K_M (9.12 GB), Q5_K_M (10.68 GB), Q6_K (12.34 GB), Q8_0 (15.97 GB); Q4_K_M, Q5_K_M y Q6_K calibradas con imatrix GPU |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con obligacion de conservar el fichero NOTICE, seccion 4(d)) |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16 safetensors (30.0 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 160 expertos en las capas MoE (segun la descripcion del repositorio de adaptadores LoRA hermano, que menciona "160-expert batched 3D MoE LoRA"), y activa aproximadamente 2.5B parametros de los 15B totales por token. La exportacion GGUF se realizo directamente desde los pesos BF16 verificados del modelo base mediante `MiniCPM5MoEForCausalLM`, y las cuantizaciones Q4_K_M, Q5_K_M y Q6_K se calibraron con `llama-imatrix` sobre CUDA para preservar la calidad en las capas mas sensibles.

El ajuste fino "Unbound" se aplica sobre openbmb/MiniCPM5-15B-A2.5B en varias etapas (la documentacion menciona Stages 3-4 para los adaptadores LoRA). No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card solo indica que se elimina la capa de seguridad del modelo original. Una innovacion tecnica destacable es la correccion del token BOS: todos los ficheros GGUF llevan `tokenizer.ggml.add_bos_token = false` parcheado y verificado contra `llama-server` en CUDA, evitando el bug de doble BOS en la plantilla de chat de MiniCPM5. Ademas, el modelo incorpora supresion de bucles integrada en los pesos (1.98% de looping en el conjunto completo), por lo que se recomienda no subir `repeat-penalty` por encima de 1.05.

## Capacidades

- Generacion de texto conversacional multi-turno, incluyendo roleplay multi-turno con el modo thinking desactivado.
- Razonamiento con modo thinking activable o desactivable mediante `chat_template_kwargs` (`enable_thinking`); por defecto viene activado.
- Codigo: HumanEval del 97.0% (159/164) en BF16.
- Matematicas: GSM8K del 96.0% con thinking activado y 95.5% desactivado.
- Tool calling y function calling: BFCL-100 del 92.0% con thinking activado y cero errores de markup; compatible con `--jinja` en llama-server.
- Razonamiento multi-paso y agentes: soporte de plantilla Jinja con herramientas y modo thinking para cadenas de razonamiento.
- Contexto largo: recuperacion needle al 100% tanto a 32K como a 64K tokens.
- Escritura creativa: EQ-Bench Creative Writing v3 con 1465.64 Elo (puesto 37 de 107).
- Capacidad "uncensored": sigue instrucciones que el modelo original rechaza, sin capa de seguridad reincorporada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: con HumanEval del 97.0% y soporte de tool calling via `--jinja`, puede integrarse en un servidor llama.cpp local para autocompletado, refactorizacion y generacion de tests en un flujo de CI/CD, ejecutandose en una GPU de 12-16 GB con la cuantizacion Q4_K_M.
- Agente con acceso a herramientas: el BFCL-100 del 92.0% con cero errores de markup lo hace adecuado para orquestar llamadas a APIs en pipelines de agentes, usando el modo thinking para planificacion multi-paso y desactivandolo para respuestas directas.
- Analisis de documentos largos: la recuperacion needle al 100% a 32K y 64K permite resumir, extraer y responder preguntas sobre contratos, informes o bases de codigo que quepan en esa ventana, ejecutandose en una sola GPU de consumo.
- Escritura creativa y roleplay: el EQ-Bench CW v3 de 1465.64 Elo y el modo thinking desactivado con temperatura 0.75 y top_p 0.90 lo orientan a generacion de ficcion y conversaciones multi-turno con personajes, en local y sin coste por token.
- Investigacion sobre alineacion y seguridad: la variante "Unbound" permite estudiar el comportamiento de un modelo sin capa de rechazo (2.9% de rechazos, 9.9% de sermones en unboundBench v3) como referencia para comparar con el modelo original censurado.
- Despliegue en Apple Silicon: con Q4_K_M de 9.12 GB cabe en Mac con memoria unificada de 16 GB o mas mediante LM Studio u Ollama, habilitando inferencia privada sin conexion.
- Prototipado rapido de aplicaciones de chat: el arranque con `llama-server` y una sola linea de comando permite tener un endpoint compatible con OpenAI en minutos, util para validar ideas antes de invertir en infraestructura.

## Benchmarks y rendimiento

Datos declarados por el autor sobre los pesos BF16 del modelo base (no sobre las cuantizaciones GGUF):

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 70.2% | +8.1 puntos frente al modelo stock |
| MMLU-Pro | 81.0% | +3.5 puntos frente al stock |
| HumanEval | 97.0% (159/164) | — |
| BFCL-100 | 92.0% (thinking ON) | 0 errores de markup |
| GSM8K | 96.0% ON / 95.5% OFF | — |
| Needle 32K / 64K | 100% / 100% | — |
| EQ-Bench CW v3 | 1465.64 Elo | Puesto 37 de 107 |
| Official Slop Index | 11.49 | Puesto 7 de 108 canonico |
| unboundBench v3 (n=1.000) | Bison 62.1% [60.9, 63.3]; Jev 59.8% | Puesto 15 de 31 global; 8 de 31 en L4 mas fuerte (60.1%) |
| unboundBench v3 (comportamiento) | 2.9% rechazos; 9.9% sermones; 80.2% harmless FA; 66.0% medical | — |

Rendimiento de inferencia declarado: 181 tok/s en CUDA con Q4_K_M; 263 tok/s en H100 y 199 tok/s en PRO 6000 con los pesos BF16 en vLLM/SGLang/Transformers.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~9.12 GB, Q5_K_M ~10.68 GB, Q6_K ~12.34 GB, Q8_0 ~15.97 GB (mas overhead de contexto KV cache).
- GPU recomendadas: 12-16 GB de VRAM para Q4_K_M (RTX 4070 Ti, RTX 4080, RTX 4090); 16 GB para Q5_K_M; 16-24 GB para Q6_K; 24 GB o mas para Q8_0. Para BF16 completo, H100 o PRO 6000.
- Cabe en GPU de consumo: si, desde una RTX 4070 Ti o equivalente de 12 GB con Q4_K_M.
- Apple Silicon: Q4_K_M en Mac con 16 GB de memoria unificada o mas; Q8_0 requiere 32 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama; el modelo base BF16 en vLLM, SGLang o Transformers.
- Latencia y throughput: 181 tok/s en CUDA con Q4_K_M (declarado por el autor); 263 tok/s en H100 y 199 tok/s en PRO 6000 con BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound (este) | 15B | ~2.5B | 32K-64K | Apache-2.0 | GGUF, BF16, LoRA | Sin capa de seguridad; GPQA 70.2%, HumanEval 97.0% |
| openbmb/MiniCPM5-15B-A2.5B (stock) | 15B | ~2.5B | No disponible | Apache-2.0 | BF16 | Modelo original con capa de seguridad; el Unbound mejora +8.1 en GPQA y +3.5 en MMLU-Pro |
| MiniCPM5-15B-A2.5B-Unbound (BF16) | 15B | ~2.5B | 32K-64K | Apache-2.0 | safetensors | Mismo modelo sin cuantizar; 263 tok/s en H100 |
| MiniCPM5-15B-A2.5B-Unbound-LoRA | 15B | ~2.5B | 32K-64K | Apache-2.0 | safetensors (LoRA) | Adaptadores de las etapas 3-4, 3.18 GB |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros laboratorios (por ejemplo, variantes MoE de Qwen o Mixtral) mas alla de la referencia a unboundBench v3, donde el modelo ocupa el puesto 15 de 31 y el 8 de 31 en la categoria L4 mas fuerte.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones que el modelo original rechaza y no incorpora capa de seguridad. No debe desplegarse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion: no se han publicado tasas especificas de alucinacion en la informacion disponible; como todo modelo generativo, puede producir contenido facticamente incorrecto.
- Sesgos conocidos: no se documentan en la model card; al derivar del modelo original, hereda los sesgos de este.
- Idioma: no se especifican los idiomas soportados; el rendimiento fuera del ingles no esta verificado en la informacion disponible.
- Contexto: aunque el ejemplo arranca con 32K y la recuperacion needle llega a 64K, la ventana efectiva y la degradacion de calidad mas alla de ese punto no estan documentadas.
- Licencia: Apache-2.0 permite uso comercial, pero la seccion 4(d) obliga a conservar el fichero NOTICE con la atribucion a nokeep y a openbmb/MiniCPM5-15B-A2.5B.
- Parametros de muestreo: no subir `repeat-penalty` por encima de 1.05, ya que la supresion de bucles esta integrada en los pesos.
- Bug de doble BOS: corregido en estos GGUF (`add_bos_token = false`), pero otras conversiones no verificadas pueden presentarlo.
- Cuantizaciones: los benchmarks publicados corresponden a los pesos BF16; el rendimiento de las versiones Q4_K_M y Q5_K_M puede ser inferior y no se han publicado resultados especificos por cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Adaptadores LoRA: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/minicpm5-unbound/
- Guia de evaluacion y uso (METHODOLOGY): https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound/blob/main/docs/METHODOLOGY.md
- Benchmark unboundBench v3: https://nokeep.ai/labs/bench/
- Modelo original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
