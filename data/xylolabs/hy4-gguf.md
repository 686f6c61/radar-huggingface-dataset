# Xylolabs/Hy4-GGUF

## Resumen

Hy4 es un modelo multimodal de tipo image-text-to-text desarrollado por Tencent, con 769.907.408.797 parámetros totales según los pesos en safetensors del modelo base. La versión aquí descrita, Xylolabs/Hy4-GGUF, es una conversión a formato GGUF y cuantización del modelo original tencent/Hy4, publicada por Xylolabs para permitir la inferencia con llama.cpp en hardware muy diverso, desde estaciones de trabajo con GPUs consumer hasta clústeres de ocho aceleradores.

El modelo emplea una arquitectura de mezcla de expertos (MoE) y procesa tanto texto como imágenes, lo que lo sitúa en la categoría de modelos fundacionales multimodales de gran escala. Su relevancia actual radica en que la conversión GGUF hace accesible un modelo de casi 770.000 millones de parámetros en entornos donde el despliegue en precisión completa sería inviable, ofreciendo cuantizaciones desde Q8_0 (818,5 GB) hasta IQ2_XXS (219,4 GB), con métricas de divergencia KL y acuerdo top-1 frente al modelo BF16 publicadas por el autor de la conversión.

La ficha se centra en la versión GGUF, aunque se indican los datos del modelo base cuando están disponibles. La licencia es la Tencent Hy License, versión 1.0, y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 769.907.408.797 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens en configuraciones de 8 x H200 o 8 x B200; 512K en Mac Studio M5 Ultra de 512 GB; 256K en 2 x H200, 4 x H200 y B300; 64K en Mac Studio M5 Ultra de 256 GB y 4 x B200; 32K en configuraciones de 48-192 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ3_S, IQ2_XXS; proyector visual en BF16 y Q8_0; imatrix en dos variantes |
| Idiomas soportados | en, zh |
| Licencia | Tencent Hy License, Version 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | GGUF (multiparte, 13 partes por cuantización); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4 es un transformer multimodal con arquitectura de mezcla de expertos, según los tags del repositorio (moe, multimodal). Procesa entradas de imagen y texto y genera texto (pipeline image-text-to-text). La conversión GGUF incluye un proyector visual independiente (mmproj) en BF16 (2,7 GB) o Q8_0 (1,6 GB), lo que confirma la separación entre el codificador visual y el modelo de lenguaje.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La conversión de Xylolabs emplea matrices de importancia (imatrix) para guiar la cuantización, con dos variantes: Hy4.imatrix.gguf y Hy4.imatrix.ub12288.gguf, ambas de 2,4 GB. El soporte en llama.cpp requiere el PR #32517 hasta su fusión, y se advierte de que un ubatch superior a 8192 puede producir salidas incorrectas en esa compilación.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja (--jinja).
- Comprensión de imágenes y texto combinados (image-text-to-text): descripción, respuesta a preguntas sobre imágenes y razonamiento visual.
- Razonamiento y generación de código: no se documenta explícitamente en la model card, pero es esperable en un modelo fundacional de este tamaño; no disponible como dato confirmado.
- Soporte multilingüe limitado a inglés y chino.
- Despliegue en llama.cpp con llama-cli y llama-server, compatible con endpoints.
- Inferencia con offload de expertos a RAM del sistema (--n-cpu-moe), lo que permite ejecutar el modelo en configuraciones con menos VRAM que el tamaño del archivo.
- Cuantizaciones de muy baja precisión (IQ2_XXS) para hardware con memoria unificada o clústeres modestos.

## Casos de uso

- Asistente multimodal en local para estaciones de trabajo con Mac Studio M5 Ultra de 512 GB: ejecutar Hy4-IQ3_S con 512K de contexto permite analizar documentos extensos con imágenes intercaladas sin salir del equipo.
- Análisis de documentos técnicos con figuras: el modelo puede responder preguntas sobre diagramas, capturas y tablas en inglés o chino, adecuado para equipos de investigación que trabajan con documentación bilingüe.
- Servicio de atención al cliente bilingüe (en/zh): con llama-server y una ventana de 32K en una H100, se pueden gestionar conversaciones multi-turno con historial largo e imágenes adjuntas de productos.
- Procesamiento por lotes de imágenes y texto en clústeres de 4 x H200 con Q4_K_M y 256K de contexto: clasificación y resumen de grandes volúmenes de material visual con contexto suficiente para múltiples elementos por petición.
- Investigación en cuantización: las métricas de divergencia KL y acuerdo top-1 publicadas permiten estudiar el impacto de la cuantización en un MoE multimodal de gran escala, comparando Q8_0, Q6_K, Q4_K_M, IQ3_S e IQ2_XXS.
- Prototipado en hardware consumer de gama alta: aunque una RTX 4090 de 24 GB no puede alojar el modelo, configuraciones con offload de expertos a RAM y una GPU de 32-96 GB permiten experimentar con 32K de contexto.
- Evaluación de modelos fundacionales en entornos air-gapped: al ser GGUF y ejecutarse con llama.cpp, puede desplegarse sin conexión en infraestructuras con requisitos de soberanía de datos.

