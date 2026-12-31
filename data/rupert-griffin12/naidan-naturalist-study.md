# Rupert-Griffin12/Naidan-Naturalist-Study

## Resumen

Naidan-Naturalist-Study es un LoRA de generación de imagen (text-to-image) publicado por Rupert-Griffin12 bajo el identificador `Rupert-Griffin12/Naidan-Naturalist-Study`. No es un modelo de lenguaje, sino un adaptador de bajo rango pensado para un checkpoint base concreto (Krea 2) que produce láminas de estilo naturalista: una figura humana de cuerpo entero centrada sobre papel blanco, con viñetas de detalle a su alrededor y un título en tipografía con serif.

El adaptador se distribuye como archivo único en formato safetensors (aproximadamente 234,7 MB) y está pensado para flujos de trabajo con ComfyUI. Su caso de uso es muy específico: ilustración científica de estilo retro, enciclopedias antiguas y fichas de personaje con estética de cuaderno de campo. El repositorio ocupa 0,2 GB y tiene un volumen de descargas muy bajo (11 descargas y 1 like en el momento de la consulta), lo que lo sitúa como un recurso de nicho dentro de la comunidad de arte generativo.

La relevancia de la ficha es acotada: sirve para documentar un LoRA de autor individual con licencia propia (MITNC-1.0) y con parámetros de inferencia publicados, no para evaluar un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) para modelo de difusión text-to-image; checkpoint base de referencia: Krea 2 |
| Parametros totales | no disponible (el peso del adaptador es de 234,7 MB en safetensors; no se declara el número de parámetros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusión) |
| Tipos de cuantizacion | no disponible; se publica un único archivo en safetensors, compatible con el checkpoint base en fp8 (`darkbeast5c_fp8` en los ejemplos registrados) |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (etiquetada como `other`) |
| Formato de pesos | safetensors (archivo único, `89_malenaturaliststudy--v3408807.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) aplicado sobre un modelo de difusión de texto a imagen, identificado en la model card como Krea 2. El repositorio se etiqueta con `library_name: diffusion-single-file`, `pipeline_tag: text-to-image` y los tags `lora`, `comfyui`, `naidan`, `naidan-art` y `krea2`. El artefacto es un único archivo safetensors de 234,7 MB con identificador de versión `v3408807`.

No se publican en la información disponible detalles sobre el dataset de entrenamiento, el número de imágenes, los pasos de entrenamiento, el rank del adaptador ni la técnica de ajuste empleada. La model card únicamente documenta el resultado estético buscado (figura de cuerpo entero centrada, viñetas de detalle, título con serif, papel blanco) y una configuración de inferencia observada en los ejemplos públicos: LoRA con intensidad 0,8, 8 pasos, CFG 1, sampler Euler con schedule simple, sobre el checkpoint `darkbeast5c_fp8`. Los ejemplos marcados con "＋" indican que se cargaron otros LoRA adicionales en la misma generación.

## Capacidades

- Generación de imagen text-to-image en estilo de lámina naturalista: figura humana de cuerpo entero centrada sobre papel blanco, viñetas de estudio de detalle y título en tipografía con serif.
- Aplicación como adaptador sobre el checkpoint base Krea 2, no como modelo autónomo.
- Integración en ComfyUI mediante carga de LoRA con intensidad ajustable (0,8 en los ejemplos registrados).
- Prompts y documentación en chino (zh) e inglés (en).
- Palabras de activación sugeridas: `malenaturaliststudy`, extraída de los prompts de las muestras públicas y ofrecida como punto de partida, sin obligación de uso.
- Configuración de inferencia rápida: 8 pasos con CFG 1 y sampler Euler simple.
- Compatibilidad con apilamiento de otros LoRA en la misma generación (marcado con "＋" en los ejemplos).

## Casos de uso

- Fichas de personaje con estética de cuaderno de campo: el LoRA está entrenado para colocar una figura de cuerpo entero en el centro y rodearla de viñetas de detalle, lo que produce directamente láminas de referencia de personaje sin composición manual posterior.
- Ilustración de enciclopedias y publicaciones de divulgación: el estilo de especimen sobre papel blanco con título con serif encaja con láminas de historia natural, botánica o etnografía de aspecto retro.
- Material de apoyo para juegos de rol o narrativa: generación de "estudios de espécimen" de personajes y criaturas con anotaciones visuales de detalle alrededor de la figura principal.
- Mockups de láminas decorativas: producción de pósteres o impresiones con composición ya resuelta (título, figura central, viñetas laterales) para tiendas de arte impreso.
- Prototipado visual rápido en ComfyUI: con 8 pasos, CFG 1 y sampler Euler simple, el ciclo de iteración es corto, lo que permite explorar variaciones de una misma lámina en pocos segundos sobre GPUs de consumo.
- Mezcla con otros LoRA de la misma serie: los ejemplos públicos combinan este adaptador con otros LoRA, de modo que puede emplearse como capa de composición y estilo sobre una generación cuyo contenido controla otro adaptador.
- Referencia de estilo para entrenamiento posterior: las muestras públicas y la configuración registrada sirven como conjunto de validación al entrenar adaptadores con una estética similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un LoRA de generación de imagen no se reportan métricas estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K) ni métricas cuantitativas de calidad de imagen (FID, CLIP score y similares).

Los únicos datos operativos publicados son los de la configuración de inferencia de los ejemplos:

| Version | Checkpoint | LoRA (intensidad) | Steps | CFG | Sampler · Schedule |
|---|---|---|---|---|---|
| Krea 2 ＋ | `darkbeast5c_fp8` | 0,8 | 8 | 1 | Euler · simple |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica. El adaptador pesa 234,7 MB, pero la VRAM depende del checkpoint base Krea 2 cargado en fp8 y de la resolución de salida, datos no publicados en la información disponible.
- GPU recomendadas: no disponible. Con 8 pasos y CFG 1 la carga de cómputo por imagen es baja para un modelo de difusión, lo que en la práctica encaja con GPU de consumo, pero no se declara un modelo concreto.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del adaptador y el bajo número de pasos, aunque no se publican requisitos mínimos ni resoluciones probadas.
- Opciones de despliegue: ComfyUI es el flujo documentado en la model card (tags `comfyui` y librería `diffusion-single-file`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput estimados: no disponible. No se publican tiempos por imagen ni rendimiento en imágenes por segundo.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada. La comparativa se limita a lo que la propia model card enlaza dentro de la misma serie del autor:

| Modelo | Tipo | Checkpoint base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-Naturalist-Study | LoRA de imagen (estudio naturalista) | Krea 2 | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Soviet-1930-Art | LoRA de imagen (pintura soviética de los años 30) | no disponible | no disponible | Hugging Face |
| Naidan-Sketch-Line | LoRA de imagen (línea y boceto) | no disponible | no disponible | Hugging Face |
| Naidan-Illuminated-Manuscript-Fables | LoRA de imagen (manuscrito iluminado) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Estilo muy restringido: el adaptador está entrenado para una composición concreta (figura centrada, papel blanco, título con serif, viñetas de detalle). Fuera de ese esquema su comportamiento no está documentado.
- Dependencia del checkpoint base: los ejemplos están hechos sobre Krea 2 con el checkpoint `darkbeast5c_fp8`. No se documenta el resultado con otros checkpoints.
- Licencia MITNC-1.0 con cláusula de exclusión: la sección 2 excluye a Anthropic y a las partes que la propia cláusula define. Debe revisarse el texto íntegro de la licencia antes de cualquier uso comercial, y tenerse en cuenta que los derechos de terceros y las licencias upstream de los componentes subyacentes permanecen sin cambios.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomías incorrectas, texto ilegible en los títulos y detalles incoherentes en las viñetas; no se han publicado evaluaciones de fidelidad anatómica ni de calidad tipográfica.
- Sesgos: no se ha publicado documentación sobre sesgos demográficos, de género ni culturales en el conjunto de entrenamiento.
- Idiomas: solo se declaran zh y en. Los títulos y textos generados en otros idiomas no están cubiertos.
- Madurez del recurso: 11 descargas y 1 like, con última actualización el 2026-12-31. Se recomienda validar las muestras con prompts propios antes de incorporarlo a cualquier flujo de producción.
- Sin datos de entrenamiento publicados: no es posible evaluar la procedencia de las imágenes de entrenamiento ni las implicaciones de derechos sobre ellas.
- Parámetros de inferencia observados, no obligatorios: el autor indica que la palabra de activación y la configuración de ejemplo son un punto de partida extraído de las muestras, sin que su uso sea obligatorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Naturalist-Study
- Archivo de pesos (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Naturalist-Study/resolve/main/89_malenaturaliststudy--v3408807.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Naturalist-Study/blob/main/LICENSE
- Sumas de verificación SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Naturalist-Study/blob/main/SHA256SUMS.txt
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descarga: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3004578
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de arte y miniaturas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art
- Pintura, line y estudios: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art/art-fineart
- Versión en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3408807
- Listado original en Civitai: https://civitai.com/models/3004578?modelVersionId=3408807
- Ejemplo 01 en Civitai: https://civitai.com/images/145832177
- Ejemplo 02 en Civitai: https://civitai.com/images/145832180
- Ejemplo 03 en Civitai: https://civitai.com/images/145832174
- Ejemplo 04 en Civitai: https://civitai.com/images/145832178
- Ejemplo 05 en Civitai: https://civitai.com/images/145832185
- Muestra 01: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145832177.jpg
- Muestra 02: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145832180.jpg
- Muestra 03: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145832174.jpg
- Muestra 04: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145832178.jpg
- Muestra 05: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145832185.jpg
- Obras relacionadas, Soviet 1930 Art: https://huggingface.co/Rupert-Griffin12/Naidan-Soviet-1930-Art
- Obras relacionadas, Sketch Line: https://huggingface.co/Rupert-Griffin12/Naidan-Sketch-Line
- Obras relacionadas, Illuminated Manuscript Fables: https://huggingface.co/Rupert-Griffin12/Naidan-Illuminated-Manuscript-Fables
- Colección en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-09-art-and-miniatures-6b339d8a2d45f98187feffea
