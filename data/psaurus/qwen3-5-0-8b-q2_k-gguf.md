# psaurus/Qwen3.5-0.8B-Q2_K-GGUF

## Resumen
`psaurus/Qwen3.5-0.8B-Q2_K-GGUF` es una cuantizacion en formato GGUF (tipo Q2_K) del modelo `Qwen/Qwen3.5-0.8B`, generada mediante el espacio GGUF-my-repo de ggml.ai a partir de llama.cpp. Se trata, por tanto, de un derivado de terceros y no del checkpoint oficial de Qwen: el autor del repositorio es `psaurus`, mientras que el modelo base pertenece a la familia Qwen3.5 de Alibaba.

El modelo base tiene 772.845.888 parametros (aproximadamente 0,77B) y esta etiquetado en el Hub con el pipeline `image-text-to-text`, lo que indica capacidades multimodales de entrada imagen y texto. La cuantizacion Q2_K reduce el peso del repositorio a unos 0,4 GB, lo que permite ejecutar el modelo en hardware muy modesto, incluida CPU, mediante llama.cpp.

Su relevancia practica radica en el binomio tamano minimo y multimodalidad: es un candidato para prototipos locales, entornos con recursos limitados y despliegues en el borde (edge) donde no es viable cargar modelos de mayor tamano. No obstante, al ser una cuantizacion de 2 bits, cabe esperar una degradacion notable de la calidad respecto al modelo original en punto flotante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es Qwen3.5; arquitectura concreta no detallada en la informacion) |
| Parametros totales | 772.845.888 (aproximadamente 0,77B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion (el ejemplo de servidor usa `-c 2048`) |
| Tipos de cuantizacion | Q2_K (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base `Qwen/Qwen3.5-0.8B` ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El pipeline declarado, `image-text-to-text`, sugiere un modelo multimodal capaz de procesar imagenes junto con texto, pero no se especifica el codificador visual ni el mecanismo de fusion.

Lo unico documentado es el proceso de cuantizacion: el checkpoint original se convirtio a GGUF mediante llama.cpp a traves del espacio GGUF-my-repo de ggml.ai, aplicando una cuantizacion de 2 bits con el esquema Q2_K. No se mencionan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.) en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Entrada multimodal imagen-texto segun el pipeline `image-text-to-text` declarado.
- Ejecucion local mediante llama.cpp (CLI y servidor).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (modo pensamiento, audio, etc.): no disponibles en la informacion.

## Casos de uso
- Prototipado local en CPU: gracias a sus 0,4 GB en Q2_K, el modelo puede ejecutarse con `llama-cli` o `llama-server` en portatiles sin GPU dedicada, util para validar flujos conversacionales antes de escalar a modelos mayores.
- Clasificacion y etiquetado de imagenes con texto asociado: el pipeline `image-text-to-text` permite generar descripciones o respuestas sobre imagenes en aplicaciones de bajo coste computacional.
- Asistente conversacional embebido en el borde: su tamano reducido facilita integrarlo en dispositivos con memoria limitada donde no cabe un modelo de varios miles de millones de parametros.
- Filtrado y preprocesado de datos: uso como modelo auxiliar para generar resumenes cortos o etiquetas en pipelines de datos antes de pasar a un modelo mayor.
- Educacion y experimentacion: ideal para aprender el flujo completo de cuantizacion GGUF y despliegue con llama.cpp sin requerir hardware de gama alta.
- Pruebas de integracion con servidores compatibles con la API de llama.cpp: el formato GGUF y el servidor `llama-server` permiten montar un endpoint local para pruebas de integracion de aplicaciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,4 GB de pesos en Q2_K; con overhead de contexto y buffers de llama.cpp, cabe en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluidas integradas) y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad GGUF, otros runners basados en llama.cpp; Ollama, vLLM o TGI no estan confirmados en la informacion para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion; al ser un modelo sub-1B en 2 bits, cabe esperar latencias bajas en CPU y muy bajas en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| psaurus/Qwen3.5-0.8B-Q2_K-GGUF | 0,77B | no disponible | GGUF Q2_K | Apache 2.0 | Cuantizacion de terceros, multimodal |
| Qwen/Qwen3.5-0.8B (base) | 0,77B | no disponible | safetensors (original) | Apache 2.0 | Checkpoint oficial, mayor calidad al no estar cuantizado a 2 bits |
| Otros modelos sub-1B GGUF | no disponible | no disponible | GGUF | variable | No se dispone de datos concretos en la informacion |

La comparativa se limita al modelo base oficial, del que este repositorio es una cuantizacion; no se han proporcionado datos de benchmarks ni de otros modelos comparables.

## Limitaciones y advertencias
- La cuantizacion Q2_K (2 bits) degrada de forma significativa la calidad respecto al modelo original; no es recomendable para tareas que exijan precision alta.
- Riesgo de alucinacion elevado por el tamano reducido del modelo (sub-1B) y la cuantizacion agresiva.
- No hay informacion sobre idiomas soportados; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada; el ejemplo del servidor usa 2048 tokens, pero no confirma el maximo real.
- Es un repositorio de terceros (`psaurus`), no oficial de Qwen; conviene verificar la integridad y procedencia antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribucion y avisos de la licencia.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en produccion sin validacion previa.
- El pipeline multimodal (`image-text-to-text`) esta declarado en metadatos, pero no se detalla el soporte real de vision en esta cuantizacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/psaurus/Qwen3.5-0.8B-Q2_K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
