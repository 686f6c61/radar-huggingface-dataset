# Xylolabs/RWKV7-3B-160k-harness-GGUF

## Resumen

Xylolabs/RWKV7-3B-160k-harness-GGUF es un conjunto de cuantizaciones en formato GGUF, generadas por Xylolabs para llama.cpp, del modelo base rwkv-org/RWKV7-3B-160k-harness. Se trata de un modelo de 2,948 millones de parametros con arquitectura RWKV-7, una red neuronal recurrente lineal sin cache KV que mantiene una huella de memoria constante en inferencia y un razonamiento de un solo token por paso. Su ventana de contexto nominal es de 160.000 tokens, aunque los archivos publicados se han validado hasta 64.000 tokens.

El valor anadido de este repositorio no es el modelo en si, sino la receta de cuantizacion. El autor documenta que la receta estandar Q4_K_M degrada severamente este modelo (KL de 0,61 frente a BF16 y acuerdo top-1 del 73,65%), por lo que los archivos publicados mantienen la matriz de embeddings del tokenizador y las primeras matrices de salida del time-mix en Q8_0 y BF16. Los archivos Q8_0, Q6_K y Q5_K_M alcanzan un acuerdo top-1 frente a BF16 del 98,88%, 98,32% y 97,27% respectivamente, medido con llama.cpp sobre una NVIDIA H200.

El modelo destaca en flujos de agentes: soporta razonamiento controlable en cuatro niveles (reasoning_effort: off, low, medium y high), function calling multiturno y harnesses compatibles con OpenAI. En tareas de agente de codigo alcanza un 84,77% de acierto avg@32 combinando los harnesses pi y dsh. Su licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7, red neuronal recurrente lineal (clase RWKV7ForCausalLM) |
| Parametros totales | 2.948.229.120 (aproximadamente 2,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 160.000 tokens nominales; evaluado hasta 64.000 tokens sin degradacion de KL |
| Tipos de cuantizacion | Q8_0 (3,28 GB), Q6_K (2,78 GB), Q5_K_M (2,45 GB); metodos imatrix y BFP muscular propios de Xylolabs |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia RWKV-7, una arquitectura recurrente lineal de tipo RNN con actualizacion constante de estado. Consta de 32 capas, hidden_size de 2560, 40 cabezas de atencion y vocabulario de 65.536 tokens. A diferencia de los transformers con atencion completa, RWKV-7 no requiere cache KV, por lo que la memoria no crece linealmente con la longitud de la secuencia; esto explica que, segun el autor, la divergencia KL de las cuantizaciones no aumente entre 1.000 y 64.000 tokens.

El entrenamiento del modelo base lo realizo rwkv-org y construye sobre la serie rwkv7-g1m-2.9b. La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO; esos datos no estan disponibles en la informacion facilitada. Si se documenta que el modelo ha sido ajustado para function calling multiturno y para harnesses de agentes (dsh, pi y compatibles con OpenAI), con mejoras sustanciales sobre la version 1.0 que reducen los errores de llamadas a herramientas en mas del 65%. El modelo incluye un chat_template.jinja que gestiona las etiquetas think, la fusion automatica de mensajes consecutivos de usuario y los marcadores de tool_call y tool_response.

## Capacidades

- Generacion de texto conversacional multiturno con preservacion del razonamiento entre turnos.
- Razonamiento controlable en cuatro niveles (off, low, medium y high) mediante reasoning_effort, con medium como valor por defecto. El modelo piensa antes de responder usando etiquetas think.
- Function calling y tool calling multiturno con los marcadores tool_call y tool_response.
- Integracion con harnesses de agentes de codigo como dsh y pi, y compatibilidad con la API de OpenAI.
- Respuesta bilingue en ingles y chino.
- Razonamiento matematico y resolucion de problemas de tipo STEM (GSM8K, MATH-500).
- Generacion de codigo y tareas de edicion y correccion sobre bases de codigo (HumanEval, tareas de lectura de bugs y escritura de tests).
- Generacion de codigo con decodificacion especulativa y atencion lineal no aplicable; si esta disponible el modo de razonamiento efectivo con 4 niveles.
- Capacidad de inferencia de contexto largo con memoria constante.

## Casos de uso

- Agentes de codigo automatizados en pipeline CI/CD: el modelo puede leer un bug, escribir un test y editar el arreglo. Los harnesses pi y dsh alcanzan un 84,77% de acierto avg@32, con un 100% de exito en tareas de lectura de bug (t1_read_bug) y de no-invocacion de herramienta cuando no se requiere (t4_no_tool).
- Asistente de revision de codigo en produccion: gracias al function calling multiturno, se puede conectar a APIs de repositorio y ejecutar consultas secuenciales sobre archivos editados, manteniendo el contexto de turnos previos.
- Atencion al cliente automatizada bilingue (ingles/chino): su ventana de hasta 160.000 tokens y memoria constante en longitud permite mantener historiales largos de conversacion sin hinchar el consumo de VRAM.
- Despliegue en hardware de gama media: con cuantizacion Q5_K_M de 2,45 GB, cabe en tarjetas de consumo como la RTX 3060 12 GB, la RTX 4060 8 GB o una RTX 4090, permitiendo un asistente local de razonamiento y uso de herramientas.
- Generacion de respuestas con razonamiento explicito en entornos educativos: el nivel reasoning_effort=high permite obtener cadenas de razonamiento detalladas para problemas de matematica (GSM8K 78,06%, MATH-500 63,20%).
- Analisis de documentos largos en ingles y chino: hasta 64.000 tokens evaluados sin aumento de KL, ideal para resumenes y extraccion de informacion de informes extensos.
- Integracion como backend compatible con OpenAI en entornos self-hosted: llama-server expone /v1/chat/completions con chat_template_kwargs, por lo que puede sustituir a APIs comerciales en prototipos de agentes.

## Benchmarks y rendimiento

Resultados del modelo base (evaluados con temperature=0,8 y top_p=0,95; estaticos con avg@3, agenticos con avg@32):

| Benchmark | low | medium |
|---|---:|---:|
| GSM8K | 76,27% ± 0,72% | 78,06% ± 1,07% |
| MATH-500 | 62,20% ± 1,31% | 63,20% ± 1,11% |
| HumanEval (pass@1) | 55,89% ± 2,54% | 64,02% ± 0,61% |
| BFCL-13 (estatico) | 70,92% ± 0,50% | 69,72% ± 0,80% |
| BFCL Agentic (memoria) | 20,43% | no disponible |
| BFCL Multi-Turn | 6,75% | no disponible |
| pi + dsh overall (avg@32) | 84,77% (217/256) | 84,38% (216/256) |
| └ pi (4 tareas) | 91,41% | 91,41% |
| └ dsh (4 tareas) | 78,12% | 77,34% |

Calidad de las cuantizaciones GGUF frente a BF16 (medida con llama.cpp en NVIDIA H200; "Own answers" = 148 respuestas del modelo BF16 a los cuatro niveles de razonamiento, algunas con herramientas):

| Cuantizacion | Tamano | Own answers KL | top-1 | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,28 GB | 0,00074 | 98,88% | 0,00122 | 97,75% | 0,00122 | 98,00% |
| Q6_K | 2,78 GB | 0,00172 | 98,32% | 0,00236 | 97,13% | 0,00215 | 97,40% |
| Q5_K_M | 2,45 GB | 0,00479 | 97,27% | 0,00610 | 95,67% | 0,00538 | 96,28% |
| Q4_K_M (receta estandar, no incluida) | 1,88 GB | 0,60974 | 73,65% | 1,36951 | 51,30% | 1,91533 | 42,34% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB en Q8_0 (3,28 GB de pesos mas overhead de runtime), 3-3,5 GB en Q6_K y 2,7-3 GB en Q5_K_M.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones), A100, H100 o GPUs de 24 GB como la RTX 4090 para contexto muy largo.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas; en la practica, RTX 3060 12 GB, RTX 4060 8 GB y RTX 4090 permiten ejecutar cualquiera de los archivos, aunque el contexto maximo de 64.000 tokens se recomienda en GPUs con mas VRAM.
- Opciones de despliegue: llama.cpp (llama-server, release b13681 o posterior), llama-cpp-python, y servidores compatibles con la API OpenAI. No se documentan recetas para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card solo indica una tendencia de inferencia rapida y memoria constante en el contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-3B-160k-harness GGUF (este) | 2,9B | 160.000 (evaluado a 64.000) | Apache 2.0 | 84,77% avg@32 en pi+dsh; 98,88% top-1 Q8_0 vs BF16 | Hugging Face, GGUF para llama.cpp |
| rwkv-org/RWKV7-3B-160k-harness (BF16) | 2,9B | 160.000 | Apache 2.0 | linea base de referencia para la cuantizacion | Hugging Face |
| rwkv7-g1m-2.9b | 2,9B | no disponible | Apache 2.0 | modelo del que deriva el ajuste agentico | Hugging Face (familia RWKV) |
| Modelos transfformer densos de 3B (familia Llama 3.2 3B o Qwen2.5 3B) | 3B | 8.000-32.000 tipico | Apache 2.0 o licencias comunitarias | menor ventana de contexto | Hugging Face, formatos GGUF y safetensors |

