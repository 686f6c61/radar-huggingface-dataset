# RagingGirlAI/HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon

## Resumen

HexaDragon-32GB es una cuantizacion GGUF Q4_K_M de Swift-Qwen4-35B-A3B-LiberShift, un modelo MoE de la familia Qwen4 con capacidad de vision, publicado por RagingGirlAI. El objetivo declarado es ejecutar un modelo de 35.000 millones de parametros totales (unos 55.500 millones segun los metadatos del Hub) en ordenadores con 32 GB de memoria, incluidos portatiles ARM64 con Snapdragon X, combinando CPU, NPU y GPU.

El paquete se reparte en cuatro ficheros GGUF: el modelo principal (20,5 GB), una tabla de n-gramas de 11,5 GB que se mantiene en SSD con `--lazy-mode on`, un proyector de vision en Q8_0 (0,6 GB) y un modelo borrador MTP en Q4_K (1,1 GB) para decodificacion especulativa. La cuantizacion se genero con una receta de mejora recursiva (`RSI-80`) heredada de otra variante del mismo autor, con tabla de importancia imatrix.

Es relevante porque documenta con detalle un flujo de inferencia local de un MoE multimodal en hardware ARM64 de consumo, con licencia Apache 2.0 pero sin salvaguardas (variante abliterada y uncensored), lo que exige evaluacion previa antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`), con modulo MTP de decodificacion especulativa y proyector de vision |
| Parametros totales | 55.518.065.792 segun metadatos del Hub; la nomenclatura del modelo indica 35B-A3B |
| Parametros activos | ~3B (indicado en el nombre del modelo, no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens en el ejemplo de lanzamiento (`-c 32768`) |
| Tipos de cuantizacion | Q4_K_M para el modelo principal y el borrador MTP (Q4_K); Q8_0 para el proyector de vision; cuantizacion con imatrix |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en shards, para llama.cpp b13489 o superior |

## Arquitectura y entrenamiento

Se trata de una cuantizacion de Swift-Qwen4-35B-A3B-LiberShift de akumaburn, a su vez derivado de Swift-Qwen4-35B-A3B de UkisAI. La arquitectura es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con modalidad imagen-texto mediante un proyector de vision independiente (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`). Incluye un modulo MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa con `--spec-type draft-mtp`.

No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni metodo de alineacion (RLHF, DPO). La model card indica que la variante procede de un proceso de abliteracion y es uncensored, por lo que no lleva salvaguardas. La receta de cuantizacion, denominada `RSI-80` (recursive self-improvement), fue generada por un agente que construye, mide y ajusta cada iteracion; segun el autor, dicha receta se tomo de la variante Chiseled del mismo modelo y solo se verifico brevemente en esta version.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos (tags `conversational`, `moe`).
- Procesamiento de imagenes: el pipeline del Hub es `image-text-to-text` y se incluye proyector de vision.
- Generacion de codigo y matemeticas: no confirmado explicitamente en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion facilitada.
- Soporte de agentes: el autor plantea su uso con agentes de codigo (OpenCode, Claude Code, Codex) mediante un prompt de instalacion, no como capacidad declarada del modelo.
- Multilingue: ingles y chino.
- Decodificacion especulativa asistida por el modulo MTP incluido.
- Variante sin censura y abliterada: rechaza menos peticiones, pero sin filtros de seguridad.

## Casos de uso

