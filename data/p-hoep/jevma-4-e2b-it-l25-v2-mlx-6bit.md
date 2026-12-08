# p-hoep/jevma-4-E2B-it-L25-v2-MLX-6bit

## Resumen

jevma-4-E2B-it-L25-v2-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (MLX) del modelo jevma-4-E2B-it-L25-v2, un modelo de decision de "System 1" construido sobre una arquitectura Gemma 4 E2B de 25 capas. Lo desarrolla el usuario p-hoep y su proposito no es la generacion libre de texto, sino la seleccion calibrada de una opcion entre un conjunto arbitrario de alternativas dado un contexto. El modelo incorpora una cabeza de decision (`EquivariantOptionHead`) en float32, seis tokens de pausa latentes y una temperatura aprendida por prompt.

El modelo tiene 3.303.875.865 parametros y se distribuye en formato MLX safetensors con un tamano de repositorio de 2,7 GB (2,55 GB en disco). Esta pensado para ejecutarse en Metal sobre Apple Silicon, con una ventana de contexto que admite contextos truncados por el medio de 2048 tokens o mas.

Su relevancia practica radica en que ofrece una salida estructurada y calibrada (con esquema estricto del 100% en las pruebas del autor) para tareas de clasificacion y enrutamiento, con latencias de decenas o cientos de milisegundos en hardware de consumo Apple. No obstante, el ecosistema es muy reciente y de nicho: 53 descargas, 0 likes y una unica fuente de evaluacion (JevBench) publicada por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E2B, 25 capas, con `EquivariantOptionHead` (float32) y 6 tokens de pausa latentes |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048+ tokens (contextos truncados por el medio) |
| Tipos de cuantizacion | 6 bits (MLX); la familia incluye variantes 4-bit, 8-bit, ONNX-Q4 y float |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B, un transformer de 25 capas, sobre el que se anade una cabeza de decision equivariante en float32 y seis tokens de pausa latentes que permiten al modelo "pensar" de forma interna antes de emitir la opcion elegida. La temperatura se aprende por prompt, lo que permite calibrar la confianza de cada decision de forma individual. El contexto se trunca por el medio, de modo que se conservan los extremos del prompt y se descarta la parte central cuando se supera la ventana disponible.

El entrenamiento se basa en el corpus de destilacion SargeDev/jev-distill-corpus-v3, segun los metadatos del modelo. La model card no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La innovacion principal es el enfoque de "System 1": una unica pasada de decision con salida calibrada (ECE y Brier reportados) y soporte para un numero ilimitado de opciones, en lugar de generacion autoregresiva de texto.

## Capacidades

- Seleccion de una opcion entre un conjunto arbitrario de alternativas dado un contexto, con salida estructurada.
- Calibracion de la confianza por prompt mediante temperatura aprendida.
- Soporte de un numero ilimitado de opciones de eleccion.
- Salida con esquema estricto validado (100% de validez estricta segun el autor).
- Razonamiento de un solo paso (System 1) con tokens de pausa latentes.
- Clasificacion de texto (pipeline declarado: text-classification).
- Solo ingles; no se declaran capacidades multilingues.
- No se declaran tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Enrutamiento de incidencias en operaciones: dado un contexto como "la replica de la base de datos primaria alcanza el 100% de CPU y el pool de conexiones esta agotado", el modelo elige entre acciones como "activar failover automatico" o "reiniciar el demonio primario". Es adecuado por su salida estructurada y su calibracion.
- Clasificacion de tickets de soporte: seleccionar la categoria o el equipo destino entre un conjunto abierto de etiquetas, aprovechando el soporte de opciones ilimitadas y la temperatura aprendida por prompt.
- Triage de alertas de monitorizacion: decidir entre silenciar, escalar o reiniciar, con una confianza calibrada que permite umbralizar decisiones automaticas.
- Moderacion de contenido binaria o multiclase: elegir entre "permitir", "revisar" o "bloquear" con una probabilidad calibrada que facilita el ajuste de umbrales en produccion.
- Evaluacion de respuestas en pipelines de QA: seleccionar la mejor respuesta entre varias candidatas generadas por otro modelo, usando el contexto y las opciones como entrada.
- Enrutamiento de prompts en sistemas multi-modelo: decidir que modelo o herramienta debe atender una consulta, con latencias de cientos de milisegundos en Apple Silicon.
- Clasificacion local en dispositivos Apple: ejecutar el modelo en un Mac con MLX sin depender de la nube, gracias a su tamano de 2,55 GB en disco.

## Benchmarks y rendimiento

Resultados JevBench publicados por el autor (231 tareas publicas: 48 easy, 72 original, 111 hard) sobre Apple Silicon Metal:

