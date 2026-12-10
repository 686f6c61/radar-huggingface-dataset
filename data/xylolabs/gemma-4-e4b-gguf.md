# Xylolabs/gemma-4-E4B-GGUF

## Resumen

Gemma 4 E4B es un modelo multimodal de Google DeepMind publicado bajo licencia Apache 2.0, capaz de procesar texto e imagen (y audio en esta variante E4B) y generar texto. Forma parte de la familia Gemma 4, que incluye cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B) con arquitecturas densas y Mixture-of-Experts, y una ventana de contexto de hasta 256K tokens con soporte para mas de 140 idiomas.

La ficha que nos ocupa, Xylolabs/gemma-4-E4B-GGUF, es una conversion a formato GGUF de los pesos de google/gemma-4-E4B para su uso con llama.cpp, con cuantizacion Q4_K_M y Q4_K_M-proj8. La conversion omite las torres de vision y audio del modelo original, por lo que el resultado es un modelo de texto puro, etiquetado como base-model (no instruction-tuned): se le debe proporcionar un prefijo de texto para que lo continue.

Su relevancia practica es que reduce un modelo de 7.518.069.290 parametros a un fichero de 5.1 GB que cabe holgadamente en GPUs consumer de 24 GB y permite contexto de 128K con llama.cpp. Incluye calibracion imatrix y ficheros mmproj separados (BF16 y Q8_0) para quien quiera recuperar la entrada multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio) en el modelo base; la conversion GGUF elimina las torres de vision y audio |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que E4B sea MoE) |
| Longitud de contexto | 128K tokens en la configuracion GGUF recomendada; el modelo base soporta hasta 256K |
| Tipos de cuantizacion | Q4_K_M y Q4_K_M-proj8 (imatrix); mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko (segun metadatos del repo); el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo original en safetensors |
| Tamano del repo | 12.0 GB |
| Ficheros principales | gemma-4-E4B-Q4_K_M.gguf (5.126 GB), gemma-4-E4B-Q4_K_M-proj8.gguf (5.328 GB), imatrix (3.95 MB), mmproj BF16 (0.992 GB), mmproj Q8_0 (0.560 GB) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B es un transformer multimodal de Google DeepMind que procesa texto e imagen (y audio en las variantes E2B, E4B y 12B) y genera texto. La familia Gemma 4 combina arquitecturas densas y Mixture-of-Experts, con variantes preentrenadas e instruction-tuned. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La aportacion de Xylolabs es exclusivamente de conversion y cuantizacion: transforma los pesos a GGUF para llama.cpp, omite las torres de vision y audio del modelo original y aplica calibracion imatrix sobre Q4_K_M. La variante proj8 anade retencion completa en F32 de los embeddings por capa y mejoras en las proyecciones. Se proporcionan ficheros mmproj separados para reincorporar la entrada multimodal mediante llama-mtmd-cli.

## Capacidades

- Generacion de texto por continuacion de prefijo (modelo base, no instruccional): requiere un prompt de texto y produce continuacion, sin plantilla de chat.
- Entrada multimodal (imagen y audio) si se carga el fichero mmproj correspondiente con llama-mtmd-cli; la conversion GGUF por si sola es solo texto.
- Soporte multilingue declarado por el modelo base en mas de 140 idiomas; los metadatos del repo GGUF solo listan en y ko.
- Razonamiento, codigo y matematicas: el modelo base esta disenado para estas tareas segun su model card, aunque al ser base-model no incluye alineamiento conversacional.
- Tool calling y function calling: no disponible en la informacion proporcionada para esta conversion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Contexto largo de hasta 128K tokens en la configuracion GGUF recomendada.

## Casos de uso

- Continuacion de texto especializada: al ser un base-model, se puede afinar o utilizar para completar documentacion tecnica, articulos o corpus de dominio proporcionando un prefijo claro y controlando la longitud de generacion con llama-completion.
- Generacion de codigo en local: con 5.1 GB en Q4_K_M cabe en una RTX 4090 y permite autocompletar fragmentos de codigo o generar tests en un pipeline de desarrollo sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Analisis de imagenes con mmproj: cargando mmproj-gemma-4-E4B-Q8_0.gguf con llama-mtmd-cli se puede describir o extraer texto de capturas, diagramas o fotografias en entornos sin GPU de datacenter.
- Transcripcion y analisis de audio con mmproj: la variante E4B del modelo base admite audio, por lo que con el proyector adecuado se pueden procesar notas de voz o reuniones.
- Despliegue en estaciones de trabajo y equipos Apple Silicon: el modelo cabe en Mac Studio con memoria unificada y permite inferencia local para prototipos, investigacion y entornos con requisitos de privacidad.
- Base para fine-tuning y experimentacion: al ser un base-model con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado en dominios concretos y para comparar el impacto de la cuantizacion frente a BF16.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de cuantizacion frente a los pesos BF16 del propio modelo, medidas sobre WikiText-2 y un conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M-proj8 | 5.328 GB | 0.018954 | 93.765% | 0.017435 | 94.500% | 7/7 |
| Q4_K_M | 5.126 GB | 0.027166 | 92.505% | 0.024118 | 93.578% | 7/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 5.1 GB para Q4_K_M y 5.3 GB para Q4_K_M-proj8, mas el espacio de cache KV necesario para el contexto elegido; con 128K tokens el consumo crece de forma significativa.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para contexto de 128K; RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB) y B200 (192 GB) segun la tabla del autor.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 8-12 GB para contextos moderados; el autor valida 24 GB para 128K.
- Equipos Apple Silicon y unificados: Mac Studio M5 Max y M5 Ultra (128-512 GB) y DGX Spark (128 GB unificados).
- Opciones de despliegue: llama.cpp (build cd959bae o posterior), con llama-completion para texto y llama-mtmd-cli para multimodal. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/gemma-4-E4B-GGUF | 7.518 M | 128K (GGUF) / 256K base | GGUF Q4_K_M | Apache 2.0 | Base-model, sin torres de vision ni audio en el fichero principal |
| google/gemma-4-E4B | 7.518 M | 256K | safetensors | Apache 2.0 | Modelo original multimodal completo, requiere framework compatible |
| Q4_K_M-proj8 (mismo repo) | 7.518 M | 128K | GGUF Q4_K_M-proj8 | Apache 2.0 | Variante con mejor fidelidad (KL 0.0190 frente a 0.0272) a cambio de 0.2 GB mas |

No se dispone de datos de benchmarks de capacidad ni de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no responde a instrucciones ni mantiene formato de chat; hay que darle un prefijo para continuar.
- La conversion GGUF omite las torres de vision y audio; para multimodal hay que cargar los ficheros mmproj con llama-mtmd-cli.
- Los metadatos del repo solo declaran en y ko, aunque el modelo base afirma soporte para mas de 140 idiomas; el rendimiento real en castellano no esta verificado.
- Riesgo de alucinacion y de continuaciones no deseadas propio de un base-model sin alineamiento.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y las condiciones de Google DeepMind para Gemma 4.
- Requiere un build concreto de llama.cpp (cd959bae o posterior); versiones anteriores pueden no cargar los ficheros.
- El contexto de 128K con Q4_K_M consume VRAM adicional por la cache KV; en GPUs de 24 GB hay que vigilar el total.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- GitHub de Google Gemma: https://github.com/google-gemma
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF/blob/main/BENCHMARKS.md
