# Rupert-Griffin12/Naidan-Cyber-Night

## Resumen
Naidan-Cyber-Night (霓虹雨夜) es un LoRA de estilo para generación de imagen por difusión, publicado por el autor Rupert-Griffin12 dentro de su colección personal de arte digital. Codifica un estilo concreto: una ciudad nocturna justo después de la lluvia, con charcos en el suelo, letreros de neón y faros estirados en reflejos largos y coloreados, torres en azul frío y luces cercanas en naranja y rojo cálidos, además de un suave bloom en cada farola.

No es un modelo base autónomo: se distribuye en dos variantes de archivo único (`diffusion-single-file`), una para el checkpoint Krea 2 y otra para MOSS Image, ambas activadas con el trigger `cybernightstyle`. El repositorio ocupa 0,4 GB e incluye los dos safetensors, una guía de uso, sumas SHA-256 y un aviso de licencia propio MITNC-1.0.

Su interés es acotado pero claro: un estilo de fotografía nocturna realista con gradación cinematográfica, listo para ComfyUI o Civitai, sobre el que el autor documenta ajustes de inferencia concretos por familia de checkpoint (8 pasos con CFG 1 en Krea 2; 50 pasos con CFG 3 en MOSS Image).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de adaptacion de bajo rango compatible con checkpoints de difusion (Krea 2 y MOSS Image); arquitectura del modelo base no disponible |
| Parametros totales | no disponible (archivos de 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors de precision no declarada en la model card |
| Idiomas soportados | zh, en (idiomas de los prompts) |
| Licencia | MITNC-1.0 (licencia propia del autor; la model card declara tambien `license: other`) |
| Formato de pesos | safetensors, archivo unico (`diffusion-single-file`) |

## Arquitectura y entrenamiento
Como LoRA, el artefacto no es un modelo completo sino un conjunto de matrices de bajo rango que se inyectan sobre un checkpoint de difusion: el autor publica una version para `darkbeast5C_K2T_bf16` (familia Krea 2, 234,7 MB) y otra para `pornmasterMoss_v1` (familia MOSS Image, 148,7 MB). Cada variante se activa con la misma palabra clave, `cybernightstyle`.

No se han publicado en la model card el dataset de entrenamiento, el número de imágenes, la resolución de entrenamiento, el rango del LoRA, ni si hubo técnicas como LoRA de destilación o ajuste con datos sintéticos. La única información operativa son los ajustes de inferencia registrados en los ejemplos públicos: Euler con scheduler simple, 8 pasos y CFG 1 para Krea 2 (ejemplos con otros LoRA superpuestos, fuerza 1); Euler con `sgm_uniform`, 50 pasos y CFG 3 para MOSS Image (fuerza 0,8). El propio autor advierte que los ejemplos marcados con «＋» combinan otros LoRA, por lo que los resultados no son atribuibles al archivo en solitario.

## Capacidades
- Generacion de imagen a partir de prompt en texto (text-to-image) mediante un pipeline de difusion.
- Aplicacion de un estilo visual concreto: noche lluviosa urbana, charcos, reflejos de neon, faros y letreros, gradacion cinematografica.
- Comportamiento de fotografia realista y no de ilustracion, segun la descripcion del autor.
- Composicion guiada por prompt: instrucciones de camara (a ras de suelo, a traves de un escaparate, contrapicado desde la calle), lugar, neon y reflejos, y por ultimo personas con edad, accion y expresion.
- Soporte de orientacion vertical preferente.
- Control de texto dentro de la imagen: deletrear el texto del letrero o indicar que el letrero no lleva texto, para evitar texto ilegible.
- Modificacion de la fuerza del LoRA por ejemplo (valores registrados: 1 y 0,8) y combinacion con otros LoRA.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de estilizado de imagen.

## Casos de uso
- Ilustracion conceptual de escenas cyberpunk: usar `cybernightstyle,` al inicio del prompt y describir primero la camara y el lugar para obtener reflejos coherentes en charcos y escaparates.
- Generacion de fondos para videojuegos o visuales musicales: la orientacion vertical y el control de camara permiten producir fondos consistentes de callejon o avenida nocturna.
- Creacion de carteles y portadas: la guia de prompt obliga a especificar el texto del letrero, lo que evita el texto corrupto tipico en este tipo de estilos al preparar un rotulo concreto.
- Composicion fotografica ficticia para editoriales: el modelo produce gradacion cinematografica realista, adecuada para piezas de ambientacion sin gasto de produccion.
- Prototipado de escenas para preproduccion audiovisual: con 8 pasos y CFG 1 en Krea 2 el coste por iteracion es bajo y permite explorar encuadres rapidamente antes de pasar a produccion.
- Integracion en flujos de ComfyUI con otros LoRA: el autor documenta combinaciones con otros adaptadores, util para construir estilos compuestos (por ejemplo, personaje mas iluminacion nocturna).
- Explotacion via API de Civitai: las versiones estan publicadas como modelVersionIds concretos, lo que facilita invocarlas de forma reproducible en pipelines externos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge ajustes de inferencia cualitativos y galerias de ejemplos comparando Krea 2 y MOSS Image.

## Requisitos de hardware
- VRAM estimada: dominada por el checkpoint base, no por el LoRA. Con Krea 2 en bf16 a 1024 px, una estimacion razonable es de 16 a 24 GB; con MOSS Image el rango es similar. Para cuantizaciones de 8 bits, entre 8 y 12 GB. Estos valores son orientativos: la model card no los publica.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) para las dos variantes en bf16/fp16; A100 o H100 para lotes grandes o resoluciones altas.
- Consumer GPU: si, el LoRA en si cabe en cualquier GPU; lo que condiciona es el checkpoint base. Tarjetas de 12 GB pueden ejecutar las variantes con cuantizacion de 8 bits o con optimizaciones de memoria.
- Opciones de despliegue: ComfyUI (etiqueta explicita en el repositorio), difusion como extensible en Automatic1111/Forge, y plataformas tipo Civitai. El autor no menciona llama.cpp, vLLM ni TGI, que no aplican a una LoRA de imagen.
- Latencia y throughput: no disponibles. Los ejemplos sugieren 8 pasos en Krea 2 (muy rapido) y 50 pasos en MOSS Image (bastante mas lento).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Cyber-Night (Krea 2) | LoRA de estilo | Krea 2 (darkbeast5C_K2T_bf16) | 234,7 MB | MITNC-1.0 | Hugging Face + Civitai |
| Naidan-Cyber-Night (MOSS Image) | LoRA de estilo | MOSS Image (pornmasterMoss_v1) | 148,7 MB | MITNC-1.0 | Hugging Face + Civitai |
| Naidan Real Dawn Light | LoRA de estilo (luz de amanecer) | no disponible | no disponible | MITNC-1.0 (misma coleccion) | Hugging Face |
| Naidan Better Dusk & Twilight | LoRA de estilo (luz de atardecer) | no disponible | no disponible | MITNC-1.0 (misma coleccion) | Hugging Face |