## Benchmarks y rendimiento

El autor de la conversión publica métricas de fidelidad frente al modelo BF16 (divergencia KL media y acuerdo top-1) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 818,5 GB | 0,0373 | 94,6% | 0,1187 | 93,3% | 0,0173 | 96,0% |
| Q6_K | 638,3 GB | 0,0431 | 93,8% | 0,1235 | 92,8% | 0,0188 | 95,5% |
| Q4_K_M | 464,1 GB | 0,0920 | 90,8% | 0,1590 | 91,3% | 0,0408 | 93,8% |
| IQ3_S | 328,0 GB | 0,3237 | 82,8% | 0,2851 | 87,3% | 0,1535 | 88,1% |
| IQ2_XXS | 219,4 GB | 0,8881 | 70,1% | 0,5610 | 80,7% | 0,4522 | 80,3% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el tamaño del archivo GGUF es el mínimo de memoria para los pesos; Q8_0 requiere 818,5 GB, Q4_K_M 464,1 GB e IQ2_XXS 219,4 GB, más overhead de contexto y caché KV.
- GPU recomendadas: H100 (80 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB), RTX PRO 6000 Blackwell (96 GB); clústeres de 2, 4 u 8 GPUs para cuantizaciones mayores.
- Consumer GPU: una RTX 4090 o RTX 3090 de 24 GB no puede alojar el modelo (la tabla del autor indica "none"). Una RTX 5090 de 32 GB solo permite offload con 32K de contexto; una RTX 6000 Ada o 2 x 24 GB permiten offload con 32K.
- Memoria unificada: Mac Studio M5 Ultra de 256 GB ejecuta IQ2_XXS con 64K (requiere elevar el límite de memoria GPU de macOS); la de 512 GB ejecuta IQ3_S con 512K. DGX Spark (128 GB) y Mac Studio M5 Max (128 GB) no pueden alojar ninguna cuantización según la tabla.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con el PR #32517; offload de expertos con --n-cpu-moe 78 para mantener los pesos de expertos en RAM del sistema.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, la versión GGUF de Hy4 se distingue por su escala (769.907 millones de parámetros totales), su naturaleza multimodal MoE y su licencia específica de Tencent, frente a otros modelos abiertos de menor tamaño que sí caben en GPUs consumer.

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Hy4 (esta ficha, GGUF) | 769.907.408.797 | hasta 1M según hardware | Tencent Hy License 1.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está garantizado ni documentado.
- Licencia: Tencent Hy License, Version 1.0; es una licencia "other" que debe revisarse antes de cualquier uso comercial, ya que puede imponer restricciones adicionales a las de una licencia permisiva estándar.
- Cuantización agresiva: IQ2_XXS muestra un acuerdo top-1 de solo 70,1% en WikiText-2 y una divergencia KL de 0,8881, lo que indica degradación notable de la fidelidad; IQ3_S también pierde precisión de forma apreciable (82,8% top-1 en WikiText-2).
- Soporte incompleto en llama.cpp: requiere el PR #32517 hasta su fusión; un ubatch superior a 8192 puede producir salidas incorrectas.
- Riesgo de alucinación: no documentado en la información disponible, pero inherente a los modelos generativos de gran escala; se recomienda validación en producción.
- Sesgos: no documentados en la información disponible.
- Requisitos de hardware extremos: incluso la cuantización más pequeña (219,4 GB) exige memoria unificada de gama alta o clústeres multi-GPU; no es viable en GPUs consumer de 24 GB.
- El repositorio ocupa 2.477,3 GB, lo que implica costes de almacenamiento y descarga considerables.
- No se documentan parámetros activos del MoE, lo que dificulta estimar el coste computacional real por token.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy4-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4
- Licencia: https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/LICENSE
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32517
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy4-GGUF/blob/main/BENCHMARKS.md
