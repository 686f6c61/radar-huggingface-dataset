# turkishai/Trendyol-Vision-Master

## Resumen

Trendyol-Vision-Master es un modelo de vision-lenguaje (VLM) de 27.356 millones de parametros obtenido por ajuste fino supervisado completo (SFT) sobre Qwen/Qwen3.5-27B. Lo desarrolla Trendyol y lo distribuye en un espejo comunitario de la organizacion turkishai en Hugging Face, con licencia CC BY 4.0. Su proposito no es el chat abierto, sino la operacion de catalogos de comercio electronico: moderacion y enriquecimiento de fichas de producto a partir de imagen, titulo y metadatos.

El modelo cubre tareas concretas de catalogo como deteccion de categoria a partir de una lista de candidatas, verificacion de marca, similitud entre anuncios, extraccion de atributos estructurados, generacion de titulos y descripciones, clasificacion de seguridad de contenido y extraccion de cantidad por pack. Admite multiples imagenes por peticion y trabaja principalmente en turco, con ingles como idioma secundario.

Su relevancia actual radica en que expone un VLM de 27B especializado en tareas de produccion de comercio electronico con una receta de despliegue abierta basada en vLLM, salidas estructuradas con xgrammar y un formato de peticion OpenAI-compatible unico para todos los casos de uso. El repo ocupa 54,7 GB en el Hub y no registra descargas ni likes en la fecha de creacion (24 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.5-27B (transformer multimodal) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 16.384 tokens configurados en el ejemplo de servicio (`--max-model-len 16384`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos safetensors sin cuantizar; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Turco (principal), ingles (secundario) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3.5-27B, un transformer multimodal de 27B de parametros con codificador visual y entrada image-text-to-text, segun la etiqueta `qwen3_5` del Hub y el tipo de pipeline `image-text-to-text`. El entrenamiento documentado consiste en un ajuste fino supervisado completo (full SFT) sobre datos multimodales de catalogo de Trendyol, sin que la informacion disponible detalle el numero de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

Como innovaciones operativas destacan dos decisiones de diseno del autor: el modo de razonamiento se desactiva en inferencia (`enable_thinking: false`), lo que reduce latencia y controla el formato de salida, y la deteccion de categoria se reformula como seleccion del indice de una opcion entre las candidatas facilitadas en el prompt, en lugar de generar un nombre de categoria libre. Ademas, el despliegue recomendado utiliza vLLM con backend de salidas estructuradas xgrammar, lo que refuerza el cumplimiento estricto del formato en tareas de clasificacion.

## Capacidades

- Deteccion de categoria: devuelve el indice de la opcion candidata mas adecuada combinando imagen y titulo.
- Similitud de producto: determina si dos anuncios (imagenes y titulos) corresponden al mismo SKU.
- Deteccion de marca: infiere la marca a partir de la imagen del producto, con contexto de categoria opcional.
- Extraccion de atributos estructurados: obtiene atributos de producto desde imagen y titulo o descripcion.
- Generacion de titulos de catalogo: produce un titulo limpio a partir de la imagen y un titulo de referencia.
- Descripcion de producto: genera captions fundamentados en la imagen y metadatos opcionales.
- Clasificacion de seguridad de contenido: etiqueta 0 (Forbidden), 1 (Fantasy, contenido publicable pero tratado como +18) o 2 (Safe).
- Extraccion de cantidad por pack: obtiene numero de unidades y unidad de medida desde imagen y titulo largo.
- Entrada multimodal con soporte de multiples imagenes.
- Modo de razonamiento desactivado en inferencia, con etiquetas think desactivadas explicitamente mediante `enable_thinking: false`.
- Soporte multilingue limitado a turco e ingles.

## Casos de uso

- Moderacion de catalogo a escala: el modelo clasifica imagen y titulo con tres etiquetas de seguridad definidas (prohibido, contenido para adultos y seguro), lo que permite automatizar el filtrado previo a publicacion de listados nuevos.
- Deteccion de categoria en alta de producto: dada una lista numerada de categorias candidatas en el prompt, el modelo devuelve el indice de la mejor opcion; es util cuando existe un arbol de categorias cerrado y se necesita una salida determinista y parseable.
- Enriquecimiento de fichas para motores de busqueda: la extraccion de atributos estructurados y la generacion de titulos limpios permiten rellenar campos obligatorios y mejorar la calidad de los anuncios en lote.
- Deduplicacion de catalogo: la tarea de similitud de producto sirve para detectar listados que representan el mismo SKU con imagenes o titulos distintos, reduciendo duplicidades antes de indexar.
- Verificacion de marca y proteccion contra falsificaciones: la deteccion de marca a partir de imagen, con contexto de categoria, permite contrastar la marca declarada en el titulo con la observada visualmente.
- Normalizacion de formatos de venta: la extraccion de cantidad por pack y unidad resuelve titulos ambiguos del tipo "pack de 3" y homogeneiza el inventario para comparativas y pedidos.
- Generacion de descripciones para fichas pobres: el modelo produce captions fundamentados en la imagen y metadatos, utiles en catalogos con imagenes pero sin texto descriptivo.
- Evaluacion e investigacion en VLM aplicados a comercio electronico: con licencia CC BY 4.0 y receta de despliegue publica, sirve como linea base reproducible en estudios de moderacion y enriquecimiento multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la documentacion. Por el tamano de los pesos (54,7 GB en safetensors, es decir, aproximadamente 2 bytes por parametro, coherente con pesos bf16), la inferencia completa requiere del orden de 55-60 GB solo para los pesos, mas las estructuras de atencion y las imagenes procesadas.
- Configuracion recomendada por el autor: servicio multi-GPU con `--tensor-parallel-size 2`, lo que implica al menos dos GPU de 40 GB o superiores.
- GPU de gama profesional sugeridas por el perfil de memoria: dos A100 40 GB, dos A100 80 GB, dos H100 80 GB o equivalentes. No se documentan pruebas concretas con modelos especificos.
- GPU de consumo: el modelo no cabe en una RTX 4090 de 24 GB en precision completa; no se han publicado variantes cuantizadas que permitan ejecutarlo en hardware de consumo.
- Opciones de despliegue: vLLM 0.19.1 es la unica via validada por el autor, con `--trust-remote-code`, `--max-model-len 16384`, `--interleave-mm-strings` y `--structured-outputs-config.backend xgrammar`, exponiendo una API compatible con OpenAI.
- Latencia y throughput: no disponibles. El autor senala que el modo de razonamiento se desactiva siempre y que para cargas de alto trafico en una sola GPU conviene el modelo hermano Trendyol-Vision-Flash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Trendyol-Vision-Master | 27,36B | 16.384 en despliegue vLLM | tr, en | CC BY 4.0 | Especializado en catalogo; requiere multi-GPU |
| Trendyol-Vision-Flash | no disponible | no disponible | no disponible | no disponible | Modelo hermano mas ligero, orientado a alto trafico y una GPU |
| Qwen/Qwen3.5-27B | 27B | no disponible | no disponible | no disponible | Modelo base generalista multilingue y multimodal; sin ajuste de catalogo |
| Alternativas VLM abiertas de rango 24-30B | no disponible | no disponible | no disponible | no disponible | No se aportan datos verificables en la informacion disponible |

La diferenciacion relevante frente a su base es la especializacion por SFT en tareas de catalogo con salidas deterministas, a costa de renunciar al chat abierto de proposito general. Frente a Trendyol-Vision-Flash, el autor indica que Master esta pensado para casos criticos o dificiles, en especial deteccion de categoria, y conserva mejores capacidades generales.

## Limitaciones y advertencias

- Requiere al menos dos GPU de gama profesional con la configuracion recomendada; no es viable en GPU de consumo en su precision publicada.
- El modo de razonamiento debe desactivarse siempre (`enable_thinking: false`); omitirlo puede alterar el formato de las respuestas.
- La deteccion de categoria devuelve un indice de opcion, no un nombre; si la lista de candidatas no es correcta o esta incompleta, la salida sera erronea.
- El modelo no esta pensado para chat abierto de proposito general, consejo medico o legal, vigilancia ni usos similares.
- Los idiomas soportados son turco y ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion en la generacion de titulos y descripciones: se recomienda validacion posterior o anclaje a metadatos del catalogo.
- La etiqueta "Fantasy" (valor 1) implica contenido publicable pero tratado como adulto; integrar mal ese umbral afecta a la politica editorial del catalogo.
- La licencia CC BY 4.0 permite uso comercial y derivados con atribucion; el espejo pide citar a los autores originales de Trendyol.
- No se han publicado evaluaciones cuantitativas de sesgo ni de robustez; el repositorio comunitario no registra descargas ni interacciones en la fecha consultada, lo que limita la evidencia externa de uso.
- La informacion publicada no documenta cuantizaciones ni optimizaciones de memoria, por lo que la planificacion de capacidad debe hacerse con los valores de despliegue validados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/Trendyol-Vision-Master
- Modelo original (Trendyol): https://huggingface.co/Trendyol/Trendyol-Vision-Master
- Revision citada del original: https://huggingface.co/Trendyol/Trendyol-Vision-Master/tree/0e8a53099965b42ffccd2c4e50aad21eab67f5a6
- Modelo hermano: https://huggingface.co/Trendyol/Trendyol-Vision-Flash
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Documentacion de vLLM: https://docs.vllm.ai
