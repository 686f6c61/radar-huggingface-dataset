# wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-General-10in1-NVFP4-Basalt es un empaquetado en un unico archivo `.basalt` del modelo Uni-Merge-Qwen4-35B-A3B-General-10in1, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos derivado de Qwen4-35B-A3B. El pack lo publica el usuario wzy2786 y se construye de forma bit-exacta a partir de la version NVFP4 calibrada con NVIDIA ModelOpt del modelo Uni-Merge, que a su vez fusiona diez variantes especializadas del modelo base. La arquitectura es de tipo Mixture-of-Experts con trunk denso, conexiones hiper (hyper-connections), cabezal de prediccion multi-token (MTP) para decodificacion especulativa y proyector de vision nativo, lo que lo convierte en un modelo multimodal image-text-to-text.

El pack ocupa 42,26 GiB repartidos en 17 secciones: 16,88 GiB de expertos enrutados en NVFP4, 23,85 GiB de trunk denso y tabla PLE en FP8, 0,28 GiB de drafter MTP, 0,86 GiB de vision y 0,35 GiB de conexiones hiper. Su relevancia practica es que permite ejecutar un MoE de 35B con contexto declarado de hasta 262.144 tokens en una unica GPU de 16 GB (RTX 5060 Ti, 4060 Ti, 4080 o 5090) con 32-64 GB de RAM del sistema, mediante el motor Basalt. La licencia es Apache 2.0, heredada de Qwen/Qwen4-35B-A3B y de inclusionAI/Uni-Merge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con trunk denso, hyper-connections (hc8) y cabezal MTP; multimodal vision-language |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens (valor usado en el ejemplo de `basalt serve --max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (group_size=16) para expertos enrutados; Q6_K/Q8_0 para proyecciones densas; FP8 para tabla PLE y secciones hyper-connection; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (single-file pack de 42,26 GiB, 17 secciones); existe version NVFP4 estandar para vLLM/SGLang y pack Strata |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B totales y 3B activos, lo que permite un coste de inferencia por token equivalente al de un modelo denso de ~3B. Sobre ese esqueleto, el pack incorpora tres elementos diferenciales: un cabezal de Multi-Token Prediction (MTP) de 0,28 GiB que actua como drafter de decodificacion especulativa, un proyector de vision nativo de 0,86 GiB que habilita la modalidad image-text-to-text, y conexiones hiper (hyper-connections) en FP8 de 0,35 GiB. El trunk denso se almacena en Q6_K/Q8_0 y la tabla PLE (N-gram) en FP8.

La cuantizacion de los expertos enrutados es NVFP4 bit-exacta generada con NVIDIA ModelOpt (GGML_TYPE_NVFP4, group_size=16), calibrada sobre el modelo Uni-Merge. El modelo Uni-Merge procede de una fusion de diez variantes especializadas del Qwen4-35B-A3B base, lo que explica las mejoras reportadas en benchmarks de conocimiento chino, matemáticas, codigo e instrucciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general en un modelo MoE de 35B con 3B activos.
- Capacidad multimodal image-text-to-text mediante el proyector de vision incluido en el pack (seccion `vision/*`).
- Generacion de codigo con soporte de tool calling y function calling, segun los resultados reportados en BFCL-v3 (86,3) y BFCL-v3 Multi-Turn (37,8).
- Razonamiento matematico, con MATH-500 en 83,0.
- Seguimiento de instrucciones (IFEval 81,7).
- Conocimiento y evaluacion en chino (C-Eval 76,1; SecEval 78,0; CTI-MCQ 74,4).
- Decodificacion especulativa integrada via drafter MTP, que acelera la generacion autoregresiva.
- Contexto largo declarado de hasta 262.144 tokens con KV cache en int8.
- Capacidad de desactivar la torre de vision (`--vision off`) para maximizar el ahorro de VRAM en uso solo texto.
- Idiomas: no disponible (la model card no lista el conjunto de idiomas soportados).

## Casos de uso

- Asistencia de codigo en local: el modelo combina HumanEval+ 90,9 con soporte de tool calling (BFCL-v3 86,3), por lo que puede integrarse en asistentes de IDE o pipelines que invocan herramientas y ejecutan funciones generadas.
- Atencion al cliente multilingue y multi-turno: el contexto de hasta 262.144 tokens permite mantener historiales largos de conversacion; el BFCL-v3 Multi-Turn de 37,8 indica que puede encadenar llamadas a herramientas en varios turnos.
- Analisis de documentos e imagenes en local: la modalidad image-text-to-text con proyector de vision permite extraer informacion de capturas, diagramas o documentos escaneados sin salir del equipo.
- Razonamiento matematico y resolucion de problemas: MATH-500 en 83,0 lo hace util para tutoria o verificacion de calculos en entornos educativos o de ingenieria.
- Procesamiento de conocimiento en chino: C-Eval 76,1 y SecEval 78,0 lo orientan a tareas de dominio financiero y tecnico en chino.
- Despliegue en estaciones de trabajo con GPU consumer: al ejecutarse en una GPU de 16 GB (RTX 5060 Ti, 4060 Ti, 4080, 5090) con 32-64 GB de RAM, es adecuado para prototipado y uso personal o de pequeno equipo sin infraestructura de datacenter.
- Generacion aumentada por recuperacion (RAG) con contexto largo: la ventana de 262.144 tokens permite inyectar muchos fragmentos recuperados en una sola llamada, reduciendo la necesidad de reordenar o truncar documentos.
- Agentes multi-paso: el drafter MTP y el soporte de tool calling permiten construir agentes que planifican y ejecutan acciones con latencia reducida respecto a un modelo denso equivalente.

## Benchmarks y rendimiento

Los datos disponibles comparan el modelo Uni-Merge 10-in-1 con el Qwen4-35B-A3B base. No se proporcionan resultados del pack NVFP4 frente al modelo en precision completa, aunque la model card afirma que la conversion es bit-exacta respecto a la version NVFP4 calibrada y lossless respecto al pack de origen.

| Benchmark | Base Qwen4-35B-A3B | Uni-Merge 10-in-1 | Ganancia |
|---|---:|---:|---:|
| SecEval | 60,6 | 78,0 | +17,4 |
| C-Eval | 59,8 | 76,1 | +16,3 |
| CTI-MCQ | 63,0 | 74,4 | +11,4 |
| IFEval | 76,3 | 81,7 | +5,4 |
| MATH-500 | 79,6 | 83,0 | +3,4 |
| HumanEval+ | 87,8 | 90,9 | +3,1 |
| LiveCodeBench | 48,0 | 50,9 | +2,9 |
| BFCL-v3 Multi-Turn | 35,1 | 37,8 | +2,6 |
| BFCL-v3 | 84,3 | 86,3 | +2,0 |

## Requisitos de hardware

- VRAM estimada: el pack esta disenado para ejecutarse en una unica GPU de 16 GB (RTX 5060 Ti, 4060 Ti, 4080 o 5090) junto con 32-64 GB de RAM del sistema; el desglose de 42,26 GiB indica que parte de los pesos se descargan a RAM o se gestionan fuera de la VRAM.
- GPU recomendadas: RTX 5060 Ti, RTX 4060 Ti, RTX 4080 y RTX 5090 segun la model card. No se especifican GPUs de datacenter (A100, H100) para el formato `.basalt`.
- Cabe en GPU consumer: si, en las GPUs de 16 GB citadas.
- Opciones de despliegue: motor Basalt (`basalt serve`) para el pack `.basalt`; version NVFP4 estandar para vLLM y SGLang; existe tambien un pack Strata como alternativa.
- Ahorro de VRAM: la opcion `--vision off` libera la torre de vision (0,86 GiB) para uso solo texto; el KV cache se puede fijar en int8.
- Latencia y throughput: no disponible. La model card no publica cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-General-10in1-NVFP4-Basalt | 35B / 3B | 262.144 tokens | `.basalt`, NVFP4 + Q6_K/Q8_0 + FP8 | Apache 2.0 | Hugging Face (wzy2786) |
| Qwen4-35B-A3B-General-10in1-NVFP4 (estandar) | 35B / 3B | no disponible | NVFP4 ModelOpt para vLLM/SGLang | Apache 2.0 | Hugging Face (wzy2786) |
| Qwen4-35B-A3B-General-10in1-NVFP4-Strata | 35B / 3B | no disponible | Pack Strata | Apache 2.0 | Hugging Face (wzy2786) |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 (base) | 35B / 3B | no disponible | Pesos sin cuantizar | Apache 2.0 | Hugging Face (inclusionAI) |
| Qwen4-35B-A3B (base original) | 35B / 3B | no disponible | Pesos sin cuantizar | Apache 2.0 | Hugging Face (Qwen) |

Las tres variantes de wzy2786 comparten el mismo modelo subyacente y solo cambian el formato de empaquetado y el motor de inferencia compatible. No se dispone de datos de benchmarks de modelos de otros fabricantes para una comparativa cruzada.

## Limitaciones y advertencias

- El pack esta atado al motor Basalt: no es directamente cargable en vLLM, SGLang, llama.cpp u Ollama; para esos motores debe usarse la version NVFP4 estandar o el pack Strata.
- No se listan los idiomas soportados en la model card; el sesgo linguistico y la cobertura multilingue no estan documentados.
- Riesgo de alucinacion no cuantificado: no se publican tasas de alucinacion ni evaluaciones de calibracion.
- Los benchmarks disponibles corresponden al modelo Uni-Merge sin cuantizar; no hay evaluacion publicada del pack NVFP4 frente a la version en precision completa, aunque la model card afirma perdida nula en la conversion.
- La cuantizacion NVFP4 de los expertos y FP8 de la tabla PLE puede degradar tareas sensibles a precision numerica; no se aportan mediciones especificas.
- El contexto maximo de 262.144 tokens depende de la configuracion del motor (`--max-context`) y del presupuesto de VRAM/RAM; no se garantiza a esa longitud en todas las GPU de 16 GB.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones heredadas de Qwen/Qwen4-35B-A3B y de inclusionAI/Uni-Merge.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026: no hay evidencia de comunidad ni de mantenimiento a largo plazo.
- El modelo base Uni-Merge es una fusion de diez variantes; el efecto de la fusion sobre sesgos y comportamientos de seguridad no esta documentado.

## Enlaces

- Pack Basalt en Hugging Face: https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Basalt
- Version NVFP4 estandar (vLLM/SGLang): https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4
- Pack Strata: https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Strata
- Modelo base Uni-Merge: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
