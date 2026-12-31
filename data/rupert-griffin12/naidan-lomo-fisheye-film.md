# Rupert-Griffin12/Naidan-Lomo-Fisheye-Film

## Resumen

Naidan-Lomo-Fisheye-Film es un LoRA de estilo fotografico para modelos de difusion de texto a imagen, publicado por el usuario Rupert-Griffin12 (bajo la marca Naidan) dentro de su serie dedicada a camaras y optica. No es un modelo base autonomo, sino un adaptador de bajo rango que se aplica sobre checkpoints de terceros (Krea 2 y MOSS Image) para reproducir el aspecto de una camara Lomo de ojo de pez con pelicula: imagen circular dentro de un marco negro grueso, distorsion que agranda los objetos cercanos a la lente, grano grueso, dominantes de color propias de revelado cruzado, ligero desenfoque, una fuga de luz naranja-roja desde uno de los bordes y franjas cromaticas en los contornos de alto contraste.

El repositorio incluye dos variantes en formato safetensors de archivo unico (single-file) listas para ComfyUI: una de 234,7 MB para Krea 2 y otra de 148,7 MB para MOSS Image, ambas activadas con la palabra clave `lomofisheye`. El repo completo ocupa 0,4 GB y el modelo maneja prompts en chino e ingles.

Es relevante porque los LoRA de efecto optico permiten a desarrolladores y artistas tecnicos reproducir un lenguaje visual muy especifico (fotografia analogica de ojo de pez) sin entrenar un modelo desde cero y aplicarlo sobre multiples checkpoints base, con lo que se reduce el coste de almacenamiento y se aumenta la composibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusion de texto a imagen (Krea 2 y MOSS Image) |
| Parametros totales | No disponible (adaptadores LoRA: 234,7 MB en Krea 2, 148,7 MB en MOSS Image) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos LoRA en safetensors; no se documentan versiones GGUF/INT8) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MITNC-1.0 (license: other) |
| Formato de pesos | safetensors (single-file, libreria diffusion-single-file) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de difusion, es decir, una matriz de actualizacion de bajo rango inyectada en los pesos de atencion (u otras capas) de un modelo base de difusion de texto a imagen. Se publica como archivos safetensors de archivo unico (uno para Krea 2 y otro para MOSS Image) y se integra en ComfyUI, donde se carga como nodo LoRA con intensidad configurable (los ejemplos documentados usan 0.8 sobre `darkbeast5C_K2T_bf16` y 0.6 sobre `fineviewMOSS_moss3DEEPSICK_bf16`). El efecto optico (distorsion de ojo de pez, vineteado circular, fuga de luz, aberracion cromatica) se activa con la palabra clave `lomofisheye`.

No se ha publicado informacion sobre volumen de datos de entrenamiento, composicion del dataset, uso de RLHF/DPO ni sobre innovaciones tecnicas especificas de entrenamiento (mas alla del propio metodo LoRA). Tampoco se indica si el adaptador se comparte entre ambos checkpoints o si se entrenaron de forma independiente; solo se confirma que se distribuyen dos versiones separadas.

## Capacidades

- Generacion de imagenes fotorrealistas con estetica de camara Lomo de ojo de pez: encuadre circular con marco negro, distorsion radial que amplia objetos cercanos, grano de pelicula, dominantes de color de revelado cruzado y fuga de luz naranja-roja.
- Compatibilidad con dos checkpoints base distintos (Krea 2 y MOSS Image), permitiendo aplicar el mismo efecto a diferentes modelos.
- Funciona como modulo composible: los ejemplos muestran que se puede apilar con otros LoRA cargados simultaneamente.
- Prompting especifico: guia de uso indica empezar con `lomofisheye,`, describir primero lo que esta mas cerca de la lente (se agranda) y despues las personas y el escenario; tambien sugiere describir el borde negro circular explicito.
- Bilingue en prompts (zh y en).
- No se declara soporte de tool calling, agentes, razonamiento multi-paso ni modalidades adicionales (audio, vision) distintas de la generacion de imagen.

## Casos de uso

- Ilustracion editorial con estetica analogica: el LoRA aplica un look de camara Lomo de ojo de pez sobre cualquier checkpoint base, util para piezas de revista o portada con distorsion circular y fuga de luz.
- Direccion de arte y pruebas de concepto: un equipo de diseno puede generar variaciones rapidas del mismo concept (persona en escena) con dos checkpoints (Krea 2 y MOSS Image) para evaluar cual encaja mejor antes de producir.
- Contenido musical o de fiesta: la distorsion de ojo de pez y el grano grueso son adecuados para flyers, portadas de albums o material de redes con estetica de camara analogica.
- Prototipado de LUTs y efectos en postproduccion: el LoRA sirve como referencia visual para calibrar filtros de color o moleculas de grano en videojuegos y rodajes.
- Composicion de LoRA en pipelines ComfyUI: al ser safetensors de archivo unico, se integra en workflows existentes (ver ejemplos con `darkbeast5C_K2T_bf16` y `fineviewMOSS_moss3DEEPSICK_bf16`) apilandose con otros LoRA.
- Registro de marca o fotografia de producto: la distorsion que agranda objetos cercanos a la lente es util para destacar un producto en primer plano con un personaje de fondo.
- Generacion de assets para prototipos de apps creativas: el LoRA se usa como capa de estilo sobre modelos base de texto a imagen en un backend propio (por ejemplo, un servicio que cambie el check base sin retocar el adaptador).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta parametros de muestreo de las imagenes de ejemplo (por ejemplo, 8 pasos, CFG 1, sampler Euler / schedule simple sobre Krea 2; y 25 pasos, sampler res_multistep / schedule simple sobre MOSS Image), sin metricas cuantitativas de calidad (FID, CLIP score, etc.) ni comparaciones numericas.

