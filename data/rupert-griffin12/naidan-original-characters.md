# Rupert-Griffin12/Naidan-Original-Characters

## Resumen

Naidan-Original-Characters es una coleccion de adaptadores LoRA para generacion de imagenes a partir de texto (text-to-image), publicada por el usuario Rupert-Griffin12 en Hugging Face. El repositorio agrupa 10 LoRA independientes, cada uno entrenado sobre la base Krea 2 para representar a un personaje original concreto (吕涛, 周岳, 姜振宇, 王学斌, 马俊阳, 马俊浩, Ivanov, Antoine, Jack y 刘晓虎), identificados mediante disparadores en latin como `lvtao`, `zhouyue`, `majunhao27` o `ivanov`.

El problema que resuelve es la consistencia de personaje en flujos de difusion: cada archivo safetensors de 234,7 MB permite fijar la identidad visual de un personaje en generaciones nuevas sin reentrenar el modelo base. Esta dirigido a creadores que trabajan con ComfyUI o con el ecosistema de Civitai y que necesitan mantener una misma apariencia entre distintas escenas, poses e iluminaciones.

Su relevancia es limitada pero concreta: se trata de un paquete de personajes de nicho, con solo 127 descargas y 1 like en el momento de la consulta, publicado el 29 de diciembre de 2026 y actualizado el 31 de diciembre de 2026. El autor marca explicitamente el contenido como adulto y restringe usos denigrantes o R18G, lo que condiciona su aplicabilidad en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre un modelo base de difusion identificado como Krea 2; libreria `diffusion-single-file` |
| Parametros totales | No disponible (adaptadores LoRA; rango y configuracion no especificados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en safetensors sin cuantizar (234,7 MB por LoRA) |
| Idiomas soportados | zh, en (idiomas de las etiquetas y prompts documentados) |
| Licencia | otras, nombre `mitnc-1.0` (enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (`diffusion-single-file`); compatible con ComfyUI |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino 10 adaptadores LoRA en formato safetensors de 234,7 MB cada uno, pensados para cargarse sobre el modelo base Krea 2. Los metadatos etiquetan el pipeline como `text-to-image` e incluyen las etiquetas `lora`, `comfyui`, `krea2` y `moss-image`, lo que sitúa el entrenamiento en la familia de modelos de difusion de Krea 2, con compatibilidad declarada con ComfyUI.

No se documenta en la informacion disponible el rango de los adaptadores, el numero de imagenes de entrenamiento, la resolucion de entrenamiento, el optimizador, la tasa de aprendizaje ni si hubo tecnicas de regularizacion o curacion del dataset. Tampoco se indican innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.), lo cual es coherente con la naturaleza de un LoRA: no modifica la arquitectura del modelo base, solo su comportamiento en los conceptos disparados por los tokens de activacion.

## Capacidades

- Generacion de imagenes de personajes fijos a partir de texto (text-to-image) mediante el disparador correspondiente a cada archivo.
- Consistencia de identidad visual de un personaje entre generaciones distintas, siempre que se use un unico archivo por inferencia (el autor indica que se cargue solo una identidad cada vez).
- Integracion con ComfyUI como nodo de LoRA sobre Krea 2; los pesos son archivos unicos `diffusion-single-file`.
- Soporte de prompts en chino y en ingles, segun los idiomas declarados en los metadatos.
- Compatibilidad con el ecosistema Civitai, donde cada version del conjunto esta indexada con ejemplos de referencia.
- Capacidades de control de contenido limitadas por diseno: el material se clasifica como `not-for-all-audiences` y el autor prohibe contenido R18G o denigrante.
- No dispone de tool calling, razonamiento multi-paso, agentes, vision ni audio: es un modelo de difusion, no un modelo de lenguaje.

## Casos de uso

- Ilustracion de personajes propios en proyectos creativos: el creador carga el LoRA del personaje correspondiente en ComfyUI y genera variaciones de pose, vestuario e iluminacion manteniendo el rostro y la fisonomia del original.
- Prototipado visual de guiones o relatos: generar planchas de escenas con personajes recurrentes sin redefinir el diseno en cada prompt, usando un archivo LoRA distinto por personaje.
- Produccion de fichas de personaje para juegos de rol o narrativa transmedia: generar retratos y poses de referencia del mismo personaje con prompts en chino o ingles.
- Exploracion de estilo por parte de artistas que entrenan personajes propios: el repositorio sirve como referencia de como empaquetar 10 identidades LoRA de forma independiente con disparadores unicos y tamanos homogeneos de 234,7 MB.
- Automatizacion en pipelines de ComfyUI: al ser archivos safetensors unicos, se pueden intercambiar por script segun la identidad solicitada dentro de un grafo de generacion por lotes.
- Estudio comparativo de adaptadores de bajo rango: los 10 LoRA comparten base y formato, lo que facilita medir la influencia del token disparador y del rango en la fidelidad del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas cuantitativas de fidelidad, similitud perceptual (LPIPS, CLIP-I, DINO), tasas de exito de disparo ni comparativas con otros LoRA de personajes.

## Requisitos de hardware

- VRAM estimada: no disponible para los LoRA en si; la memoria vendra determinada por el modelo base Krea 2 sobre el que se apliquen. Cada LoRA ocupa 234,7 MB en disco y se suma a los pesos del modelo base en memoria.
- GPU recomendadas: no disponibles. No se especifica un requisito minimo en la model card; en la practica dependera de la VRAM del modelo base de difusion empleado con ComfyUI.
- Cabe en GPU de consumo: no disponible; sin datos del modelo base no puede confirmarse ni descartarse en RTX 3060, RTX 4060 Ti, RTX 4090 u otras.
- Opciones de despliegue: ComfyUI como entorno principal documentado; al ser safetensors `diffusion-single-file`, tambien deberia poder cargarse en cualquier runtime que soporte LoRA en formato safetensors, aunque no se documenta explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Original-Characters | LoRA sobre Krea 2, 10 personajes | 234,7 MB por LoRA | zh, en | otras (`mitnc-1.0`) con restricciones | Hugging Face (127 descargas) y Civitai |
| Otros LoRA de personajes para Krea 2 | LoRA de personaje unico | No disponible | no disponible | no disponible | Civitai / Hugging Face |
| LoRA de personajes para bases de difusion alternativas (por ejemplo, familias SD/SDXL) | LoRA de personaje | No disponible | no disponible | no disponible | Civitai / Hugging Face |
| Modelo base de difusion completo (Krea 2) | text-to-image | No disponible | no disponible | no disponible | No documentado en esta ficha |

No se dispone de comparativas cuantitativas ni de modelos comparables documentados en la informacion proporcionada, por lo que la tabla se limita a la categoria.

## Limitaciones y advertencias

- Contenido clasificado como `not-for-all-audiences`: la model card declara explicitamente que es material solo para adultos (18+) con temas maduros o marcados en Civitai; no es apto para productos no restringidos.
- Restricciones de uso: el autor prohibe el uso de sus personajes en contenido R18G o denigrante. La licencia `mitnc-1.0` es "other" y remite a un archivo LICENSE propio; no se detallan en esta ficha sus condiciones comerciales, por lo que debe revisarse antes de uso en produccion.
- Uso de una unica identidad por inferencia: el propio autor advierte de no cargar varios archivos a la vez, lo que puede derivar en mezcla de rasgos o artefactos.
- Sesgos conocidos: no disponibles. No hay documentacion sobre diversidad de datasets ni evaluacion de sesgos.
- Riesgo de alucinacion o deformacion visual: no cuantificado; como todo LoRA sobre difusion, puede presentar artefactos en manos, anatomia o coherencia entre planos no evaluados en el repositorio.
- Dependencia del modelo base: el rendimiento depende de la version de Krea 2 y de las etiquetas `moss-image` y `krea2`; fuera de ese entorno el comportamiento del LoRA no esta garantizado.
- Documentacion escasa: no hay datos de parametros del adaptador, dataset, resolucion recomendada, fuerza de LoRA aconsejada ni CFG; esto dificulta su reproducibilidad en produccion.
- Adopcion muy baja: 127 descargas y 1 like; no existe comunidad consolidada ni soporte conocido para depurar problemas.
- Idiomas limitados a chino e ingles en la documentacion; no se garantiza el comportamiento de los disparadores con prompts en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Original-Characters
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Original-Characters/blob/main/LICENSE
- Portafolio del autor (series adultos): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Portafolio del autor (trabajos clasificados en Civitai): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-rated
- Modelo en Civitai: https://civitai.com/models/3007823
- Ejemplo 吕涛 (Krea 2): https://civitai.com/images/148516584
- Ejemplo 周岳 (Krea 2): https://civitai.com/images/148406986
- Ejemplo 姜振宇 (Krea 2): https://civitai.com/images/148410482
- Ejemplo 王学斌 (Krea 2): https://civitai.com/images/148176929
- Ejemplo 马俊浩 (Krea 2): https://civitai.com/images/148088628
- Version 吕涛: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3461422
- Version 周岳: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3459270
- Version 姜振宇: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3455404
- Version 王学斌: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3454899
- Version 马俊阳: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3454358
- Version 马俊浩: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3453944
- Version Ivanov: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3417841
- Version Antoine: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3415530
- Version Jack: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3415749
- Version 刘晓虎: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3412972
