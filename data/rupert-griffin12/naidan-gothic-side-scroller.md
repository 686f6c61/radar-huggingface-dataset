# Rupert-Griffin12/Naidan-Gothic-Side-Scroller

## Resumen
Naidan Gothic Side-Scroller es una colección de LoRA para generación de imágenes con temática de videojuego gótico de desplazamiento lateral (side-scroller), publicada por el usuario Rupert-Griffin12 dentro de la serie Naidan. No es un modelo base autónomo, sino un adaptador que se aplica sobre checkpoints de difusión (Krea 2 y MOSS Image) para condicionar estilo, composición y personajes hacia escenas de aventura gótica 2D con cámara lateral fija y acabado micro-pixel.

El repositorio incluye dos variantes del LoRA: una para Krea 2 (`gothicsideview--v3391524.safetensors`, 234,7 MB) y otra para MOSS Image (`gothicsideview_moss--v3498644.safetensors`, 148,7 MB). Ambas se activan con el disparador `gothicsideview` y están pensadas para flujos de trabajo en ComfyUI. El autor documenta 150 imágenes de ejemplo repartidas en 25 tipos de escena, con ajustes de generación concretos (pasos, CFG y sampler) para cada versión.

Su relevancia es acotada pero útil para equipos de arte de videojuegos que necesitan generar concept art coherente de niveles y personajes con una dirección estética muy específica sin entrenar un modelo desde cero. La licencia `mitnc-1.0` es personalizada y debe revisarse antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusión text-to-image; arquitectura base no disponible |
| Parámetros totales | No disponible (pesos en disco: 234,7 MB para la versión Krea 2 y 148,7 MB para la versión MOSS Image) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de difusión text-to-image) |
| Tipos de cuantización | No disponible; se distribuye en precisión nativa del archivo `.safetensors` sin cuantizaciones publicadas |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | `mitnc-1.0` (licencia personalizada "other", enlace en el repositorio) |
| Formato de pesos | Safetensors (archivo único, etiqueta `diffusion-single-file`) |

## Arquitectura y entrenamiento
El artefacto es un LoRA de difusión de rango bajo que se inyecta en las capas de atención de un modelo base de generación de imágenes. No se publica información sobre el rango, el número de módulos adaptados, el dataset de entrenamiento ni el proceso de ajuste. El autor indica que la colección de ejemplo cubre 25 tipos de escena (interiores, exteriores, luz diurna, lluvia, atardecer, luz de velas y nocturna) con 150 imágenes verificadas, lo que sugiere un conjunto de entrenamiento amplio pero sin detalles cuantitativos.

El LoRA condiciona tres ejes: cámara fija en vista lateral, trazado horizontal legible del escenario y personajes de cuerpo completo. La versión para MOSS Image está orientada a un acabado "micro-pixel" muy sutil sobre ilustración realista 2D, mientras que la versión para Krea 2 comparte el mismo disparador `gothicsideview`. El prompt de ejemplo recomienda empezar con `gothicsideview, Realistic 2D gothic side-scrolling game artwork with a very subtle micro-pixel finish shows` seguido de dirección de movimiento, acción y altura de plataforma. Los ajustes registrados son 35 pasos, CFG 3, sampler `er_sde` con schedule `simple` para MOSS Image (checkpoint `pornmasterMoss_mix_v2_bf16`) y 30 pasos, CFG 1,35, sampler Euler con schedule `simple` para Krea 2 (checkpoint `darkbeast3_krea2_fp8`).

## Capacidades
- Generación de imágenes text-to-image con temática gótica de desplazamiento lateral, aplicada sobre checkpoints Krea 2 o MOSS Image.
- Control de pose y orientación del personaje: permite especificar dirección de mirada, movimiento (caminar, correr, saltar, agacharse) y altura de la plataforma.
- Composición de niveles 2D: genera plataformas horizontales, escalones cortos, pendientes, puentes de madera y huecos, manteniendo un camino transitable entre izquierda y derecha.
- Consistencia de materiales: piedra, madera, tela, cuero, agua y nieve con detalle realista en la versión MOSS Image.
- Dirección cromática y de iluminación: luz de mañana en claustros, luz de forja, nieve, cementerio otoñal, capilla con vidrieras, azoteas lluviosas y cuevas.
- Prompts bilingües: el autor documenta el uso en chino e inglés.
- Integración con ComfyUI y con el ecosistema de Civitai (la ficha enlaza versiones en Civitai para descarga y reproducción).
- No soporta tool calling, razonamiento de agentes ni capacidades multimodales de entrada; es exclusivamente un adaptador de imagen.

