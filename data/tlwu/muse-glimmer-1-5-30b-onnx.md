# tlwu/Muse-Glimmer-1.5-30B-ONNX

## Resumen

Muse-Glimmer-1.5-30B-ONNX es un paquete de cuantizacion en formato ONNX Runtime GenAI del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario tlwu. El repositorio empaqueta los pesos del modelo objetivo en INT4 (GPTQ, bloque 32) junto con un borrador de decodificacion especulativa (DFlash 2, tambien INT4) para ejecucion en GPU NVIDIA mediante el execution provider CUDA de ONNX Runtime GenAI. El objetivo del paquete es servir un modelo de 30.000 millones de parametros con contexto de 256K tokens dentro de un limite de 30 GiB de VRAM.

La relevancia de este repositorio es practica: no es un modelo nuevo, sino un artefacto de despliegue optimizado. Combina cuantizacion INT4 de todas las proyecciones del decoder y del LM head, cache KV en INT8 con escalas calibradas por canal, grafos CUDA y verificacion de 16 filas en un solo paso, lo que permite velocidades de decodificacion de entre 417 y 655 tokens por segundo en una H200. El modelo es solo de texto: el encoder de percepcion del modelo base no se exporta.

El repositorio incluye dos variantes de paquete, `int4_dflash2` e `int4_ubtree`, que comparten los mismos pesos objetivo y difieren en el mecanismo de borrador especulativo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion GQA (13 capas globales mencionadas en la model card); detalles completos de la arquitectura base no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | INT4 GPTQ (simetrica, bloque 32) en decoder y LM head; cache KV INT8 con escalas por canal; borrador INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (paquetes onnxruntime-genai), prepacked en layout CUDA SM80 fpA_intB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 30B parametros con atencion GQA y capas globales (la model card menciona 13 capas globales al justificar la cache KV INT8). El paquete ONNX no reentrena el modelo: exporta y cuantiza los pesos del checkpoint original. La cuantizacion es INT4 simetrica con bloque 32 mediante GPTQ, con codigos calibrados parcialmente sobre respuestas generadas por el propio modelo; todas las proyecciones del decoder y el LM head estan en INT4, y la proyeccion gate/up del MLP aplica SwiGLU fusionado en su epilogo (`MatMulNBits` con `activation="swiglu"`).

La innovacion principal es la decodificacion especulativa acoplada al runtime. El borrador DFlash 2 propone 15 tokens por ronda y el modelo objetivo los verifica en un unico paso de 16 filas, manteniendo la distribucion de salida del objetivo. La variante `int4_ubtree` sustituye el borrador por un arbol de tokens de 15 nodos construido con un selector de bigramas UBTree sobre el backbone de DFlash 2, verificado en las mismas 16 filas. Los pesos se entregan prepacked en el layout CUDA SM80 fpA_intB y la ejecucion usa grafos CUDA. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en un unico turno y en conversaciones multi-turno, con ventana de 256K tokens.
- Razonamiento extenso con modo de esfuerzo alto (reasoning effort high), con hasta 8192 tokens nuevos en las evaluaciones reportadas.
- Generacion de codigo, evaluada con LiveCodeBench v6 (90,9% en `int4_dflash2`).
- Conocimiento general y razonamiento academico, evaluado con MMLU-Pro (85,0% en 200 preguntas).
- Decodificacion especulativa integrada en el runtime, con ganancias de 2,6x a 4x en velocidad de decodificacion frente al mismo objetivo sin borrador.
- Capacidad multimodal: no incluida. El encoder de percepcion del modelo base no se exporta; el paquete es solo de texto.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de chat de larga duracion: con 256K tokens de contexto y un pico de 25,3 GiB de VRAM, el paquete permite mantener conversaciones o documentos extensos en una sola GPU dentro de un limite de 30 GiB, algo inviable con el modelo en BF16.
- Asistentes de programacion en produccion: el 90,9% en LiveCodeBench v6 y la decodificacion a 417-655 tok/s en trazas de razonamiento lo hacen adecuado para autocompletado y generacion de codigo con baja latencia percibida.
- Procesamiento de repositorios y documentos largos: el contexto de 256K permite analizar codebases o contratos completos sin troceado agresivo, con cache KV INT8 para contener el consumo de memoria.
- Razonamiento por lotes en servidor: con cuatro peticiones concurrentes el rendimiento agregado se mantiene (3,9-4,1 tokens por ronda en `int4_dflash2`, 4,3-5,0 en `int4_ubtree`), lo que permite servir varias consultas por GPU.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye dos borradores (DFlash 2 y UBTree) sobre los mismos pesos, util para medir el impacto de la estrategia de verificacion en velocidad y calidad.
- Despliegue en entornos con ONNX Runtime GenAI: equipos que ya usan el stack de Microsoft pueden integrar el paquete sin convertir pesos a otro formato, aprovechando el execution provider CUDA.
- Analisis de codigo con ventana completa: la combinacion de contexto de 256K y evaluacion en LiveCodeBench v6 lo hace apto para tareas de revision y correccion de parches sobre ficheros grandes.

## Benchmarks y rendimiento

Resultados medidos en NVIDIA H200 (141 GB), un proceso por GPU, segun la model card:

