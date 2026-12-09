# OzzyGT/moss_image_custom_blocks

## Resumen

MOSS-Image Modular Diffusers es un conjunto de bloques modulares para la librería diffusers que permiten ejecutar el modelo de generación de imágenes OpenMOSS-Team/MOSS-Image-SFT, un text-to-image de 5.000 millones de parámetros. Lo publica el usuario OzzyGT como adaptación comunitaria del modelo original de OpenMOSS, empaquetando la lógica de inferencia en bloques reutilizables de `ModularPipelineBlocks`. El modelo base emplea un codificador de texto Qwen3.5 y el VAE de FLUX.2, y destaca por su capacidad de renderizar texto legible en inglés y chino, además de aceptar prompts de maquetación con cajas delimitadoras.

La relevancia de esta ficha radica en que el repositorio no contiene pesos nuevos ni un fine-tuning propio, sino un envoltorio de inferencia que facilita el uso del modelo base con la API modular de diffusers. Incluye además variantes cuantizadas SDNQ en 8 y 4 bits publicadas por el mismo autor, pensadas para GPUs con menos de 32 GB de VRAM. El modelo trabaja con prompts en lenguaje natural, listas de etiquetas y prompts estructurados en JSON con posicionamiento por bounding boxes.

La licencia Apache 2.0 y el soporte bilingüe inglés-chino lo sitúan como una opción interesante para generación de imágenes con texto integrado y control espacial, aunque su ecosistema es todavía incipiente (33 descargas y 4 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (bloques modulares diffusers sobre MOSS-Image-SFT); codificador de texto Qwen3.5 y VAE FLUX.2 |
| Parametros totales | 5.000 millones (modelo base MOSS-Image-SFT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompts de texto; sin ventana de contexto declarada) |
| Tipos de cuantizacion | bfloat16 (por defecto), VAE en float32; variantes SDNQ dinámicas de 8 bits y 4 bits |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors vía diffusers (repositorio de componentes y repositorio de bloques) |

## Arquitectura y entrenamiento

El repositorio `OzzyGT/moss_image_custom_blocks` no entrena un modelo nuevo: define bloques de `ModularPipelineBlocks` que orquestan el pipeline de difusión del modelo base MOSS-Image-SFT. La arquitectura subyacente es un modelo de difusión text-to-image de 5.000 millones de parámetros que combina un codificador de texto Qwen3.5 con el VAE de FLUX.2. El flujo de inferencia por defecto usa 28 pasos y una escala de guía (guidance scale) de 3,0, valores que el autor indica que ofrecen buenos resultados en aproximadamente la mitad del tiempo.

Los pesos y el código del modelo residen en el repositorio `OzzyGT/MOSS_Image_SFT_diffusers`, y las versiones cuantizadas SDNQ (8 y 4 bits) en repositorios separados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. La innovación técnica destacable es el soporte de prompts de maquetación en JSON con cajas delimitadoras en formato `[y_min, x_min, y_max, x_max]` en píxeles con origen en el centro del lienzo, lo que permite control espacial fino de objetos y texto.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con prompts en lenguaje natural.
- Generación condicionada por imagen (image-to-image), según las etiquetas del repositorio.
- Renderizado de texto legible en inglés y chino dentro de la imagen generada.
- Prompts de maquetación estructurados en JSON con `summary.caption` para la escena global e `items` con `label` (`object` o `text`), `caption`, `text` exacto y `bbox`.
- Control de posición mediante bounding boxes en espacio absoluto centralizado (`abs_centralized`) y formato `yxyx`.
- Soporte de saltos de línea en el texto renderizado mediante `\n`.
- Aceptación de listas de etiquetas además de lenguaje natural.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusión).

## Casos de uso