- Asistente de codigo local en portatil Snapdragon X: el modelo corre con llama-server en 32 GB de RAM, dejando la tabla de n-gramas en SSD, y puede conectarse a un agente de codigo para tareas de edicion y refactorizacion.
- Analisis de capturas y diagramas tecnicos: el proyector de vision Q8_0 permite pasar imagenes junto al texto y obtener descripciones o explicaciones en local, sin enviar datos a un servicio externo.
- Prototipado de agentes sobre ARM64: el modulo MTP acelera la generacion en respuestas largas, adecuado para bucles de multiples pasos donde la latencia por token es critica.
- Investigacion en modelos sin censura: util para estudios sobre comportamiento de modelos abliterados y alineacion, dado el caracter uncensored declarado y la licencia Apache 2.0.
- Generacion de texto bilingue ingles-chino en entornos de desarrollo: tareas de traduccion tecnica, resumenes y documentacion en ambos idiomas dentro de la ventana de 32.768 tokens.
- Experimentacion con despliegue hibrido CPU+NPU+GPU: los directorios `engine-omarchy` y `engine-windows` incluyen el motor HexaDragon, pensado para verificar reparto de carga entre unidades de un Snapdragon X.
- Evaluacion de tecnicas de cuantizacion: la tabla de n-gramas externa y el modelo borrador MTP permiten medir el impacto de la decodificacion especulativa sobre throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones completas realizadas sobre la variante Chiseled (`HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon`), pero no aporta cifras.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 33,7 GB en total para el paquete completo (20,5 GB modelo principal + 11,5 GB tabla de n-gramas + 0,6 GB proyector + 1,1 GB borrador MTP), antes de contar el contexto KV. Con `--lazy-mode on` la tabla de n-gramas permanece en SSD, reduciendo la residencia en memoria en 11,5 GB.
- Dispositivos de referencia: Snapdragon X de 32 GB (Linux/Omarchy); motor de Windows probado en Snapdragon X2 Elite Extreme de 48 GB.
- GPU: el motor HexaDragon usa CPU, NPU y GPU de forma conjunta; no se especifican modelos de GPU discretas compatibles.
- Consumo en GPU en tarjeta grafica: no disponible.
- Opciones de despliegue: `llama-server` de llama.cpp b13489 o superior; motor HexaDragon (`engine-omarchy`, `engine-windows`); ToRc como alternativa recomendada por el autor; soporte de llama.cpp estandar para el resto de plataformas.
- Latencia y throughput: no disponibles de forma cuantitativa; el autor recomienda el motor HexaDragon para las mediciones de referencia y advierte que no es apto para produccion.
- Para equipos con 16 GB existe la variante `HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HexaDragon-32GB Swift-Qwen4-35B-A3B-LiberShift | ~55,5B (35B-A3B) | 32.768 (ejemplo) | Apache 2.0 | GGUF en HF | Cuantizacion Q4_K_M con n-gramas y MTP, orientada a Snapdragon |
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift | no disponible | no disponible | no disponible | HF | Modelo base, sin cuantizar para 32 GB |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | HF | Version previa de la familia |
| RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | no disponible | no disponible | Apache 2.0 (segun model card) | GGUF en HF | Variante con RSI completo y mediciones de referencia |
| RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon | no disponible | no disponible | Apache 2.0 (segun model card) | GGUF en HF | Variante para 16 GB de memoria |

## Limitaciones y advertencias

- Sesgos: no hay documentacion sobre sesgos; al ser un modelo abliterated y uncensored, la probabilidad de respuestas ofensivas o sesgadas es mayor que en la version alineada.
- Alucinacion: el propio autor advierte que las respuestas pueden ser incorrectas, ofensivas o daninas, y no hay datos de evaluacion que lo cuantifiquen.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta documentado.
- Licencia: Apache 2.0 permite uso comercial, pero el autor indica que el modelo se ofrece solo con fines de investigacion y su variante sin salvaguardas responsabiliza al usuario.
- Verificacion limitada de la cuantizacion: la receta `RSI-80` se importo de otra variante y, segun la model card, se comprobo solo brevemente.
- Dependencia de la tabla de n-gramas: si no se usa `--lazy-mode on`, 11,5 GB adicionales ocupan RAM, lo que puede impedir la carga en equipos de 32 GB.
- Produccion: el motor HexaDragon de referencia no esta recomendado para produccion; para entornos productivos el autor sugiere ToRc u otras alternativas.
- Requisito de version: llama.cpp b13489 o superior.
- Contexto limitado a 32.768 tokens en la configuracion de ejemplo, insuficiente para tareas de documentos extensos.
- Sin resultados publicados de benchmarks que permitan validar la calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon
- Modelo base: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo original de la familia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante con RSI completo: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Variante de 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon
- Motor ToRc: https://github.com/Rendeverance/ToRc
- Omarchy: https://omarchy.org
- Perfil del colaborador (Reddit): https://www.reddit.com/user/strawgodargument/
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/LICENSE
- Avisos y creditos: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/NOTICE
