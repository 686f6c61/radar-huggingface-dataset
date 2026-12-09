# wolfiesch/Qwen4-35B-A3B-oQ4e-mtp-tuned

## Resumen

Qwen4-35B-A3B-oQ4e-mtp-tuned es un ajuste fino parcial del modelo mlx-community/Qwen4-35B-A3B-oQ4e-mtp, una variante cuantizada a 4 bits del modelo Qwen4 de arquitectura MoE (mezcla de expertos) publicado por el equipo Qwen de Alibaba. El autor del ajuste, wolfiesch, ha reentrenado exclusivamente la cabeza de prediccion multi-token (MTP, multi-token prediction) utilizada para decodificacion especulativa, manteniendo el tronco del modelo congelado. El objetivo no es mejorar la calidad del texto generado, sino aumentar la tasa de aceptacion de los tokens propuestos por la cabeza borrador y, con ello, acelerar la decodificacion en entornos de agente de codificacion.

El modelo conserva la arquitectura MoE del original, con 35 000 millones de parametros nominales y aproximadamente 3 000 millones activos por token (de ahi la denominacion A3B), y se distribuye en formato MLX para su ejecucion en hardware Apple Silicon. El repositorio ocupa 35,2 GB e incluye pesos en safetensors de 4 bits. La relevancia de esta ficha radica en que ilustra una tecnica poco habitual: el ajuste de una cabeza especulativa sobre las propias salidas del modelo en sesiones reales de agente, sin tocar el tronco, lo que permite acelerar la inferencia sin alterar la distribucion de salida.

El caso de uso declarado es la codificacion agentica en terminal, con integracion en oMLX 0.8.5 o superior y en llama.cpp mediante el GGUF equivalente. La licencia es Apache 2.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza de prediccion multi-token (MTP) para decodificacion especulativa |
| Parametros totales | 56 823 261 843 (segun safetensors); denominacion comercial 35B |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQ4e, cuantizacion refinada con imatrix en el modelo base); cabeza MTP reexportada con redondeo round-to-nearest |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 56 800 millones de parametros totales y unos 3000 millones activos por token. Incorpora una cabeza MTP que propone varios tokens candidatos por paso de decodificacion; el tronco verifica cada token propuesto, de modo que la salida final es identica a la del modelo sin la cabeza ajustada. La unica modificacion respecto al modelo base afecta a las tres particiones de pesos que contienen tensores `mtp.*`; el resto de particiones, el tokenizer y la configuracion son identicos byte a byte al repositorio de origen.

El entrenamiento de la cabeza se realizo sobre 207 secuencias de tokens generados por el propio modelo en sesiones de agente de codificacion en terminal. Antes de tokenizar se reescribieron identificadores privados (rutas de inicio, nombres de usuario, hosts, correos y rutas fuera del repositorio de trabajo), y un escaneo de todas las secuencias decodificadas no encontro marcadores residuales. Solo se entrena la cabeza MTP, contra estados ocultos del tronco congelado, con un termino KL hacia la cabeza original; 6 epocas en una GPU H200 y seleccion del mejor checkpoint por tokens por ciclo de verificacion en validacion. La exportacion re-cuantiza la cabeza en bf16 con redondeo round-to-nearest al diseno de tensores del modelo base, que usaba redondeo oQ4e refinado con imatrix.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del tronco Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), por lo que admite entradas multimodales.
- Codificacion agentica en terminal: el ajuste se entreno sobre sesiones reales de agente de codificacion.
- Decodificacion especulativa mediante cabeza MTP, con verificacion por parte del tronco.
- Compatibilidad con oMLX 0.8.5 o superior con `mtp_enabled` y `trust_remote_code` activados.
- Soporte de tool calling y razonamiento multi-paso: no confirmado en la informacion disponible, aunque el caso de uso agentico lo sugiere.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codificacion en terminal: el modelo se sirve con oMLX y ejecuta tareas sobre repositorios pequenos, alternando pasos de edicion y verificacion; la cabeza MTP ajustada eleva los tokens por ciclo de verificacion de 2,20 a 2,61 en la evaluacion del autor.
- Aceleracion de inferencia en Apple Silicon: con un Mac equipado con M5 Pro y 64 GB, el modelo decodifica entre 45 y 60 tokens por segundo segun la carga, lo que lo hace viable para sesiones interactivas de desarrollo.
- Asistente de refactorizacion local: al ejecutarse en MLX sobre hardware Apple, permite procesar codigo propietario sin enviarlo a servicios externos.
- Generacion de parches en pipelines de CI: el modelo puede integrarse como paso de agente que propone cambios y los valida contra el arbol del repositorio.
- Prototipado de agentes con decodificacion especulativa: sirve como banco de pruebas para medir la tasa de aceptacion de borradores MTP en cargas reales, con metricas de tokens por ciclo y aceptacion por paso.
- Evaluacion comparativa de cabezas especulativas: el autor alterna cabezas por ronda con servidor nuevo, lo que permite reproducir el protocolo para comparar variantes.
- Despliegue en llama.cpp: mediante el GGUF equivalente, el mismo modelo puede servirse en entornos no Apple con una mejora de velocidad declarada del 19 % al 27 %.

