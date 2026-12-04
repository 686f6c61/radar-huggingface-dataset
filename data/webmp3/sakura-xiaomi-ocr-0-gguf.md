# webmp3/Sakura-Xiaomi-OCR-0-GGUF

## Resumen

Sakura-Xiaomi-OCR-0-GGUF es una cuantizacion comunitaria en formato GGUF del modelo xiaomi-research/Xiaomi-OCR-0, un modelo multimodal orientado a reconocimiento optico de caracteres (OCR) desarrollado por Xiaomi Research. La cuantizacion la firma el usuario webmp3 bajo la etiqueta "Sakura" y no constituye un lanzamiento oficial del autor original. El modelo base emplea la arquitectura identificada como `qwen35` y cuenta con 752.393.024 parametros totales, lo que lo situa en la gama de modelos compactos aptos para hardware de consumo.

La relevancia de esta publicacion radica en que reduce el peso del modelo desde los 1,5 GB del BF16 GGUF de origen hasta 0,4 GB en Q2_K y 0,8 GB en Q8_0, manteniendo una fidelidad de prediccion medida frente al original. Incluye ademas un proyector de vision (`mmproj-bf16.gguf`) que habilita la entrada de imagenes, si bien el autor advierte que la entrada de imagen no ha sido probada en esta release. Esta pensado para despliegues locales con llama.cpp, LM Studio u Ollama, y para integrarse en pipelines mediante una API compatible con OpenAI.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial. El modelo soporta ingles y chino, los dos idiomas declarados en la model card, y esta orientado a tareas de extraccion de texto a partir de imagenes y documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (transformer multimodal con proyector de vision) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 8192`) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector de vision en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia `qwen35`, con 752 millones de parametros, que combina un codificador de vision con un modelo de lenguaje para realizar OCR y descripcion de imagenes. La cuantizacion Sakura parte del fichero `Xiaomi-OCR-0.BF16.gguf` publicado en el repositorio prithivMLmods/Xiaomi-OCR-0-GGUF y aplica cuantizacion con matriz de importancia (imatrix) calculada sobre un texto de calibracion fijo. El proyector de vision se copia sin modificar desde el repositorio de origen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La model card de la cuantizacion solo documenta el proceso de cuantizacion, los hashes SHA-256 de los ficheros y las mediciones de perplejidad y divergencia KL frente al BF16 de referencia. La innovacion tecnica destacable de esta release es precisamente el uso de imatrix para preservar la calidad en cuantizaciones agresivas, con ratios de perplejidad cercanos a 1 en Q4_K_M y superiores.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes, segun el proposito declarado del modelo base.
- Descripcion de imagenes mediante el proyector de vision `Xiaomi-OCR-0.mmproj-bf16.gguf` (no probado en esta release).
- Generacion de texto conversacional en ingles y chino.
- Compatibilidad con endpoints tipo OpenAI a traves de `llama-server`.
- Ejecucion local en llama.cpp, LM Studio y Ollama con builds que soporten la arquitectura `qwen35`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede extraer texto de imagenes de facturas, formularios o paginas escaneadas, y su tamano reducido permite ejecutarlo en un portatil sin GPU dedicada con la cuantizacion Q4_K_M de 0,5 GB.
- Procesamiento por lotes de imagenes en servidor: con `llama-server` y la API compatible con OpenAI en `http://127.0.0.1:8080/v1`, se puede integrar en un pipeline que reciba imagenes y devuelva el texto reconocido, usando Q8_0 para maximizar fidelidad.
- Extraccion de texto en aplicaciones de escritorio: al caber en 0,4-0,8 GB, se puede empaquetar con Ollama (`ollama run hf.co/webmp3/Sakura-Xiaomi-OCR-0-GGUF:Q4_K_M`) dentro de una herramienta de captura de pantalla que transcriba el contenido visible.
- Traduccion asistida de documentos entre ingles y chino: el modelo cubre ambos idiomas, por lo que puede emplearse para transcribir y contextualizar documentos bilingues en un flujo de preprocesamiento.
- Prototipado rapido de funciones OCR en investigación: investigadores que necesiten comparar resultados de OCR sin depender de servicios en la nube pueden desplegar la cuantizacion Q6_K (0,6 GB) en local y medir la calidad frente al BF16.
- Entornos con recursos limitados o air-gapped: la cuantizacion Q2_K de 0,4 GB permite ejecutar OCR en maquinas sin conexion y con poca memoria, a costa de una mayor divergencia respecto al original (ratio de perplejidad 1,2946).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye mediciones de fidelidad de la cuantizacion frente al BF16 de origen sobre dos textos de dominio publico (*Pride and Prejudice* en ingles y *Hongloumeng* en chino, 64 ventanas de 512 tokens):

