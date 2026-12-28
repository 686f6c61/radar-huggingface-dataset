# prithivMLmods/Inkling-2-Mini-Thinkingless-GGUF

## Resumen

Inkling-2-Mini-Thinkingless-GGUF es la version cuantizada en formato GGUF de Inkling-2-Mini-Thinkingless, un checkpoint derivado de thinkingmachines/Inkling-2-Mini (un MoE de 26.4B parametros y 24 capas). El modelo original es una variante "drop-in" obtenida mediante weight-space programming: no se entrena, sino que aplica una edicion de rango 1 en forma cerrada sobre cinco capas BF16 `attn.wo_ud` (0, 11, 12, 16 y 17) dentro del bucle recurrente de 3 pasadas (L6-L17), sin tocar los expertos MoE nativos NVFP4/MXFP8.

El objetivo de esta variante es reducir la re-verificacion circular del modo de razonamiento ("thinking") sin perder profundidad de exploracion. Segun la model card, en el nivel `high` reduce los tokens de pensamiento un 35% en GPQA-Diamond y un 12% en LiveCodeBench v6, y en `xhigh` eleva LiveCodeBench v6 hasta 80.57%. El repositorio de prithivMLmods distribuye los pesos en distintas cuantizaciones (de Q4_K_S a Q8_K_XL, ademas de NVFP4), archivos de proyeccion multimodal y un drafter dspark para decodificacion especulativa.

Es relevante porque permite ejecutar un MoE grande con capacidades multimodales y de tool-use en entornos llama.cpp con un coste de computo de razonamiento reducido, manteniendo licencia Apache 2.0 y compatibilidad con vLLM, SGLang y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con bucle recurrente de 3 pasadas (L6-L17), 24 capas; capas `attn.wo_ud` editadas mediante weight-space programming (rank-1) |
| Parametros totales | 26.4B (modelo base no cuantizado); checkpoint fusionado ~20 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con tope de 64k en la model card) |
| Tipos de cuantizacion | NVFP4, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q8_0, Q8_K_XL; proyeccion multimodal mmproj-bf16 y mmproj-q8_0; LoRA F32 de 9.4 MB y control ortogonal |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), LoRA safetensors (F32), BF16 dspark |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de 26.4B parametros con 24 capas organizadas en un bucle recurrente de 3 pasadas sobre las capas 6 a 17 (L6-L17). Los expertos MoE nativos permanecen en precision NVFP4/MXFP8 y no se modifican. Sobre cinco capas `attn.wo_ud` en BF16 se aplica una edicion de rango 1 en espacio de pesos, ajustada para activarse en los estados de razonamiento de las pasadas 1 y 2 mientras suprime la pasada 0. Esta edicion se complementa con un adaptador LoRA F32 independiente de 9.4 MB y un control ortogonal con la misma norma (`thinkingless_control.safetensors`) que la model card reporta sin reduccion de tokens.

