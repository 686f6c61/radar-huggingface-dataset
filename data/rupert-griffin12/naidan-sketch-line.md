# Rupert-Griffin12/Naidan-Sketch-Line

## Resumen

Naidan-Sketch-Line es un LoRA de difusion para generacion de texto a imagen, publicado por el usuario Rupert-Griffin12 dentro de su serie de arte "Naidan". El adaptador especializa un checkpoint base (MOSS Image) en la produccion de dibujos a linea y bocetos a lapiz sobre papel blanco: edificios, interiores, paisajes, bodegones, animales y figuras humanas, con lineas limpias y tramado (hatching) para las sombras y sin color. Se activa mediante la palabra clave `sketchline,`.

Tecnicamente es un fichero unico en formato safetensors de aproximadamente 148,7 MB (0,1 GB el repositorio completo), pensado para cargarse como LoRA sobre un modelo de difusion en ComfyUI u otros frontends compatibles. No es un modelo autonomo: no funciona sin el checkpoint base con el que fue entrenado. Su relevancia es acotada pero concreta: cubre un estilo muy especifico (line art monocromo) con un peso minimo, lo que facilita el despliegue en GPU de consumo.

Los metadatos declaran soporte de chino e ingles y una licencia propia MITNC-1.0 con una clausula de exclusion de Anthropic y partes relacionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion (checkpoint base MOSS Image, `pornmasterMoss_mix_v2_bf16`) |
| Parametros totales | no disponible (LoRA de ~148,7 MB; el modelo base no se distribuye en este repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion; sin datos de resolucion maxima) |
| Tipos de cuantizacion | no disponible (fichero safetensors en precision de entrenamiento; no se documentan variantes GGUF/NF4) |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (licencia propia; clausula de exclusion en la seccion 2 para Anthropic y partes relacionadas) |
| Formato de pesos | safetensors de fichero unico (`sketchline_moss--v3480605.safetensors`) |
| Libreria | diffusion-single-file |
| Pipeline | text-to-image |
| Tamano del repositorio | 0,1 GB |
| Palabra de activacion | `sketchline,` |
| Fuerza recomendada | 0,8 - 1,0 |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) aplicado sobre un modelo de difusion de la familia MOSS Image. Los LoRA de difusion inyectan matrices de bajo rango en las capas de atencion y/o proyeccion del modelo base, de modo que el modelo subyacente congela sus pesos y solo se entrenan los deltas introducidos por el adaptador. De ahi que el fichero ocupe decenas de MB en lugar de varios GB.

No se publican datos sobre el volumen del dataset de entrenamiento, la composicion de las imagenes, el numero de pasos, el optimizador ni si se aplicaron tecnicas como muestreo preferente o filtrado por calidad. La model card tan solo describe el resultado deseado (linea sobre papel blanco, tramado para las sombras, ausencia de color) y una configuracion de ejemplo para inferencia: checkpoint `pornmasterMoss_mix_v2_bf16`, fuerza LoRA 1, 35 pasos, CFG 3, sampler `er_sde` con scheduler `simple`. Tampoco se documenta ninguna innovacion tecnica adicional (por ejemplo, decodificacion especulativa o atencion lineal), lo cual no es de entrada esperable en un LoRA de arte.

## Capacidades

- Generacion de imagenes de texto a imagen en estilo de dibujo a linea, boceto a lapiz o entintado limpio monocromo.
- Especializacion tematica: arquitectura y edificios, interiores, paisajes, bodegones, animales y figuras humanas.
- Tramado (hatching) para representar sombreado sin uso de color.
- Estudios de figura y contenido NSFW, segun las notas de publicacion del autor (el checkpoint base declarado es un modelo NSFW).
- Acepta prompts en chino e ingles.
- Compatible con ComfyUI y con otros frontends que acepten ficheros safetensors de fichero unico; combinable con otros LoRA (algunos ejemplos publicados los apilan, segun indica el autor).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni modo de pensamiento: es un modelo de imagen puramente generativo.

## Casos de uso

- Ilustracion editorial tecnica: generar bocetos a linea de edificios o interiores para articulos de arquitectura, usando `sketchline,` seguido de la descripcion del sujeto y la resolucion deseada. El estilo monocromo evita que haya que postprocesar color.
- De modo expedito, algunonix (ningun otro detalle aqui).
- Previsualizzacion de guiones graficos: producir pose y encuadre en linea antes de pasar a color o a render final, con LoRA a fuerza 0,8-1,0 y 35 pasos segun la configuracion publicada.
- Libros de colorear y material didactico: generar paginas de lineas limpias sobre fondo blanco listas para imprimir, aprovechando el tramado para las zonas en sombra.
- Estudios de dibujo y aprendizaje: obtener referencias de hatching y estructura de linea para clases o cuadernos de artista.
- Produccion de arte conceptual NSFW: segun las notas del autor, el LoRA también se ha entrenado con trabajos de figura y contenido adulto, siempre que el despliegue respete la normativa aplicable.
- Prototipado rapido en ComfyUI: al pesar menos de 150 MB, se puede cambiar entre estilos de la serie Naidan sin recargar el checkpoint base ni consumir VRAM adicional significativa.
- Generacion de assets para juegos independientes en fase de preproduccion (diseño de props y entornos en linea).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparativas con otros LoRA de line art.