## Benchmarks y rendimiento

Resultados publicados por el autor en oMLX 0.8.5 sobre Apple M5 Pro con 64 GB:

| Medicion | Cabeza original | Cabeza ajustada |
|---|---|---|
| Turnos de agente en validacion (30), tokens por ciclo de verificacion | 2,07 | 2,51 |
| Turnos de agente en validacion (30), tok/s de decodificacion | 60,3 | 60,5 |
| Evaluacion de agente en vivo, 20 tareas x 3 rondas, tareas superadas | 58/60 | 56/60 |
| Evaluacion en vivo, tokens por ciclo de verificacion | 2,20 | 2,61 |
| Evaluacion en vivo, aceptacion de borrador paso 2 / paso 3 | 0,53 / 0,27 | 0,77 / 0,71 |
| Evaluacion en vivo, tok/s de decodificacion (media de 3 rondas) | 45,2 | 46,2 |

La cabeza ajustada logra aproximadamente un 20 % mas de tokens por ciclo de verificacion. En oMLX esto no se ha traducido aun en una mejora medible de velocidad de decodificacion; en llama.cpp la misma cabeza decodifica entre un 19 % y un 27 % mas rapido. La diferencia de dos tareas superadas sobre 60 esta dentro de la variabilidad entre rondas del agente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio pesa 35,2 GB en 4 bits; se recomienda al menos 48 GB de memoria unificada, y el autor valida con 64 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M5 Pro con 64 GB en la evaluacion); para el entrenamiento de la cabeza se uso una H200.
- Cabe en GPU de consumo: en el ecosistema Apple, si el equipo dispone de memoria unificada suficiente; no hay datos para GPU NVIDIA de consumo.
- Opciones de despliegue: oMLX 0.8.5 o superior con MTP activado y Trust Remote Code habilitado; llama.cpp mediante el GGUF equivalente.
- Latencia y throughput: 45,2 a 60,5 tok/s de decodificacion en las mediciones del autor; la velocidad entre rondas identicas vario hasta un 45 % (37 a 54 tok/s), por lo que la metrica estable es tokens por ciclo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wolfiesch/Qwen4-35B-A3B-oQ4e-mtp-tuned | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | MLX safetensors y GGUF | Cabeza MTP ajustada para agentes de codigo |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | MLX safetensors | Modelo base sin ajuste de cabeza |
| wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | Cabeza MTP emparejada con el LoRA omp-v3 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste solo modifica la cabeza MTP; no mejora la calidad del texto ni el razonamiento del tronco.
- En oMLX no se ha observado una mejora medible de velocidad de decodificacion con la cabeza ajustada, pese al aumento de tokens por ciclo.
- La evaluacion en vivo muestra dos tareas superadas menos (56/60 frente a 58/60), aunque dentro de la variabilidad del agente.
- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad en entornos no confiables.
- La cabeza ajustada esta pensada para el modelo base sin adaptar; si se usa el LoRA omp-v3 debe emplearse la cabeza MTP emparejada del repositorio correspondiente.
- El entrenamiento se realizo sobre solo 207 secuencias, lo que limita la generalizacion a dominios distintos de la codificacion en terminal.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponible en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-oQ4e-mtp-tuned
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Cabeza MTP emparejada con omp-v3 LoRA: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF
- GGUF de la misma cabeza: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-mtp-tuned-GGUF
- Codigo, pipeline de datos y analisis: https://github.com/wolfiesch/omp-lora
- Servidor oMLX: https://github.com/jundot/omlx
