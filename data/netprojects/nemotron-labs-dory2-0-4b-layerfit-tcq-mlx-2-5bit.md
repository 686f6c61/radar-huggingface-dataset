# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit

## Resumen

Nemotron-Labs Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit es una cuantizacion de 2,5 bits del modelo NVIDIA Nemotron-Labs Dory 2.0 4B, realizada por NetProjects (Paris Michalas) para Macs con Apple Silicon mediante la libreria MLX. Dory 2.0 es un modelo de lenguage de 4B parametros con arquitectura "looped": un bloque compartido de 24 capas se ejecuta entre una y cuatro veces por token, de modo que el checkpoint puede intercambiar velocidad por precision sin cargar un segundo modelo.

Esta build combina la cuantizacion TCQ (trellis-coded quantization) con la receta LayerFit para comprimir los pesos a 2,5 bits de media en un unico archivo de 1,55 GB. Con 80,7 % de coincidencia en el siguiente token a 2 loops y una KL de 0,192 frente al modelo en bf16, ofrece un compromiso de tamano y calidad notablemente mejor que una cuantizacion 3-bit convencional (74,4 % de coincidencia y KL 0,334 a un tamano ligeramente mayor).

La relevancia practica radica en que resulta ejecutable en hardware de consumo Apple Silicon con 2,2 GB de pico de memoria y un throughput de 103 tokens/s en un M5 Max, manteniendo tool calling funcional. No esta afiliada a NVIDIA y se distribuye bajo licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped; bloque compartido de 24 capas ejecutado de 1 a 4 veces por token, con capas recurrentes Gated DeltaProduct y 6 capas de atencion |
| Parametros totales | 4B (segun modelo base; el recuento no esta verificado) |
| Parametros activos | No aplica: no es MoE; el ruteo se hace mediante el numero de loops (1 a 4), no por expertos |
| Longitud de contexto | Hasta 256K tokens (validado por NVIDIA; no verificado en esta build) |
| Tipos de cuantizacion | 2,5 bits TCQ en matrices principales; 8 bits en dos proyecciones gate por capa recurrente y en la maquinaria de loops; 3 bits en embeddings y capa de salida |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (MLX), con codigo de decodificacion `dory2_tcq.py` incluido en el repo |

## Arquitectura y entrenamiento

Dory 2.0 es un modelo de lenguage transformer "looped": en lugar de apilar 96 capas de forma independiente, define un bloque compartido de 24 capas que se ejecuta varias veces por token. Dentro del bloque conviven capas recurrentes Gated DeltaProduct (una familia de SSM con mecanismo delta) y seis capas de atencion clasica. El mecanismo de loops incluye condicionamiento de loop, entry/exit del loop, actualizacion de estado y adaptadores por capa. El contexto validado por NVIDIA alcanza 256K tokens y el modelo piensa antes de responder por defecto, ademas de soportar tool calling.

El entrenamiento se realizo en bf16 y dio lugar al checkpoint `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`. La cuantizacion de esta build, LayerFit TCQ, codifica las matrices principales a lo largo de un trellis a 2,5 bits por peso, usando la importancia de cada input medida sobre texto de muestra. Los tensores cuya forma no admite el formato trellis (dos pequeñas proyecciones gate en cada capa recurrente) se mantienen a 8 bits, al igual que la maquinaria de loops; embeddings y salida van a 3 bits. En un modelo looped las capas de la parte compartida se usan en cada pasada, por lo que LayerFit redondea cada peso teniendo en cuenta su uso real a 2 y a 4 loops. La receta completa esta en `layerfit-recipe.json` dentro del repo.

## Capacidades

- Generacion de texto en modo conversacional y base.
- Razonamiento de varios pasos con modo de pensamiento activado por defecto (etiquetas think).
- Matematicas: NVIDIA reporta 94,6 en AIME25 con 4 loops.
- Generacion de codigo y resolucion de tareas de ingenieria: 65,5 en SWE-bench Verified con 4 loops.
- Tool calling y function calling funcionales, verificado por NetProjects en todas sus builds.
- Agentes multi-paso gracias al modo de razonamiento y al soporte de herramientas.
- Ajuste de precision/latencia en tiempo de ejecucion mediante el numero de loops (1 a 4).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin soporte de vision ni audio (no mencionado).

## Casos de uso

- Asistente de programacion local en Mac: con tool calling y razonamiento activo, puede resolver tareas de edicion de codigo sobre repositorios en un portatil Apple Silicon sin conexion a servicios en la nube, usando 2 loops para iteracion rapida y 4 cuando la correccion importa.
- Administracion de sistemas con llamadas a herramientas: su soporte de function calling permite conectar el modelo a scripts de shell o APIs REST y encadenar varias acciones en un mismo turno, manteniendose dentro de los 2,2 GB de memoria de esta build.
- Atencion al cliente offline en aplicaciones de escritorio: el modelo puede gestionar conversaciones multi-turno gracias al contexto largo de Dory 2.0 (hasta 256K tokens validados por NVIDIA), aunque en la practica la cuantizacion de 2,5 bits deja margen de error en el texto generado.
- Razonamiento matematico asistido en entornos sin GPU: con 4 loops, el modelo alcanza resultados cercanos a los reportados en AIME25, adecuado para tutoria interactiva o comprobacion de ejercicios en un Mac sin acelerador externo.
- Experimentacion con modelos looped: sirve para estudiar en local el efecto del numero de loops en calidad y latencia, cambiando `n_recurrent_loops` o `DORY2_LOOPS` sin descargar otro checkpoint.
- Prototipado de agentes en CI ligera: al ser un binario MLX de 1,55 GB, se puede integrar en pipelines de test de agentes en macOS runners, aunque el throughput de 103 tokens/s en un M5 Max limita el volumen.
- Evaluacion de tecnicas de cuantizacion: la tabla comparativa de builds (8-bit, 6-bit, 4-bit, 3-bit, 2,5-bit, 2-bit) y la receta LayerFit la convierten en referencia para comparar TCQ frente a cuantizacion plana.

