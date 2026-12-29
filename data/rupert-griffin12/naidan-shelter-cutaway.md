# Rupert-Griffin12/Naidan-Shelter-Cutaway

## Resumen

Naidan-Shelter-Cutaway es un LoRA de difusión para generación de imágenes, publicado por Rupert-Griffin12 dentro de su colección de arte de "奶蛋" (Naidan). Está especializado en ilustraciones de corte o sección de refugios y búnkeres: vistas frontales donde se ven las habitaciones abiertas, los forjados, las escaleras entre plantas y la actividad cotidiana de sus habitantes. Se distribuye en dos ficheros compatibles con Krea 2 y MOSS Image, con pesos en formato safetensors de un solo archivo y un tamaño total de repositorio de 0,4 GB.

El modelo resuelve un problema muy concreto de generación de concept art: producir composiciones de arquitectura interior legibles y con un número controlado de estancias (de 4 a 8 salas visibles, más tomas medias de dos habitaciones), algo que los modelos base de texto a imagen suelen fallar. Para ello se entrenó con un conjunto de 150 imágenes etiquetadas, 30 por cada uno de cinco temas (refugio industrial subterráneo, estación de investigación submarina, puesto polar, refugio desértico y hábitat ecológico plantado). La activación se hace con el disparador `sheltercutawaymale` y se recomienda una intensidad de LoRA entre 0,8 y 1,0.

Es relevante ahora por su enfoque muy estrecho y bien documentado: no pretende ser un modelo generalista, sino un adaptador especializado con instrucciones de prompt explícitas y ajustes de muestreo probados para dos checkpoints distintos. Sus idiomas de trabajo son chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusion de texto a imagen (Krea 2 y MOSS Image) |
| Parametros totales | no disponible (el repo ocupa 0,4 GB; el fichero Krea 2 pesa 234,7 MB y el de MOSS Image 148,7 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de difusion) |
| Tipos de cuantizacion | no disponible; los checkpoints base referenciados incluyen variantes fp8 (Krea 2) y bf16 (MOSS) |
| Idiomas soportados | zh, en |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusion-single-file) |

## Arquitectura y entrenamiento

Se trata de un LoRA de bajo rango aplicado sobre dos checkpoints de difusión de texto a imagen: `darkbeast3_krea2_fp8` (familia Krea 2) y `pornmasterMoss_mix_v2_bf16` (familia MOSS Image). La model card no detalla el rango del adaptador, la arquitectura interna del modelo base (UNet o DiT) ni el hiperentrenamiento (tasa de aprendizaje, número de pasos), por lo que esos datos quedan como no disponibles.

El conjunto de entrenamiento descrito contiene 150 imágenes con pie de foto, 30 por cada uno de cinco temas de refugio, incluyendo 120 escenas de 4 a 8 salas visibles y 30 vistas medias de dos salas. El recuento de habitaciones se verificó imagen por imagen, con reglas explícitas: las escaleras y pasillos estrechos compartidos no cuentan como sala, varias camas o máquinas dentro de un mismo espacio siguen siendo una sala, y una cocina-comedor sin tabique cuenta como una sola. El estilo busca materiales táctiles (hormigón, metal, madera, vegetación), iluminación cálida de interior y trazos contenidos. No se menciona el uso de RLHF o DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Generación de imágenes de texto a imagen: ilustraciones semi-realistas de corte arquitectónico de refugios, búnkeres, estaciones submarinas, bases polares y hábitats.
- Control de composición por recuento de salas: admite prompts que indican el número exacto de habitaciones visibles y su distribución por plantas.
- Asignación semántica de espacios: permite describir usos concretos por sala (invernadero hidropónico, dormitorio de literas, cocina-comedor, sala de tratamiento de agua, gimnasio, clínica, biblioteca, lavandería, cuarto de máquinas).
- Representación de personajes: adultos jóvenes varones de 18 a 24 años, atléticos y con ropa de trabajo ajustada y funcional.
- Coherencia estructural: suelos horizontales, escaleras compartidas, contornos de edificio y separaciones claras entre estancias.
- Variación temática: cinco ambientaciones base (industrial subterránea, submarina, polar, desértica, ecológica).
- Compatible con flujos ComfyUI y con el formato diffusion-single-file.
- Soporte de prompt en chino e inglés.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio o visión, por ser un modelo de imagen.

## Casos de uso

