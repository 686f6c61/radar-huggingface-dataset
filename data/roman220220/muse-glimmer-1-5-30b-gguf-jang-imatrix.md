# roman220220/Muse-Glimmer-1.5-30B-GGUF-jang-imatrix

## Resumen
Muse-Glimmer-1.5-30B-GGUF-jang-imatrix es una conversion cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de Meta, preparada por el usuario de Hugging Face roman220220 (IPSupport LLC). El modelo base es un modelo de imagen-texto a texto de aproximadamente 27.850 millones de parametros de peso completo, pensado para ejecucion local con llama.cpp y runtimes compatibles como LLMTray. Su propuesta principal es ofrecer variantes mas pequenas que el Q4_K oficial de Meta (15,7 GB), dirigidas a GPUs de 16 GB de VRAM, junto con un codificador de vision (mmproj) cuantizado a 8 bits.

El repositorio no repite el GGUF de Meta, ya que el modelo se entreno con destilacion con conocimiento de cuantizacion (QAD) y sus pesos Q4_K son los pesos entrenados. En su lugar, contiene re-cuantizaciones selectivas de las capas MLP a IQ3_S e IQ3_XXS manteniendo el resto de tensores (atencion, embeddings y cabeza de salida) byte a byte como los entreno Meta, ademas de una matriz de importancia (imatrix) para builds propios.

Es relevante ahora porque permite ejecutar un modelo multimodal de cerca de 28.000 millones de parametros en equipos consumer de 16 GB de VRAM, con degradaciones medidas de perplejidad del 2,2 % al 5,8 % segun la variante, y con capacidad de vision en imagenes y video verificada en pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + torre de vision); detalles exactos no disponibles |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (pesos originales de Meta), IQ3_S (upgate y mlp), IQ3_XXS (upgate), mmproj Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF para vision |

## Arquitectura y entrenamiento
Se trata de una conversion derivada de meta-models/Muse-Glimmer-1.5-30B-INT4, un modelo de imagen-texto a texto con torre de vision. Segun la model card, Meta entreno Muse Glimmer 1.5 en 4 bits mediante destilacion con conocimiento de cuantizacion, y el repositorio oficial meta-models/Muse-Glimmer-1.5-30B-GGUF almacena esos pesos entrenados sin perdida como Q4_K (15,7 GB). La torre de vision en BF16 procede de la release BF16, y el adaptador y la proyeccion vision-texto del release INT4, ya que Meta entreno esa proyeccion con el modelo de lenguaje de 4 bits. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Las re-cuantizaciones se generaron con `llama-quantize --allow-requantize --pure Q4_K` sobre el Q4_K de Meta, aplicando overrides `--tensor-type` solo a las capas MLP. La matriz de importancia se calculo sobre el Q4_K de Meta con 200 x 1024 tokens de wikitext-2 train (sin codigo, porque el archivo de calibracion tenia codigo despues del wikitext, mas alla de los 200 chunks). El mmproj Q8_0 se convirtio desde la torre de vision del release BF16. El autor senala que en MLX una version de 8 bits de la torre BF16 produjo caracteristicas de imagen mas cercanas a la torre sin cuantizar que la torre PTQ de Meta (coseno 0,998-0,9995 frente a 0,953-0,992 en tres imagenes de prueba), pero que el mmproj Q8_0 de este repositorio no se midio de esa forma, solo se comprobo en respuestas.

## Capacidades
- Generacion de texto conversacional en formato chat (requiere `--jinja` en llama.cpp).
- Comprension de imagenes y video (pipeline image-text-to-text) mediante el mmproj Q8_0.
- Transcripcion de texto en imagenes: el autor reporto transcripcion exacta de dos imagenes sinteticas de texto (1400x300 y 360x1100) tanto con el Q4_K de Meta como con IQ3_S-mlp usando este mmproj.
- Descripcion de imagenes: el autor reporto descripcion correcta de una fotografia.
- Comprension de video: en un video de prueba de 12 segundos con tres escenas de colores y una palabra cada una, devolvio las escenas en orden con colores, palabras y tiempos de inicio, igual que el mmproj de Meta.
- Compatibilidad con API compatible con OpenAI a traves de runtimes como LLMTray.
- Soporte de decodificacion especulativa con el drafter DFlash de Meta: el autor indica que existe en el repositorio de Meta, pero no se probo con estos archivos.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso
- Ejecucion local en GPU de 16 GB: las variantes IQ3_S (12,93-13,85 GB) e IQ3_XXS (12,28 GB) permiten cargar un modelo de casi 28.000 millones de parametros con contexto en tarjetas de 16 GB, donde el Q4_K oficial (15,7 GB) no deja espacio para la ventana de contexto.
- Asistente multimodal de escritorio: con llama-server y el mmproj Q8_0 se puede levantar un servidor local compatible con OpenAI que acepte imagenes y video, integrable en aplicaciones de escritorio sin enviar datos a la nube.
- Digitalizacion de documentos y capturas: el modelo transcribe texto presente en imagenes (verificado en imagenes sinteticas), lo que sirve para extraer texto de capturas, carteles o documentos escaneados en un flujo local.
- Analisis de video corto: la capacidad verificada de enumerar escenas, colores, palabras y tiempos de inicio en un clip de 12 segundos lo hace apto para resumenes rapidos de clips locales.
- Prototipado y evaluacion de modelos multimodales: la inclusion de la imatrix (27 MB) permite a desarrolladores generar sus propias cuantizaciones reproducibles sin recalcular la matriz de importancia.
- Despliegue en macOS via MLX: el autor publica un hermano MLX (roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang) para LLMTray en macOS, cubriendo equipos Apple Silicon.
- Uso como backend de agentes de codigo locales: la model card menciona integracion con IPSupport Code y LLMTray para servir una API compatible con OpenAI a agentes de programacion, aunque no se documentan benchmarks de codigo.

