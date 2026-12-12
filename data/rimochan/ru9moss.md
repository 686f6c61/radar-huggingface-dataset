# rimochan/ru9moss

## Resumen

RU9MOSS es un adaptador LoRA de estilo para el modelo de difusion de imagenes MOSS-Image-SFT (OpenMOSS-Team). Lo desarrolla el autor independiente rimochan y su proposito es inyectar estilos de ilustracion de autor concreto (estilos "de dibujante") en la generacion de imagenes, orientado sobre todo a ilustracion de tipo anime. El adaptador se entrena con la herramienta RU9M, un proyecto propio del mismo autor publicado en GitHub, y expone un mecanismo de activacion por etiquetas: se anade `@nombre_de_artista` al final del prompt y el modelo aplica el estilo correspondiente.

El modelo cubre 128 estilos de dibujante distintos y permite combinar varios en un mismo prompt concatenando varias etiquetas `@`. El repositorio pesa aproximadamente 3 GB e incluye varias versiones del adaptador; el autor recomienda la variante `ru9moss_2_232000_comfy_fp8.safetensors` como la de mejor comportamiento en sus pruebas, pensada para su uso en ComfyUI.

Es relevante ahora porque demuestra un flujo de trabajo de personalizacion de estilos sobre un modelo de difusion reciente mediante LoRA, con un formato de prompt sencillo y compatible con pipelines de ComfyUI. No obstante, la informacion publica disponible es muy escasa: no hay ficha tecnica de parametros, licencia, idiomas ni benchmarks, y el repositorio no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusion MOSS-Image-SFT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | variante fp8 incluida en el repo (`ru9moss_2_232000_comfy_fp8.safetensors`); otras variantes no detalladas |
| Idiomas soportados | no disponible (los prompts del ejemplo estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |
| Modelo base | OpenMOSS-Team/MOSS-Image-SFT |
| Tamano del repositorio | ~3,0 GB |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo completo. La arquitectura subyacente es la del modelo base MOSS-Image-SFT, un modelo de difusion para generacion de imagenes de OpenMOSS-Team; el LoRA modifica los pesos de ese modelo para especializarlo en estilos de ilustracion. El entrenamiento se realiza con RU9M, la herramienta del propio autor, cuyo repositorio de GitHub contiene el codigo de entrenamiento y la explicacion del algoritmo.

El adaptador esta entrenado para 128 estilos de dibujante, activables mediante etiquetas `@nombre`. Segun la model card, el checkpoint recomendado es el identificado como `232000` en su variante fp8 para ComfyUI. No se especifican en la informacion disponible el numero de pasos de entrenamiento, el volumen del dataset, la composicion de las imagenes de entrenamiento ni si hubo tecnicas de ajuste adicionales (RLHF, DPO u otras). Tampoco se detalla el rango ni los modulos objetivo del LoRA.

## Capacidades

- Generacion de imagenes en estilos de ilustracion de autor concreto: 128 estilos disponibles mediante etiquetas `@nombre_de_artista`.
- Combinacion de estilos: se pueden encadenar varias etiquetas `@` en un mismo prompt para mezclar estilos.
- Control fino del contenido mediante prompt en lenguaje natural (escenas, personajes, entornos), como muestra el ejemplo `1girl, momoi (blue archive), indoors, @fuzichoco, @kani biimu`.
- Integracion con ComfyUI: el autor distribuye una variante fp8 pensada para este entorno.
- Compatibilidad con el ecosistema del modelo base MOSS-Image-SFT (condicionada por las capacidades de dicho modelo).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento, ya que no aplican a un adaptador de generacion de imagenes.

## Casos de uso

- Ilustracion de personajes en estilo anime: el adaptador permite fijar un estilo de dibujante concreto con una sola etiqueta `@`, lo que resulta util para producir ilustraciones coherentes con una direccion de arte definida.
- Prototipado de estilos para estudios de animacion o videojuegos: se pueden generar variantes de un mismo personaje en varios de los 128 estilos para evaluar cual encaja mejor antes de encargar arte final.
- Generacion de fan art y contenido para comunidades: la referencia a personajes existentes en el prompt (por ejemplo, `momoi (blue archive)`) y la mezcla de estilos permiten crear piezas para publicacion en redes.
- Flujos de trabajo en ComfyUI: al incluir una variante fp8, el adaptador se puede cargar en grafos de ComfyUI junto al modelo base para generar lotes de imagenes de forma automatizada.
- Exploracion de mezclas de estilo: la concatenacion de etiquetas `@` permite experimentar con hibridos de dos o mas autores, util para artistas que buscan una voz visual propia.
- Creacion de datasets sinteticos de ilustracion: se pueden generar imagenes etiquetadas por estilo para entrenar otros modelos o para aumentar datasets de investigacion en generacion de imagenes.
- Personalizacion de assets para merchandising o publicaciones: generar ilustraciones en un estilo concreto para camisetas, posters o portadas, siempre que la licencia del modelo base y del adaptador lo permita (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser un LoRA sobre un modelo de difusion, el requisito dominante es el del modelo base MOSS-Image-SFT, no el del adaptador (que pesa unos pocos GB en el repo).
- GPU recomendadas: no disponible. El autor publica una variante fp8 orientada a ComfyUI, lo que sugiere su uso en GPUs de consumo con soporte de fp8.
- GPU de consumo: no se confirma que quepa en ninguna GPU concreta; depende del modelo base y de la cuantizacion empleada.
- Opciones de despliegue: ComfyUI (mencionado en los tags y en la model card). Otros entornos (Diffusers, Automatic1111, vLLM, llama.cpp, Ollama, TGI) no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia de categoria, el modelo base es MOSS-Image-SFT de OpenMOSS-Team, pero no se dispone de sus especificaciones en esta ficha.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se publican parametros, licencia, idiomas ni detalles de entrenamiento, lo que dificulta evaluar su idoneidad para produccion.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base MOSS-Image-SFT y la del propio adaptador antes de usarlo en productos.
- Dependencia total del modelo base: el adaptador solo funciona sobre MOSS-Image-SFT; no es un modelo autonomo.
- Sesgos: no documentados, pero al estar entrenado sobre estilos de ilustracion anime, es probable que herede sesgos estilisticos y de representacion de ese dominio.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, texto ilegible o incoherencias en escenas complejas; no se documenta mitigacion.
- Estilos de autor: el uso de estilos de dibujantes reales puede plantear cuestiones de derechos de autor y de atribucion; la model card no aborda este punto.
- Idiomas: no se especifican; los ejemplos usan prompts en ingles, y no hay evidencia de soporte de prompts en castellano.
- Repositorio sin descargas registradas y con solo 4 likes: senal de adopcion muy baja y de validacion comunitaria limitada.
- Compatibilidad: solo se menciona ComfyUI; el uso en otros pipelines no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rimochan/ru9moss
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repositorio de RU9M (codigo de entrenamiento y lista completa de 128 artistas): https://github.com/RimoChan/RU9M
