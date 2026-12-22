# OSMIA1/OPO-IA-Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

OPO-IA-Qwen4-35B-A3B-GSQ-RCO-GGUF es un reempaquetado en formato GGUF de cuantizaciones no uniformes del modelo Qwen4-35B-A3B, un mixto de expertos (MoE) disperso de 35.000 millones de parametros con 3.000 millones activos por token. La cuantizacion original fue producida por el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria (ISTA) mediante dos tecnicas: GSQ (Gumbel-Softmax Quantization) para cuantizacion escalar de baja precision y RCO (Riemannian Constrained Optimization) para asignar un tipo de cuantizacion distinto a cada tensor bajo una restriccion de tamano total.

El modelo base Qwen4-35B-A3B combina atencion lineal Gated DeltaNet y atencion dispersa Qwen Sparse Attention en 40 capas, con 256 expertos enrutados por capa (8 activos) mas un experto compartido, y una ventana de contexto de 1M de tokens. Incluye ademas una tabla de embeddings de n-gramas de 20.000 millones de parametros. El interes practico de esta publicacion es que permite ejecutar un MoE de 35B con ventanas de contexto muy largas en hardware de consumo, reduciendo el peso por parametro hasta 2,75 bits sin recurrir a cuantizacion vectorial.

La ficha se centra en el modelo cuantizado y en los artefactos publicados por OSMIA1, que es un re-upload del repositorio original de IST-DASLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso hibrido: 40 capas con 30 de atencion lineal Gated DeltaNet y 10 de Qwen Sparse Attention (patron 3:1) |
| Parametros totales | 35B (34,5B medidos para el bit-width; 32,2B en expertos enrutados) + 20B de embedding de n-gramas separado |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50), Q3_K_XXS (3,00), Q3_K (3,50), Q3_K_XL (4,00), Q4_K_S (4,50); tipos escalares Q2_0, Q2_K, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards `-00001-of-00002.gguf` y sucesivos) |

