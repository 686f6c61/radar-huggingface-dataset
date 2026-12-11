# TatsukiTetsu/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, publicadas por el usuario TatsukiTetsu. El modelo base es un MoE disperso de 35B parametros (3B activos por token) desarrollado por Alibaba Qwen, con una arquitectura hibrida que combina atencion lineal Gated DeltaNet y Qwen Sparse Attention en 40 capas, 256 expertos enrutados por capa y una ventana de contexto de 1M tokens. Ademas incorpora un embedding n-gram de 20B parametros que se distribuye en un fichero separado.

Lo relevante de esta publicacion no es el modelo base, sino el metodo de cuantizacion: se aplican GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization), ambos desarrollados en el DASLab del Institute of Science and Technology Austria. GSQ aprende las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, mientras que RCO asigna un tipo de cuantizacion distinto a cada tensor bajo una restriccion de tamano total, optimizando directamente sobre la perdida de la tarea. El resultado son cuatro builds GGUF de entre 2,75 y 3,50 bits por peso que, segun el autor, preservan buena parte de la calidad del modelo original en tareas de razonamiento y codigo.

La ficha describe tanto el modelo base como las particularidades de estas cuantizaciones, incluyendo el reparto de precisión por tensor, el tratamiento del embedding de tokens en BF16 y la tabla n-gram que se lee desde disco sin ocupar VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con atencion hibrida: 30 capas de Gated DeltaNet (atencion lineal) y 10 de Qwen Sparse Attention, patron de 3 lineales + 1 sparse |
| Parametros totales | 35B (34,5B medidos para el bit-width; 20,48B en safetensors del checkpoint publicado) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); asignacion no uniforme por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-parte, 2 ficheros por build: modelo + tabla n-gram) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que alterna dos mecanismos de atencion: 30 capas usan Gated DeltaNet, una atencion lineal con estado recurrente que reduce el coste computacional en contextos largos, y 10 capas usan Qwen Sparse Attention. El patron se repite cada cuatro capas (tres lineales seguidas de una sparse). Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido siempre activo. Los expertos enrutados concentran 32,2B de los 34,5B pesos sobre los que se mide el bit-width, por lo que dominan el presupuesto de tamano. El modelo incluye ademas un embedding n-gram de 20B parametros y una capa MTP (multi-token prediction) que no se cuantiza en estos builds.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card (numero de tokens, composicion del dataset, RLHF/DPO): no disponible. La innovacion tecnica de esta publicacion reside en el pipeline de cuantizacion. GSQ realiza cuantizacion escalar post-entrenamiento aprendiendo conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits manteniendo compatibilidad con formatos escalares como GGUF. RCO asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto de tamano total, reformulando la restriccion como una variedad riemanniana suave en el espacio de logits, lo que permite optimizar con gradiente sobre la perdida de la tarea sin hiperparametros especificos de la restriccion. La asignacion se hace por capa (no por experto, algo que GGUF no puede expresar), por separado para las proyecciones gate/up y down. El embedding de tokens se mantiene en BF16 en todos los builds y la tabla n-gram se distribuye aparte, en BF16 o Q8_0.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo thinking mediante etiquetas think.
- Procesamiento image-text-to-text (pipeline declarado en el repo): el modelo base acepta entradas de imagen y texto.
- Generacion de codigo y resolucion de problemas matematicos, evaluado en los benchmarks del autor sobre AIME25, GPQA-Diamond y LiveCodeBench v6.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingues: no disponible (idiomas no declarados en el repo).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo thinking y la capa MTP del modelo base apuntan a ese uso.
- Prediccion multi-token (capa MTP presente en el modelo base, no cuantizada en estos builds).

## Casos de uso

