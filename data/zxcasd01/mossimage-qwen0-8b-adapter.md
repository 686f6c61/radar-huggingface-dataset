# zxcAsD01/MossImage-Qwen0.8b-Adapter

## Resumen

MossImage-Qwen0.8b-Adapter es un adaptador multimodal ligero publicado por el usuario zxcAsD01 que actúa como puente entre el modelo de lenguaje Qwen/Qwen3.5-0.8B y la familia de modelos de difusion para generacion de imagenes MOSS-Image (OpenMOSS-Team/MOSS-Image-SFT y OpenMOSS-Team/MOSS-Image-Base). Concretamente, extrae las representaciones internas de ocho capas del backbone Qwen3.5-0.8B, las normaliza y las concatena en una secuencia de 8192 dimensiones, y las proyecta al espacio de condicionamiento de 4096 dimensiones que esperan los modelos MOSS-Image.

El adaptador se distribuye unicamente como pesos (model.safetensors, 128 MB en bfloat16) y contiene 67,12 millones de parametros, repartidos en dos proyecciones lineales (text_proj y vision_proj) de 8192 a 4096 con sesgo. Su principal aportacion practica es reducir el coste del codificador de MOSS-Image: frente a los aproximadamente 17 GB de VRAM que requiere el codificador nativo de 9B, este adaptador junto con Qwen3.5-0.8B ocupa unos 2,2 GB, lo que permite ejecutar la inferencia con text_encoder=None en hardware mas modesto.

La relevancia del proyecto reside en que mantiene la compatibilidad exacta con la interfaz de MOSS-Image (mismo tokenizador Qwen3.5, misma plantilla de chat con thinking habilitado y los mismos tensores prompt_embeds y prompt_attention_mask), de modo que puede sustituir al codificador original sin modificar el pipeline de difusion. El repositorio no incluye scripts de codigo independientes, solo pesos, configuracion y documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de proyeccion lineal sobre representaciones internas de Qwen3.5-0.8B (8 capas concatenadas, 8192D -> 4096D) |
| Parametros totales | 67.117.056 (67,12 M) en el adaptador; el backbone Qwen/Qwen3.5-0.8B se carga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Qwen3.5-0.8B, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El adaptador no es un modelo generativo autonomo, sino un modulo de proyeccion que se inserta entre el backbone Qwen3.5-0.8B y el pipeline de difusion MOSS-Image. Toma las activaciones ocultas de las capas 4, 8, 12, 16, 18, 20, 22 y 24 (indexadas desde 1) del backbone, aplica a cada una una normalizacion RMS sin parametros y las concatena a lo largo de la dimension del modelo para formar un tensor [B, S, 8192]. Sobre esa representacion actuan dos proyecciones lineales independientes: text_proj (8192 -> 4096) para los tokens de texto y vision_proj (8192 -> 4096) para los tokens de vision, enrutadas automaticamente cuando el token coincide con image_token_id = 248056. La salida es un tensor prompt_embeds de forma [1, S, 4096] en bfloat16 acompanado de prompt_attention_mask booleano.

La informacion proporcionada no detalla el proceso de entrenamiento del adaptador: no se indica el numero de tokens, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se describe la funcion de perdida ni el regimen de congelacion de capas. Lo unico documentado es que el backbone debe ser la version Chat/Instruct de Qwen3.5-0.8B con ViT nativo, y no la version Base, y que la plantilla de chat se aplica con add_generation_prompt=True y thinking habilitado para mantener la compatibilidad con MOSS-Image.

## Capacidades

- Generacion de condicionamiento para difusion texto-a-imagen: produce prompt_embeds y prompt_attention_mask compatibles con MOSS-Image-SFT y MOSS-Image-Base.
- Enrutamiento dual de modalidades: separa tokens de texto y tokens de vision mediante text_proj y vision_proj, activando la ruta de vision cuando el token es image_token_id = 248056.
- Soporte de prompts en lenguaje natural, renderizado de texto multilingue y layouts espaciales descritos en JSON, segun la model card.
- Entrada multimodal con imagenes de referencia: acepta listas de imagenes RGB junto con el prompt de texto.
- Compatibilidad directa con el tokenizador y la plantilla de chat de Qwen3.5, incluida la etiqueta de pensamiento (thinking) activada.
- No es un modelo de chat ni de generacion de texto por si mismo: no tiene capacidades autonomas de razonamiento, codigo, matematicas ni tool calling; su funcion es exclusivamente de codificacion de prompts para el pipeline de difusion.

## Casos de uso

