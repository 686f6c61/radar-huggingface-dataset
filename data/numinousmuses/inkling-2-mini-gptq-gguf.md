# numinousmuses/Inkling-2-Mini-GPTQ-GGUF

## Resumen

Inkling-2-Mini-GPTQ-GGUF es una cuantizacion agresiva a 2-4 bits del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mixture-of-experts con 26.070.385.152 parametros totales, publicado por el usuario numinousmuses. El objetivo es comprimir un modelo de 52,2 GB en BF16 hasta un unico archivo GGUF de 8,01 GB que se ejecuta en llama.cpp estandar sin kernels personalizados ni forks, reduciendo el requisito de VRAM a unos 9,5 GB con 32k de contexto.

El trabajo combina GPTQ por experto (con matrices de Hessian acumuladas sobre 352 secuencias y 229k tokens de calibracion), una matriz de importancia (imatrix) propia, un cuantizador Q2_0 de cuatro niveles para las proyecciones down (que no admiten tipos de bloque 256 por tener dimension 1.152) y un asignador voraz de tipos por tensor bajo un presupuesto de bytes. El resultado es un archivo 0,48 GB menor que la alternativa de Unsloth (UD-IQ2_XXS, 8,49 GB) con un rendimiento medio en tareas de 88,0 frente a 88,2, y mejor en la suite agentica (90/100 frente a 89/100 en una A100 SXM4).

Su relevancia actual es practica: demuestra que un MoE de 26B con 128 expertos por capa y 24 capas puede servirse en GPUs consumer de 12 GB con contexto largo usando llama.cpp, y documenta de forma reproducible (codigo, imatrix y tipos por tensor incluidos) cada decision de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (24 capas, 128 expertos por capa) |
| Parametros totales | No disponible en la model card; se puede estimar en torno a 26B a partir del peso total de 52,2 GB en BF16 y de los 26.070.385.152 parametros reportados por el Hub |
| Parametros activos | No disponible |
| Longitud de contexto | 32k verificado en pruebas de memoria (8k y 32k medidos) |
| Tipos de cuantizacion | GGUF mixto: IQ1_M, IQ2_XXS, IQ2_S, IQ3_XXS, Q2_0 (4 niveles), IQ4_NL, Q4_K, IQ4_XS, Q5_K; GPTQ aplicado a todos los tensores de experto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix GGUF de 91 MB y listado de tipos por tensor |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de 24 capas con 128 expertos por capa. Los tensores de experto (gate/up y down) concentran la mayor parte de los parametros y son los que sufren la cuantizacion mas agresiva: los gate/up se reparten entre IQ1_M (13 capas), IQ2_XXS (8), IQ2_S (2) e IQ3_XXS (1), totalizando 4,03 GB; las proyecciones down usan Q2_0 de cuatro niveles en 18 capas e IQ4_NL en 6 capas (5, 15 a 19), sumando 2,87 GB. La atencion se cuantiza a Q5_K, la cabeza de salida a IQ4_XS y los embeddings a Q4_K.

El proceso de cuantizacion es el elemento diferencial. El autor ejecuto el modelo BF16 en transformers y acumulo H = XᵀX por cada uno de los 128 expertos en cada capa, escalando la entrada de cada token por su peso de routing; ningun experto quedo sin uso (mediana de unos 10k tokens por experto y unos 31k en las capas con bucle de tres pasadas). Cada matriz se cuantizo por bloques de columna con las rutinas exactas de ggml (llamadas mediante un shim en C), propagando el error al resto de columnas con la factorizacion de Cholesky de H⁻¹. Para la proyeccion down, cuyo ancho de 1.152 impide tipos de bloque 256, se implemento un Q2_0 de cuatro niveles que busca signo y escala por bloque frente al error ponderado, reduciendo el error ponderado a 0,24 veces el del cuantizador de referencia, y cuyos bytes se insertan en el GGUF final porque `llama-quantize` no puede generarlos. La asignacion final de tipos por tensor se resuelve con un algoritmo voraz guiado por los errores GPTQ por tensor.