Metadatos adicionales del Hub: 20.480.458.752 parametros en los pesos completos, tamano del repositorio 194,9 GB, 2146 descargas, 0 likes, creado y actualizado el 21 de diciembre de 2026. Pipeline declarado: `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 35B parametros con 3B activos. De las 40 capas, 30 emplean Gated DeltaNet (atencion lineal con estado recurrente) y 10 emplean Qwen Sparse Attention, intercaladas en un patron de tres capas lineales seguidas de una dispersa. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido. La ventana de contexto alcanza 1M de tokens. El modelo incorpora un embedding de n-gramas de 20B parametros que se distribuye como archivo aparte; llama.cpp mantiene el embedding de tokens en memoria del sistema y lee la tabla de n-gramas desde SSD, por lo que ninguno de los dos ocupa VRAM.

El proceso de cuantizacion es la innovacion tecnica principal. GSQ (paper arXiv:2604.18556) es un metodo de cuantizacion escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits. RCO (paper arXiv:2605.00649) asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto total de tamano, reformulando la restriccion como una variedad riemanniana suave en espacio de logits que permite optimizacion por gradiente sobre la perdida de tarea con cumplimiento exacto del presupuesto. La asignacion es por capa (no por experto, que GGUF no puede expresar), separando las proyecciones gate, up y down. El embedding de tokens se mantiene en BF16 en todas las builds. No se dispone de datos sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general en un modelo de 35B con solo 3B activos por token.
- Procesamiento de imagen y texto: el pipeline declarado en el Hub es `image-text-to-text`.
- Ventana de contexto de 1M tokens, adecuada para documentos largos, repositorios de codigo completos y conversaciones multi-turno extensas.
- Razonamiento matematico y generacion de codigo, evaluados en los benchmarks publicados (AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1, DeepSWE 1.1).
- Ejecucion en llama.cpp con soporte nativo de Qwen4, incluyendo gestion del embedding de n-gramas fuera de VRAM.
- Capacidad de despliegue en el motor Strata, recomendado por los autores para cargas con alta concurrencia usando las builds escalares.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Analisis de repositorios completos**: con 1M de tokens de contexto, el modelo puede ingerir un repositorio mediano completo y responder preguntas sobre arquitectura, dependencias o localizacion de bugs sin necesidad de recuperacion externa. La naturaleza MoE con 3B activos mantiene el coste de inferencia bajo pese al tamano total.
- **Asistente de codigo en local**: las builds Q3_K (3,50 bpw) caben en GPUs de consumo de 24 GB con cuantizacion adicional del estado KV; el modelo puede integrarse en editores y flujos de CI/CD para revision de codigo, generacion de tests y explicacion de cambios.
- **Procesamiento de documentos extensos con imagen**: el pipeline `image-text-to-text` permite extraer informacion de PDFs escaneados, informes con graficos o capturas de pantalla junto con texto largo, aprovechando la ventana de 1M tokens para mantener el documento completo en contexto.
- **Agentes multi-paso**: el modelo puede encadenar razonamiento y llamadas a herramientas en tareas de varios pasos (busqueda, ejecucion de codigo, verificacion) siempre que el runtime GGUF exponga tool calling; la evaluacion en Terminal-Bench 2.1 y DeepSWE 1.1 sugiere capacidad para tareas de agente sobre terminal y entornos de desarrollo.
- **Atencion al cliente con historial largo**: conversaciones multi-turno con contexto de hasta 1M tokens permiten mantener el historial completo de un cliente, incluyendo documentos adjuntos y transcripciones, sin truncado ni resumenes agresivos.
- **Despliegue en servidores con VRAM limitada**: las builds IQ2_S (2,75 bpw) e IQ3_XXS (3,25 bpw) reducen el peso a un rango que permite ejecutar el modelo en una sola GPU de 24 GB o incluso en configuraciones con offload parcial a RAM, manteniendo calidad util segun los benchmarks publicados.
- **Evaluacion de tecnicas de cuantizacion**: el repositorio sirve como referencia reproducible para investigadores que quieran comparar GSQ/RCO frente a cuantizacion uniforme en un MoE de gran escala con contexto largo.

## Benchmarks y rendimiento

Los autores publican graficas comparando el modelo base con las builds GSQ-RCO en AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1 (las builds IQ en las cinco pruebas, las escalares en cuatro). No se proporcionan valores numericos en la informacion disponible, solo la afirmacion de que no hay diferencia significativa entre Q3_K y las builds mayores Q3_K_XL y Q4_K_S.

| Benchmark | Modelo base | IQ2_S | IQ3_S | Q3_K | Q4_K_S |
|---|---|---|---|---|---|
| AIME25 | No disponible | No disponible | No disponible | No disponible | No disponible |
| GPQA-Diamond | No disponible | No disponible | No disponible | No disponible | No disponible |
| LiveCodeBench v6 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Terminal-Bench 2.1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| DeepSWE 1.1 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados numericos de benchmarks en la informacion disponible; las graficas del repositorio no incluyen cifras en el texto extraido.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita. Como referencia, un MoE de 35B a 3,50 bpw ocupa aproximadamente 15-16 GB de pesos; a 2,75 bpw, unos 12 GB. El embedding de tokens (BF16) y la tabla de n-gramas (BF16 o Q8_0) no consumen VRAM en llama.cpp, ya que se leen desde memoria del sistema y SSD respectivamente.
- **GPU recomendadas**: no disponibles en la informacion proporcionada. Por tamano de pesos, las builds Q3_K y superiores encajan en GPUs de 24 GB (RTX 4090, RTX 3090, A10G); las builds IQ2_S e IQ3_XXS podrian caber en GPUs de 16 GB con contexto reducido.
- **Cabe en GPU de consumo**: si, en GPUs de 24 GB con las builds Q3_K o inferiores; en 16 GB con las builds IQ y contexto moderado.
- **Opciones de despliegue**: llama.cpp (soporte nativo de Qwen4, con lectura de la tabla de n-gramas desde SSD), y el motor Strata recomendado por los autores para cargas con alta concurrencia con las builds escalares. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OPO-IA-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | 1M | Apache 2.0 | GGUF | Hub de Hugging Face, 2146 descargas |
| Qwen4-35B-A3B (base) | 35B / 3B | 1M | Apache 2.0 | safetensors (formato no confirmado en la informacion) | Hub de Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | 1M | Apache 2.0 | GGUF | Hub de Hugging Face (repositorio original) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles. El modelo base Qwen4-35B-A3B no documenta sesgos en la informacion proporcionada.
- **Riesgo de alucinacion**: no cuantificado en la informacion disponible; como todo LLM de generacion, requiere verificacion en tareas factuales.
- **Limitaciones de idioma**: los idiomas soportados no estan declarados en los metadatos del Hub; la evaluacion se limita a benchmarks en ingles (AIME25, GPQA, LiveCodeBench, Terminal-Bench, DeepSWE).
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios. El re-upload de OSMIA1 mantiene la licencia del original.
- **Caveats de produccion**: las builds IQ requieren kernels especificos de llama.cpp para los tipos IQ2_S, IQ3_XXS, IQ3_S e IQ4_XS; las builds escalares son mas portables. La asignacion de cuantizacion es por capa y no por experto, lo que limita la granularidad de la optimizacion. El embedding de n-gramas es un archivo separado que debe descargarse y referenciarse correctamente; si falta o la ruta es incorrecta, el modelo no cargara o producira salidas degradadas. El repositorio ocupa 194,9 GB, por lo que la descarga completa de todas las builds requiere espacio considerable.
- **Re-upload**: este repositorio es un re-upload del original de IST-DASLab; conviene verificar que los archivos coinciden con el repositorio fuente antes de confiar en ellos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio original de IST-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
- Discord del autor: https://discord.gg/hKrYsatX9X