## Benchmarks y rendimiento

NetProjects publica una tabla comparativa de proximidad al modelo bf16 medida sobre 8.192 posiciones de tokens de documentos y codigo no usados en la construccion de las builds:

| Build | Tamano | Coincidencia siguiente token (2 loops) | Coincidencia (4 loops) | KL (2 loops) | KL (4 loops) | Velocidad (2 loops) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3 % | 98,1 % | 0,002 | 0,001 | 77 tok/s | 5,1 GB |
| 6-bit (recomendado) | 3,41 GB | 96,3 % | 96,2 % | 0,006 | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1 % | 90,5 % | 0,051 | 0,050 | 116 tok/s | 3,1 GB |
| 4-bit plano | 2,42 GB | 86,9 % | 87,3 % | 0,081 | 0,079 | 115 tok/s | 3,1 GB |
| 3-bit LayerFit TCQ | 1,75 GB | 85,2 % | 84,9 % | 0,114 | 0,112 | 103 tok/s | 2,4 GB |
| 3-bit LayerFit | 1,91 GB | 79,7 % | 79,6 % | 0,258 | 0,266 | 129 tok/s | 2,6 GB |
| 3-bit plano | 1,92 GB | 74,4 % | 76,0 % | 0,334 | 0,324 | no disponible | no disponible |
| 2,5-bit LayerFit TCQ (esta build) | 1,55 GB | 80,7 % | 81,2 % | 0,192 | 0,189 | 103 tok/s | 2,2 GB |
| 2-bit LayerFit TCQ | 1,36 GB | 75,2 % | 75,7 % | 0,350 | 0,344 | 107 tok/s | 2,0 GB |
| 2-bit plano | 1,43 GB | 37,4 % | 38,6 % | 2,417 | 2,351 | no disponible | no disponible |

Medidos en un MacBook Pro M5 Max de 128 GB el 23 de diciembre de 2026, con una peticion generando 128 tokens. No hay benchmarks publicados de los modelos base (AIME25, SWE-bench Verified) para esta build cuantizada; las cifras 94,6 y 65,5 corresponden al modelo original a 4 loops reportadas por NVIDIA.

## Requisitos de hardware

- VRAM o memoria unificada: 2,2 GB de pico medidos en esta build; el repo ocupa 1,6 GB en disco (descarga de 1,55 GB).
- GPU compatibles: solo Apple Silicon (M-series). No funciona en tarjetas NVIDIA o AMD.
- Si cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon con al menos 4 GB de memoria unificada; el rendimiento medido se ha obtenido en un M5 Max de 128 GB.
- Motores de despliegue: mlx-lm 0.32.2 o superior; no es compatible con LM Studio, Ollama ni llama.cpp. Para llama.cpp o GGUF existe la build alternativa del mismo autor.
- Latencia y throughput: 103 tokens/s generando 128 tokens a 2 loops en M5 Max; no se han publicado cifras a 1, 3 o 4 loops.
- Requiere `--trust-remote-code` o `trust_remote_code=True` para cargar el decodificador TCQ `dory2_tcq.py` incluido en el repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs Dory2.0 4B (bf16, NVIDIA) | 4B | 256K | safetensors (bf16) | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs Dory2.0 4B 6-bit MLX (NetProjects, recomendado) | 4B | 256K | MLX safetensors | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs Dory2.0 4B GGUF (NetProjects, para llama.cpp) | 4B | 256K | GGUF | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs Dory2.0 4B 2,5-bit LayerFit TCQ MLX (esta build) | 4B | 256K | MLX safetensors | OpenMDW 1.1 | Hugging Face |

No se identifican en la informacion proporcionada otros modelos de la misma categoria (looped o 4B para Apple Silicon) con los que comparar parametros y benchmarks directamente.

## Limitaciones y advertencias

- Solo se ejecuta en macOS con Apple Silicon mediante mlx-lm; no funciona en NVIDIA, AMD, LM Studio, Ollama ni llama.cpp.
- Requiere confiar en codigo remoto (`--trust-remote-code`) por el decodificador TCQ personalizado `dory2_tcq.py` incluido en el repo.
- Es una cuantizacion de 2,5 bits: frente al modelo bf16 solo coincide en el 80,7 % de los siguientes tokens a 2 loops y presenta una KL de 0,192; hay degradacion observable en generacion de texto, aunque NetProjects confirma que todas sus builds responden una pregunta matematica y hacen una llamada a herramienta correcta.
- El modelo piensa antes de responder por defecto, lo que aumenta la longitud de salida y la latencia si no se controla.
- La longitud de contexto nominal es de hasta 256K tokens validados en bf16; el comportamiento real a esa longitud en la build de 2,5 bits no se ha medido.
- Idiomas soportados: no disponible; no se ha confirmado el rendimiento en castellano.
- Licencia OpenMDW 1.1: deben revisarse sus condiciones antes de uso comercial o redistribution; la licencia del modelo base es la misma.
- No afiliada a NVIDIA; la marca LayerFit es una marca registrada de NetProjects.
- El recuento de parametros del modelo cuantizado no esta verificado por el autor; el tamano de 4B procede de la denominacion del modelo base.
- Riesgo de alucinacion en un modelo 4B cuantizado a baja precision, especialmente en tareas de codigo o matematicas sin tool calling correctivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build 6-bit (recomendada): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Explicacion de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
