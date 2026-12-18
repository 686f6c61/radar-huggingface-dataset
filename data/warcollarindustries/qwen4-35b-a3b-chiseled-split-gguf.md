# WarCollarIndustries/Qwen4-35B-A3B-Chiseled-Split-GGUF

## Resumen

Qwen4-35B-A3B-Chiseled-Split-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Chiseled, un transformer de tipo Mixture-of-Experts (MoE) con 35.896 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B). El modelo base pertenece a la familia Qwen4 y ha sido publicado por WarCollarIndustries, que aplica un post-entrenamiento orientado a eficiencia de tokens, uso agentico y generacion de codigo, ademas de una variante "abliterated" sin censura.

La particularidad tecnica de esta publicacion es que los pesos se dividen en dos ficheros: el modelo principal (911 tensores, incluida la cabeza MTP) y un "Engram", una tabla de embeddings de n-gramas que el modelo necesita para funcionar. El repositorio ofrece diez pares de ficheros (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M y cinco builds RCO con imatrix entre 2.75 y 4.5 bits por peso), pensados para ejecutarse con llama.cpp mediante el flag `--ple`.

El modelo esta publicado bajo licencia Apache 2.0 y soporta ingles y chino. Su relevancia actual reside en que permite ejecutar un MoE de ~36B parametros en hardware de consumo gracias a las cuantizaciones de 2.75 a 4.5 bpw, aunque el Engram anade una huella de memoria considerable que hay que tener en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza MTP y tabla de embeddings de n-gramas (Engram) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, RCO imatrix 4.5/4.0/3.5/3.0/2.75 bpw, Engram en Q8_0/Q5_1/Q5_0/Q4_0/IQ4_NL/BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF dividido (main + engram); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts: de los 35.896 millones de parametros totales solo se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional por token frente a un denso equivalente. Incluye una cabeza MTP (multi-token prediction), que suele emplearse para decodificacion especulativa y acelerar la inferencia.

La innovacion estructural mas destacable es el "Engram": una tabla de embeddings de n-gramas que se distribuye como fichero separado y que el modelo requiere para ejecutarse. El fichero principal conserva 911 tensores (incluida la cabeza MTP) y necesita el Engram correspondiente. Los builds RCO (Rate-Controlled Quantization) con imatrix permiten bajar el nucleo del modelo hasta 2.75 bpw manteniendo la tabla Engram en Q8_0, lo que explica que el par RCO 2.75 pese 32.73 GiB pese a que el fichero principal ocupe solo 12.47 GiB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El post-entrenamiento de la variante Chiseled se orienta, segun la model card, a eficiencia de tokens ("efficient-thinking", "token-efficient"), uso agentico, coding y terminal-bench, y existe una rama "abliterated/uncensored" que elimina los mecanismos de rechazo.

## Capacidades

- Generacion de texto, razonamiento y codigo, con enfasis en eficiencia de tokens y modo de pensamiento optimizado.
- Capacidades agenticas y multi-step reasoning, orientadas a entornos de terminal y tareas de tipo terminal-bench.
- Generacion de SVG.
- Conversacion multi-turno.
- Variante abliterated sin censura (sin rechazos por contenido).
- Soporte multilingue limitado a ingles y chino.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni tool calling/function calling en la informacion disponible.

## Casos de uso

