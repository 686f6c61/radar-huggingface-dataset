# nokkela-ai/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es una familia de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) dispersa desarrollado por Alibaba Qwen. Esta reproduccion concreta la publica nokkela-ai como fork independiente del trabajo original de ISTA-DASLab (Institute of Science and Technology Austria), que aplica las tecnicas GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization) para comprimir el modelo a entre 2,75 y 3,50 bits por peso manteniendo la mayor parte de la calidad del checkpoint original.

El modelo base combina 35.000 millones de parametros totales con solo 3.000 millones activos por token, gracias a 256 expertos enrutados por capa (8 activos) mas un experto compartido, y una ventana de contexto de 1 millon de tokens. Su arquitectura hibrida alterna 30 capas de atencion lineal Gated DeltaNet con 10 capas de Qwen Sparse Attention, e incorpora un embedding n-gram de 20.000 millones de parametros que se almacena aparte. La relevancia de esta publicacion radica en que hace desplegable en hardware de consumo un modelo de 35B con contexto de 1M, algo imposible con los pesos en BF16.

La innovacion principal no esta en el modelo base sino en el metodo de cuantizacion: en lugar de aplicar un unico tipo de cuantizacion a todos los tensores, RCO asigna un tipo distinto a cada tensor mediante una busqueda basada en gradientes bajo una restriccion de tamano total, mientras que GSQ aprende las rejillas de cuantizacion escalar por coordenada. El resultado son ficheros GGUF estandar compatibles con llama.cpp, con cuatro variantes de tamano entre 13,39 GB y aproximadamente 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa con atencion hibrida (Gated DeltaNet lineal + Qwen Sparse Attention) |
| Parametros totales | 35B (34,53B medidos para el bit-width; 20,48B en safetensors reportados por Hugging Face) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); asignacion no uniforme por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tabla n-gram separada en BF16 o Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso de 40 capas que intercala tres capas de atencion lineal Gated DeltaNet seguidas de una capa de Qwen Sparse Attention, patron que se repite a lo largo de la red. Cada capa contiene 256 expertos enrutados (8 activos por token) mas un experto compartido, y el modelo incorpora un embedding n-gram de 20B parametros que en llama.cpp se lee desde SSD sin ocupar VRAM. Los expertos enrutados concentran 32,2B de los 34,5B pesos sobre los que se mide el bit-width, por lo que dominan el presupuesto de tamano.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, fases de RLHF o DPO): no disponible. La innovacion tecnica documentada corresponde al proceso de cuantizacion post-entrenamiento. GSQ (Gumbel-Softmax Quantization) aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits. RCO (Riemannian Constrained Optimization) reformula la restriccion de presupuesto como una variedad riemanniana suave en espacio logit, permitiendo optimizar directamente sobre la perdida de tarea con cumplimiento exacto del presupuesto y sin hiperparametros especificos de restriccion. La asignacion se hace por capa (no por experto, algo que GGUF no puede expresar), separando las proyecciones gate/up de la proyeccion down. El embedding de tokens se mantiene en BF16 en todas las variantes.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text: el pipeline declarado es multimodal (entrada de imagen y texto).
- Capacidad de contexto extremadamente largo: hasta 1M tokens, adecuada para documentos completos o repositorios de codigo.
- Razonamiento con modo thinking: la model card del ecosistema Qwen4 emplea etiquetas think para separar el razonamiento interno de la respuesta final.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque es habitual en la familia Qwen4.
- Capacidades multilingues: no disponible el listado concreto de idiomas.
- Despliegue en llama.cpp con soporte nativo de la arquitectura Qwen4 y de la tabla n-gram externa.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un monorepo o una base de codigo extensa y responder preguntas transversales sobre arquitectura, dependencias o deuda tecnica sin trocear el contenido.
- Asistente de documentacion tecnica: procesar manuales, RFCs y especificaciones completas en una sola pasada para generar resumenes, indices o respuestas citadas, aprovechando la ventana de contexto y el modo thinking para razonamiento trazable.
- Inferencia en estacion de trabajo con GPU de consumo: la variante IQ2_S ocupa 11,88 GB en GPU, por lo que cabe en tarjetas de 16 GB o 24 GB (RTX 4080, 4090) dejando margen para el contexto, algo inviable con los pesos BF16.
- Procesamiento multimodal de documentos: al ser image-text-to-text, sirve para extraer y razonar sobre diagramas, capturas de pantalla o paginas escaneadas combinadas con texto largo.
- Backend de agentes con tool calling: desplegado con llama.cpp en un servidor con una o dos GPU, el modelo puede orquestar flujos de varios pasos con contexto largo entre llamadas, aunque el soporte de herramientas debe validarse en la practica.
- Prototipado e investigacion en cuantizacion: los cuatro niveles de bpw permiten estudiar la curva calidad/tamano de un mismo modelo y comparar la cuantizacion no uniforme GSQ-RCO frente a cuantizaciones uniformes estandar.
- Despliegue con presupuesto de VRAM ajustado: la separacion de la tabla n-gram en SSD y del embedding de tokens en memoria de sistema reduce la VRAM efectiva necesaria frente a un GGUF convencional del mismo tamano.

