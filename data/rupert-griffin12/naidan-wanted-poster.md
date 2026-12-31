# Rupert-Griffin12/Naidan-Wanted-Poster

## Resumen

Naidan-Wanted-Poster es un LoRA de un solo archivo (148,7 MB, formato safetensors) para generacion de imagenes texto-a-imagen, publicado por Rupert-Griffin12. Su proposito es especializar el modelo base MOSS Image en la generacion de carteles de "se busca" (wanted posters) de estilo estadounidense: papel color crema fijado con chinchetas a un corcho, titulo WANTED, linea de delito, un primer plano del rostro y una fotografia de cuerpo entero de la misma persona. El LoRA se activa mediante la palabra clave `wantedphotoposter`.

Se trata de un adaptador de bajo rango (LoRA) que se carga sobre checkpoints derivados de MOSS Image; el autor indica que funciona mejor con el checkpoint MOSS MIX_V2 en bf16. El repositorio ocupa 0,1 GB y contiene un unico archivo de pesos; no incluye el modelo base. La ficha se publica bajo licencia MITNC-1.0, una variante de la licencia MIT que excluye de su concesion a Anthropic y a las partes relacionadas definidas en su seccion 2.

El modelo esta etiquetado como `not-for-all-audiences` y dirigido a contenido para adultos. Su relevancia es acotada: no es un modelo de proposito general, sino un adaptador de estilo y composicion muy especifico para un tipo de cartel. Para desarrolladores, lo relevante es entender como integrar un LoRA de ComfyUI con un checkpoint concreto y que implicaciones tiene su licencia y su etiquetado de contenido sensible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre diffusion text-to-image; modelo base MOSS Image |
| Parametros totales | no disponible (archivo de 148,7 MB en safetensors; el rango y las dimensiones del LoRA no se publican) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ejemplos usan el checkpoint base en bf16) |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (licencia MIT modificada que excluye a Anthropic y partes relacionadas) |
| Formato de pesos | safetensors (archivo unico: `wantedphotoposter_moss--v3510434.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de difusion de archivo unico, pensado para ser cargado en un pipeline de ComfyUI sobre un checkpoint MOSS Image. La model card no detalla el rango, el alpha, la capa objetivo ni la arquitectura interna del adaptador; unicamente documenta el nombre del archivo, su hash SHA-256 y los ajustes recomendados de inferencia. El modelo base no se distribuye en este repositorio: quien lo use debe disponer de un checkpoint compatible, concretamente MOSS MIX_V2 (bf16) segun las pruebas del autor.

No hay informacion sobre los datos de entrenamiento: numero de imagenes, composicion del dataset, proceso de captura de captions, tecnicas de regularizacion o si se empleo un esquema de fine-tuning especifico. El autor indica que el LoRA se activa con `wantedphotoposter` y que trabaja con fuerza 0,8–1,0. Los ajustes de ejemplo registrados en la model card son 35 pasos, CFG 3 y sampler/scheduler `er_sde` / `simple` sobre `pornmasterMoss_mix_v2_bf16`.

## Capacidades

- Generacion texto-a-imagen especializada en carteles de "se busca" de estilo estadounidense: cabecera WANTED, linea de delito, primer plano y fotografia de cuerpo entero de la misma persona.
- Soporte de escenarios variados: papel fijado a un corcho, pegado a una pared o sobre un escritorio; color de papel controlable en el prompt.
- Delitos predefinidos observados en el material de referencia: robo de arte, allanamiento, incendio provocado, fraude, robo de coches, atraco, falsificacion, robo a banco, robo de mercancias y robo de joyas.
- Control de texto del cartel mediante literales entre comillas dentro del prompt.
- Prompt bilingue: el autor proporciona plantillas en ingles y en chino.
- No es un modelo de lenguaje: no hay soporte de tool calling, agentes, razonamiento multi-paso, vision de entrada ni modo "thinking" (etiquetas think inexistentes).

## Casos de uso

- Generacion de atrezo para juegos de rol de mesa o novelas graficas: el LoRA produce carteles creibles y consistentes con la ambientacion del oeste o criminal, con tipografia WANTED y delito legibles en la imagen.
- Concept art para videojuegos: sirve para poblar escenarios con carteles ambientales que reutilizan la misma plantilla visual, lo que ahorra trabajo de diseno repetitivo.
- Prototipado de escenas narrativas: integrado en ComfyUI con el checkpoint MOSS MIX_V2, permite iterar rapidamente sobre composicion (corcho vs. pared vs. mesa) cambiando solo el prompt.
- Ilustracion editorial para articulos sobre crimen, historia o ficcion policiaca, siempre que el uso comercial cumpla con la licencia MITNC-1.0.
- Creacion de material promocional tematico para eventos (juegos de misterio, actividades de rol en vivo) donde se necesita un cartel con texto controlado y una foto de personaje ficticio.
- Experimentacion creativa en entornos de investigacion sobre tecnicas de LoRA: este adaptador ejemplifica el uso de palabras clave y de prompt estructurado para controlar tanto la composicion como la tipografia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA pesa 148,7 MB en safetensors; su huella de VRAM adicional es pequena en relacion con el checkpoint base.
- La VRAM total vendra determinada por el checkpoint MOSS Image subyacente (no indicada en el repositorio). La model card referencia su uso en bf16, lo que implica requisitos propios del modelo base mas que del LoRA.
- El autor probo con `pornmasterMoss_mix_v2_bf16`, 35 pasos, CFG 3, sampler `er_sde` y schedule `simple`.
- El tag `comfyui` y el empaquetado de archivo unico indican que el flujo principal de despliegue es ComfyUI; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un LoRA de difusion de este tipo).
- No hay datos de latencia ni de throughput. Con 35 pasos y CFG 3, el coste de inferencia es el tipico de un modelo de difusion de imagen a ese regimen, pero el repositorio no ofrece mediciones.
- Cabe en GPU de consumo en la medida en que lo haga el checkpoint base; el repositorio no confirma que el base corra en GDDR de consumo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Wanted-Poster | LoRA de difusion sobre MOSS Image | no disponible (archivo 148,7 MB) | no disponible | sin benchmarks | MITNC-1.0 | Hugging Face + Civitai |
| Naidan-Outfit Control | LoRA de difusion del mismo autor | no disponible | no disponible | sin benchmarks | no disponible en la fuente | Hugging Face |
| Naidan-Home-CCTV HD | LoRA de difusion del mismo autor | no disponible | no disponible | sin benchmarks | no disponible en la fuente | Hugging Face |
| Checkpoint MOSS Image base | Modelo de difusion completo | no disponible | no disponible | sin benchmarks | no disponible | Solo como base |

No se dispone de modelos directamente comparables en la misma tarea (carteles de "se busca") con datos verificables de parametros o benchmarks. Los modelos mas cercanos son los otros LoRA del mismo autor, publicados en su coleccion "Naidan 12 Mature".

## Limitaciones y advertencias

- Contenido para adultos: el repositorio esta etiquetado como `not-for-all-audiences` y el autor advierte explicitamente de que es material 18+ con temas maduros o clasificacion para adultos en el sitio original.
- Dependencia del modelo base: es un LoRA, no un modelo autonomo. Sin el checkpoint MOSS MIX_V2 u otro compatible, el archivo safetensors no es utilizable; el repositorio no incluye el base.
- Rendimiento dependiente de la configuracion: el autor recomienda fuerza 0,8–1,0 y una receta concreta (35 pasos, CFG 3, er_sde/simple); otros valores no estan documentados.
- Licencia restrictiva: MITNC-1.0 es una licencia MIT modificada que excluye a Anthropic y partes relacionadas de la concesion. Cualquier uso comercial debe revisar el texto completo de la licencia en el repositorio antes de integrarlo en produccion.
- Derechos de terceros: el propio autor advierte de que los derechos de terceros y las licencias de las dependencias subyacentes permanecen vigentes, lo que es relevante al usar un checkpoint base externo.
- Idiomas: la documentacion explicita zh y en; no se documenta el comportamiento con prompts en otros idiomas, y el texto del cartel se genera en esos idiomas.
- Sin benchmarks ni evaluacion cuantitativa: no hay datos de fidelidad, consistencia de rostros entre la foto grande y la de cuerpo entero, ni tasas de fallo tipografico.
- Riesgo de alucinacion tipografica: al ser un modelo de difusion de imagen con texto incrustado, la legibilidad exacta del texto del cartel no esta garantizada por mediciones del repositorio.
- Repositorio muy reciente y con poca traccion: 15 descargas y 1 like en la fecha de consulta, sin evidencia de verificacion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Wanted-Poster
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Wanted-Poster/resolve/main/wantedphotoposter_moss--v3510434.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Wanted-Poster/blob/main/LICENSE
- SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Wanted-Poster/blob/main/SHA256SUMS.txt
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3079331
- Portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie para adultos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Listado original en Civitai: https://civitai.com/models/3079331
- Version en Civitai: https://civitai.com/models/3079331?modelVersionId=3510434
- Imagenes de ejemplo en Civitai: https://civitai.com/images/151715321, https://civitai.com/images/151715341, https://civitai.com/images/151715328, https://civitai.com/images/151715343
- Coleccion "Naidan 12 Mature": https://huggingface.co/collections/Rupert-Griffin12/naidan-12-mature-6b339e2043183f8dc7ae89bb
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Outfit-Control, https://huggingface.co/Rupert-Griffin12/Naidan-0p5x-Ultra-Wide-Selfie, https://huggingface.co/Rupert-Griffin12/Naidan-Home-CCTV-HD, https://huggingface.co/Rupert-Griffin12/Naidan-Hidden-View, https://huggingface.co/Rupert-Griffin12/Naidan-Backyard-Hot-Tub, https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash
