# Rupert-Griffin12/Naidan-Backrooms

## Resumen

Naidan-Backrooms (黄色迷宫 · Backrooms) es un LoRA de estilo visual para generación de imágenes por difusión, publicado por el usuario Rupert-Griffin12 dentro de su colección artística "Naidan". El adaptador reproduce la estética de los "Backrooms": papel de pared amarillo monótono, moqueta beige húmeda, paneles fluorescentes zumbando, habitaciones idénticas repetidas hasta el infinito y las piscinas de baldosa blanca con agua turquesa inmóvil, con un acabado de fotografía digital antigua ligeramente sobreexpuesta y con dominante amarillo-verde.

El repositorio distribuye dos versiones del LoRA en formato single-file safetensors: una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con la palabra de activación `backroomstyle`. El paquete completo ocupa 0,4 GB y está pensado para ComfyUI. Es relevante ahora porque ejemplifica el ecosistema de adaptadores LoRA publicados en Hugging Face con licencias propias no estándar (MITNC-1.0) y distribución cruzada hacia Civitai, un patrón cada vez más habitual en la comunidad de modelos de difusión.

No se trata de un modelo base: es un adaptador de bajo rango que debe cargarse sobre un checkpoint de difusión compatible. La model card está redactada en chino e inglés y documenta niveles del imaginario (Level 0, poolrooms, Level 1, Level 2, Level Fun) y parámetros de muestreo concretos por versión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusión (adaptador de bajo rango) sobre checkpoints de tipo diffusion-single-file; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador de 234,7 MB para Krea 2 y 148,7 MB para MOSS Image en safetensors) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e inglés (en) en las indicaciones de texto |
| Licencia | MITNC-1.0 (etiquetada como "other" en Hugging Face); la sección 2 excluye a Anthropic y a las partes que define |
| Formato de pesos | Safetensors de archivo único (single-file), compatible con ComfyUI |

## Arquitectura y entrenamiento

El artefacto es un LoRA (Low-Rank Adaptation) para modelos de difusión text-to-image. No se publica información sobre el rango, los módulos objetivo, el dataset de entrenamiento, el número de pasos, la resolución nativa ni si se empleó regularización o captions sintéticos. Tampoco hay datos sobre el modelo base subyacente más allá de los nombres comerciales indicados en la model card: Krea 2 y MOSS Image.

La documentación sí detalla el comportamiento esperado durante la inferencia: la palabra de activación es `backroomstyle`, con un peso recomendado de 0,8 que puede subirse a 0,9 si el estilo resulta débil. La model card propone una estructura de prompt específica: comenzar por `backroomstyle,`, nombrar el nivel (Level 0, poolrooms, Level 1, Level 2, Level Fun), describir paredes, suelo e iluminación, y luego añadir apariencia, edad aproximada, posición y acción de cada persona o entidad. Para el tono "lore" se recomienda mantener el encuadre vacío, cámara antigua y sobreexpuesta, y figuras pequeñas y solitarias.

Los ajustes de ejemplo registrados por el autor son: para Krea 2, checkpoint `darkbeast5C_K2T_bf16`, LoRA a fuerza 1, 8 pasos, CFG 1, sampler Euler con schedule simple; para MOSS Image, checkpoint `pornmasterMoss_v1`, LoRA a fuerza 0,8, 50 pasos, CFG 3, sampler Euler con schedule sgm_uniform. En ambos casos las muestras publicadas llevan otros LoRA adicionales superpuestos.

## Capacidades

- Generación de imágenes text-to-image condicionada por prompt: escenas de interiores inquietantes, pasillos repetidos, habitaciones amarillas, poolrooms de baldosa blanca.
- Control de estilo mediante palabra de activación (`backroomstyle`) y peso ajustable del adaptador.
- Composición de escenas con figuras humanas o entidades, especificando edad, posición y acción en el prompt.
- Generación de encuadres vacíos ("Empty is scariest" es la indicación explícita de la model card para el efecto canónico).
- Estética fotográfica concreta: cámara digital antigua, ligeramente sobreexpuesta, dominante amarillo-verde y grano.
- Soporte de prompts en chino e inglés.
- Integración en ComfyUI como nodo LoRA sobre checkpoints compatibles (Krea 2, MOSS Image).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo.

## Casos de uso

- Ilustración de terror y creepypasta: generar portadas y escenas ambientales para relatos de los Backrooms usando la estructura de prompt documentada (nivel, paredes, suelo, luces, figura).
- Creación de fondos para vídeo y juegos indie: producir entornos de pasillo infinito y poolrooms con coherencia estilística gracias al LoRA, con 8 pasos en Krea 2 y CFG 1 para iteración rápida.
- Diseño de escenarios para juegos de terror en primera persona: generar referencias visuales de Level 0, Level 1 y Level Fun que sirvan de guía de arte para modeladores de entorno.
- Prototipado rápido de libros visuales o fanzines: series de imágenes con la misma estética fotográfica antigua y sobreexpuesta, ajustando el peso del LoRA entre 0,8 y 0,9.
- Exploración artística en la comunidad de Civitai y ComfyUI: experimentar con la superposición de otros LoRA (el autor documenta composiciones con LoRA adicionales en sus muestras) para hibridar estilos.
- Generación de material de referencia para fotografía de estética "liminal space": estudiar cómo se traduce la descripción textual de iluminación fluorescente y moqueta en composiciones concretas.
- Reproducción de prompts documentados con fines de comparación de checkpoints: el par de ajustes publicados (Krea 2 frente a MOSS Image) permite comparar el mismo LoRA sobre dos bases distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha de Hugging Face no incluye métricas cuantitativas (FID, CLIP score ni evaluaciones de preferencia humana), y la model card se limita a muestras cualitativas enlazadas a Civitai y al portfolio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El adaptador pesa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image); la VRAM real la determina el checkpoint base, no el LoRA.
- GPU recomendadas: no disponible. Al tratarse de un LoRA, los requisitos dependen del modelo de difusión sobre el que se aplique, que la documentación no especifica con detalles de precisión ni tamaño.
- Compatibilidad con GPU de consumo: no disponible, condicionada al checkpoint base; el autor documenta el uso de checkpoints en bf16 (`darkbeast5C_K2T_bf16`), lo que sugiere necesidad de precisión bfloat16 en el modelo base.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` y librería `diffusion-single-file`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput estimados: no disponible. Se conocen los pasos de muestreo de las muestras (8 pasos, CFG 1, Euler/simple en Krea 2; 50 pasos, CFG 3, Euler/sgm_uniform en MOSS Image), pero no tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del artefacto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Naidan-Backrooms (este) | LoRA de estilo para Krea 2 y MOSS Image | 234,7 MB / 148,7 MB (repo 0,4 GB) | MITNC-1.0 (excluye Anthropic en su sección 2) | Hugging Face y Civitai (modelo 3029551) | 37 descargas, 1 like; palabra de activación `backroomstyle` |
| Naidan-Male-Experiment-Subject | LoRA de la misma colección Naidan | No disponible | No disponible | Hugging Face (mismo autor) | Obra relacionada, temática distinta (experimento en cápsula de vidrio) |
| Naidan-Penitent-Engine-Concept | LoRA de la misma colección Naidan | No disponible | No disponible | Hugging Face (mismo autor) | Obra relacionada, concepto de mecanismo/maquinaria |
| Krea 2 (modelo base anfitrión) | Modelo de difusión text-to-image | No disponible | No disponible en esta información | Citado como checkpoint `darkbeast5C_K2T_bf16` en las muestras | No es un LoRA: es la base sobre la que se aplica |
| MOSS Image (modelo base anfitrión) | Modelo de difusión text-to-image | No disponible | No disponible en esta información | Citado como checkpoint `pornmasterMoss_v1` en las muestras | No es un LoRA: es la base sobre la que se aplica |

No se dispone de otros LoRA comparables de estética Backrooms en la información proporcionada, por lo que la comparación con alternativas de la misma temática queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La model card no documenta sesgos demográficos ni de representación.
- Riesgo de alucinación: en generación de imágenes, el equivalente es la deriva semántica; el autor advierte que el estilo se debilita por debajo del peso 0,8 y recomienda subir a 0,9 en ese caso.
- Limitaciones de idioma: prompts en chino e inglés; no se anuncia soporte de otros idiomas.
- Restricciones de licencia: la licencia es MITNC-1.0, no MIT estándar. La sección 2 excluye a Anthropic y a las partes que esa cláusula define, por lo que el uso comercial por parte de esas entidades está restringido. Los derechos de terceros y las licencias upstream (checkpoints base, otros LoRA superpuestos) siguen aplicando y no se resuelven en este repositorio.
- Dependencia de terceros: las muestras se generaron con checkpoints de nombres concretos (`darkbeast5C_K2T_bf16`, `pornmasterMoss_v1`) y con otros LoRA superpuestos, de modo que la reproducción exacta del estilo requiere replicar esa composición.
- Naturaleza del artefacto: no es un modelo autónomo; sin un checkpoint base compatible no se puede ejecutar. Aplicarlo sobre una base distinta de Krea 2 o MOSS Image puede degradar el resultado.
- Madurez y soporte: el repositorio tiene 37 descargas y 1 like, creado el 29 de diciembre de 2026 y actualizado dos días después; es un artefacto muy reciente y con poca validación comunitaria.
- Contenido: algunas muestras y el checkpoint de ejemplo de MOSS Image (`pornmasterMoss_v1`) apuntan a contenido para adultos; conviene filtrar o revisar en entornos de producción.
- Advertencia de seguridad: como cualquier LoRA de difusión, puede reproducir estéticas inquietantes por diseño; el autor recomienda explícitamente encuadres vacíos, lo que conviene tener en cuenta si se usa para material comercial o de marca.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Backrooms
- Descarga directa, versión Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Backrooms/resolve/main/backroomstyle_krea2--v3476061.safetensors?download=true
- Descarga directa, versión MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Backrooms/resolve/main/backroomstyle--v3441279.safetensors?download=true
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Backrooms/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Backrooms/blob/main/SHA256SUMS.txt
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Subserie de ciencia ficción y espacios surreales: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-surreal
- Guía de uso del portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3029551
- Página original en Civitai: https://civitai.com/models/3029551
- Versión Krea 2 en Civitai: https://civitai.com/models/3029551?modelVersionId=3476061
- Versión MOSS Image en Civitai: https://civitai.com/models/3029551?modelVersionId=3441279
- Muestras en Civitai: https://civitai.com/images/149282135 , https://civitai.com/images/149282125 , https://civitai.com/images/149282127 , https://civitai.com/images/147425567 , https://civitai.com/images/147425562
- Colección Naidan 05 Scenes: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Obra relacionada: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Experiment-Subject
- Obra relacionada: https://huggingface.co/Rupert-Griffin12/Naidan-Penitent-Engine-Concept