| Split | Precision | ECE (menor mejor) | Brier (menor mejor) | Parafraseo | Latencia p50 | Latencia p95 |
|---|---|---|---|---|---|---|
| easy | 100,00% | 0,0151 | 0,0041 | no disponible | 246,0 ms | 1672,1 ms |
| original | 86,11% | 0,0828 | 0,2377 | 83,3% | 380,4 ms | 4000,6 ms |
| hard | 43,24% | 0,2257 | 0,7335 | no disponible | 2804,8 ms | 6718,3 ms |

Comparativa dentro de la familia L25-v2 (datos del autor):

| Variante | Hardware | Disco (GB) | easy Acc | original Acc | original ECE | hard Acc | orig p50/p95 |
|---|---|---|---|---|---|---|---|
| L25-v2 (base) | RTX 5090 | 6,28 | 100,00% | 84,72% | 0,0682 | 45,95% | 17,1 / 17,5 ms |
| MLX-4bit | Apple Silicon | 1,78 | 100,00% | 80,56% | 0,0944 | 46,85% | 395,2 / 4035,6 ms |
| ONNX-Q4 | RTX 5090 (ORT CPU) | 2,02 | 100,00% | 81,94% | 0,0464 | 47,75% | 353,8 / 444,1 ms |
| MLX-6bit (esta ficha) | Apple Silicon | 2,55 | 100,00% | 86,11% | 0,0828 | 43,24% | 380,4 / 4000,6 ms |
| MLX-8bit | Apple Silicon | 3,32 | 100,00% | 83,33% | 0,0674 | 44,14% | 340,4 / 2866,1 ms |
| 8bit | RTX 5090 | 5,06 | 100,00% | 83,33% | 0,0517 | 45,05% | 74,9 / 76,0 ms |
| 4bit | RTX 5090 | 4,51 | 100,00% | 75,00% | 0,1058 | 40,54% | 27,8 / 28,4 ms |

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 2,55 GB en disco para los pesos en 6 bits; en Apple Silicon la memoria unificada debe acomodar el modelo mas el estado de inferencia, por lo que se recomienda un minimo de 8 GB.
- GPU recomendadas: Apple Silicon con Metal (M1 o posterior); el autor realiza las pruebas en hardware Apple Silicon local.
- Cabe en GPU de consumo Apple: si, en cualquier Mac con chip de la serie M y al menos 8 GB de memoria unificada.
- Opciones de despliegue: MLX y mlx-lm en Apple Silicon; el autor menciona un endpoint `/v1/systemone`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia: p50 de 246 ms en easy, 380 ms en original y 2,8 s en hard; p95 de hasta 6,7 s en hard. En una RTX 5090 la variante base baja a 17 ms p50, por lo que MLX es considerablemente mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-MLX-6bit | 3,3 B | 2048+ | 86,11% | apache-2.0 | Hugging Face (MLX) |
| jevma-4-E2B-it-L25-v2-MLX-4bit | 3,3 B | 2048+ | 80,56% | apache-2.0 | Hugging Face (MLX) |
| jevma-4-E2B-it-L25-v2 (base) | 3,3 B | 2048+ | 84,72% | apache-2.0 | Hugging Face (safetensors) |
| jevma-4-E2B-it-L25-v2-ONNX-Q4 | 3,3 B | 2048+ | 81,94% | apache-2.0 | Hugging Face (ONNX) |

No se dispone de comparaciones con modelos de proposito general de tamano similar (por ejemplo, clasificadores basados en Gemma o Llama) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no es adecuado para castellano ni otros idiomas.
- La precision en el split hard cae al 43,24%, con un ECE de 0,2257 y un Brier de 0,7335, lo que indica una calibracion deficiente en casos dificiles.
- El truncado de contexto por el medio puede eliminar informacion relevante en prompts largos.
- No es un modelo generativo: no produce texto libre, solo selecciona entre opciones dadas.
- Los benchmarks proceden de una unica fuente (JevBench) publicada por el propio autor; no hay validacion independiente.
- La model card no documenta sesgos conocidos, datos de entrenamiento detallados ni riesgos de alucinacion en el sentido generativo.
- El ecosistema es de nicho (53 descargas, 0 likes) y la libreria de inferencia (`jevmma_mlx`) no esta ampliamente contrastada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la atribucion requerida y las dependencias del codigo asociado.
- Las latencias p95 en el split hard (hasta 6,7 s) pueden ser incompatibles con flujos interactivos en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-6bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Variante MLX-4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-4bit
- Variante MLX-8bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-8bit
- Variante ONNX-Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4
- Repositorio de codigo, notebooks y exportadores: https://github.com/P-Hoep/Jevma-2b
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- JevBench: https://huggingface.co/fstandhartinger/jevbench