| Paquete | Tamano | KLD | Top-1 | MMLU-Pro 200 | LiveCodeBench v6 | Decode tok/s | VRAM pico (256K) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `int4_dflash2` | 19,6 GB | 0,0161 | 96,1% | 85,0% (170) | 90,9% (159) | 417-655 (razonamiento) | 25,3 GiB |
| `int4_ubtree` | 19,6 GB | 0,0161 | 96,1% | 85,0% (170) | 90,3% (158) | 1,05x (T=1) / 1,16x (greedy) frente a `int4_dflash2` | 25,3 GiB |

Datos adicionales de la model card:

| Metrica | Valor |
|---|---|
| Objetivo sin borrador (decode) | 162 tok/s |
| Objetivo con DFlash 2 (decode en razonamiento) | 417-655 tok/s (2,6x-4x) |
| SPEED-Bench v1.1 output throughput (geomean) | 255 tok/s con borrador frente a 125 tok/s sin borrador |
| Objetivo en BF16 (MMLU-Pro) | 86,0% |
| Construccion todo INT8 (MMLU-Pro) | 85,5% |
| Checkpoint INT4 de Meta (W4A16, mejor caso) | KLD 0,032; MMLU-Pro 82,5% (165); LiveCodeBench 92,0% (161) |
| Construccion anterior (8 filas, XQA, LM head INT8, sin SwiGLU fusionado) | SPEED-Bench output 228 tok/s frente a 255 tok/s |

La metodologia de KLD usa 21.806 posiciones (8192 tokens de wikitext-2, 8192 de codigo y tres respuestas de razonamiento generadas por el modelo). MMLU-Pro 200 usa 200 preguntas equiespaciadas con decodificacion greedy. LiveCodeBench v6 usa los 175 problemas del 4 de enero al 6 de abril de 2025 con un rollout por problema (temperatura 1.0, top_k 20, top_p 0.95).

## Requisitos de hardware

- VRAM estimada: 25,3 GiB de pico para una peticion de 261.000 tokens mas 128 tokens nuevos, dentro de un limite de 30 GiB; el paquete pesa 19,6 GB en disco.
- GPU recomendadas: NVIDIA H200 (141 GB) es la plataforma de medida. El requisito real es una GPU con al menos 30 GiB disponibles y soporte del execution provider CUDA de ONNX Runtime GenAI.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) con contexto de 256K; con contextos mucho menores el pico de memoria no esta documentado.
- Opciones de despliegue: ONNX Runtime GenAI con el plugin CUDA (unico runtime soportado por estos paquetes). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 417-655 tok/s en decodificacion de razonamiento con un request; unos 260 tok/s en un ensayo libre; 255 tok/s de output en SPEED-Bench v1.1 (geomean) frente a 125 tok/s sin borrador; hasta 1,16x adicional con `int4_ubtree` en modo greedy.
- Nota: `int4_ubtree` requiere un cambio en ONNX Runtime sobre el PR #34714.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-ONNX (`int4_dflash2`) | 30B | 256K | 85,0% (200 preguntas) | Apache 2.0 | ONNX Runtime GenAI, solo texto |
| Muse-Glimmer-1.5-30B-INT4 (Meta) | 30B | no disponible | 82,5% (165) | no disponible en la informacion | Checkpoint INT4 con QAD, W4A16 |
| Muse-Glimmer-1.5-30B en BF16 | 30B | 256K | 86,0% | no disponible en la informacion | Pesos Hugging Face |

La comparativa se limita a variantes del mismo modelo base, que son las unicas referenciadas en la informacion disponible. Frente al checkpoint INT4 de Meta, el paquete ONNX obtiene mejor KLD (0,0161 frente a 0,032) y mejor MMLU-Pro. No se dispone de datos de modelos de otros fabricantes para comparar.

## Limitaciones y advertencias

- El paquete es solo de texto: el encoder de percepcion del modelo base no se exporta, por lo que no hay capacidades de vision.
- La decodificacion especulativa mantiene la distribucion del objetivo, pero la cuantizacion INT4 introduce una divergencia medida de KLD 0,0161 frente al BF16; el Top-1 de acuerdo es del 96,1%.
- La velocidad depende de la tasa de aceptacion de borradores: 417-655 tok/s en trazas de razonamiento pero unos 260 tok/s en texto libre.
- El contexto de 256K exige al menos 30 GiB de VRAM; en GPUs de 24 GB no es viable con esa ventana.
- La variante `int4_ubtree` necesita un cambio en ONNX Runtime sobre el PR #34714, lo que complica su despliegue frente a `int4_dflash2`.
- Los resultados de LiveCodeBench v6 se basan en un unico rollout por problema, con ruido de muestreo apreciable (la model card documenta una segunda ejecucion con 156 frente a 161).
- La cuantizacion se calibro parcialmente sobre respuestas del propio modelo, lo que puede sesgar la evaluacion hacia su distribucion.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan los terminos del modelo base ni de los datos de entrenamiento.
- Sesgos conocidos, idiomas soportados y riesgos de alucinacion: no disponibles en la informacion proporcionada.
- Repositorio con 86 descargas y 0 likes; es un artefacto de terceros, no una publicacion oficial de Meta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tlwu/Muse-Glimmer-1.5-30B-ONNX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Borrador DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Borrador UBTree: https://huggingface.co/tlwu/Muse-Glimmer-1.5-30B-UBTree
- Checkpoint INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- Subpaquete `int4_dflash2`: ./int4_dflash2/README.md
- Subpaquete `int4_ubtree`: ./int4_ubtree/README.md