- Concept art para videojuegos de simulación de gestión: generar plantas de refugio con usos de sala definidos y personajes realizando tareas, útil como referencia rápida para diseñadores de niveles y de sistemas de recursos.
- Ambientación de escenarios de rol de mesa o narrativa interactiva: producir secciones de búnker con 4 a 8 salas para ilustrar mapas y puntos de interés de una partida.
- Fichas de worldbuilding: documentar bases polares o estaciones submarinas con una imagen por planta y un listado de estancias coherente con la ambientación.
- Arte conceptual para proyectos de arquitectura hostil y ciencia ficción dura: ilustrar hábitats compactos con iluminación práctica cálida y materiales realistas.
- Ilustración de portadas y material promocional de juegos indie: obtener escenas de sección con actividad cotidiana como imágenes base para retoque posterior en pintura digital.
- Prototipado rápido de habitaciones individuales: la variante de dos salas permite generar tomas medias para estudiar detalles de mobiliario, maquinaria y higiene de materiales.
- Post-procesado de prompts existentes: al ser un LoRA de bajo rango, puede combinarse con otros adaptadores, como demuestra el ajuste registrado con Krea 2, donde se superpuso a otras LoRA a intensidad 0,85.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación del adaptador; depende íntegramente del checkpoint base. Como referencia, el fichero LoRA en sí ocupa entre 149 MB y 235 MB y no añade peso significativo a las inferencias.
- GPU recomendadas: no disponible. Por tratarse de difusión de texto a imagen, caben con menos margen en tarjetas como RTX 4090, RTX 4080 o A100, pero no hay datos confirmados para los checkpoints citados.
- Compatibilidad con GPU de consumo: plausible en tarjetas NVIDIA con 12-24 GB de VRAM según el checkpoint y la resolución de salida; el adaptador LoRA no cambia ese requisito de forma determinante. No hay confirmación en la información disponible.
- Opciones de despliegue: ComfyUI (formato diffusion-single-file); el resto de backends no viene referenciado en la model card.
- Latencia y throughput: no disponible. Los ajustes de muestreo registrados son 28 pasos con CFG 1,35 y muestreador Euler/simple para el checkpoint Krea 2 modificado, y 35 pasos con CFG 3 y er_sde/simple para MOSS Image.

## Comparativa con modelos similares

No hay datos de benchmarks ni inventario comparado en la información proporcionada. Como alternativas de la misma categoría funcional (LoRA de escenarios arquitectónicos y de simulación de interiores para los mismos checkpoints base), el autor referencia tres trabajos relacionados de su propia colección:

| Modelo | Tipo | Checkpoints base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-Shelter-Cutaway | LoRA de escenarios | Krea 2, MOSS Image | no disponible | Hugging Face y Civitai |
| Tavern Management (酒馆经营) | LoRA de interiores | Krea 2, MOSS Image | no disponible | Hugging Face |
| Cartoon Life-Simulation (卡通生活模拟) | LoRA de simulación de vida | Krea 2, MOSS Image | no disponible | Hugging Face |

No se dispone de parámetros totales, longitud de contexto ni métricas de calidad para ninguna de las alternativas; las diferencias se limitan al tema visual y al estilo.

## Limitaciones y advertencias

- Sesgos: el conjunto de entrenamiento se centra en un arquetipo muy concreto de personaje (hombres adultos jóvenes, musculosos, con detalles de anatomía artificialmente reforzados). Puede reproducir este sesgo de forma sistemática y tener dificultades para generar otros géneros, edades o complexiones.
- Riesgo de alucinación estructural: el conteo de habitaciones es una indicación en el prompt, no una garantía; el número real de estancias puede desviarse, y resulta necesario revisar cada imagen individualmente.
- Limitaciones de contexto lingüístico: los prompts de referencia están en chino e inglés, y la documentación de parámetros de muestreo está pensada para dos checkpoints concretos (incluidos checkpoints privados o de terceros con nombres que sugieren contenido para adultos). No hay garantía de comportamiento con otros modelos base.
- Licencia no disponible: no es posible confirmar si se permite uso comercial, redistribución ni publicación de imágenes generadas. El autor remite a los términos de uso de Civitai, que tampoco se detallan en la información disponible.
- Uso en producción: sin licencia explícita y con cero descargas y cero likes en el momento del registro, el adaptador no tiene validación comunitaria; debe evaluarse mediante pruebas propias antes de incluirlo en un flujo de trabajo.
- Riesgo de contenidos NSFW derivado de los checkpoints base referenciados, que no son modelos neutros; conviene filtrar y supervisar los resultados.
- Los ajustes de LoRA recomendados varían entre versiones (0,8-1,0 en MOSS Image, 0,85 con superposición de otras LoRA en Krea 2); copiar los parámetros de una versión a otra puede degradar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Shelter-Cutaway
- Fichero Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Shelter-Cutaway/resolve/main/sheltercutawaymale--v3389827.safetensors
- Fichero MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Shelter-Cutaway/resolve/main/sheltercutawaymale_moss--v3510318.safetensors
- Versión en Civitai (Krea 2): https://civitai.com/models/2989537?modelVersionId=3389827
- Versión en Civitai (MOSS Image): https://civitai.com/models/2989537?modelVersionId=3510318
- Términos de uso en Civitai: https://civitai.com/models/2989537
- Colección Krea2-MOSS-LoRA: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Sección de juegos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Ficha Krea 2 en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3389827
- Ficha MOSS Image en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510318
- Guía relacionada de Tavern Management: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/guides/2999883.md
- Guía relacionada de Cartoon Life-Simulation: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/guides/2992823.md