No se han publicado comparativas directas con otros modelos de la misma categoria en la informacion proporcionada; los valores de la ultima fila son referencias generales de categoria y no resultados medidos.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evidencia de calidad en castellano ni en otros idiomas.
- BFCL Multi-Turn obtiene un 6,75% y BFCL Agentic (memoria) un 20,43%, muy por debajo del rendimiento en las tareas de harness de codigo; la robustez en escenarios de function calling multiturno genericos es limitada.
- Riesgo de alucinacion presente, como en cualquier modelo de ~3B; el modo de razonamiento no elimina este riesgo.
- La cuantizacion Q4_K_M de receta estandar degrada severamente la precision (top-1 de 73,65% frente a 98,88% en Q8_0). No se recomienda usar recetas de cuantizacion genericas sin verificar el acuerdo top-1.
- Aunque la ventana nominal es de 160.000 tokens, las mediciones documentadas solo cubren hasta 64.000 tokens.
- Licencia Apache 2.0 sin restricciones de uso comercial, pero el modelo es una conversion de terceros (Xylolabs) del modelo de rwkv-org; conviene revisar el LICENSE original del modelo base.
- Requiere llama.cpp b13681 o posterior para el soporte de la arquitectura RWKV-7 y de los tokens think y ChatML; versiones anteriores pueden fallar o degradar la calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-GGUF
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b13681: https://github.com/ggml-org/llama.cpp/releases/tag/b13681
- Documentacion de benchmarks: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-GGUF/blob/main/LICENSE
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