## Benchmarks y rendimiento
El autor publica mediciones de llama-perplexity sobre 40 x 1024 tokens comparando cada variante con el Q4_K de Meta (el modelo entrenado):

| Archivo | PPL vs Q4_K (wikitext / codigo) | Divergencia KL (wikitext / codigo) | Mismo token top (wikitext / codigo) |
|---|---|---|---|
| IQ3_S-upgate | +2,2 % / +2,2 % | 0,028 / 0,029 | 93,4 % / 95,8 % |
| IQ3_S-mlp | +3,3 % / +3,7 % | 0,043 / 0,046 | 91,6 % / 94,5 % |
| IQ3_XXS-mlp | +4,3 % / +5,8 % | 0,061 / 0,067 | 90,0 % / 93,4 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: IQ3_S-upgate 13,85 GB; IQ3_S-mlp 12,93 GB; IQ3_XXS-mlp 12,28 GB; Q4_K oficial de Meta 15,7 GB. A ello hay que sumar el mmproj Q8_0 (2,06 GB) si se usa vision y el espacio para la ventana de contexto.
- GPU recomendadas: el autor orienta las variantes pequenas a GPUs de 16 GB; el Q4_K de Meta y la ejecucion completa encajan en GPUs de 24 GB o superiores. No se indican modelos concretos como A100, H100 o RTX 4090.
- Consumer GPU: si cabe en GPUs de 16 GB (por ejemplo, clase RTX 4060 Ti 16 GB o RTX 5080, aunque el autor no nombra modelos especificos) con las variantes IQ3.
- Opciones de despliegue: llama.cpp (llama-server, llama-quantize), LLMTray para Windows (x64 y ARM64) y macOS, y Ollama (la model card menciona "ollama / llama.cpp" como formato GGUF). vLLM y TGI no se mencionan.
- Comando de ejemplo del autor: `llama-server -m Muse-Glimmer-1.5-30B-IQ3_S-mlp.gguf --mmproj mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf -ngl 99 --jinja -fa on`.
- Requisito de version: llama.cpp con soporte de vision de Muse Glimmer 1.5 (PR #35153, diciembre de 2026) y `--jinja` para la plantilla de chat.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (IQ3_S-mlp / IQ3_XXS-mlp) | 27.854.794.240 | no disponible | IQ3_S / IQ3_XXS en MLP + Q4_K en el resto | Apache 2.0 | Hugging Face, 41,2 GB de repo, 4.558 descargas |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | mismos pesos | no disponible | Q4_K (15,7 GB) | Apache 2.0 | Repositorio oficial de Meta |
| roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang | mismos pesos | no disponible | MLX | Apache 2.0 | Hugging Face (macOS/Apple Silicon) |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | mismos pesos | no disponible | INT4 | Apache 2.0 | Repositorio base de Meta |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- Es una conversion de terceros: IPSupport LLC no entreno el modelo y lo distribuye "tal cual", sin garantia expresa o implicita, sin responsabilidad sobre contenidos, salidas o danos derivados del uso.
- Las variantes IQ3_S e IQ3_XXS degradan la perplejidad entre un 2,2 % y un 5,8 % frente al Q4_K entrenado, con divergencia KL de hasta 0,067 y caida del token top hasta el 90,0 % en wikitext; no son equivalentes al modelo original.
- La matriz de importancia se calculo solo con wikitext-2 train (200 x 1024 tokens) y sin codigo, por lo que la calibracion puede estar sesgada hacia texto enciclopedico.
- El mmproj Q8_0 no se midio con la metrica de coseno contra la torre sin cuantizar; solo se verifico cualitativamente en respuestas (transcripcion, descripcion y video).
- La decodificacion especulativa con el drafter DFlash de Meta no se probo con estos archivos.
- Requiere una version reciente de llama.cpp (soporte de vision de Muse Glimmer 1.5, diciembre de 2026) y `--jinja`; versiones anteriores no funcionaran correctamente.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; conviene evaluarlo antes de usarlo en produccion.
- La ficha no documenta soporte de tool calling ni de agentes; no debe asumirse.
- Licencia Apache 2.0: permite uso comercial, pero al ser una obra derivada conviene conservar los avisos de licencia y atribucion del modelo base.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-GGUF-jang-imatrix
- Modelo base (INT4): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- GGUF oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Hermano MLX: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang
- LLMTray para Windows (repositorio): https://github.com/ipsupport-llc/llmtray-windows
- LLMTray (sitio): https://www.ipsupport.us/llmtray/
- LLMTray en Microsoft Store: https://apps.microsoft.com/detail/9NPT1456KS29
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- PR de llama.cpp con soporte de vision de Muse Glimmer 1.5: #35153 (diciembre de 2026)
