# Xylolabs/Qwen3-4B-NVFP4

## Resumen
Qwen3-4B-NVFP4 es una cuantizacion en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo denso Qwen3-4B, realizada por Xylolabs sobre los pesos del checkpoint oficial `Qwen/Qwen3-4B` (commit `1cfa9a7208`). El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin contar embeddings), 36 capas y atencion con GQA (32 cabezas de consulta y 8 de clave/valor), con una ventana nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

La cuantizacion reduce el peso del repositorio a 2,82 GB, lo que permite servir el modelo en una unica GPU NVIDIA H200 o incluso en un DGX Spark con vLLM 0.35.0 usando `--quantization modelopt_fp4`. Segun los datos del autor, el impacto en calidad es moderado: una divergencia KL media de 0,05291 frente al BF16 y una concordancia top-1 del 91,37 % en 159 ventanas de 512 tokens.

Su relevancia actual reside en que demuestra que la cuantizacion FP4 a nivel de pesos mantiene una perplejidad muy cercana al modelo original (21,9 frente a 20,9 en WikiText-2) mientras reduce el espacio de almacenamiento a menos de un tercio, lo que abre la puerta a desplegar modelos de 4B con contexto largo en hardware de consumo o de borde con aceleracion FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con GQA |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos de 4 bits con escalas compartidas por capa); tambien disponible en variantes con activaciones de 4 bits |
| Idiomas soportados | No disponible en la ficha (el modelo base Qwen3 declara soporte para mas de 100 idiomas y dialectos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2,8 GB de tamano de repo) |

## Arquitectura y entrenamiento
Se trata de un transformer causal denso con 36 capas y atencion de grupo (32 cabezas Q, 8 KV), el mismo esqueleto que Qwen3-4B. La cuantizacion emplea NVFP4 aplicada sobre los pesos (W4A16, es decir, pesos en 4 bits y activaciones en 16 bits), generada con Modelopt; las capas que vLLM fusiona comparten una unica escala y los ficheros no incluyen escalas de activacion, segun la nota de changelog del 22 de diciembre de 2026. El modelo admite conmutacion entre modo con razonamiento (etiquetas think) y modo sin razonamiento dentro del mismo checkpoint.

Qwen3-4B, el modelo base, fue entrenado por Alibaba Qwen en dos fases (pretraining y post-training) con alineacion para preferencias humanas, y forma parte de la familia Qwen3 que incluye modelos densos y MoE. La ficha del cuantizador no detalla el numero de tokens de entrenamiento ni la composicion del dataset; esos datos solo estan disponibles en la documentacion del modelo base. La cuantizacion propiamente dicha no reentrena pesos: solo aproxima los pesos BF16 a NVFP4 con escalas por bloque, de ahi que las metricas de fidelidad se midan como divergencia KL frente a BF16.

## Capacidades
- Generacion de texto, razonamiento logico, matematicas y generacion de codigo, tanto en modo con razonamiento como sin el (etiquetas think).
- Seguimiento de instrucciones y conversacion multi-turno con preferencias alineadas.
- Capacidades de agente y function calling / tool calling, con integracion de herramientas externas en ambos modos.
- Razonamiento multi-paso para tareas complejas.
- Soporte multilingue segun el modelo base (mas de 100 idiomas y dialectos; no verificado en la ficha del cuantizador).
- Contexto largo: 32.768 tokens nativos y hasta 131.072 con configuracion YaRN.
- Sin capacidades de vision, audio ni modalidades adicionales; el pipeline declarado es text-generation.

## Casos de uso
- Atencion al cliente automatizada: conversaciones multi-turno con hasta 32.768 tokens de contexto permiten mantener el historial completo de una sesion sin truncar; el modelo cabe en una sola GPU con 2,82 GB de pesos.
- Generacion de codigo asistida en local: el modelo soporta tool calling y puede integrarse en editores o agentes de codigo que ejecuten herramientas y validen compilaciones; el tamano FP4 facilita ejecutarlo en estaciones de trabajo.
- Agentes autonomos de varios pasos: el modo con razonamiento combinado con function calling permite planificar y ejecutar tareas encadenadas sobre APIs externas.
- Procesamiento de documentos largos en local: con YaRN a 131.072 tokens se pueden resumir o responder preguntas sobre contratos, informes o expedientes extensos sin trocear el texto.
- Traduccion y asistentes multilingues: el modelo base Qwen3 declara soporte para mas de 100 idiomas, lo que permite atender consultas en varios idiomas desde un mismo despliegue.
- Prototipado en DGX Spark o hardware de borde: segun el autor, en DGX Spark genera 68,3 tokens/s con una peticion y 624 tokens/s con 16 en paralelo, lo que lo hace viable para demos y entornos con presupuesto de VRAM limitado.
- Evaluacion de pipelines vLLM: sirve como caso de prueba para medir la perdida de precision de NVFP4 frente a BF16 (KL media de 0,05291 y 91,37 % de top-1) antes de adoptar cuantizacion FP4 en produccion.