- Generación de carteles y rótulos con texto integrado: el modelo puede renderizar cadenas exactas en inglés y chino dentro de la imagen, útil para prototipos de señalética, carteles de precios o letreros de tienda, controlando el texto literal mediante el campo `text` del prompt de maquetación.
- Maquetación publicitaria con control espacial: gracias a las bounding boxes en formato `yxyx` con origen central, se pueden posicionar productos, figuras y bloques de texto en coordenadas concretas, lo que facilita iterar sobre composiciones de anuncios.
- Diseño de interiores y escenas complejas: el prompt de ejemplo (taller de bicicletas) muestra cómo describir iluminación, cámara y múltiples objetos; adecuado para previsualizar escenas con varios elementos posicionados.
- Localización de materiales gráficos inglés-chino: el soporte bilingüe permite generar una misma composición con texto en ambos idiomas, útil para equipos que adaptan creatividades entre mercados.
- Prototipado rápido de ilustraciones editoriales: con 28 pasos y guidance 3,0 se obtienen resultados en aproximadamente la mitad del tiempo que configuraciones más costosas, lo que agiliza la exploración de bocetos.
- Integración en pipelines de diffusers modulares: al estar empaquetado como `ModularPipelineBlocks`, se puede componer con otros bloques y flujos (`workflow="text2image"`), facilitando su incorporación en herramientas internas de generación de imágenes.
- Despliegue en GPUs de gama media mediante cuantización SDNQ: las variantes de 8 y 4 bits permiten ejecutar el modelo en hardware con menos de 32 GB de VRAM, habilitando pruebas en estaciones de trabajo consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: más de 32 GB con todos los componentes en GPU a resolución 2048 x 1152 en bfloat16 (VAE en float32), según la model card.
- Para GPUs más pequeñas, usar las variantes SDNQ de 8 bits o 4 bits como `components_repo` y añadir `import sdnq` antes de la carga.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de VRAM, se orienta a GPUs profesionales (A100, H100) para la versión completa y a GPUs consumer de gama alta con las versiones cuantizadas.
- Cabe en GPU consumer: no confirmado para la versión completa; las variantes SDNQ están pensadas explícitamente para GPUs más pequeñas.
- Opciones de despliegue: diffusers instalado desde el código fuente (`pip install git+https://github.com/huggingface/diffusers`), con `ModularPipelineBlocks`, `trust_remote_code=True` y `trust_components_code=True`.
- Latencia y throughput: no disponibles; solo se indica que 28 pasos y guidance 3,0 dan buenos resultados en aproximadamente la mitad del tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/prompt | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image Modular Diffusers (OzzyGT) | 5.000 M (base) | Prompts de texto y JSON con bbox | en, zh | Apache 2.0 | Hugging Face (diffusers) |
| OpenMOSS-Team/MOSS-Image-SFT (base) | 5.000 M | Prompts de texto y JSON con bbox | en, zh | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio es un envoltorio de bloques modulares, no un modelo entrenado de forma independiente; su calidad depende del modelo base MOSS-Image-SFT.
- Requiere diffusers instalado desde el código fuente, lo que puede introducir inestabilidad o incompatibilidades con versiones publicadas.
- `trust_remote_code=True` y `trust_components_code=True` ejecutan código descargado del Hub; solo deben usarse con repositorios de confianza y revisando el código antes.
- El requisito de más de 32 GB de VRAM a 2048 x 1152 limita el uso en GPUs consumer sin cuantización.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otros idiomas para el texto renderizado.
- Riesgo de alucinación visual y de errores en el texto renderizado, especialmente en cadenas largas o con caracteres poco frecuentes; no se documentan métricas de fidelidad de texto.
- No se dispone de información sobre sesgos del modelo base ni sobre evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes (Qwen3.5, VAE FLUX.2) por si tuvieran términos adicionales.
- Ecosistema muy incipiente (33 descargas, 4 likes), con soporte comunitario limitado y sin garantías de mantenimiento.

## Enlaces

- Repositorio de bloques: https://huggingface.co/OzzyGT/moss_image_custom_blocks
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Código y pesos en diffusers: https://huggingface.co/OzzyGT/MOSS_Image_SFT_diffusers
- Versión SDNQ 8 bits: https://huggingface.co/OzzyGT/MOSS_Image_SFT_sdnq_dynamic_8bit
- Versión SDNQ 4 bits: https://huggingface.co/OzzyGT/MOSS_Image_SFT_sdnq_dynamic_4bit
- Guía de usuario de MOSS-Image: https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md
- Repositorio de diffusers: https://github.com/huggingface/diffusers
- Imagen de ejemplo: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/MOSS_Image_SFT/bf16_2048x1152.png