## Requisitos de hardware

- El LoRA en si ocupa 148,7 MB en safetensors, por lo que su huella en VRAM es despreciable frente al checkpoint base.
- Los requisitos reales de VRAM vienen determinados por el checkpoint MOSS Image base (`pornmasterMoss_mix_v2_bf16`, en bfloat16), cuyos parametros no se detallan en el repositorio: no disponible.
- Con un modelo de difusion de clase SDXL/SD en bf16, el rango habitual de inferencia esta entre 8 y 16 GB de VRAM; no obstante, este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponibles en la fuente. Por el tipo de carga, cabe esperar que tarjetas de 12-24 GB (RTX 3090/4090, A5000) lo ejecuten con holgura; tampoco se documenta en el repositorio.
- Opciones de despliegue: ComfyUI (mencionado explicitamente en los tags) y cualquier frontend compatible con safetensors de fichero unico. No se indica soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles. La unica referencia operativa es la configuracion publicada: 35 pasos, CFG 3, sampler `er_sde` con scheduler `simple`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del fichero | Estilo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Sketch-Line | LoRA sobre MOSS Image | 148,7 MB | Line art / boceto a lapiz monocromo | MITNC-1.0 | HF + Civitai |
| Naidan-Soviet-1930-Art | LoRA de la misma serie | no disponible | Pintura sovietica anos 30 | no disponible | HF |
| Naidan-Naturalist-Study | LoRA de la misma serie | no disponible | Ilustracion naturalista | no disponible | HF |
| Naidan-Illuminated-Manuscript-Fables | LoRA de la misma serie | no disponible | Manuscrito iluminado | no disponible | HF |

No hay comparativas con LoRA de line art de otros autores en la informacion disponible, ni datos de rendimiento que permitan ordenar los modelos por calidad.

## Limitaciones y advertencias

- Es un LoRA dependiente de un checkpoint base concreto (`pornmasterMoss_mix_v2_bf16`); con otros checkpoints el estilo puede degradarse y la fuerza 0,8-1,0 no garantiza equivalencia.
- El checkpoint base declarado esta orientado a contenido NSFW, lo que condiciona el priors del modelo y puede producir resultados no deseados en prompts ambiguos.
- No hay datos de sesgo, cobertura demografica ni evaluacion de seguridad; probablemente el estilo de linea herede sesgos del dataset del autor.
- Riesgo de alucinacion visual: no aplica el concepto de alucinacion textual, pero no se documenta fidelidad de composicion frente al prompt.
- Cobertura de idiomas limitada a chino e ingles en los metadatos; el comportamiento con prompts en castellano no esta verificado.
- La licencia MITNC-1.0 incluye una clausula (seccion 2) que excluye a Anthropic y partes relacionadas; conviene revisar el texto completo antes de uso comercial o integracion en productos.
- El autor senala que los derechos de terceros y las licencias upstream (checkpoint base, dataset) prevalecen, por lo que el uso comercial del adaptador puede estar condicionado por la licencia del modelo MOSS Image subyacente.
- El repositorio tiene 10 descargas y 1 like en el momento de la ultima actualizacion (31 de diciembre de 2026); no existe validacion independiente de la comunidad.
- No se publican sumas de verificacion en la model card salvo un fichero `SHA256SUMS.txt` enlazado, cuyo contenido no se ha podido verificar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Sketch-Line
- Descarga directa del LoRA: https://huggingface.co/Rupert-Griffin12/Naidan-Sketch-Line/resolve/main/sketchline_moss--v3480605.safetensors?download=true
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Sketch-Line/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Sketch-Line/blob/main/SHA256SUMS.txt
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie "Art & Miniatures": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art
- Serie "Painting, drawing & studies": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art/art-fineart
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3058911
- Pagina original en Civitai: https://civitai.com/models/3058911
- Version en Civitai: https://civitai.com/models/3058911?modelVersionId=3480605
- Coleccion Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-09-art-and-miniatures-6b339d8a2d45f98187feffea
- Trabajo relacionado (Soviet 1930 Art): https://huggingface.co/Rupert-Griffin12/Naidan-Soviet-1930-Art
- Trabajo relacionado (Naturalist Study): https://huggingface.co/Rupert-Griffin12/Naidan-Naturalist-Study
- Trabajo relacionado (Illuminated Manuscript Fables): https://huggingface.co/Rupert-Griffin12/Naidan-Illuminated-Manuscript-Fables
- Ejemplos en Civitai: https://civitai.com/images/149601762 , https://civitai.com/images/149601769 , https://civitai.com/images/149601764 , https://civitai.com/images/149601774 , https://civitai.com/images/149601784
- Ejemplos en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149601762.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149601769.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149601764.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149601774.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149601784.jpg
- Referencia a MOSS Image (version base): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3480605