Las alternativas dentro de la misma categoria (LoRA de iluminacion nocturna o atmosferica) no aparecen con datos de parametros ni de rendimiento en la informacion disponible; la comparativa se limita a los productos hermanos del mismo autor para las series de luz y tiempo atmosferico.

## Limitaciones y advertencias
- No es un modelo usable de forma independiente: requiere un checkpoint base compatible y, ademas, versiones distintas para Krea 2 y MOSS Image. Cargar el archivo en la familia equivocada no funcionara.
- Los ajustes de ejemplo se extrajeron de generaciones con otros LoRA superpuestos («＋»), por lo que la calidad esperada al usarlo aislado no esta garantizada.
- Riesgo de texto ilegible en letreros: el propio autor instruye a deletrear el texto o indicar explicitamente que el letrero no lleva texto.
- Sesgos y contenido: el checkpoint base empleado en los ejemplos de MOSS Image (`pornmasterMoss_v1`) indica que los ejemplos publicados pueden incluir contenido para adultos; no hay evaluacion de sesgos ni de seguridad en la model card.
- Riesgo de alucinacion visual: no aplica como en modelos de lenguaje, pero si la deformacion tipica de la difusion en manos, rostros y texto.
- Licencia: MITNC-1.0 es una licencia del autor distinta de MIT. La seccion 2 excluye a Anthropic y a las partes relacionadas que esa seccion define. Para uso comercial hay que leer el texto completo antes de desplegar; la model card remite al archivo LICENSE.
- Derechos de terceros: los derechos de terceros y las condiciones de los modelos base (Krea 2, MOSS Image) se mantienen y pueden imponer restricciones adicionales.
- Repositorio de muy baja adopcion (21 descargas, 1 like), sin pruebas independientes publicadas. Para produccion conviene validar el estilo con una bateria propia de prompts antes de fijarlo.
- Solo soporta prompt en chino e ingles; no hay documentacion de comportamiento en castellano.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Cyber-Night
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Cyber-Night/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Cyber-Night/blob/main/SHA256SUMS.txt
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie Luz y clima: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/light
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3030809
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3474795
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3442999
- Listado original en Civitai: https://civitai.com/models/3030809
- Version Civitai Krea 2: https://civitai.com/models/3030809?modelVersionId=3474795
- Version Civitai MOSS Image: https://civitai.com/models/3030809?modelVersionId=3442999
- Coleccion en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-04-light-and-weather-6b339cd35dfe6706db82e1b1
- Trabajo relacionado (amanecer): https://huggingface.co/Rupert-Griffin12/Naidan-Real-Dawn-Light-Cold-Blue-Sunrise
- Trabajo relacionado (atardecer): https://huggingface.co/Rupert-Griffin12/Naidan-Better-Dusk-and-Twilight
