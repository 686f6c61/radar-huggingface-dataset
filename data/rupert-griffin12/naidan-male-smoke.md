# Rupert-Griffin12/Naidan-Male-Smoke

## Resumen

Naidan-Male-Smoke es un LoRA de difusion para generacion de imagen a partir de texto (text-to-image) especializado en la representacion de la accion de fumar en personajes masculinos: posicion de los dedos, del cigarrillo, perfil de la cara y direccion del humo. Lo publica el autor Rupert-Griffin12 dentro de su serie de "detalles y materiales" (Naidan), y se distribuye como dos safetensors de archivo unico compatibles con ComfyUI: una version para el modelo base Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB).

El modelo resuelve un problema muy concreto en flujos de generacion de imagen: los detalles finos de manos, cigarrillos y humo son propensos a artefactos. Este LoRA se activa con la palabra clave `malesmoke` y se combina con prompts descriptivos en ingles o chino. Es relevante dentro del ecosistema de ComfyUI y Civitai porque enlaza directamente con el modelo original (modelo 3012685) y aporta ajustes de inferencia probados (pasos, CFG y sampler) para cada modelo base.

No se trata de un modelo de lenguaje ni de un transformer de texto: es un adaptador de difusion de bajo rango (LoRA) que se superpone a checkpoints externos. Por tanto, sus "parametros" no se publican como un total independiente y el repo ocupa solo 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion (adaptador de bajo rango) sobre modelos base Krea 2 y MOSS Image; pipeline text-to-image |
| Parametros totales | No disponible (no se publica el rango ni el numero de tensores del adaptador) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica como modelo de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors (lo que implica pesos de difusion sin los cuantizados es por el modelo base) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MITNC-1.0 (tipo "other"; la seccion 2 excluye a Anthropic y a las partes que define) |
| Formato de pesos | safetensors, archivo unico (diffusion-single-file) para ComfyUI |

## Arquitectura y entrenamiento

Es un LoRA de difusion, disenado para cargarse junto a un checkpoint base compatible. Se ofrecen dos variantes entrenadas sobre el mismo conjunto de datos: `malesmoke_krea2--v3485272.safetensors` para el modelo base Krea 2 y `malesmoke--v3419306.safetensors` para MOSS Image. El peso de la variante Krea 2 es mayor (234,7 MB frente a 148,7 MB), lo que indica un adaptador de mayor rango o dimension distinta en cada caso; la model card no detalla los rangos.

La model card describe el uso por prompts: empezar con la palabra clave `malesmoke`, especificar la ubicacion, si el personaje esta encendiendo el cigarrillo o exhalando humo, y de donde procede la luz. Tambien recomienda describir explicitamente los dedos, el cigarrillo y el perfil de la cara, y dar direccion al humo. Se publican dos configuraciones de inferencia probadas en las imagenes de muestra: Krea 2 (con otros LoRA superpuestos), 8 pasos, CFG 1, sampler Euler con schedule simple; MOSS Image (tambien con otros LoRA), 50 pasos, CFG 3, Euler con schedule simple. Para Krea 2 se sugiere una intensidad de LoRA de 1.0 combinada con un LoRA "Lenovo" de 0.3. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de refinamiento (RLHF/DPO no aplican a un LoRA de difusion).

## Capacidades

- Generacion de imagen text-to-image orientada a retrato masculino fumando.
- Control fino de la accion: posicion de dedos, posicion del cigarrillo, perfil de la cara, estado (encendiendo o exhalando) y direccion del humo.
- Integracion como LoRA en ComfyUI y flujos basados en diffusion-single-file.
- Uso con dos modelos base documentados: Krea 2 y MOSS Image.
- Prompts en chino e ingles.
- Capacidad combinatoria con otros LoRA (las imagenes de muestra cargan LoRA adicionales; p. ej., Lenovo a 0.3 en Krea 2).
- No incluye tool calling, agentes, vision ni capacidades de texto: es un adaptador de generacion de imagen.

## Casos de uso

