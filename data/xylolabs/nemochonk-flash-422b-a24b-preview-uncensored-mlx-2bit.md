# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit es una version cuantizada a 2 bits en formato MLX del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs el 18 de diciembre de 2026. El nombre indica una arquitectura de mezcla de expertos (MoE) con 422.000 millones de parametros totales y 24.000 millones de parametros activos por token, con capacidades de entrada imagen-texto y salida texto. El sufijo "Uncensored" y la etiqueta "abliterated" indican que se ha eliminado o reducido la capa de rechazo del modelo base.

La publicacion ocupa 125,4 GB en el repositorio y esta orientada a ejecucion local en hardware Apple Silicon mediante la libreria MLX. El acceso es restringido (gated): es necesario aceptar las condiciones de la licencia mistral-5-ecosystem-open-weight-license en Hugging Face para descargarlo. Con 452 descargas y 2 likes, es un modelo de nicho con traccion limitada en el momento de esta ficha.

Su relevancia practica radica en combinar un modelo de gran escala con cuantizacion agresiva a 2 bits para reducir el coste de memoria, a costa de una perdida de precision que el autor no documenta publicamente. La model card no aporta datos de entrenamiento, benchmarks ni evaluaciones de la version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag mistral_large5 y la nomenclatura MoE sugieren transformer con mezcla de expertos, sin confirmacion en la model card) |
| Parametros totales | 422.000 millones (segun el nombre del modelo; no verificado) |
| Parametros activos | 24.000 millones (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (formato MLX) |
| Idiomas soportados | no disponibles en la model card; los tags listan en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en la plataforma) |
| Formato de pesos | safetensors en formato MLX, cuantizacion 2-bit |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica detallada en la model card sobre la arquitectura interna del modelo base ni sobre la del modelo cuantizado. El identificador del modelo base (mistralai/NemoChonk-Flash-422B-A24B-Preview) y el tag mistral_large5 apuntan a un modelo de la familia Mistral de ultima generacion, con estructura de mezcla de expertos dado el ratio entre parametros totales y activos (422B/24B). No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras.

La modificacion realizada por Xylolabs consiste en cuantizar el modelo base a 2 bits en formato MLX (pensado para Apple Silicon) y aplicar ablacion de rechazo, segun las etiquetas "uncensored" y "abliterated". No se especifican el metodo de ablacion (por ejemplo, ortogonalizacion de direcciones de rechazo), los datos utilizados para el proceso ni las metricas de degradacion resultantes de la cuantizacion a 2 bits.

## Capacidades

- Generacion de texto en modo chat/multilingue.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text, por lo que el modelo acepta imagenes junto con texto.
- Conocimiento multilingue amplio segun los tags: mas de 40 idiomas listados, incluyendo espanol, frances, aleman, chino, arabe, hindi, tailandes o coreano.
- Modo "uncensored"/abliterated: el comportamiento de rechazo se ha reducido, lo que permite completar peticiones que el modelo base podria rechazar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible en la informacion proporcionada.
- Thinking mode, audio u otras capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta cuantizado a 2 bits en MLX, lo que permite ejecutarlo en equipos Mac con memoria unificada (segun el repositorio de 125,4 GB, se necesita un Mac con al menos 128 GB de RAM unificada o configuraciones con memoria ampliada), sin depender de GPUs de centro de datos.
- Prototipado de aplicaciones multimodales: el pipeline image-text-to-text permite construir demos de descripcion de imagenes, analisis de capturas o extraccion de texto de imagenes con un modelo conversacional grande.
- Investigacion sobre cuantizacion extrema: el modelo sirve como caso de estudio del impacto de la cuantizacion a 2 bits y de la ablacion de rechazo sobre un modelo de gran escala, permitiendo evaluar degradacion de calidad frente a la version en precision original.
- Chat multilingue de cobertura amplia: el soporte de mas de 40 idiomas permite usarlo en asistentes de demostracion para idiomas con menos recursos donde los modelos mas pequenos rinden peor.
- Generacion de contenido sin filtros de rechazo: por la ablacion aplicada, puede emplearse en tareas editoriales, creativas o de analisis de contenido sensible donde el modelo base rechazaria peticiones; debe revisarse la licencia antes de uso comercial.
- Evaluacion comparativa de cuantizaciones: combinado con la version de precision completa del modelo base, permite lanzar experimentos A/B de calidad percibida y precision en tareas de vision-lenguaje con presupuesto de memoria reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 125,4 GB. No se ha inferido una estimacion de VRAM a partir de ese tamano, conforme a la informacion disponible.
- Formato MLX: la ejecucion esta pensada para Apple Silicon (M-series) con memoria unificada. Para cargar pesos de 125,4 GB se necesita un equipo con al menos esa cantidad disponible en memoria unificada (configuraciones de 128 GB o superiores), aunque la cifra exacta de memoria operativa no esta documentada.
- GPU NVIDIA: el formato MLX no es directamente ejecutable en CUDA, por lo que no se recomienda su despliegue en GPUs NVIDIA sin una re-conversion previa (no disponible).
- Compatibilidad con GPUs de consumo (RTX 4090 de 24 GB, etc.): no disponible; con 125,4 GB de pesos es improbable que quepa en una GPU de consumo individual.
- Opciones de despliegue: MLX (libreria oficial de la publicacion). Otras opciones (Ollama, llama.cpp, vLLM, TGI) no estan soportadas en la informacion disponible por tratarse de un formato MLX cuantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit | 422B totales / 24B activos (segun nombre) | no disponible | sin benchmarks | mistral-5-ecosystem-open-weight-license (acceso restringido) | gated en Hugging Face, 452 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos (segun nombre) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | modelo base, no verificado en esta busqueda |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada; no se han incluido cifras de rendimiento ni de contexto por falta de datos.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce deterioro de calidad no cuantificado; no se han publicado evaluaciones de precision frente al modelo base.
- La abreviacion "uncensored"/"abliterated" implica reduccion de rechazos: el modelo puede generar contenido sensible, incorrecto o inapropiado sin advertir; se requiere moderacion en el lado servidor.
- Acceso restringido (gated): el uso y la redistribucion obligan a aceptar la licencia mistral-5-ecosystem-open-weight-license en Hugging Face; las condiciones comerciales concretas no se detallan en la model card y deben revisarse antes de uso en produccion.
- No hay informacion sobre sesgos conocidos, ni sobre riesgo de alucinacion especifico, ni sobre longitud de contexto real del modelo, al no estar disponible en la model card.
- Formato MLX: no es portable a PILAS CUDA sin conversion; limita el despliegue a entornos Apple Silicon.
- Sin benchmarks ni card tecnica detallada: no es posible justificar decisiones de produccion con datos objetivos.
- Los parametros indicados en el nombre (422B/24B) no estan verificados (segun el aviso de la plataforma), por lo que no deben usarse como cifra exacta en estimaciones de coste.
- La fecha de creacion (18 de diciembre de 2026) y el numero de descargas (452) indican un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit
- Modelo base (referenciado en la model card): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview (no verificado en esta busqueda)
- Libreria MLX: https://github.com/ml-explore/mlx
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
