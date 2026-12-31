# Rupert-Griffin12/Naidan-DickChart

## Resumen

Naidan-DickChart es un LoRA de concepto para modelos de difusion de texto a imagen, alojado por el usuario Rupert-Griffin12 en Hugging Face y orientado a la generacion de graficos de comparacion de tamano de genitales masculinos con personajes adultos ficticios. El archivo distribuido es un unico safetensors de 234,7 MB pensado para cargarse sobre el checkpoint Krea 2 (la model card cita `darkbeast3_krea2_fp8` como modelo de prueba), y funciona con flujos tipo ComfyUI mediante la libreria `diffusion-single-file`.

El LoRA fija una estructura de filas y columnas muy concreta: en cada fila aparece una cara recortada a la izquierda, una representacion horizontal en el centro y una regla de medicion debajo, con etiquetas de longitud relativa o absoluta en centimetros y pulgadas. La model card incluye instrucciones detalladas de prompt (trigger `dickchart`, conteo `1boy`/`2boys`/`3boys` y tag de composicion `measuring ruler, side by side comparison chart, showing only his face`) y valores recomendados de peso entre 0,75 y 0,90, con CFG 1,25, 22 pasos y sampler Euler simple en los ejemplos publicados.

Es relevante ahora por su caracter de caso limite en la difusion open source: un LoRA de nicho con marca de contenido para adultos (`not-for-all-audiences`, `naidan-mature`), licencia personalizada `mitnc-1.0` y un flujo de publicacion que enlaza a Civitai, a un portfolio externo y a un archivo SHA-256. Para desarrolladores e investigadores sirve como ejemplo de control fino de composicion, tipografia ausente y coherencia numerica en modelos de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion de texto a imagen (checkpoint base citado: Krea 2; arquitectura interna del base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusion) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; la cuantizacion depende del checkpoint base) |
| Idiomas soportados | zh, en (idiomas de la documentacion y de los prompts) |
| Licencia | mitnc-1.0 (campo `license: other` con `license_name: mitnc-1.0`) |
| Formato de pesos | safetensors (single file, libreria `diffusion-single-file`) |
| Tamano del repo | 0,2 GB (archivo LoRA de 234,7 MB) |
| Trigger | `dickchart` |
| Peso recomendado del LoRA | 0,75 - 0,90 |
| Ajustes de ejemplo | 22 pasos, CFG 1,25, sampler Euler con schedule simple |
| Descargas / likes | 15 descargas, 1 like |
| Etiqueta de contenido | `not-for-all-audiences`, `naidan-mature` (solo adultos, 18+) |

## Arquitectura y entrenamiento

Se trata de un LoRA, no de un modelo completo: el adaptador se aplica sobre un checkpoint de difusion de texto a imagen identificado en la model card como Krea 2, con el que se generaron las imagenes de ejemplo. El peso del adaptador es de 234,7 MB en un unico archivo safetensors, lo que es coherente con un LoRA de rango bajo sobre un modelo base de difusion de gran tamano, aunque el rango, los modulos objetivo y el numero de parametros entrenables no se declaran y quedan como no disponibles. La model card menciona un nombre de archivo de entrenamiento del tipo `DickChart_krea2_*_epoch_10.safetensors`, lo que sugiere un entrenamiento de 10 epocas con captions cortos seguidos de un parrafo descriptivo.

El conjunto de entrenamiento se compone de imagenes de graficos de comparacion de tres columnas conceptuales (cara, representacion horizontal y regla) a las que se recortaron las bandas de titulo, la ficha biografica de la derecha y la tira de nombres de la izquierda, de modo que el adaptador aprenda solo el nucleo del grafico. Los captions usan los valores reales de la regla en centimetros y pulgadas e indican explicitamente que personaje es mas corto o mas largo en la misma tarjeta; la model card insiste en que no se deben pedir tarjetas con texto legible ni nombres de personajes. No hay informacion sobre volumen de imagenes, composicion del dataset, uso de RLHF/DPO (no aplica a un LoRA de difusion) ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de imagenes de texto a imagen mediante LoRA aplicado a un checkpoint de difusion (Krea 2 en los ejemplos publicados).
- Control de composicion en rejilla: filas con recorte de rostro a la izquierda, elemento horizontal central y regla de medicion debajo.
- Conteo controlado de sujetos mediante los tags `1boy`, `2boys` y `3boys`, que deben coincidir con el numero de filas.
- ETIQUETADO de longitudes relativas entre filas (`the shortest of the three`, `medium length of the three`, `the longest of the three`) y absolutas con unidades (`about 13cm`, `measuring 13cm (5.1 inches) on the ruler`).
- Soporte de atributos morfologicos y accesorios mencionados en la model card, como `uncut`, `flared mushroom glans`, `upward curve` o `chastity cage`.
- Prompting bilingue: documentacion y ejemplos en chino y en ingles, con estructura recomendada de tags cortos seguidos de un parrafo `Caption:`.
- Integracion con ComfyUI mediante archivos safetensors individuales (tag `comfyui`).
- Sin capacidades de razonamiento, tool calling, agentes, vision, audio ni generacion de codigo: el modelo es exclusivamente de generacion de imagenes.

## Casos de uso