| Cuantizacion | Perplejidad | Ratio frente al origen | Divergencia KL media | Mismo token top |
|---|---:|---:|---:|---:|
| Q2_K | 215.302 | 1.2946 ± 0.0200 | 0.42767 | 54,46 % |
| Q3_K_M | 169.899 | 1.0216 ± 0.0086 | 0.12704 | 72,68 % |
| Q4_K_M | 171.040 | 1.0285 ± 0.0047 | 0.03562 | 84,94 % |
| Q5_K_M | 170.568 | 1.0256 ± 0.0026 | 0.01284 | 90,62 % |
| Q6_K | 167.774 | 1.0092 ± 0.0020 | 0.00802 | 92,52 % |
| Q8_0 | 167.696 | 1.0087 ± 0.0009 | 0.00134 | 97,08 % |

El BF16 de referencia obtiene una perplejidad de 166.304 en ese mismo texto. Estas cifras miden la concordancia con el modelo original, no la calidad en tareas de OCR.

## Requisitos de hardware

- VRAM estimada: entre 0,4 GB (Q2_K) y 0,8 GB (Q8_0) para los pesos, mas el proyector de vision de 0,2 GB si se usa entrada de imagen. Con overhead de contexto, un presupuesto de 2-4 GB de memoria es suficiente.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090). Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en todas las cuantizaciones; Q2_K y Q4_K_M funcionan incluso en equipos con 8 GB de RAM en modo CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), LM Studio, Ollama. Requiere una build que soporte la arquitectura `qwen35`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo se situa en la categoria de modelos multimodales compactos (menos de 1000 millones de parametros) con licencia Apache 2.0 y pesos en GGUF, pero no se han publicado cifras de MMLU, OCR-Bench u otras que permitan contrastarlo con modelos de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Sakura-Xiaomi-OCR-0-GGUF | 752 M | no disponible | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion comunitaria no oficial; el autor original no la respalda ni la ha validado.
- La entrada de imagen no ha sido probada en esta release, segun la propia model card.
- La cuantizacion Q2_K presenta una divergencia notable (ratio de perplejidad 1,2946 y solo 54,46 % de coincidencia en el token top); no se recomienda para produccion.
- Las mediciones de fidelidad se limitan a dos textos de dominio publico y no permiten extrapolar la calidad a tareas de OCR ni a otros idiomas.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada, aunque es esperable en modelos de este tamano.
- Requiere builds recientes de llama.cpp, LM Studio u Ollama con soporte para la arquitectura `qwen35`; versiones antiguas fallaran al cargar el modelo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y atribucion del modelo base xiaomi-research/Xiaomi-OCR-0 antes de desplegarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Xiaomi-OCR-0-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Repositorio GGUF de origen: https://huggingface.co/prithivMLmods/Xiaomi-OCR-0-GGUF
- Model card del commit de referencia: https://huggingface.co/prithivMLmods/Xiaomi-OCR-0-GGUF/blob/7bbfa072e0f3d70ac722e26fbccef5b9f64b7121/README.md