- Generacion de imagenes texto-a-imagen en entornos con VRAM limitada: el adaptador permite sustituir el codificador nativo de 9B de MOSS-Image por Qwen3.5-0.8B mas este adaptador, reduciendo el consumo del codificador de unos 17 GB a unos 2,2 GB y habilitando la inferencia con text_encoder=None en GPUs de gama media.
- Renderizado de texto dentro de imagenes: gracias a la compatibilidad con el tokenizador Qwen3.5 y a la ruta de texto de text_proj, se pueden generar carteles, rotulos o interfaces con texto legible en varios idiomas.
- Composicion espacial mediante prompts JSON: el adaptador acepta descripciones de layout en JSON que se traducen en condicionamiento de 4096D, util para generar escenas con objetos colocados en posiciones concretas.
- Edicion o generacion condicionada por imagen de referencia: la ruta vision_proj permite pasar imagenes RGB junto al prompt para tareas de image-to-image o guiado visual dentro de MOSS-Image.
- Prototipado rapido de pipelines de difusion en investigacion: al mantener exactamente la interfaz prompt_embeds y prompt_attention_mask del codificador nativo, se puede intercambiar el codificador sin reescribir el pipeline, lo que facilita experimentos comparativos entre codificadores de distinto tamano.
- Despliegue en entornos de desarrollo con una sola GPU consumer: la combinacion Qwen3.5-0.8B + adaptador (unos 2,2 GB) deja mas presupuesto de VRAM para el modelo de difusion, lo que permite ejecutar MOSS-Image en tarjetas de 12-16 GB.
- Integracion en servicios de generacion de imagenes bajo licencia permisiva: tanto el adaptador como el backbone se distribuyen con licencia Apache 2.0, lo que facilita su uso en productos comerciales siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada del adaptador: 128 MB en bfloat16 para los pesos; en la practica, el consumo relevante es el del conjunto adaptador mas backbone Qwen3.5-0.8B, que la model card cifra en unos 2,2 GB de VRAM para el codificador completo.
- Comparacion con el codificador nativo: el codificador de 9B de MOSS-Image requiere aproximadamente 17 GB, frente a los 2,2 GB de esta combinacion, una reduccion de en torno al 87 %.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el perfil de memoria, la combinacion cabe en GPUs consumer de gama media-alta (12-16 GB) y en GPUs de datacenter como A100 o H100, aunque el presupuesto total dependera del modelo de difusion MOSS-Image que se ejecute en paralelo.
- Opciones de despliegue: la model card proporciona un ejemplo en PyTorch con transformers (>=5.3), diffusers (>=0.38), safetensors, huggingface_hub y Pillow; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MossImage-Qwen0.8b-Adapter | Adaptador de proyeccion para MOSS-Image | 67,12 M (adaptador) + 0,8 B (backbone) | no disponible | Apache 2.0 | Hugging Face (zxcAsD01) |
| Codificador nativo de MOSS-Image (9B) | Codificador multimodal de MOSS-Image | 9 B (aproximado, segun la model card) | no disponible | no disponible | Incluido en OpenMOSS-Team/MOSS-Image-SFT y MOSS-Image-Base |
| Qwen/Qwen3.5-0.8B | Modelo de lenguaje multimodal base | 0,8 B | no disponible | no disponible | Hugging Face |

La comparativa se limita a estas tres referencias porque la informacion proporcionada no incluye otros adaptadores equivalentes. La diferencia clave frente al codificador nativo de 9B es el consumo de VRAM (2,2 GB frente a unos 17 GB) manteniendo la misma interfaz de condicionamiento; frente a Qwen3.5-0.8B por si solo, el adaptador anade la proyeccion al espacio de 4096D que exige MOSS-Image.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el backbone Qwen3.5-0.8B y sin el pipeline MOSS-Image no produce ninguna salida util.
- Dependencia estricta de la version del backbone: la model card advierte explicitamente de que debe usarse la version Chat/Instruct de Qwen3.5-0.8B y no la version Base; usar la variante incorrecta puede degradar o invalidar el condicionamiento.
- Dependencia de versiones de librerias: el ejemplo requiere transformers >= 5.3 y diffusers >= 0.38, lo que puede complicar la integracion en entornos con versiones antiguas.
- El repositorio solo contiene pesos y configuracion, sin scripts de codigo independientes; el usuario debe implementar la clase del adaptador y el cargador a partir del ejemplo de la model card.
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos ni evaluaciones de fidelidad; al heredar el comportamiento del backbone y del modelo de difusion, los sesgos de ambos se propagan a la salida.
- Idiomas soportados: no disponibles en la ficha; aunque la model card menciona renderizado de texto multilingue, no se enumeran los idiomas cubiertos.
- Longitud de contexto: no disponible; el limite vendra determinado por el backbone Qwen3.5-0.8B y por el pipeline de difusion.
- Adopcion muy baja: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria ni soporte documentado mas alla de la model card.
- Licencia: Apache 2.0 para el adaptador, pero conviene verificar por separado las licencias del backbone Qwen3.5-0.8B y de los modelos MOSS-Image antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/zxcAsD01/MossImage-Qwen0.8b-Adapter
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Pipeline MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Pipeline MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