- Automatizacion de terminal y agentes de codigo: el modelo esta post-entrenado para terminal-bench y coding, por lo que puede integrarse en agentes que ejecutan comandos, interpretan salidas y corrigen errores en bucle, aprovechando su modo de razonamiento eficiente en tokens.
- Generacion de codigo en local: los pares RCO 3.5 (35.74 GiB) y RCO 3.0 (33.74 GiB) permiten ejecutar el modelo en GPUs de 48 GB o en configuraciones multi-GPU de consumo, sirviendo como asistente de codigo offline sin enviar datos a la nube.
- Asistente conversacional sin filtros: la variante abliterated resulta adecuada para aplicaciones donde se necesita conversacion sin rechazos, como herramientas de escritura creativa o analisis de contenido sensible, siempre que el operador asuma la responsabilidad del contenido generado.
- Generacion de graficos vectoriales: la capacidad SVG permite producir iconos, diagramas y graficos vectoriales a partir de descripciones textuales, util en pipelines de diseno automatizado.
- Razonamiento con presupuesto de tokens ajustado: el post-entrenamiento "token-efficient" lo hace apto para entornos con limite de tokens de salida, como APIs con coste por token o agentes con ventanas de contexto reducidas.
- Despliegue en hardware de consumo: con el par IQ4_XS (28.84 GiB) o RCO 2.75 (32.73 GiB) puede ejecutarse en estaciones con 32-48 GB de VRAM, habilitando prototipado de agentes MoE sin infraestructura de datacenter.
- Procesamiento bilingue ingles-chino: adecuado para tareas de traduccion o generacion en ambos idiomas en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existen secciones de "Benchmarks" y "GGUF results" en el repositorio, pero los valores numericos no estan incluidos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: depende del par elegido. El par Q8_0 ocupa 55.87 GiB, Q6_K 47.79 GiB, Q5_K_M 38.20 GiB, Q4_K_M 33.60 GiB, IQ4_XS 28.84 GiB, Q3_K_M 26.94 GiB y los builds RCO entre 32.73 GiB (2.75 bpw) y 39.75 GiB (4.5 bpw). Los tamanos de par no predicen el uso de VRAM, pero sirven como cota inferior.
- GPU recomendadas: A100 80 GB o H100 para los pares Q8_0 y Q6_K; A6000 48 GB, L40S o RTX 4090 (24 GB, insuficiente para un par completo) para builds intermedios; configuraciones dual-GPU de consumo (2x24 GB) para IQ4_XS y RCO 2.75/3.0.
- Cabe en GPU de consumo: solo en configuraciones multi-GPU o con offload parcial a RAM, dado que el par mas pequeno (Q3_K_M, 26.94 GiB) supera los 24 GB de una RTX 4090.
- Opciones de despliegue: llama.cpp con soporte `--ple` (probado en el commit b8cf501a3), mediante `llama-server`. No se documentan otras opciones como vLLM, Ollama o TGI para esta publicacion dividida.
- Latencia y throughput: no disponibles. La cabeza MTP sugiere soporte de decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Chiseled-Split-GGUF | 35.9B totales / ~3B activos | no disponible | Apache 2.0 | GGUF dividido + safetensors | MoE con Engram separado, builds RCO |
| Qwen3-30B-A3B (referencia de familia) | 30.5B totales / ~3.3B activos | 128K (segun version) | Apache 2.0 | safetensors, GGUF | MoE sin tabla Engram separada |
| Mixtral 8x7B | 46.7B totales / ~12.9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE denso en activaciones, mas coste por token |
| DeepSeek-V2-Lite | 15.7B totales / ~2.4B activos | 32K | MIT | safetensors, GGUF | MoE mas pequeno, menor huella |

La comparativa con modelos concretos es aproximada: no se dispone de datos de rendimiento del modelo para establecer diferencias cuantitativas. Frente a Mixtral 8x7B, el modelo de WarCollarIndustries activa muchos menos parametros por token (~3B frente a ~12.9B), lo que reduce el coste de inferencia, pero anade la carga del Engram separado. Frente a Qwen3-30B-A3B, el modelo base de Qwen4 es de generacion posterior y su post-entrenamiento Chiseled esta orientado a eficiencia de tokens y uso agentico.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo: puede generar contenido sensible, ilegal o danino sin filtros, lo que exige controles adicionales en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinacion.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- El modelo requiere dos ficheros (main + Engram) y un build reciente de llama.cpp con soporte `--ple`; no funciona con versiones antiguas ni con herramientas que no gestionen el split.
- Cambiar la precision del Engram (por ejemplo, sustituir Q8_0 por BF16) puede alterar las salidas del modelo, segun advierte la model card.
- El repositorio ocupa 351.7 GB, por lo que descargar todos los pares es inviable en la mayoria de entornos; hay que seleccionar un unico par.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificarla.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el post-entrenamiento de terceros pueden tener condiciones adicionales no detalladas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-Split-GGUF
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/b8cf501a3b19f7c474770e1af8dc87d58af4f9de
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
