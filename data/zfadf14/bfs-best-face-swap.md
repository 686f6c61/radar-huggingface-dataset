# zfadf14/BFS-Best-Face-Swap

## Resumen

BFS (Best Face Swap) es una coleccion de adaptadores LoRA para intercambio de cara, cabeza y cuerpo sobre modelos de generacion y edicion de imagen de ultima generacion: Qwen Image 2.1, Qwen Image Edit 2509/2511, Flux 2 Klein (4B y 9B), Krea 2 y pesos experimentales para LTX-2. Lo publica el usuario zfadf14 en Hugging Face bajo licencia MIT, con un repositorio de 13,3 GB que agrupa pesos, guias y workflows de ComfyUI.

El problema que resuelve es la sustitucion controlada de identidad en imagenes: reemplazar una cara o cabeza por otra de referencia manteniendo coherencia de iluminacion, pose y estilo, o sustituir el cuerpo completo de una persona, incluyendo una variante selectiva que solo modifica al sujeto marcado en magenta en escenas con varias personas. Cada familia de LoRA tiene su propio modelo base, orden de entrada de imagenes y contrato de prompt, por lo que el autor documenta guias separadas por version.

Es relevante ahora porque los modelos de edicion de imagen con soporte de LoRA permiten personalizacion de identidad sin reentrenar el modelo base, y porque el ecosistema ComfyUI ya consume estos adaptadores directamente. El pipeline declarado es image-to-image y el idioma indicado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelos base de difusion texto-a-imagen / edicion de imagen |
| Parametros totales | No disponible (depende del modelo base; los pesos LoRA se distribuyen como safetensors individuales) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen; no hay contexto de texto) |
| Tipos de cuantizacion | No disponible; se mencionan variantes fp8 y fp16/fp32 de los modelos base y de algunos LoRA (p. ej. `bfs_head_v5_2511_merged_version_rank_16_fp16.safetensors`, `bfs_head_v5_2511_merged_version_rank_32_fp32.safetensors`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (LoRA); workflows en JSON para ComfyUI |

## Arquitectura y entrenamiento

BFS no es un modelo generativo completo, sino un conjunto de LoRA entrenados sobre modelos de difusion existentes. Los adaptadores se aplican sobre Qwen Image 2.1, Qwen Image Edit 2509/2511, Flux 2 Klein en variantes de 4B y 9B (incluidas versiones base y fp8), Krea 2 Raw y, de forma experimental, LTX-2. El repositorio incluye variantes con distinto rango (rank 16, rank 32, rank 64, rank 128) y distintos pasos de entrenamiento (por ejemplo, step 3500 y step 3750 en los LoRA de Flux 2 Klein 9B).

El autor no publica en la model card detalles sobre el dataset de entrenamiento, el numero de imagenes, el proceso de captions ni si hubo tecnicas de regularizacion o filtrado. La unica informacion operativa es el contrato de uso: cada release exige un modelo base concreto, un orden de entrada especifico (varios LoRA de cabeza usan primero la imagen de cuerpo y despues la cara de referencia) y una fuerza de LoRA inicial de 1.0. Existe una variante selectiva que reemplaza solo a la persona marcada en magenta, pensada para fotos de grupo y escenas con varias figuras.

## Capacidades

- Intercambio de cara (face swap) sobre imagenes de entrada, manteniendo la identidad de la cara de referencia.
- Intercambio de cabeza (head swap), que incluye pelo, cuello y parte superior.
- Intercambio de cuerpo completo (body swap) sobre el modelo base Qwen Image 2.1.
- Intercambio de cuerpo selectivo: modifica unicamente al sujeto marcado con una anotacion magenta, util en escenas con multiples personas.
- Edicion de imagen guiada por prompt y por imagen de referencia (pipeline image-to-image).
- Integracion con ComfyUI mediante workflows JSON incluidos en el repositorio.
- Compatibilidad con varias familias de modelos base (Qwen Image, Flux 2 Klein, Krea 2, LTX-2 experimental), lo que permite elegir el backbone segun requisitos de calidad o VRAM.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision comprensiva ni audio.

## Casos de uso

- Produccion audiovisual y doblaje: sustituir la cara de un actor por la de un doble en fotogramas concretos usando el LoRA de Qwen Image Edit 2511, que permite editar una imagen existente sin regenerar la escena completa.
- Prototipado de vestuario y caracterizacion: aplicar el body swap de Qwen Image 2.1 para previsualizar como queda una persona con un fisico o vestuario distinto antes de rodar o fabricar.
- Fotos de grupo y eventos: usar la variante selectiva con marca magenta para reemplazar solo a un asistente en una foto con varias personas sin alterar al resto.
- Creacion de contenido para marketing: generar variaciones de una misma figura de marca con distintas apariencias manteniendo coherencia de estilo, encadenando el LoRA de cabeza con el modelo base Flux 2 Klein 4B para iterar rapido en GPU de consumo.
- Investigacion en edicion de imagen: comparar el comportamiento de un mismo LoRA de identidad sobre distintos backbones (Qwen Image, Flux 2 Klein, Krea 2) para estudiar transferencia de identidad y fidelidad.
- Flujos de postproduccion en ComfyUI: importar los workflows JSON del repositorio y encadenar el LoRA con el resto del grafo (text encoder, VAE, sampler) para integrar el intercambio de identidad en un pipeline ya existente.
- Experimentacion con video: los pesos LTX-2 permiten probar intercambio de cabeza en generacion de video, aunque el propio autor los etiqueta como experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP similarity, identidad, SSIM ni comparativas numericas) para ninguna de las familias de LoRA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Depende del modelo base sobre el que se aplique el LoRA; el repositorio ocupa 13,3 GB en total, pero cada archivo safetensors se carga junto con su backbone.
- GPU recomendadas: no disponibles en la documentacion. Por el tamano de los backbones (Flux 2 Klein 4B y 9B, Qwen Image, Krea 2), se requiere al menos una GPU con suficiente VRAM para el modelo base completo; el autor no especifica modelos concretos.
- GPU de consumo: no confirmado. La existencia de variantes fp8 de Flux 2 Klein (4B y 9B) sugiere que el autor contempla despliegue en GPUs con VRAM limitada, pero no se indica cuales.
- Opciones de despliegue: ComfyUI (workflows JSON incluidos), libreria `diffusers` (declarada como `library_name`), y cualquier runtime que cargue LoRA en safetensors sobre los backbones soportados. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BFS (Best Face Swap) | Coleccion de LoRA para face/head/body swap | No disponible (adaptadores sobre backbones de 4B a 9B+) | No aplica | MIT | Hugging Face, repo zfadf14/BFS-Best-Face-Swap |
| Qwen Image 2.1 | Modelo base de generacion/edicion de imagen | No disponible en la informacion | No aplica | No disponible en la informacion | Hugging Face, Qwen/Qwen-Image-2.1 |
| Flux 2 Klein (4B / 9B) | Modelo base de generacion de imagen | 4B y 9B (segun variante) | No aplica | No disponible en la informacion | Hugging Face, black-forest-labs/FLUX.2-klein-4B y 9B |
| Krea 2 Raw | Modelo base de generacion de imagen | No disponible en la informacion | No aplica | No disponible en la informacion | Hugging Face, krea/Krea-2-Raw |

