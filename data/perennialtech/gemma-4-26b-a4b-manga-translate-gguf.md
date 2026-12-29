# perennialtech/gemma-4-26b-a4b-manga-translate-gguf

## Resumen
`perennialtech/gemma-4-26b-a4b-manga-translate-gguf` es un ajuste fino del modelo `google/gemma-4-26B-A4B-it` (26 000 millones de parametros totales, 4 000 millones activos en arquitectura MoE) especializado en traducir paginas de manga y comic de japones, chino y coreano a ingles estadounidense. Lo publica el usuario de Hugging Face perennialtech y se distribuye en formato GGUF cuantizado Q4_0, pensado para explotarse en local a traves de `llama-server` y del cliente Koharu.

El modelo mantiene intactos el torre de vision y el proyector multimodal del modelo base; el ajuste se concentra en la tarea de translateccion estructurada: recibe la imagen completa de la pagina junto con segmentos OCR en JSON y devuelve un objeto JSON con las traducciones indexadas. Su relevancia actual reside en que ofrece traduccion trilingue de comics en GPU de consumo (RTX 3080, 10 GB de VRAM con offload de expertos MoE) con una latencia mediana de 2,00 s por pagina y sin fugas de texto fuente en la evaluacion publicada.

No esta pensado como modelo de chat general: la model card indica explicitamente que debe usarse con decodificacion voraz, sin modo de razonamiento y con esquema JSON estricto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), vision + texto (image-text-to-text) |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | ~4 B (segun model card: 26B total / 4B active) |
| Longitud de contexto | 8192 tokens en la configuracion de referencia (`-c 8192`); limite maximo del modelo base no disponible |
| Tipos de cuantizacion | Q4_0 GGUF con embeddings de tokens en Q6_K (658 tensores, 13,45 GiB); proyector multimodal BF16 (1,11 GiB) |
| Idiomas soportados | Ingles (en-US), japones, chino, coreano |
| Licencia | Apache 2.0 (enlaza a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (Q4_0) + `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, un checkpoint multimodal con arquitectura MoE de 26B parametros totales y 4B activos por token, entrenado con cuantizacion QAT q4_0. El ajuste fino realizado por perennialtech conserva integramente las capas de vision y el proyector multimodal del modelo base (el `mmproj` incluido es el BF16 original de `google/gemma-4-26B-A4B-it-qat-q4_0-gguf`). El export a GGUF usa cuantizacion Q4_0 para los pesos del transformer y Q6_K para los embeddings de tokens.

El modelo base es un ajuste instruccional con cuantizacion consciente (QAT), pero la model card no detalla la composicion del dataset de preentrenamiento del base, el numero de tokens utilizados ni si se aplicaron RLHF o DPO. Para el ajuste fino especifico de traduccion de manga no se publican tampoco el volumen de datos, la estrategia de alineacion ni el metodo de congelacion de capas; solo se reporta que el modelo esta especializado en traduccion de paginas de comic con contexto de capitulo y decodificacion sin razonamiento (etiquetas think desactivadas mediante `--reasoning off --reasoning-budget 0`). Como innovacion practica destaca el uso de decodificacion especulativa con el borrador MTP oficial de Google (`mtp-gemma-4-26B-A4B-it.gguf`), que acepta el 72,4 % de los tokens propuestos y reduce la latencia por pagina.

## Capacidades
- Traduccion de paginas de manga y comic de japones, chino y coreano a ingles estadounidense, tanto a nivel de pagina individual como con contexto de capitulo multipagina.
- Entrada multimodal: imagen completa de la pagina combinada con segmentos OCR estructurados en JSON.
- Salida JSON estricta con claves indexadas correspondientes a los segmentos de entrada, validable mediante `json_schema`.
- Manejo de casos especiales: paginas con un unico segmento, paginas solo de SFX, paginas de puntuacion y paginas con ruido de OCR (verificado en 30 paginas de estres).
- Decodificacion voraz sin razonamiento con temperatura 0 para maximizar la consistencia de la traduccion.
- Soporte de decodificacion especulativa (MTP draft) en `llama-server`.
- Sin soporte documentado de tool calling, function calling, agentes generales ni uso como asistente conversacional fuera del formato de traduccion.

## Casos de uso
- Traduccion de manga de escaneos locales en Koharu: el modelo se integra con el traductor `openai-compatible` de Koharu enviando la imagen de la pagina y los segmentos OCR en JSON, y devolviendo las traducciones indexadas; la inferencia corre en local con `llama-server` en una RTX 3080 en unos 2,00 s por pagina.
- Traduccion de capitulos con coherencia de contexto: la entrada admite el campo `context` con segmentos previos, lo que permite mantener consistencia terminologica y de nombres entre paginas consecutivas de un mismo capitulo.
- Traduccion de manga coreano y comic chino a ingles: el modelo esta evaluado sobre un conjunto trilingue (ja/zh/ko -> en-US) de 134 paginas y 1011 segmentos, con 0 fugas de texto fuente.
- Pipeline de localizacion automatizada en editoriales pequenas: el JSON de salida con segmentos indexados se puede mapear directamente a las cajas de texto del OCR para regenerar paginas traducidas sin intervencion manual.
- Postprocesado de OCR ruidoso: el modelo demuestra capacity para manejar paginas con ruido de OCR (6 paginas de estres con 0 fugas y 0 salidas vacias), lo que resulta util cuando el motor OCR no esta calibrado sobre tipografias de manga.
- Traduccion de SFX y onomatopeyas: se han probado 6 paginas con solo SFX sin fugas ni salidas vacias, por lo que el modelo puede emplearse especificamente en la capa de efectos de sonido cuando el flujo principal la trata por separado.
- Prototipos e investigacion sobre traduccion visual: al distribuirse en GGUF Q4_0 con 15,6 GB de repo y offload de expertos, se puede desplegar en estaciones de trabajo sin GPU de datacenter para comparar estrategias de prompting, decodificacion especulativa y politicas de contexto.

## Benchmarks y rendimiento
Evaluacion publicada por el autor sobre un conjunto de retencion trilingue separado por artista (134 paginas / 1011 segmentos OCR, 78 artistas no vistos, ja/zh/ko -> en-US) con `llama-server` sobre una NVIDIA GeForce RTX 3080:

| Metrica | Resultado | Notas |
|---|---|---|
| Barrido determinista en retencion (134 paginas / 1011 segmentos) | 132/134 conformes a esquema (98,5 %) | 0 fugas de texto fuente en 1011 segmentos |
| Estres de casos limite sin filtrar (30 paginas) | 0 fugas, 0 salidas vacias | 15 de un solo segmento, 6 solo SFX, 6 solo puntuacion, 3 con ruido de OCR |
| Calidad ciega (escala 1-5, 60 paginas / 48 artistas) | Alineacion 4,90 · Naturalidad 4,30 · Contexto 3,88 · Precision 3,58 | Evaluacion bidireccional contrabalanceada (93,3 % de acuerdo de intercambio, kappa = 0,88) |
| Rendimiento (RTX 3080 + MTP opcional) | 2,00 s mediana/pagina (2,24 s media) | 102,5 tok/s de decodificacion media (72,4 % de aceptacion MTP) |

No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor evalua exclusivamente la tarea de traduccion.

## Requisitos de hardware
- VRAM de referencia: el autor reporta ejecucion en una RTX 3080 con 10 GB de VRAM configurando offload de expertos MoE a RAM del sistema (`-ncmoe 30 --moe-cache-mib <MiB>`), manteniendo atencion, capas densas, cache KV y `mmproj` en GPU.
- Tamanos de fichero: 13,45 GiB el GGUF Q4_0 principal y 1,11 GiB el proyector BF16, sobre un repositorio de 15,6 GB.
- GPU recomendadas: tarjetas de consumo de 10-12 GB o superiores (RTX 3080, 4070 Ti, 4080, 4090) con offload de expertos; en GPU de datacenter (A100, H100) se pueden cargar mas capas MoE en VRAM, aunque no hay cifras publicadas de latencia para esas configuraciones.
- Despliegue: `llama-server` de llama.cpp como backend principal, con soporte de API compatible con OpenAI, decodificacion especulativa MTP (`--spec-type draft-mtp`) e imagenes con `--image-max-tokens 1120 --mtmd-batch-max-tokens 1280`. No se documentan otros runtimes (vLLM, TGI, Ollama) en la model card.
- Rendimiento observado: 102,5 tok/s de media en decodificacion con el borrador MTP oficial y aceptacion del 72,4 %; sin MTP no se publica cifra concreta.
- Nota de cuantizacion: cuantizar el proyector (por ejemplo a Q8_0) degrada la precision de texto visual y de escena; se recomienda usar el `mmproj` BF16 incluido.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| perennialtech/gemma-4-26b-a4b-manga-translate-gguf | 25,2 B totales / ~4 B activos | 8192 en configuracion de referencia | Traduccion de manga ja/zh/ko -> en-US con JSON estricto | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 26 B totales / 4 B activos | No disponible | Modelo instruccional multimodal generalista | Apache 2.0 | Pesos completos en Hugging Face |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | 26 B totales / 4 B activos | No disponible | Version GGUF sin ajuste de traduccion de manga | Apache 2.0 | GGUF en Hugging Face |

Frente al modelo base, la version de perennialtech gana en fidelidad de esquema JSON y en consistencia de tarea especifica, a cambio de perder versatilidad conversacional. Las cifras detalladas del modelo base en tareas generales no se han publicado en la informacion disponible. No se dispone de cifras comparativas con otros modelos especializados en traduccion de manga (por ejemplo, grandes modelos de traduccion de Vision-LLM lanzados por otros autores) en la documentacion proporcionada.

## Limitaciones y advertencias
- No es un modelo de proposito general: la model card advierte explicitamente que no esta pensado como chat general; usarlo como asistente conversacional puede degradar calidad y producir formatos inesperados.
- Requiere decodificacion voraz y sin razonamiento (`--temp 0 --reasoning off --reasoning-budget 0`): temperaturas distintas de cero degradan la consistencia de la traduccion.
- La cuantizacion del proyector multimodal degrada la precision visual; hay que usar el BF16 `mmproj` incluido.
- Para `json_schema` con `llama.cpp` es necesario aplicar sesgos de logits a `-inf` sobre los tokens 623, 885, 6791, 4119 y 11058 (tokens que terminan en comilla doble ASCII sin escapar) para evitar truncamientos prematuros de los valores de cadena.
- Riesgo de alucinacion y fuga de texto fuente: aunque la evaluacion reporta 0 fugas en 1011 segmentos y 0 en 30 paginas de estres, cualquier sistema en produccion debe validar schema JSON antes de publicar.
- Cobertura de idiomas limitada a ja, zh, ko hacia en-US; no se contemplan otros pares de traduccion ni idiomas intermedios.
- La evaluacion ciega muestra la precision como el eje mas debil (3,58 sobre 5) frente a alineacion (4,90); conviene revision humana en originales con tipografia compleja, ocultacion de texto o ruido de OCR intenso.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4 de Google: revisar `LICENSE` y `NOTICE` del repositorio para condiciones adicionales antes de uso comercial.
- Repositorio de reciente creacion (25 de diciembre de 2026) con 770 descargas y 0 likes en el momento de la consulta; el mantenimiento no esta garantizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/perennialtech/gemma-4-26b-a4b-manga-translate-gguf
- Modelo base (pesos sin cuantizar): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Modelo base en GGUF: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Cliente Koharu: https://github.com/perennialtech/koharu
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