La variante Thinkingless no implica entrenamiento adicional: es un ajuste en forma cerrada sobre pesos existentes. El repositorio GGUF incluye tambien un archivo de proyeccion multimodal (`mmproj-bf16` de 642 MB y `mmproj-q8_0` de 346 MB) para las entradas de imagen, y un drafter `dspark` en BF16 (749 MB) pensado para decodificacion especulativa. Las evaluaciones reportadas usan `seed=42`, `temperature=1.0`, `top_p=1.0` y `top_k=-1` con tope de 64k en los seis niveles nativos de `reasoning_effort`.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento configurable mediante niveles `reasoning_effort` (seis niveles nativos, incluidos `high` y `xhigh`).
- Razonamiento y matematicas: evaluado en GPQA-Diamond y LiveCodeBench v6.
- Generacion y evaluacion de codigo: soporte para tareas tipo LiveCodeBench con respuestas verificables.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`) mediante `mmproj` y soporte de imagen en llama.cpp.
- Tool calling / function calling y uso de herramientas (tag `tool-use`).
- Conversacion multi-turno.
- Decodificacion especulativa soportada mediante el drafter `dspark`.
- Modo "thinkingless": reduccion del gasto de tokens en el razonamiento sin eliminar la exploracion.

## Casos de uso

- Razonamiento cientifico asistido: con GPQA-Diamond como referencia, el modelo resulta adecuado para preguntas complejas de fisica, quimica y biologia donde el gasto de tokens importa; la variante Thinkingless reduce el pensamiento un 35% en `high` sin perder precision (88.89% strict reportado).
- Generacion de codigo para evaluacion automatica: LiveCodeBench v6 (76.57% en `high`, 80.57% en `xhigh`) lo hace apto para pipelines de generacion de soluciones a problemas de programacion que despues se verifican con tests.
- Agentes con tool-use en local: el soporte de function calling y la compatibilidad con llama.cpp permiten desplegar agentes de automatizacion de tareas dentro de infraestructura propia.
- Asistente multimodal basico: el archivo `mmproj` permite procesar imagenes (capturas, diagramas) acompanadas de texto en aplicaciones de soporte o analisis.
- Despliegue en NVIDIA Blackwell con NVFP4: el GGUF en NVFP4 (22.9 GB) aprovecha aceleracion FP4 en hardware Blackwell para servir el modelo con baja latencia.
- Servidor de inferencia en produccion: puede cargarse en vLLM, SGLang o Transformers y servir una API compatible con OpenAI para chat.
- Reduccion de costes de razonamiento en pipelines automatizados: la variante Thinkingless recorta entre un 12% y un 35% los tokens de pensamiento, lo que reduce coste por consulta en tareas de clasificacion o verificacion.

## Benchmarks y rendimiento

Resultados reportados en la model card para la variante Thinkingless (evaluados con `seed=42`, `temperature=1.0`, `top_p=1.0`, `top_k=-1`, tope 64k):

| Nivel | Benchmark | Precision Thinkingless | Precision base | Tokens Thinkingless | Tokens base | Reduccion de tokens |
|---|---|---|---|---|---|---|
| high (0.9) | GPQA-Diamond | 88.89% strict | no disponible | 9.5k | 14.7k | -35% |
| high (0.9) | LiveCodeBench v6 | 76.57% | no disponible | 18.4k | 20.8k | -12% |
| high (0.9) | Truncaciones (n=373 combinado) | 20 | 32 | no disponible | no disponible | no disponible |
| xhigh (0.99) | LiveCodeBench v6 | 80.57% | 76.57% (base) | no disponible | no disponible | +4.00 pp precision |
| xhigh (0.99) | GPQA-Diamond | 87.88% | no disponible | no disponible | no disponible | no disponible |

Precision combinada strict reportada en `n=373`: 84.45% con una reduccion del 22% en tokens generados totales.

No se han publicado resultados de benchmarks comparativos con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos GGUF (aprox.): Q4_K_S 16.1 GB, Q4_K_M 17.5 GB, Q5_K_S 18.6 GB, Q5_K_M 19.9 GB, Q8_0 27.8 GB, Q8_K_XL 29.1 GB, NVFP4 22.9 GB.
- VRAM estimada: aproximadamente el tamano del archivo mas overhead de contexto KV (no cuantificado en la ficha; depende del largo de contexto). Para Q4_K_M se recomienda al menos 24 GB de VRAM; para Q8_K_XL, 32 GB o mas.
- GPU recomendadas: NVIDIA H100, A100 80GB, RTX 4090 (24 GB) para cuantizaciones Q4/Q5; NVIDIA Blackwell (B200, B300, RTX Pro 6000, RTX 50-series) para NVFP4.
- GPU de consumo: si, con 24 GB (RTX 4090, RTX 3090) usando Q4_K_M o Q4_K_S; con 16 GB usar Q4_K_S solo con contexto corto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama a traves de GGUF, vLLM, SGLang, Transformers. Para aceleracion con `dspark`, llama.cpp con decodificacion especulativa.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Repositorio: 152.9 GB totales (suma de todas las variantes GGUF y archivos auxiliares); descarga selectiva de un solo archivo recomendada.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la informacion disponible; la model card unicamente contrasta la variante Thinkingless con su modelo base thinkingmachines/Inkling-2-Mini.

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Thinkingless (este) | 26.4B MoE (base) | no disponible | GPQA-Diamond 87.88-88.89%, LiveCodeBench v6 76.57-80.57% | Apache 2.0 | Hugging Face, GGUF |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B MoE | no disponible | LiveCodeBench v6 76.57% en xhigh | no disponible en esta ficha | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: entrenado y evaluado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: la ficha no publica la longitud de contexto nativa; las evaluaciones usan un tope de 64k, por lo que ventanas mayores no estan verificadas.
- Alucinacion: como cualquier LLM generativo, el modelo puede producir contenido incorrecto, especialmente en tareas fuera de los dominios evaluados (GPQA, LiveCodeBench).
- Variante Thinkingless: la edicion de pesos suprime el pensamiento "circular" pero puede reducir la auto-verificacion en tareas que la requieran; la model card incluye un control ortogonal para evidenciar el efecto, no para remediar limites.
- NVFP4: solo es eficiente en hardware Blackwell y con motores que soporten esa cuantizacion; en otras GPU su uso no esta recomendado.
- Multimodal: el repositorio incluye archivos `mmproj` pero la model card no detalla cobertura de tareas de imagen, resolucion ni idiomas de OCR; capacidad multimodal limitada y poco documentada.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige conservar el aviso de licencia; verificar tambien la licencia del modelo base (no disponible en la ficha).
- Repositorio grande: 152.9 GB totales; descargar solo el archivo GGUF deseado para evitar consumo de disco.
- Datos de benchmarks producidos por el autor del modelo: no han sido verificados de forma independiente.

## Enlaces

- Hugging Face del GGUF: https://huggingface.co/prithivMLmods/Inkling-2-Mini-Thinkingless-GGUF
- Modelo base (Thinkingless): https://huggingface.co/Ash-Eriga/Inkling-2-Mini-Thinkingless
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio relacionado de Inkling-2-Mini GGUF: https://huggingface.co/prithivMLmods/Inkling-2-Mini-GGUF
- Archivo dspark (drafter): https://huggingface.co/prithivMLmods/Inkling-2-Mini-GGUF/blob/main/Inkling-2-Mini-BF16-dspark.gguf
