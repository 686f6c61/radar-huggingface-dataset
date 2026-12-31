# Rupert-Griffin12/Naidan-Retro-Quiet

## Resumen

Naidan-Retro-Quiet (复古静谧 · Retro Quiet) es un LoRA de estilo para generacion de imagenes por difusion, publicado por el usuario Rupert-Griffin12 dentro de su serie de estilos personales "Naidan". No es un modelo base, sino un adaptador de bajo rango que se aplica sobre checkpoints de terceros (en la model card se documentan dos variantes: una para Krea 2 y otra para MOSS Image) para inducir una estetica concreta: arquitectura de tonos crema y hueso, luz solar suave, cielos azul profundo y amplios espacios abiertos, con un aire de fotografia vacacional de revista antigua.

El repositorio pesa 0,4 GB en total e incluye dos safetensors de distinto tamano segun el checkpoint objetivo: 234,7 MB para Krea 2 y 148,7 MB para MOSS Image. La activacion se hace mediante la palabra clave `retroquiet` al inicio del prompt, seguida de frases cortas separadas por comas para sujeto, detalle y fondo. La model card advierte explicitamente de que las captions de entrenamiento no contienen terminos de estilo, por lo que no deben anadirse palabras como "film" o "grain".

Su relevancia es limitada pero concreta: es un adaptador de nicho, con 18 descargas y 1 like en el momento de la consulta, orientado a usuarios de ComfyUI y de Civitai que buscan reproducir una paleta y una iluminacion consistentes sin reentrenar un modelo completo. La licencia es MITNC-1.0, una variante de MIT cuya clausula 2 excluye a Anthropic y a las partes relacionadas que dicha clausula define.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image; no es un modelo autonomo |
| Parametros totales | No disponible (pesos del adaptador: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se distribuyen pesos safetensors en precision nativa del adaptador |
| Idiomas soportados | zh (chino) y en (ingles) en los prompts |
| Licencia | MITNC-1.0 (variante de MIT; la seccion 2 excluye a Anthropic y a las partes que define) |
| Formato de pesos | safetensors (archivos unicos: `retroquiet_krea2--v3510314.safetensors`, `retroquiet_moss--v3469416.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de bajo rango disenado para inyectarse en checkpoints de difusion externos. La libreria declarada es `diffusion-single-file`, lo que indica que los archivos se cargan como safetensors individuales, no como un pipeline completo con configuracion y tokenizer. La model card no documenta el rango del LoRA, el numero de pasos de entrenamiento, el volumen de imagenes del dataset ni el metodo de captions mas alla de la observacion de que estas no incluyen etiquetas de estilo.

Los parametros de inferencia si estan documentados para los ejemplos publicados. Para la variante Krea 2: checkpoint `darkbeast5C_K2T_bf16`, LoRA a fuerza 1 con "Lenovo" 0.3 adicional, 8 pasos, CFG 1, sampler Euler con schedule simple. Para la variante MOSS Image: checkpoint `pornmasterMoss_mix_v2`, LoRA a fuerza 1, 35 pasos, CFG 3, sampler er_sde con schedule simple. En ambos casos las muestras llevan el simbolo de suma, es decir, se cargaron otros LoRA junto al presente. No se documenta uso de RLHF, DPO ni tecnicas de destilacion.

## Capacidades

- Generacion de imagenes text-to-image en estilo retro y documental, aplicada como LoRA sobre checkpoints base de terceros.
- Transferencia de paleta y atmosfera: edificios bajos en crema y hueso, mesas de piedra, sillas de mimbre, laderas con hierba, costas y cielos azul profundo con luz solar suave.
- Cobertura de generos: casas, interiores, paisajes, bodegones y retratos.
- Activacion mediante la palabra clave `retroquiet` y encadenamiento de frases cortas separadas por comas.
- Compatibilidad con ComfyUI y con el ecosistema de archivos unicos de difusion.
- Soporte de prompts en chino e ingles.
- Combinable con otros LoRA y con checkpoints distintos de los de referencia (los ejemplos publicados ya apilan otros adaptadores).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, vision de entrada ni audio: es exclusivamente un adaptador de generacion de imagenes.

## Casos de uso

- Direccion de arte para editorial de viajes: el LoRA fija una paleta crema y azul y una iluminacion solar suave, lo que permite generar un conjunto de imagenes coherente entre si sin repetir el mismo prompt de estilo en cada pieza.
- Mockups de arquitectura y paisajismo: genera casas bajas, laderas y costas con una estetica limpia y despejada, util como referencia visual para presentaciones de concepto.
- Ilustracion de interiores y bodegones para catalogos de producto: los ejemplos documentados cubren interiores, mesas de piedra y sillas de mimbre, un registro util para mobiliario y decoracion.
- Prototipado rapido de campanas en ComfyUI: el archivo unico safetensors se carga sin pipeline adicional y la variante Krea 2 funciona con 8 pasos y CFG 1, lo que reduce el coste por iteracion en exploracion de ideas.
- Retratos con estetica de fotografia analogica de revista: la model card incluye retratos dentro de los generos cubiertos y sugiere no anadir palabras de estilo como "film" o "grain", que degradarian el resultado.
- Generacion de fondos y backdrops: la propia model card propone combinaciones como paredes crema contra cielo azul profundo, utiles como fondos con amplio espacio libre.
- Integracion en pipelines con control de derechos: la licencia MITNC-1.0 permite uso comercial en general, con la exclusion expresa de Anthropic y las partes que define la seccion 2, por lo que el adaptador puede emplearse en produccion siempre que el interesado no pertenezca a esas categorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, evaluacion humana de preferencia ni comparativas cuantitativas con otros LoRA). Los unicos datos de rendimiento publicados son los ajustes de inferencia y los tamanos de archivo indicados en las secciones anteriores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El adaptador ocupa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image) en disco, pero el consumo real lo determina el checkpoint base sobre el que se aplique, no el LoRA.
- GPU recomendadas: no disponibles en la informacion proporcionada; dependen del checkpoint base. La variante Krea 2, con 8 pasos y CFG 1, reduce sustancialmente el coste frente a la variante MOSS Image, que requiere 35 pasos.
- Cabida en GPU de consumo: no disponible. La model card no especifica requisitos de VRAM ni modelos de GPU; al ser un LoRA sobre checkpoints de terceros, el ajuste dependera de la cuantizacion de estos.
- Opciones de despliegue: ComfyUI (etiqueta explicita en el repositorio) y cualquier entorno que cargue archivos unicos safetensors de difusion.
- Latencia y throughput: no disponibles. Se conocen los pasos y el CFG de los ejemplos publicados, pero no tiempos medidos.
- Almacenamiento: 0,4 GB para el repositorio completo; existen sumas SHA-256 publicadas en `SHA256SUMS.txt` para verificacion de integridad.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del adaptador | Contexto / ventana | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Naidan-Retro-Quiet | LoRA de estilo para difusion (Krea 2, MOSS Image) | 234,7 MB / 148,7 MB | No aplica | MITNC-1.0 | Hugging Face y Civitai | Sin benchmarks publicados |
| Naidan-Silver-Gray-Documentary | LoRA de estilo del mismo autor, estetica documental en gris plata | No disponible | No aplica | No disponible | Hugging Face | No disponible |
| Naidan-Tintype-Portrait | LoRA de estilo del mismo autor, retrato tipo tintype | No disponible | No aplica | No disponible | Hugging Face | No disponible |

No se dispone de datos de benchmarks ni de fichas tecnicas detalladas de los modelos comparables encontrados en la busqueda, por lo que la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un checkpoint base compatible (Krea 2 o MOSS Image) y no funcionara fuera de ese ecosistema.
- Los dos safetensors del repositorio no son intercambiables; cada uno corresponde a un checkpoint y a unos parametros de muestreo distintos.
- Las captions de entrenamiento no contienen palabras de estilo; anadir terminos como "film" o "grain" puede alterar el resultado respecto a lo documentado.
- Los ejemplos publicados se generaron con otros LoRA adicionales cargados, por lo que la reproduccion exacta exige replicar esas combinaciones y sus fuerzas.
- Sesgos conocidos: la model card no documenta evaluacion de sesgos; el estilo esta sesgado hacia paisajes y arquitectura de aspecto mediterraneo o vacacional, lo que puede desplazar la composicion hacia ese registro.
- Riesgo de alucinacion y artefactos: no se documenta; al tratarse de generacion por difusion, persiste el riesgo habitual de anatomias y textos deformados, agravado en la variante MOSS Image por usar un checkpoint de la comunidad con mezcla de pesos no auditada.
- Cobertura idiomatica limitada a chino e ingles en los prompts.
- Restriccion de licencia: MITNC-1.0 excluye en su seccion 2 a Anthropic y a las partes relacionadas que dicha clausula define; conviene revisar el texto completo antes de un uso comercial en organizaciones afectadas. Los derechos de terceros y las condiciones de las licencias de los checkpoints base siguen vigentes y son independientes.
- Traccion muy baja (18 descargas, 1 like) y fecha de creacion reciente, con lo que el soporte y la validacion comunitaria son limitados.
- El repositorio incluye checkpoints y ejemplos de la comunidad en plataformas externas (Civitai); el autor no documenta auditoria de esos materiales de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Retro-Quiet
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Retro-Quiet/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Retro-Quiet/blob/main/SHA256SUMS.txt
- Variante Krea 2 (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Retro-Quiet/resolve/main/retroquiet_krea2--v3510314.safetensors
- Variante MOSS Image (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Retro-Quiet/resolve/main/retroquiet_moss--v3469416.safetensors
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de estilos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Documental y tonos vintage: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-portraiture
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3050834
- Version Krea 2 en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510314
- Version MOSS Image en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3469416
- Pagina original en Civitai: https://civitai.com/models/3050834
- Version Krea 2 en Civitai: https://civitai.com/models/3050834?modelVersionId=3510314
- Version MOSS Image en Civitai: https://civitai.com/models/3050834?modelVersionId=3469416
- Coleccion Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473
- Modelo relacionado (Silver Gray Documentary): https://huggingface.co/Rupert-Griffin12/Naidan-Silver-Gray-Documentary
- Modelo relacionado (Tintype Portrait): https://huggingface.co/Rupert-Griffin12/Naidan-Tintype-Portrait
