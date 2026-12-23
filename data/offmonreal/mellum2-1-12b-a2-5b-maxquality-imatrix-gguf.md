# offmonreal/Mellum2.1-12B-A2.5B-MaxQuality-iMatrix-GGUF

## Resumen

Mellum2.1-12B-A2.5B-MaxQuality-iMatrix-GGUF es una coleccion de cuantizaciones GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 12.149.923.072 parametros totales y 2,5B parametros activos por token, disenado para programacion agentica, matematicas y razonamiento. Lo publica el usuario offmonreal en Hugging Face, no JetBrains, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicacion reside en la calibracion con iMatrix y en los perfiles de ejecucion medidos sobre hardware real (RTX 5060 Ti de 16 GB), con velocidades declaradas de ~177 tok/s en contexto corto y ~100 tok/s a 40K tokens para la variante Q4_K_M. El modelo base emplea atencion hibrida (sliding window attention de 1024 tokens en 3 de cada 4 capas y atencion completa cada cuarta capa) y un modo de razonamiento con etiquetas think, lo que lo hace adecuado para tareas de varios pasos.

El repositorio ocupa 14,4 GB e incluye dos ficheros GGUF (Q4_K_M de 7,52 GiB y Q3_K_M de 5,89 GiB), ambos con receta estandar K-quant mas iMatrix sin sobreescrituras manuales por tensor. El contexto nativo es de 131.072 tokens, con un perfil experimental de 262.144 tokens repartido en dos slots paralelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (SWA 1024 en 3 de cada 4 capas, atencion completa cada 4.ª capa); 64 expertos enrutados, 8 activados por token |
| Parametros totales | 12.149.923.072 |
| Parametros activos | 2,5B (aproximadamente, segun el nombre del modelo) |
| Longitud de contexto | 131.072 tokens nativos; 262.144 experimental en configuracion `--parallel 2` |
| Tipos de cuantizacion | GGUF Q4_K_M (~5,3 BPW) y Q3_K_M (~4,2 BPW), ambos calibrados con iMatrix |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde el checkpoint bf16 original con `convert_hf_to_gguf.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 64 expertos enrutados y 8 activos por token, lo que reduce el coste computacional por token a pesar de los 12,1B parametros totales. La atencion es hibrida: tres de cada cuatro capas usan sliding window attention con ventana de 1024 tokens y la cuarta capa emplea atencion completa, lo que permite sostener contextos largos con un coste de KV cache menor. El convertidor oficial `convert_hf_to_gguf.py` gestiona esta arquitectura de forma nativa, sin modificaciones estructurales.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO en la informacion proporcionada. La model card si indica que el modelo es de tipo thinking: emite etiquetas think antes de la respuesta final, y recomienda los parametros de muestreo `temperature=0.6`, `top_p=0.95` y `top_k=20`. La cuantizacion se realizo con un pipeline iMatrix calibrado con el fichero `imatrix-mellum21.dat`, aplicando los presets K-quant estandar sin ajustes por tensor.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento explicito mediante etiquetas think.
- Programacion y tareas agenticas: el modelo esta etiquetado como `code` y `agentic`, orientado a flujos de varios pasos.
- Razonamiento matematico, segun la descripcion del modelo base.
- Soporte de contexto largo de hasta 131.072 tokens nativos, adecuado para repositorios de codigo extensos y sesiones multi-turno prolongadas.
- Capacidad de ejecutar dos agentes en paralelo con `--parallel 2` y 262.144 tokens de contexto agregado.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se declaran capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Agente de programacion autonomo sobre un unico GPU: con Q4_K_M y 131K de contexto cabe en una tarjeta de 16 GB (unos 10,5 GB de VRAM) y sostiene ~100 tok/s a 40K tokens, lo que permite iterar sobre ficheros de codigo grandes sin truncar el contexto.
- Pareja de agentes planificador y ejecutor: con `--parallel 2` y 262.144 tokens de contexto total, dos agentes trabajan simultaneamente a ~100 tok/s cada uno con ~5K tokens de contexto, ambos sobre la misma tarjeta.
- Revisión de codigo en pipelines de CI: el contexto nativo de 131K permite pasar diffs y ficheros completos en una sola consulta, y la licencia Apache 2.0 facilita su integracion en herramientas internas.
- Asistentes de razonamiento paso a paso: el modo thinking con etiquetas think es util para depuracion de problemas matematicos o logicos donde se necesita trazar el razonamiento intermedio antes de la respuesta.
- Despliegue en estaciones de trabajo con 6-8 GB de VRAM: la variante Q3_K_M con `-ot` que aparca los expertos de los bloques 14-27 en RAM del sistema permite ejecutar el modelo en tarjetas modestas manteniendo el contexto de 131K.
- Servidor local compatible con API de chat: `llama-server` con `--jinja` y parser de razonamiento estilo qwen3 expone el modelo como endpoint HTTP, util para prototipado de aplicaciones conversacionales en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio publica dos recetas con BPW y velocidades medidas, lo que sirve como referencia para decidir entre Q4_K_M (mayor calidad) y Q3_K_M (mayor velocidad en contexto largo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones de velocidad de generacion:

| Variante | Velocidad | Contexto maximo comodo | Offload a CPU | VRAM aproximada |
|---|---|---|---|---|
| Q4_K_M (AllGPU) | ~177 tok/s en contexto corto; ~100 tok/s a 40K tokens | 131.072 nativo; 262.144 experimental | Ninguno | ~10,5 GB |
| Q3_K_M (AllGPU) | ~130 tok/s a 40K tokens | 131.072 | Ninguno | ~9,3 GB |
| Q3_K_M (6-8 GB VRAM) | No medida | 131.072 | Expertos de bloques 14-27 en CPU (`-ot`) | No disponible |

Las mediciones se realizaron sobre Linux, NVIDIA GeForce RTX 5060 Ti de 16 GB, AMD Ryzen 9 5950X (16 nucleos / 32 hilos) y 64 GB de RAM, con `giveen/llama-cpp-turboquant` commit `8a891f4b`.

## Requisitos de hardware

- VRAM estimada: ~10,5 GB para Q4_K_M con cache KV de contexto completo; ~9,3 GB para Q3_K_M; el modelo Q4_K_M pesa 7,52 GiB en disco y Q3_K_M 5,89 GiB.
- GPU recomendadas: RTX 5060 Ti de 16 GB (hardware de referencia medido); cualquier GPU con 16 GB o mas ejecuta Q4_K_M con contexto nativo completo; GPUs con algo menos de 9 GB de VRAM libre ejecutan Q3_K_M.
- Cabe en GPU consumer: si, en tarjetas de 16 GB (Q4_K_M) y de 9 GB o mas (Q3_K_M). Para tarjetas de 6-8 GB se requiere aparcar los expertos de los bloques 14-27 en RAM del sistema con `-ot`.
- Opciones de despliegue: `llama-server` de llama.cpp con `--jinja`, `--flash-attn on`, tipos de cache KV `turbo3` (turboquant) y `--cache-reuse 512`; el perfil de 6-8 GB usa `--batch-size 8192 --ubatch-size 1024`.
- Latencia y throughput: ~177 tok/s en contexto corto y ~100 tok/s a 40K tokens con Q4_K_M; ~130 tok/s a 40K tokens con Q3_K_M. La model card advierte de que el modelo es mas rapido sin decodificacion especulativa y que, si los expertos MoE caen a CPU, las idas y vueltas por PCIe dominan el rendimiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking es la unica alternativa documentada: misma arquitectura MoE de 12B totales y 2,5B activos, mismo contexto de 131K y misma licencia Apache 2.0, pero en formato bf16 y sin cuantizar. Las dos variantes GGUF de este repositorio reducen el peso de 12,1B parametros bf16 (unos 24 GB) a 7,52 GiB y 5,89 GiB respectivamente, a cambio de una perdida de precision no cuantificada en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`en`); no hay datos sobre rendimiento en castellano u otros idiomas.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros), por lo que la calidad real de las cuantizaciones Q4_K_M y Q3_K_M frente al checkpoint bf16 no esta medida en la informacion disponible.
- Riesgo de alucinacion no evaluado en la model card; el modo thinking puede aumentar la longitud de las respuestas y el consumo de tokens.
- La cuantizacion Q3_K_M a ~4,2 BPW implica una perdida de precision mayor que Q4_K_M; la model card no documenta evaluaciones de degradacion.
- El rendimiento depende criticamente de mantener todo el modelo en VRAM: si los expertos MoE se reparten a CPU, el trafico PCIe degrada gravemente la velocidad.
- La variante de 6-8 GB VRAM con `-ot` no tiene mediciones de velocidad publicadas (la model card deja el campo de benchmark sin rellenar).
- El contexto de 262.144 tokens es experimental y requiere `--parallel 2`, dividiendo la ventana en dos slots de 131K.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de JetBrains y esta publicacion es una cuantizacion de terceros (offmonreal); conviene verificar la model card original para condiciones adicionales.
- Las mediciones de velocidad provienen de una unica configuracion de hardware y de un fork concreto de llama.cpp (`giveen/llama-cpp-turboquant`), por lo que no son extrapolables sin validacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/offmonreal/Mellum2.1-12B-A2.5B-MaxQuality-iMatrix-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Fork de llama.cpp usado en las mediciones: https://github.com/giveen/llama-cpp-turboquant
- Apoyo al autor: https://ko-fi.com/I0U227MY23