- Generacion de imagenes de personaje con accion de fumar: el LoRA fija la consistencia de manos, cigarrillo y humo con la palabra clave `malesmoke`, evitando los artefactos tipicos de manos al generar acciones finas.
- Storyboarding cinematografico: describiendo perfil, direccion del humo y origen de la luz se logran planos de personaje fumando con control compositivo, util para previsualizar secuencias.
- Ilustracion editorial y de moda: combinado con checkpoints masculinos, el LoRA permite imagenes de editorial con un gesto concreto (encender, exhalar) y una puesta de luz definida.
- Integracion en ComfyUI: al ser diffusion-single-file, se carga directamente en el nodo de LoRA sobre Krea 2 o MOSS Image sin reconvertir, y se ajusta la intensidad (1.0 en Krea 2, 0.5 en MOSS Image en los ejemplos).
- Generacion de variaciones con control de luz: con prompts que indican la fuente de luz y la direccion del humo se obtienen variantes coherentes de una misma escena para un moodboard.
- Combinacion con LoRA de detalles complementarios: los materiales y marcas de piel del mismo autor (Veins, Brand Scar, MaleSkinMark) se pueden encadenar sobre el mismo personaje para retratos de cuerpo y detalle.
- Experimentacion de inferencia: las configuraciones publicadas (8 pasos/CFG 1 en Krea 2; 50 pasos/CFG 3 en MOSS Image) sirven como punto de partida reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no se publica un requisito especifico. El LoRA pesa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); el requisito real lo marca el checkpoint base y el sampler, no el adaptador.
- GPU recomendadas: no disponible; depende del modelo base (Krea 2 o MOSS Image) que se cargue en ComfyUI.
- Cabe en GPU de consumo: si, siempre que el checkpoint base quepa; el LoRA anade menos de 0,25 GB de pesos.
- Opciones de despliegue: ComfyUI (flujo documentado), pipeline text-to-image con safetensors de archivo unico; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles; la card indica pasos (8 en Krea 2, 50 en MOSS Image) y CFG (1 y 3 respectivamente) como configuraciones probadas.

## Comparativa con modelos similares

No se han listado modelos comparables en la informacion disponible. Se puede tener en cuenta que el autor publica otras obras de la misma serie de detalles (Veins, Brand Scar, MaleSkinMark) y que existen dos variantes del propio LoRA (Krea 2 y MOSS Image).

| Modelo | Base | Tamano del adaptador | Palabra clave | Licencia |
|---|---|---|---|---|
| Naidan-Male-Smoke (Krea 2) | Krea 2 | 234,7 MB | `malesmoke` | MITNC-1.0 |
| Naidan-Male-Smoke (MOSS Image) | MOSS Image | 148,7 MB | `malesmoke` | MITNC-1.0 |
| Naidan-Veins | no disponible | no disponible | no disponible | no disponible |
| Naidan-Brand-Scar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia MITNC-1.0: la seccion 2 excluye a Anthropic y a las partes que define; conviene revisar el texto completo antes de uso comercial.
- Los derechos de terceros y los terminos de los modelos base (Krea 2, MOSS Image) siguen aplicando y no se detallan en la card.
- El LoRA esta entrenado y orientado a personajes masculinos fumando; fuera de ese dominio puede degradar la calidad del modelo base.
- Requiere ajustar intensidad y pasos del modelo base; los valores de ejemplo son orientativos (la card marca con "+" los que llevan otros LoRA).
- Riesgo de artefactos en manos y humo si el prompt no describe dedos, cigarrillo y direccion, como advierte el autor.
- Solo chino e ingles en los prompts.
- No se publican parametros, rangos del adaptador, dataset ni evaluaciones cuantitativas, por lo que el rendimiento no es verificable mas alla de las imagenes de muestra.
- Contenido de cigarrillos/humo: comprobar politicas de uso y moderacion en la plataforma de destino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Smoke
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Smoke/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Smoke/blob/main/SHA256SUMS.txt
- Descarga Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Smoke/resolve/main/malesmoke_krea2--v3485272.safetensors?download=true
- Descarga MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Smoke/resolve/main/malesmoke--v3419306.safetensors?download=true
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3012685
- Serie detalles y materiales: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/details
- Serie armas, piel y gestos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/details/details-skin
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3485272
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3419306
- Civitai (original): https://civitai.com/models/3012685
- Civitai Krea 2: https://civitai.com/models/3012685?modelVersionId=3485272
- Civitai MOSS Image: https://civitai.com/models/3012685?modelVersionId=3419306
- Ejemplos en Civitai: https://civitai.com/images/149932418, https://civitai.com/images/149932420, https://civitai.com/images/149932423, https://civitai.com/images/146317635, https://civitai.com/images/146317647
- Coleccion de Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-08-details-and-materials-6b339d782d45f98187fefbab
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Veins-Visible-Arm-Veins, https://huggingface.co/Rupert-Griffin12/Naidan-Brand-Scar-Raised-Skin-Marks, https://huggingface.co/Rupert-Griffin12/Naidan-MaleSkinMark-Tatoo-and-Scar