## Requisitos de hardware

- El LoRA en si ocupa 148,7 MB (MOSS Image) o 234,7 MB (Krea 2), por lo que el peso del adaptador no es relevante frente al checkpoint base que lo hospeda.
- VRAM necesaria: no disponible en la model card; depende del checkpoint base (Krea 2 o MOSS Image) y de la resolucion de generacion.
- GPU recomendadas: no se indica; por los checkpoints usados (`darkbeast5C_K2T_bf16` y `fineviewMOSS_moss3DEEPSICK_bf16`, en bf16) se trata de cargas orientadas a GPUs con suficiente VRAM para modelos base de tamano comun en difusion (no visible en la informacion).
- Cabe en GPU consumer: no disponible; no se documenta.
- Opciones de despliegue: integracion en ComfyUI (documentado); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica: es un LoRA de difusion).
- Latencia y rendimiento: no disponible.

## Comparativa con modelos similares

No se dispone de metricas comparativas en la informacion proporcionada. El propio autor lista LoRA relacionados de la misma serie, que son los comparables mas directos por categoria (camaras y optica en la serie Naidan):

| Modelo | Tipo | Base | Activacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Lomo-Fisheye-Film | LoRA difusion (efecto ojo de pez + pelicula) | Krea 2 y MOSS Image | `lomofisheye` | MITNC-1.0 | HF + Civitai |
| Naidan-Convex Mirror | LoRA difusion (espejo convexo) | No disponible | No disponible | No disponible | HF |
| Naidan-Swirly Bokeh Lens | LoRA difusion (bokeh giratorio) | No disponible | No disponible | No disponible | HF |
| Naidan-Prism Rainbow Lens | LoRA difusion (iris prismatico) | No disponible | No disponible | No disponible | HF |
| Naidan-Anaglyph 3D | LoRA difusion (3D anaglifo) | No disponible | No disponible | No disponible | HF |
| Naidan-TLR Viewfinder | LoRA difusion (visor TLR) | No disponible | No disponible | No disponible | HF |

## Limitaciones y advertencias

- Es un LoRA de efecto, no un modelo autonomo: requiere cargar un checkpoint base compatible (Krea 2 o MOSS Image) y la calidad final depende de ese checkpoint.
- No hay datos de benchmarks ni de evaluacion cuantitativa, por lo que su rendimiento frente a alternativas no esta medido.
- Idiomas de prompt declarados solo zh y en; el comportamiento con otros idiomas no esta documentado.
- La licencia MITNC-1.0 incluye una clausula (seccion 2) que excluye a Anthropic y a las partes relacionadas que la propia licencia define; conviene revisar los terminos antes de uso comercial y sobre todo si el proyecto se relaciona con esas partes. Los derechos de terceros y las licencias upstream de los checkpoints base siguen vigentes.
- El modelo no documenta volument de datos ni composicion del dataset, por lo que no se puede evaluar el sesgo de entrenamiento ni el riesgo de sobreajuste a estilos especificos.
- Al tratarse de un efecto optico muy marcado (distorsion de ojo de pez, vineteado circular), puede degradar composiciones que ya tengan marco o bordes propios; el propio autor recomienda describir el borde negro circular en el prompt para controlar el resultado.
- No se ofrecen versiones cuantizadas (GGUF, FP8) ni pesos en otros formatos, solo safetensors.
- No hay informacion de uso en produccion, latencias ni pruebas de robustez frente a prompts adversarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Lomo-Fisheye-Film
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Lomo-Fisheye-Film/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Lomo-Fisheye-Film/blob/main/SHA256SUMS.txt
- Descarga Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Lomo-Fisheye-Film/resolve/main/lomofisheye_krea2--v3455407.safetensors?download=true
- Descarga MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Lomo-Fisheye-Film/resolve/main/lomofisheye--v3448255.safetensors?download=true
- Guia de uso (Naidan portfolio): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie Camera & Realism: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Serie Mirrors & optical effects: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-optics
- Versiones en el portfolio: Krea 2 https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3455407 y MOSS Image https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3448255
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3034831
- Pagina de la serie en Civitai: https://civitai.com/models/3034831
- Version Krea 2 en Civitai: https://civitai.com/models/3034831?modelVersionId=3455407
- Version MOSS Image en Civitai: https://civitai.com/models/3034831?modelVersionId=3448255
- Ejemplos en Civitai: https://civitai.com/images/148220368 , https://civitai.com/images/147785400 , https://civitai.com/images/147785398 , https://civitai.com/images/147785404 , https://civitai.com/images/147785408
- Imagenes de ejemplo del portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148220368.jpg (y analogos 147785400, 147785398, 147785404, 147785408)
- Portfolio principal: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Coleccion HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Convex-Mirror , https://huggingface.co/Rupert-Griffin12/Naidan-Swirly-Bokeh-Lens , https://huggingface.co/Rupert-Griffin12/Naidan-Prism-Rainbow-Lens , https://huggingface.co/Rupert-Griffin12/Naidan-Anaglyph-3D , https://huggingface.co/Rupert-Griffin12/Naidan-TLR-Viewfinder