## Casos de uso
- Concept art de niveles para un side-scroller gótico: aplicar el LoRA sobre Krea 2 o MOSS Image para generar bocetos de nivel con plataformas, pasadizos y personajes en pose legible, acelerando la fase de preproducción antes de modelar en 3D o pixel art.
- Generación de hojas de poses de personaje: pedir al LoRA variaciones de un mismo arquetipo (caminar, correr, saltar, agacharse, sostener una linterna) con vista lateral fija, útil para guiar la animación de un sprite o un rig 2D.
- Ambientación de interiores del castillo: producir fondos de claustro con luz de mañana, forja con luz de fuego, capilla con vidrieras y azoteas lluviosas para menús, cinemáticas o fondos de diálogo con estilo unificado.
- Diseño de fondos para tienda digital o landing de un juego indie: generar ilustraciones consistentes de 1024 px de ancho con la misma estética gótica para key art secundario y banners.
- Iteración artística para direcciones de arte: usar la misma semilla y prompt cambiando solo el disparador y los ajustes de CFG/pasos para comparar la respuesta del LoRA sobre dos checkpoints distintos (Krea 2 y MOSS Image) antes de fijar un pipeline.
- Mockups para pitch decks: generar rápidamente escenas de juego con camino transitable y personaje completo que sirvan como material de presentación para estudios pequeños o proyectos independientes.
- Prototipado de prompts en ComfyUI: el LoRA actúa como plantilla de estilo reutilizable en pipelines de generación por lotes, donde se parametriza el escenario (`level_type`) y la acción del personaje en lugar de reescribir el prompt completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas cuantitativas (FID, CLIP score, preferencias humanas) ni comparativas numéricas con otros LoRA de temática similar.

## Requisitos de hardware
- Los pesos del LoRA son pequeños (0,4 GB en total el repositorio; 234,7 MB y 148,7 MB cada variante) y se aplican sobre un checkpoint base de difusión, cuyo tamaño no se documenta en este repositorio.
- La VRAM necesaria depende del checkpoint base sobre el que se cargue el LoRA, no del adaptador. El autor no publica requisitos mínimos.
- GPU recomendadas: no disponibles. La inferencia típica de un LoRA de difusión SDXL-like suele ser viable en GPUs consumer de 8-12 GB, pero el dato no está confirmado en la información proporcionada.
- Opciones de despliegue: ComfyUI (etiqueta explícita `comfyui`), y por extensión cualquier backend compatible con LoRA de difusión y archivos safetensors; el autor no documenta vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay información suficiente para comparar este LoRA con alternativas concretas dentro de la información proporcionada. La categoría exacta (LoRA de estilo gótico para side-scrollers sobre Krea 2 / MOSS Image) es muy específica y el autor no cita comparaciones.

| Modelo | Tipo | Checkpoint base | Licencia | Parámetros del adaptador |
|---|---|---|---|---|
| Naidan Gothic Side-Scroller (Krea 2) | LoRA | Krea 2 (`darkbeast3_krea2_fp8`) | mitnc-1.0 | No disponible (234,7 MB en disco) |
| Naidan Gothic Side-Scroller (MOSS Image) | LoRA | MOSS Image (`pornmasterMoss_mix_v2_bf16`) | mitnc-1.0 | No disponible (148,7 MB en disco) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un LoRA, no un modelo base autónomo: no puede ejecutarse sin un checkpoint compatible (Krea 2 o MOSS Image). Cargarlo sobre otros checkpoints puede degradar la calidad.
- Licencia `mitnc-1.0` personalizada, aunque el campo `license: other` y el fichero de licencia deben leerse completos antes de cualquier uso comercial o de redistribución.
- La model card menciona dos imágenes de ejemplo que incluyen un LoRA adicional y un checkpoint con nombre explícitamente no apto para todos los públicos; los resultados no son directamente reproducibles sin esas condiciones de contorno.
- Sesgos y estética sesgada: la colección se enfoca en protagonistas masculinos jóvenes de 18-24 años y en escenarios góticos europeos; el LoRA no se ha entrenado para otros perfiles demográficos ni para estéticas no góticas.
- Riesgo de alucinación visual: como cualquier modelo de difusión, puede mezclar geometrías de plataformas, producir caminos no transitables o coherencia espacial imperfecta en escenas densas; el autor menciona haber limpiado manualmente parte de los fondos con demasiado atrezo.
- Soporte idiomático limitado a chino e inglés en la documentación; no hay evidencia de funcionamiento con prompts en castellano.
- Repositorio con pocos descargas (37) y likes (1) en el momento de la consulta; no hay comunidad ni mantenimiento verificable.
- No hay benchmarks publicados que permitan garantizar calidad subjetiva frente a otros LoRA de estilo.

## Enlaces
- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Gothic-Side-Scroller
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Gothic-Side-Scroller/blob/main/LICENSE
- SHA-256 de los archivos: https://huggingface.co/Rupert-Griffin12/Naidan-Gothic-Side-Scroller/blob/main/SHA256SUMS.txt
- Descarga directa Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Gothic-Side-Scroller/resolve/main/gothicsideview--v3391524.safetensors?download=true
- Descarga directa MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Gothic-Side-Scroller/resolve/main/gothicsideview_moss--v3498644.safetensors?download=true
- Comparativa lado a lado: https://huggingface.co/Rupert-Griffin12/Naidan-Gothic-Side-Scroller/resolve/main/preview/03-gothic.jpg
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2990894
- Serie de juegos / arcade: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games/games-arcade
- Versión Krea 2 en Civitai: https://civitai.com/models/2990894?modelVersionId=3391524
- Versión MOSS Image en Civitai: https://civitai.com/models/2990894?modelVersionId=3498644
- Imágenes de ejemplo en Civitai: https://civitai.com/images/150896005, https://civitai.com/images/145020609, https://civitai.com/images/150896007, https://civitai.com/images/145020598, https://civitai.com/images/150896009