No se dispone de datos de rendimiento comparativo entre BFS y otras soluciones de face swap (por ejemplo, adaptadores LoRA de identidad para SDXL o Flux), por lo que la comparativa se limita a los modelos base sobre los que opera.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al ser un adaptador de intercambio de identidad, hereda los sesgos de representacion de los modelos base y del dataset de entrenamiento no publicado.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si existe riesgo de artefactos de identidad, fusion incorrecta de rasgos o perdida de coherencia en iluminacion y pose, especialmente con imagenes de referencia de baja calidad.
- Limitaciones de contexto o idioma: el unico idioma declarado es ingles; los prompts y guias estan en ese idioma. No hay ventana de contexto porque no es un modelo de lenguaje.
- Restricciones de licencia: la licencia del repositorio es MIT, pero el uso comercial depende tambien de las licencias de los modelos base (Qwen Image, Flux 2 Klein, Krea 2), que no se detallan en la informacion proporcionada y deben verificarse por separado.
- Caveat etico explicito del autor: no usar ni compartir resultados que involucren a figuras publicas o a personas que no hayan dado su consentimiento.
- Caveat tecnico: cada LoRA exige su modelo base correspondiente y un orden de entrada de imagenes concreto; usar el orden equivocado o un backbone distinto degrada el resultado. Los ejemplos del repositorio son demostraciones y no garantizan resultados identicos en todas las imagenes.
- Los pesos LTX-2 estan marcados como experimentales y no deben considerarse estables para produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zfadf14/BFS-Best-Face-Swap
- Guia Qwen Image 2.1 (head): docs/qwen-image-2.1.md
- Guia Qwen Image 2.1 (body): docs/qwen-image-2.1-body.md
- Guia Qwen Image 2.1 (body selectivo, magenta): docs/qwen-image-2.1-body-selective.md
- Guia Qwen Image Edit 2509/2511: docs/qwen-image-edit.md
- Guia Flux 2 Klein: docs/flux-2-klein.md
- Guia Krea 2: docs/krea-2.md
- Guia LTX-2 experimental: docs/ltx-2.md
- Modelo base Qwen Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base Qwen Image Edit 2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Modelo base Flux 2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base Flux 2 Klein 9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Modelo base Krea 2 Raw: https://huggingface.co/krea/Krea-2-Raw