## Benchmarks y rendimiento
Los datos publicados por el autor miden fidelidad frente al modelo BF16 y perplejidad, no benchmarks estandar como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| Tamano del checkpoint NVFP4 (W4A16) | 2,82 GB |
| Divergencia KL WikiText-2 | 0,05045 |
| Divergencia KL chat | 0,05713 |
| Divergencia KL held-out | 0,05115 |
| Divergencia KL media | 0,05291 |
| Concordancia top-1 con BF16 | 91,37 % |
| Respuestas correctas en 7 preguntas | 6/7 (BF16: 7/7) |
| Perplejidad WikiText-2 (NVFP4, H200) | 21,9 |
| Perplejidad WikiText-2 (BF16, H200) | 20,9 |
| Perplejidad WikiText-2 (NVFP4, DGX Spark) | 21,9 |
| Perplejidad WikiText-2 (BF16, DGX Spark) | 20,9 |
| Perplejidad held-out (NVFP4) | 15,4 |
| Perplejidad held-out (BF16) | 15,2 |
| Perplejidad con activaciones tambien en 4 bits (DGX Spark) | 22,5 WikiText-2 / 15,9 held-out |

El calculo de KL y top-1 se hizo sobre 80 ventanas de WikiText-2, 39 de chat y 40 de validacion de 512 tokens, con las escalas de peso que aplica vLLM. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 2,82 GB solo para pesos en NVFP4; con activaciones y cache KV en FP16 para 32.768 tokens la huella total supera ampliamente los pesos, aunque sigue siendo apta para una GPU de 24 GB.
- GPU recomendadas: NVIDIA H200 (configuracion de referencia del autor) y NVIDIA DGX Spark.
- Uso en GPU de consumo: no hay datos del autor sobre RTX 4090 u otras GPU consumer; la cuantizacion NVFP4 requiere accelerators NVIDIA compatibles con FP4 (Blackwell o posteriores), por lo que las GPU consumer de generaciones anteriores no pueden ejecutarla de forma nativa.
- Opciones de despliegue: vLLM 0.35.0 con el argumento `--quantization modelopt_fp4`; el modelo esta etiquetado como compatible con text-generation-inference y endpoints, pero solo vLLM esta documentado por el autor. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Rendimiento medido: en DGX Spark, 68,3 tokens/s para una peticion y 624 tokens/s para 16 en paralelo (1.024 tokens de entrada y 256 de salida por peticion); con activaciones en 4 bits, 65,3 y 624 tokens/s respectivamente.
- Latencia: no disponible mas alla del throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-NVFP4 | 4,0B (denso) | 32.768 (131.072 con YaRN) | NVFP4 W4A16 | Apache-2.0 | 2,82 GB; sirve en vLLM con modelopt_fp4 |
| Qwen/Qwen3-4B (BF16) | 4,0B (denso) | 32.768 (131.072 con YaRN) | BF16 | Apache-2.0 | Referencia de calidad; perplejidad WikiText-2 de 20,9 frente a 21,9 del NVFP4 |
| Qwen3-4B en 8 bits (variantes no especificadas en la ficha) | 4,0B | 32.768 | 8-bit | Apache-2.0 | El autor publica comparativas de otros cuantizados en `accuracy-by-size.csv`, sin detalle numerico en la informacion disponible |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias y tampoco de cifras de los cuantizados alternativos, que el autor recoge en sus ficheros auxiliares.

## Limitaciones y advertencias
- La cuantizacion NVFP4 introduce una perdida de calidad frente a BF16: divergencia KL media de 0,05291 y concordancia top-1 del 91,37 %, con perplejidad de 21,9 frente a 20,9 en WikiText-2; para tareas sensibles conviene validar frente al modelo BF16.
- Solo funciona en accelerators NVIDIA compatibles con NVFP4 (H200 y DGX Spark documentados); no es portable a CPU ni a GPU de generaciones previas.
- La model card advierte de repeticiones infinitas si no se ajustan los parametros de muestreo; recomienda `presence_penalty` de 1,5.
- El modelo esta diseñado para generar texto y puede alucinar; no hay mecanismos de atribucion de fuentes en la informacion disponible.
- Los idiomas soportados no estan declarados en la ficha del cuantizador; si bien Qwen3-4B declara mas de 100, no hay verificacion independiente del rendimiento en cada uno.
- Licencia Apache-2.0: permite uso comercial, pero el modelo hereda las limitaciones del modelo base y no debe usarse para fines prohibidos por la legislacion aplicable.
- Los pesos han sido reemplazados el 22 de diciembre de 2026; descargas anteriores carecen de escalas compartidas entre capas y no son correctas.
- El repositorio no incluye escalas de activacion; el despliegue con activaciones FP4 requiere configuracion adicional no documentada.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Ficheros de benchmarks: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