## Benchmarks y rendimiento

La model card referencia graficas comparativas del modelo base frente a las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6, pero los valores numericos no estan incluidos en la informacion proporcionada.

| Benchmark | Modelo base | IQ2_S | Q2_K_XL | IQ3_XXS | IQ3_S |
|---|---|---|---|---|---|
| AIME25 | no disponible | no disponible | no disponible | no disponible | no disponible |
| GPQA-Diamond | no disponible | no disponible | no disponible | no disponible | no disponible |
| LiveCodeBench v6 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM en GPU por variante (pesos en GPU, sin contar contexto): IQ2_S 11,88 GB; Q2_K_XL 12,96 GB; IQ3_XXS e IQ3_S por encima de 13 GB (valores exactos no incluidos en el fragmento disponible).
- Embedding de tokens: 1,02 GB, mantenido en BF16 en todas las variantes.
- Tabla n-gram: fichero separado de 20B parametros en BF16 o Q8_0; llama.cpp la lee desde SSD y no consume VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para las variantes IQ2_S y Q2_K_XL; A100 40/80 GB o H100 para IQ3_XXS e IQ3_S con contextos largos.
- Cabe en GPU de consumo: si, al menos las variantes de 2,75 y 3,00 bpw en tarjetas de 16 GB o mas, con margen limitado para KV cache.
- Opciones de despliegue: llama.cpp (soporte nativo de Qwen4 y de la tabla n-gram externa); otros runners GGUF como Ollama no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B | 3B | 1M | BF16 | Apache 2.0 |
| Este modelo (GSQ-RCO GGUF) | 35B | 3B | 1M | 2,75-3,50 bpw no uniforme | Apache 2.0 |
| Cuantizaciones GGUF uniformes de Qwen4-35B-A3B | 35B | 3B | 1M | bpw uniforme por tensor | Apache 2.0 |
| Alternativas de otro fabricante con MoE y contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es frente al checkpoint BF16 (que requiere del orden de 70 GB solo en pesos) y frente a cuantizaciones GGUF uniformes del mismo modelo: la propuesta GSQ-RCO asigna precision por tensor segun sensibilidad, lo que segun los autores reduce la perdida de calidad a 2-3 bits. No se dispone de datos de benchmarks ni de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado a 2,75-3,50 bits: se espera degradacion medible frente al BF16, especialmente en tareas de razonamiento y codigo; los valores exactos no estan disponibles.
- La asignacion de cuantizacion es por capa y no por experto, limitacion impuesta por el formato GGUF que puede dejar expertos poco frecuentes con menos precision de la optima.
- La tabla n-gram debe colocarse manualmente junto al fichero del modelo con el nombre exacto `-00002-of-00002.gguf`; un error de nombre o una version incompatible de llama.cpp impide la carga.
- El soporte de la arquitectura Qwen4 y de la tabla n-gram depende de la version de llama.cpp; versiones antiguas no cargaran el modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente amplificado por la cuantizacion agresiva.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera de los idiomas principales del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los metodos GSQ/RCO por separado.
- Este repositorio es un fork independiente de nokkela-ai; para produccion conviene contrastar con el repositorio original de ISTA-DASLab y verificar la integridad de los ficheros.
- Los datos de parametros de Hugging Face (20,48B en safetensors) no coinciden con los 35B declarados en la model card; probablemente reflejan solo una parte de los tensores, pero conviene tenerlo en cuenta al planificar recursos.

## Enlaces

- Repositorio Hugging Face (este fork): https://huggingface.co/nokkela-ai/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio original de cuantizaciones: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