- Analisis de documentos muy extensos: con 1M tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas en una sola pasada y responder preguntas sobre ellos sin troceado.
- Asistencia a la investigacion con imagenes: al ser image-text-to-text, permite extraer y razonar sobre figuras, tablas y graficos de papers junto con el texto circundante.
- Generacion de codigo en local: los builds IQ2_S e IQ3_XXS caben en GPUs de consumo (11,88-14,03 GB en VRAM), lo que permite desplegar un modelo de 35B en una RTX 4090 o similar para autocompletado y refactorizacion.
- Razonamiento matematico y cientifico: el autor evalua explicitamente AIME25 y GPQA-Diamond, tareas para las que el modelo esta orientado y donde la cuantizacion no uniforme busca preservar la precision.
- Despliegue en entornos con VRAM limitada: al mantener el embedding de tokens (1,02 GB) en memoria del sistema y leer la tabla n-gram desde SSD, el modelo puede ejecutarse en configuraciones donde un 35B denso no cabria.
- Procesamiento por lotes en servidores: con llama.cpp y `-ngl 99`, los builds de mayor tamano (IQ3_S, 15,11 GB en GPU) permiten servir varias instancias en una sola GPU de 24-48 GB.
- Evaluacion de tecnicas de cuantizacion: util para investigadores que quieran comparar GSQ/RCO frente a cuantizacion uniforme en un MoE de referencia.

## Benchmarks y rendimiento

La model card incluye una figura comparativa (base frente a cuantizaciones GSQ-RCO) sobre AIME25, GPQA-Diamond y LiveCodeBench v6, pero no se proporcionan los valores numericos en el texto disponible. Por tanto:

No se han publicado resultados de benchmarks numericos en la informacion disponible. El autor afirma que IQ3_XXS ofrece la misma calidad que IQ3_S dentro del ruido, con 1,1 GB menos.

## Requisitos de hardware

- VRAM para inferencia (con `-ngl 99`): IQ2_S 11,88 GB; Q2_K_XL 12,96 GB; IQ3_XXS 14,03 GB; IQ3_S 15,11 GB. Hay que sumar 1,02 GB del embedding de tokens, que llama.cpp mantiene en memoria del sistema.
- La tabla n-gram (40,96 GB en BF16 o 21,76 GB en Q8_0) se lee desde SSD y no consume VRAM, pero requiere espacio en disco suficiente.
- GPU de consumo: los cuatro builds caben en una RTX 4090 (24 GB) y probablemente en GPUs de 16 GB con holgura para IQ2_S; en 12 GB no caben completos.
- GPU profesionales: A100 (40/80 GB), H100 y L40S permiten desplegar varias instancias o el modelo completo con margen.
- Opciones de despliegue: llama.cpp es el runtime de referencia (soporte de Qwen4 y lectura de la tabla n-gram desde SSD); Ollama puede envolver los GGUF si soporta el layout de dos ficheros. vLLM y TGI no se mencionan para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache 2.0 | safetensors |
| Qwen4-35B-A3B-GSQ-RCO (esta ficha) | 35B | 3B | 1M | Apache 2.0 | GGUF 2,75-3,50 bpw |
| Cuantizaciones GGUF uniformes del mismo base | 35B | 3B | 1M | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M, etc.) |

No se dispone de datos de rendimiento numericos para establecer una comparacion cuantitativa con alternativas de la misma categoria. La ventaja declarada de estos builds frente a cuantizaciones uniformes es la asignacion de precision por tensor segun sensibilidad, que segun el autor conserva mas calidad a igual tamano.

## Limitaciones y advertencias

- Cuantizacion agresiva: 2,75-3,50 bits por peso implica perdida de calidad respecto al modelo en BF16, especialmente en tareas de razonamiento fino y en idiomas de bajos recursos.
- La asignacion de cuantizacion es por capa y no por experto, lo que limita la granularidad que el metodo podria alcanzar.
- La tabla n-gram exige entre 21,76 y 40,96 GB de disco y lectura desde SSD; sin ella el modelo no funciona segun el layout esperado por llama.cpp.
- El modelo base tiene 35B parametros declarados frente a 20,48B en safetensors del checkpoint publicado; conviene verificar el inventario real de pesos antes de desplegar.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; inherente a modelos de este tamano en contextos largos.
- Idiomas soportados no declarados: riesgo de rendimiento irregular fuera del ingles y el chino.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento de las cuantizaciones en produccion.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TatsukiTetsu/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