- Serie editorial 18+: generacion de ilustraciones de comparacion con personajes adultos ficticios para publicaciones de nicho, aprovechando la estructura fija de filas y la regla medida en centimetros que impone el LoRA.
- Control de composicion en difusion: uso del adaptador como ejemplo de especificacion estructural en el prompt (filas, recortes de cara, barra de medicion) para estudiar como un LoRA de concepto fuerza un layout determinado.
- Pruebas de coherencia de conteo en modelos de difusion: comparar `1boy`, `2boys` y `3boys` permite medir si el modelo respeta el numero de sujetos frente al numero de filas solicitadas.
- Evaluacion de trade-off de peso: con valores recomendados de 0,75 a 0,90, el LoRA se presta a barridos sistematicos de peso y CFG (1,25 en los ejemplos) para medir deriva de composicion.
- Flujos en ComfyUI: integracion en grafos locales con checkpoint FP8 (`darkbeast3_krea2_fp8`) y sampler Euler con schedule simple, documentando latencia y calidad en 22 pasos.
- Investigacion sobre sesgos y contenido para adultos: como caso de estudio de modelos de nicho con licencia restrictiva y etiqueta `not-for-all-audiences`, util para politicas de moderacion y filtrado en plataformas.
- Reproducibilidad y auditoria: verificacion de integridad mediante el archivo SHA-256 publicado y trazabilidad entre version de Civitai (3270550) y archivo descargado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta ajustes de inferencia observados en las imagenes de ejemplo: 22 pasos, CFG 1,25, sampler Euler con schedule simple, LoRA a 0,8 y checkpoint `darkbeast3_krea2_fp8` con otros LoRA adicionales cargados en esos ejemplos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma aislada; el LoRA ocupa 234,7 MB pero requiere cargar el checkpoint base Krea 2. La model card usa una variante FP8, lo que reduce el requisito frente a precision completa.
- GPU recomendadas: no especificadas. Para un checkpoint de difusion de gran tamano con variante FP8, son razonables GPUs de 24 GB o mas (RTX 4090, A100, H100); no obstante, no hay datos oficiales de memoria del checkpoint base en la informacion disponible.
- Cabe en GPU de consumo: no confirmado; el uso de un checkpoint FP8 sugiere que una RTX 4090 de 24 GB es el objetivo probable, sin confirmacion por parte del autor.
- Opciones de despliegue: ComfyUI (tag explicito `comfyui`) con archivos safetensors individuales; libreria `diffusion-single-file`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles. Numero de pasos recomendado en los ejemplos: 22.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Ajustes publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-DickChart (este LoRA) | LoRA de concepto sobre Krea 2 | 234,7 MB (adaptador) | 22 pasos, CFG 1,25, Euler simple, peso 0,75-0,90 | mitnc-1.0 | Hugging Face + Civitai |
| LoRA de concepto genericos para Krea 2 | LoRA sobre mismo base | no disponible | no disponible | no disponible | no disponible |
| LoRA de personajes (Pony/Illustrious/SDXL) | LoRA sobre SDXL y familia | tipicamente 50-300 MB | no disponible | variable | Civitai y Hugging Face |
| Checkpoint base Krea 2 | Modelo completo de difusion | no disponible | no disponible | no disponible | no disponible |

No hay datos publicados de comparacion directa contra otros LoRA del mismo checkpoint base en la informacion disponible; la comparacion se limita al tipo de artefacto y al tamano del adaptador.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta marcado como `not-for-all-audiences` y `naidan-mature`; la model card exige personajes adultos ficticios y prohibe explicitamente menores.
- Licencia restrictiva: `mitnc-1.0` (campo `license: other`), con texto en el repositorio; no se detalla si permite uso comercial, por lo que cualquier uso en produccion exige revisar el archivo LICENSE enlazado.
- Riesgo de texto ilegible: la model card advierte de que el modelo tiende a generar texto en ingles corrupto si se le piden tarjetas con nombre o edad; recomienda no solicitar `NAME / AGE` ni texto legible.
- Dependencia del checkpoint base: es un LoRA de Krea 2; cargarlo sobre otro modelo de difusion invalida los resultados y los ajustes de ejemplo.
- Riesgo de errores de conteo: el numero de personas debe coincidir con el numero de filas (`1boy`/`2boys`/`3boys`); si no, la comparativa de longitudes se desordena.
- Riesgo de alucinacion estructural: la propia model card advierte de que 13 cm y 21 cm pueden renderizarse con longitudes parecidas si no se separan lo suficiente en el prompt.
- Idiomas: cero informacion sobre el comportamiento con prompts en castellano; la documentacion esta en chino e ingles.
- Uso en produccion: 15 descargas y 1 like indican una adopcion marginal y un historial de validacion muy limitado; no hay benchmarks ni informes de estabilidad.
- Contenido sensible: la generacion de imagenes sexuales explicitas conlleva obligaciones legales y de politica de plataforma en funcion de la jurisdiccion y del servicio que las aloje.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-DickChart
- Archivo de pesos (Krea 2, v3270550, 234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-DickChart/resolve/main/dickchart--v3270550.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-DickChart/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-DickChart/blob/main/SHA256SUMS.txt
- Version en Civitai: https://civitai.com/models/2892669?modelVersionId=3270550
- Guia del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie madura del portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Encuadre y composicion: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-adultframe
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2892669
