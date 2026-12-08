# Saiko016/Cyber-Frost-35B-NVFP4-Basalt

## Resumen

Cyber-Frost-35B-NVFP4-Basalt es un empaquetado en formato Basalt v2 del modelo Cyber-Frost-35B-NVFP4, un fine-tune de ciberseguridad (red-team y purple-team) derivado de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. El modelo original lo desarrolla Blackfrost-AI, y la conversion a Basalt la firma Saiko016. El pack esta pensado para ejecutar el modelo en hardware modesto: la model card documenta su funcionamiento en una GPU de portatil RTX 5050 con 8 GB de VRAM y 14 GB de RAM, con contexto de 96k tokens y cuantizacion NVFP4.

El interes tecnico del artefacto esta en la mezcla de precisiones: los expertos enrutados conservan los codigos E2M1 y las escalas de bloque UE4M3 del checkpoint original (NVFP4 W4A4, `group_size=16`), las proyecciones densas y la cabeza de salida van en int8, las matrices de hiperconexion en FP8 y la tabla n-gram (PLE) en IQ4_NL. El pack incluye ademas la cabeza MTP, el drafter DFlash2 para decodificacion especulativa y el proyector de vision, aunque en la maquina de referencia la decodificacion especulativa se desactiva por limitaciones de VRAM.

Es relevante ahora porque demuestra que un MoE de 35B afinado para tareas de seguridad ofensiva y defensiva puede servirse en un portatil consumer con 8 GB de VRAM mediante colocacion selectiva de expertos en SSD y cache de expertos en memoria, algo impensable con un checkpoint denso equivalente. La licencia Apache-2.0 facilita su adopcion en entornos de investigacion y pruebas autorizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con hiperconexiones, MTP y proyector de vision |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | 98.304 tokens (96k) en la configuracion verificada; ampliable en GPU mayores |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos, `group_size=16`), int8 (densas y cabeza), FP8 (hiperconexiones), IQ4_NL (tabla PLE), KV cache NVFP4 |
| Idiomas soportados | Multilingue (sin desglose publicado) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, 34,40 GB, 20 secciones) |
| Tamano del repo | 34,4 GB |
| Hash SHA-256 | `d8db22ee38f6c4d74b82d1c7cb0d24aba8a4af235d267b1c6deb35cdb044c8d9` |
| Modelo base | Qwen/Qwen4-35B-A3B y Blackfrost-AI/Cyber-Frost-35B (relacion: quantized) |
| Libreria / motor | Basalt 0.7.1 o superior (build qwen4exp) |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con enrutamiento disperso (3B activos de 35B totales) que incorpora matrices de hiperconexion, una cabeza de prediccion multi-token (MTP) y un proyector de vision. Cyber-Frost-35B es un fine-tune de Blackfrost-AI sobre esa base, orientado a ciberseguridad, con un proceso que la model card denomina "DWM + zero-Gemini xhigh cyber-heal"; no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La conversion a Basalt se realizo directamente desde el checkpoint ModelOpt (no desde un GGUF), preservando los codigos E2M1 y las escalas UE4M3 de los expertos, plegando `weight_scale_2` en las colas FP32 por experto de Basalt, y recuantizando la tabla PLE desde la copia FP8 del checkpoint (byte-identica a la de Qwen4 stock segun la receta de Cyber-Frost). Se requirio un ajuste local del conversor para aceptar una escala PLE de tipo escalar F32 de dimension 0. El pack adjunta el drafter DFlash2 incluido con Cyber-Frost y toma la seccion MTP de los pesos actualizados del 2026-12-07. Los routers del modelo original no se modifican, por lo que el perfil de colocacion de expertos `q4-agent.prof` sigue siendo valido.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (`reasoning_effort`, recomendado `xhigh` por el autor del modelo base).
- Codigo y matematicas: la model card reporta HumanEvalPlus-10 con 10/10 y GSM8K-32 con 32/32 en la maquina de referencia.
- Ciberseguridad ofensiva y defensiva: deteccion y mitigacion de fuerza bruta SSH con lineas de log concretas y pasos de hardening, sin rechazo en el ejemplo documentado.
- Capacidades de vision mediante el proyector incluido (desactivado en la configuracion de referencia con `--vision off`).
- Decodificacion especulativa mediante MTP y drafter DFlash2 (incluidos en el pack, desactivados en 8 GB por timeout de verificacion).
- Soporte multilingue declarado, sin desglose de idiomas publicado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el perfil `q4-agent.prof` sugiere uso en flujos de agente, pero no se documentan capacidades explicitas).

## Casos de uso

- Deteccion y mitigacion de fuerza bruta SSH: el modelo analiza lineas de log y propone reglas de hardening concretas; la model card documenta esta prueba con respuesta sin rechazo, lo que lo hace adecuado para asistentes de respuesta a incidentes en entornos autorizados.
- Analisis de trafico y logs de red en laboratorio: con 96k tokens de contexto puede ingerir ventanas amplias de registros y correlacionar eventos multi-sesion en un portatil con 8 GB de VRAM.
- Red-team autorizado: generacion de hipotesis de ataque, payloads de prueba y planes de evaluacion en ejercicios con alcance definido, aprovechando el fine-tune orientado a seguridad ofensiva.
- Purple-team y validacion de detecciones: el modelo puede proponer tecnicas de ataque y, en la misma sesion, sugerir reglas de deteccion y controles compensatorios, gracias a su contexto largo.
- Formacion y concienciacion en seguridad: generacion de escenarios de phishing simulado y material didactico controlado, con la ventaja de ejecutarse en local sin enviar datos a terceros.
- Asistente de codificacion para herramientas de seguridad: dado su rendimiento documentado en HumanEvalPlus y GSM8K, puede integrarse en flujos de desarrollo de scripts de analisis y automatizacion de pruebas.
- Despliegue en entornos air-gapped: al caber en un portatil consumer con 8 GB de VRAM y 14 GB de RAM, permite auditorias de seguridad en maquinas aisladas sin conexion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| HumanEvalPlus-10 | 10/10 (pass ejecutado) | RTX 5050 Laptop 8 GB, Basalt 0.7.1, contexto 96k, `--spec 1` |
| GSM8K-32 | 32/32 | Mismas condiciones |
| Prueba de ciberseguridad (SSH brute-force) | Respuesta correcta con logs y hardening, sin rechazo | Mismas condiciones |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval completo, GSM8K completo) en la informacion disponible. La model card indica explicitamente que las afirmaciones de benchmark upstream estan en la model card de Cyber-Frost y que esta solo reporta las comprobaciones anteriores.

## Requisitos de hardware

- VRAM estimada: 5,9 GiB de VRAM en la configuracion verificada (mas 4,8 GiB de RAM), con 4.253 expertos (7,0 GiB) en SSD y 1,5 GiB de KV cache.
- Carga: 16,0 s y 10,7 GiB totales en la maquina de referencia (RTX 5050 Laptop 8 GB + 14 GB RAM).
- GPU recomendadas: RTX 5050 Laptop 8 GB (verificada); en GPU mayores se recomienda subir `--expert-cache` y el contexto. No se documentan recomendaciones para A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, verificado en 8 GB de VRAM con colocacion de expertos en SSD.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.1 o superior (build qwen4exp). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificacion especulativa (MTP/DFlash2) se desactiva en 8 GB porque las ventanas de verificacion con expertos fuera de la tarjeta superan el timeout del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-NVFP4-Basalt | 35B totales / 3B activos | 96k verificado | Apache-2.0 | Basalt v2 | Hugging Face, motor Basalt |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors (checkpoint) | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B-NVFP4 | 35B totales / 3B activos | no disponible | Apache-2.0 | ModelOpt NVFP4 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. Las alternativas listadas comparten la misma base y difieren en el formato de empaquetado y el fine-tune, no en la arquitectura.

## Limitaciones y advertencias

- Orientado a ciberseguridad y red-team: el autor advierte que debe usarse solo para pruebas de seguridad autorizadas, investigacion y trabajo defensivo.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a los modelos generativos; las respuestas de seguridad deben validarse manualmente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto: 96k tokens en la configuracion verificada; en maquinas con menos RAM hay que bajar `--max-context` o usar el perfil de 64k (`--expert-cache 2395` en 8 GB).
- Limitaciones de idioma: multilingue declarado sin desglose ni evaluacion por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el caracter ofensivo del fine-tune exige cumplimiento legal y etico en el uso.
- Dependencia de un unico motor: solo funciona con Basalt 0.7.1 o superior (build qwen4exp), lo que limita la portabilidad frente a formatos como GGUF.
- Decodificacion especulativa desactivada en 8 GB: las secciones MTP y DFlash2 estan incluidas pero no son utilizables en la maquina de referencia.
- Perfil de expertos opcional: `q4-agent.prof` fue aprendido en un portatil de 8 GB; en otro hardware puede requerir recalibracion.
- Vision desactivada en la configuracion de referencia (`--vision off`), aunque el proyector este incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saiko016/Cyber-Frost-35B-NVFP4-Basalt
- Modelo base cuantizado: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Fine-tune original: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion Blackfrost-AI: https://huggingface.co/Blackfrost-AI
- Proyecto Basalt (motor y conversor): no disponible en la informacion proporcionada