La calibracion uso 352 secuencias (229k tokens): 64 ventanas de wiki, web, codigo y texto generado por el propio Inkling, mas 96 conversaciones cortas completas generadas por el modelo para prompts del split de entrenamiento, sin elementos de test. Los datos de entrenamiento del modelo original (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (la model card indica pipeline text-generation y tag conversational).
- Razonamiento agentico de multiples pasos: la suite agentica del autor mide 90/100 con este archivo frente a 77/100 del BF16 en la misma GPU (el BF16 sufrio 28 timeouts por velocidad de decodificacion).
- Capacidad de seguir instrucciones y resolver tareas generales de texto (task mean de 88,0 en dos ejecuciones, frente a 88,8 del BF16).
- Rendimiento en codigo y texto tecnico inferido del uso de ventanas de codigo en la calibracion; no hay benchmarks publicados de HumanEval en la informacion disponible.
- Soporte de ejecucion en llama.cpp estandar sin fork ni kernel propio, lo que habilita servidores compatibles con OpenAI (endpoints_compatible en los tags).
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Servicio de chat en produccion sobre una GPU de 12 GB: el archivo ocupa 8,01 GB y el proceso completo consume 9.484 MiB con 32k de contexto y flash attention, lo que permite alojar un MoE de 26B en una RTX 3060 12 GB, RTX 4070 o similar con margen de unos 2,8 GB.
- Despliegue en portatiles Apple Silicon: el consumo modelado de 9.484 MiB queda por debajo del limite de working set Metal de 11,84 GiB de un M1 de 16 GB, lo que permite inferencia local sin GPU dedicada.
- Pipelines agenticos autoalojados: con 90/100 en la suite agentica y tool calling expuesto a traves de llama-server, es adecuado para agentes que encadenan varias llamadas a herramientas donde el BF16 no cabe o decodifica demasiado lento.
- Analisis de documentos largos: la ventana de 32k verificada permite resumir, extraer entidades y responder preguntas sobre contratos o informes de decenas de paginas en una sola pasada.
- Generacion de codigo asistida en entornos con GPU modesta: al eliminar la necesidad de forks, se integra en configuraciones de VS Code (Continue, llama.cpp server) en maquinas de desarrollo con 12 GB de VRAM.
- Prototipado de investigacion sobre cuantizacion: el repositorio incluye la imatrix, el listado de tipos por tensor, el pipeline GPTQ y el shim en C, lo que permite reproducir bit a bit los codigos de cuantizacion y comparar estrategias de asignacion.
- Evaluacion de costes en la nube: frente a servir el BF16 de 52,2 GB en una A100 de 80 GB, el archivo de 8,01 GB puede correr en una A100 SXM4 compartida o en una L4, con tiempos de decodificacion muy inferiores y menos timeouts.

## Benchmarks y rendimiento

Metricas publicadas por el autor en la model card (medidas el 2026-12-24 con llama.cpp b580dc1, salvo el archivo de TernaryNet que requiere su propio fork):

| Archivo | Tamano | Task mean (2 ejecuciones) | Agentico (A100 SXM4) |
|---|---|---|---|
| Base BF16 | 52,2 GB | 88,8 | 77/100 (28 timeouts) |
| Unsloth UD-IQ2_XXS | 8,49 GB | 88,2 | 89/100 |
| gptq-v5q5 (este archivo) | 8,01 GB | 88,0 | 90/100 |
| TernaryNet T-Inkling2-Mini | 7,78 GB | 87,2 (una ejecucion) | 82/100 |

Divergencia KL frente a los logits BF16 con `llama-perplexity --kl-divergence`, 40 fragmentos de 512 tokens:

| Version | Cambio | Tamano | KL wiki / top-1 | KL chat / top-1 |
|---|---|---|---|---|
| V1 sin feedback de error | redondeo por imatrix, Q2_0 ternario | 7,97 GB | 0,251 / 79,1% | 0,186 / 86,5% |
| V1 | + GPTQ | 7,97 GB | 0,185 / 82,4% | 0,123 / 89,3% |
| V3 | + Q2_0 de cuatro niveles, cabeza IQ4_XS | 7,96 GB | 0,142 / 84,7% | 0,093 / 90,9% |
| V4a | atencion Q8_0 a Q6_K, 5 capas gate/up suben un nivel | 7,95 GB | 0,1325 / 85,2% | 0,0890 / 91,0% |
| V5q4 | atencion Q4_K, 4 capas gate/up mas | 7,93 GB | 0,1320 / 85,4% | 0,0891 / 90,7% |
| V5q5 (este archivo) | atencion Q5_K, mismas 4 capas | 8,01 GB | 0,1265 / 85,6% | 0,0863 / 91,0% |
| Unsloth UD-IQ2_XXS | - | 8,49 GB | 0,098 / 86,8% | 0,083 / 91,2% |
| TernaryNet | - | 7,78 GB | 0,072 / 88,7% | 0,132 / 88,9% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de KL muestran que en texto conversacional el archivo iguala a Unsloth (0,0863 frente a 0,083 de KL), mientras que en texto wiki queda algo por detras (0,1265 frente a 0,098).

## Requisitos de hardware

- VRAM medida en `nvidia-smi` para el proceso llama-server (modelo, contexto y buffers, un slot, flash attention activado) tras generar 512 tokens en una A100: 8.644 MiB con 8k de contexto y 9.484 MiB con 32k. Con Unsloth UD-IQ2_XXS son 9.884 MiB a 32k.
- No cabe en una GPU de 8 GB a 32k de contexto; si cabe en una de 12 GB (12.288 MiB) con unos 2,8 GB de margen.
- En Apple Silicon de 16 GB el valor modelado (9.484 MiB) queda por debajo del limite de working set Metal de 11,84 GiB; la cifra para Mac esta modelada a partir del dato CUDA, no medida.
- GPUs recomendadas: A100 SXM4 (entorno donde se toman las mediciones), L4/L40S, RTX 4070 12 GB, RTX 3060 12 GB. Para contextos de 8k puede ajustarse en tarjetas de 10 GB, dato no verificado.
- Opciones de despliegue: llama.cpp estandar (llama-server, llama-cli, llama-quantize), cualquier front-end compatible con GGUF (Ollama, LM Studio, KoboldCpp) siempre que use un build reciente de llama.cpp; no requiere fork ni kernel personalizado. vLLM y TGI no soportan GGUF nativamente y no estan mencionados para este archivo.
- Latencia y throughput no se reportan en valores absolutos; el BF16 en una sola A100 acumulo 28 timeouts en la suite agentica frente a ninguno o muy pocos en el archivo cuantizado, lo que indica una velocidad de decodificacion sensiblemente superior.

## Comparativa con modelos similares

| Modelo / archivo | Tamano | Contexto | Task mean | Agentico | Licencia | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-GPTQ-GGUF (este) | 8,01 GB | 32k verificado | 88,0 | 90/100 | Apache 2.0 | llama.cpp estandar, incluye imatrix y pipeline |
| Unsloth UD-IQ2_XXS de Inkling-2-Mini | 8,49 GB | no disponible | 88,2 | 89/100 | Apache 2.0 (heredada) | Mejor KL en wiki (0,098), 9.884 MiB a 32k |
| TernaryNet T-Inkling2-Mini | 7,78 GB | no disponible | 87,2 (1 ejec.) | 82/100 | no disponible | Requiere fork propio (release inkling-v1.2-c653d2e); mejor KL en wiki (0,072) |
| Inkling-2-Mini BF16 | 52,2 GB | no disponible | 88,8 | 77/100 | Apache 2.0 | Referencia de calidad; demasiado lento en una sola A100 |

## Limitaciones y advertencias

- La cuantizacion IQ1_M/IQ2_XXS en los expertos gate/up introduce divergencia frente a BF16 (KL de 0,1265 en wiki y 0,0863 en chat): en tareas muy sensibles al detalle (matematicas exactas, codigo con sintaxis estricta) la perdida de calidad puede ser mayor que la reflejada en la suite agregada.
- Las capas de proyeccion down siguen en 2 bits en 18 de 24 capas; el autor comprueba que la atencion a Q4_K fue un paso demasiado agresivo y la fijo en Q5_K, por lo que reducirla de nuevo degradaria la calidad.
- La ventana de contexto verificada es de 32k; el comportamiento mas alla de esa longitud no esta documentado.
- No hay informacion sobre sesgos, idiomas distintos del ingles, ni datos de entrenamiento del modelo base; la evaluacion se hizo sobre suites propias del autor, no sobre benchmarks estandar de terceros.
- El archivo requiere un build reciente de llama.cpp con soporte de IQ1_M, IQ2_XXS, Q2_0 de cuatro niveles y llama-server con flash attention; builds antiguos pueden fallar al cargar los tensores Q2_0 escritos manualmente.
- `llama-quantize` no puede reproducir los codigos de cuatro niveles de Q2_0: requantizar el archivo con la herramienta estandar perdera esa mejora (el error ponderado sube a unas 4 veces el obtenido).
- Aunque la licencia es Apache 2.0, es responsabilidad del usuario verificar que el modelo base thinkingmachines/Inkling-2-Mini mantiene esa misma licencia para uso comercial.
- La medicion en Mac esta modelada, no medida; los datos de memoria solo se verificaron en A100.
- El archivo se publico el 2026-12-28 con 0 descargas y 0 likes: no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/numinousmuses/Inkling-2-Mini-GPTQ-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Articulo tecnico del autor: https://joshuaokolo.com/inkling-2-mini
- Paper de GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
