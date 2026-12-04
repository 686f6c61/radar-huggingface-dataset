# Rosa-AI/Hips1.0-0.8B

## Resumen

Hips1.0-0.8B es un modelo de generacion de texto de 752 millones de parametros desarrollado por Rosa-AI, derivado del modelo base Qwen/Qwen3.5-0.8B mediante un proceso de ajuste propio bajo la libreria transformers. Se publica con el identificador `Rosa-AI/Hips1.0-0.8B` y una arquitectura personalizada (`rosa_hips`) que requiere codigo propio (`custom_code`) para su carga, lo que indica modificaciones estructurales o de configuracion respecto al modelo original.

El modelo se distribuye en formato safetensors con un repositorio de 4,5 GB, lo que sugiere pesos en precision alta (probablemente bf16/fp16) sin cuantizaciones oficiales publicadas. Su licencia es propietaria (`rosa-ai-proprietary`), lo que restringe el uso comercial sin autorizacion expresa del autor, y declara unicamente el idioma ingles entre sus capacidades.

Por su tamano reducido y su origen en la familia Qwen3.5, el modelo encaja en el segmento de modelos ligeros para inferencia en hardware de consumo, aunque la informacion publica disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni composicion del dataset de ajuste. La ficha se completa con los datos verificables y se marcan explicitamente como no disponibles aquellos que no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (tipo `rosa_hips`, requiere `custom_code`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; sin GGUF/AWQ/GPTQ oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | rosa-ai-proprietary |
| Formato de pesos | safetensors (repo de 4,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se publica bajo un tipo de arquitectura propio (`rosa_hips`) que obliga a cargar codigo personalizado desde el repositorio (`trust_remote_code=True` en transformers). No se especifica en la informacion disponible en que consiste dicha modificacion: podria tratarse de cambios en la configuracion de atencion, en las capas de salida o en el tokenizador, pero no hay documentacion publica que lo confirme.

No constan datos sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento extendido). Toda esta seccion debe considerarse no disponible a partir de la informacion publica del repositorio.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3.5-0.8B.
- Razonamiento basico y respuesta a instrucciones, segun las capacidades del modelo original (no verificadas de forma independiente para este ajuste).
- Generacion de codigo y tareas de matematicas simples, previsiblemente limitadas por el tamano de 0,8B parametros.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo ingles declarado; el resto de idiomas no estan soportados oficialmente.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Clasificacion y etiquetado de texto en ingles: el modelo puede emplearse para tareas de moderacion, categorizacion de tickets o extraccion de entidades en pipelines por lotes, donde su tamano reducido permite alto throughput en una sola GPU.
- Generacion de respuestas cortas en asistentes conversacionales: adecuado para chatbots de dominio acotado en ingles donde no se requiere contexto largo ni razonamiento complejo.
- Prototipado rapido de aplicaciones NLP: su tamano de 0,8B permite iterar en local con una unica GPU de consumo antes de escalar a modelos mayores.
- Resumen extractivo de documentos breves: util para condensar correos, notas o parrafos en ingles dentro de flujos automatizados.
- Generacion de codigo asistida en entornos con recursos limitados: puede integrarse como autocompletado o sugerencia de fragmentos en editores, aceptando las limitaciones propias de un modelo de 0,8B.
- Filtrado y preprocesado en pipelines RAG: uso como modelo auxiliar para reescritura de consultas o generacion de preguntas de clarificacion antes de invocar un modelo mayor.
- Educacion y experimentacion: base para estudiar ajustes finos y tecnicas de destilacion sobre la familia Qwen3.5 en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 1,5 GB para los pesos (752M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 2-3 GB con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,8-1 GB de pesos; en 4 bits, en torno a 0,4-0,5 GB. No obstante, no se publican cuantizaciones oficiales y el `custom_code` puede complicar la conversion.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). Cabe holgadamente en GPUs de consumo.
- Despliegue: transformers con `trust_remote_code=True` es la via soportada de forma nativa. vLLM, llama.cpp, Ollama y TGI no estan confirmados para este modelo debido al codigo personalizado y a la ausencia de pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rosa-AI/Hips1.0-0.8B | 752M | no disponible | Propietaria (rosa-ai-proprietary) | Hugging Face, requiere custom_code |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | no disponible en esta ficha | Segun licencia de Qwen | Hugging Face, transformers nativo |
| Llama 3.2 1B | 1,24B | 128K | Llama Community License | Hugging Face, amplio ecosistema |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms of Use | Hugging Face, transformers nativo |

La comparativa se limita a parametros, contexto y licencia porque no hay benchmarks publicados para Hips1.0-0.8B. Frente al modelo base, la diferencia principal es la licencia propietaria y la necesidad de codigo personalizado, lo que reduce la portabilidad. Frente a alternativas como Llama 3.2 1B o Gemma 2 2B, el modelo de Rosa-AI ofrece menor tamano pero un ecosistema de herramientas mucho mas restringido.

## Limitaciones y advertencias

- Licencia propietaria (`rosa-ai-proprietary`): el uso comercial requiere autorizacion expresa del titular; no es una licencia open source.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Requiere `trust_remote_code=True` con arquitectura personalizada (`rosa_hips`): implica ejecutar codigo del autor y complica la integracion con frameworks estandar (vLLM, llama.cpp, Ollama) y la conversion a GGUF.
- Riesgo de alucinacion elevado por el tamano reducido (0,8B) y por la ausencia de documentacion sobre el ajuste.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Longitud de contexto no documentada: no debe asumirse la del modelo base sin verificacion.
- Sin cuantizaciones oficiales ni benchmarks: dificil justificar su eleccion frente a alternativas con ecosistema y evaluacion publica.
- Actividad limitada en el repositorio (341 descargas, 3 likes): comunidad pequena, menor soporte y mantenimiento incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rosa-AI/Hips1.0-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Organizacion en Hugging Face: https://huggingface.co/Rosa-AI
