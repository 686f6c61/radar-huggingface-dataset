# ThalisAI/solstice-max-caulfield-lora

## Resumen

Solstice Max Caulfield LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes en pixel art, publicado por ThalisAI como complemento del modelo base `ThalisAI/solstice-62m-pixel-art`. El adaptador condiciona al modelo base para reproducir al personaje Max Caulfield en sprites de 32×32 píxeles y retratos, con varias combinaciones de vestuario y vistas (frontal, trasera, cuerpo completo y retrato). Resuelve un problema concreto de consistencia de personaje en un dominio donde el modelo base, de tan solo 62 millones de parámetros, no dispone de representaciones fiables de un personaje con identidad visual específica.

El adaptador está entrenado a rango y alpha 16 sobre capas de atención y MLP, incluyendo los dos bloques de píxeles de 32×32, con preservación de conocimiento previo del 50 % para no degradar la generación de sprites genéricos. Es compatible con las variantes Regular y Turbo del modelo base y con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B), lo que permite desplegarlo en configuraciones de distinto coste computacional. Publicado bajo licencia Apache 2.0 y en formato safetensors, su relevancia radica en demonstrar que un adaptador de rango bajo puede especializar un modelo de difusión de tamaño muy reducido para personajes concretos sin reentrenar el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image en pixel art |
| Parámetros totales | No disponible (rango 16 sobre capas de atención y MLP del modelo base) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (text-to-image; depende del codificador de texto) |
| Tipos de cuantización | fp32 y bf16 en los ficheros publicados |
| Idiomas soportados | No disponibles (se indica en la model card que no hay datos; los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`max-caulfield.safetensors` en fp32, `max-caulfield.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado sobre las capas de atención y MLP del modelo base Solstice 62M, incluyendo los dos bloques de píxeles de 32×32 del decodificador (configuración denominada `all+pix`). Se publica al rango completo de entrenamiento, sin reducir. El entrenamiento se realizó durante 5.000 pasos con AdamW a tasa 2e-4 (100 pasos de warmup y después tasa constante), batch 16 y mirroring activado.

Los datos de entrenamiento son sprites sintéticos generados con Krea 2, con cuerpo completo y retratos, reservando aproximadamente una décima parte para validación. Se aplicó un 50 % de preservación de conocimiento previo usando sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje, de modo que el adaptador no degrade la generación de sprites genéricos. Cada caption de entrenamiento fue codificado por uno de tres codificadores de texto elegido al azar: T5Gemma 2B para la mitad de las filas, y Prism 60M y Prism 140M para un cuarto cada uno, lo que explica la compatibilidad declarada con los tres codificadores.

## Capacidades

- Generación de imágenes text-to-image en formato pixel art a resolución de 32×32 píxeles.
- Especialización en un personaje concreto (Max Caulfield) con identidad visual consistente: pelo castaño a la altura de la barbilla y rasgos faciales reproducibles entre vistas.
- Generación de sprites de cuerpo completo en vistas frontal, trasera y lateral, y retratos con encuadre ajustado.
- Control de proporciones mediante prompts: `game proportions` (cabeza más grande y cuerpo más corto) y `film proportions` (figura más alta), además de encuadre sin modificador para retratos.
- Soporte de seis combinaciones de vestuario definidas en la model card mediante etiquetas de prompt (abrigo marrón, chaqueta vaquera, chubasquero amarillo, jersey burdeos con falda de cuadros, vestido verde esmeralda y bañador azul marino).
- Compatibilidad con las variantes Regular y Turbo del modelo base y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada: es exclusivamente un adaptador de generación de imágenes.

## Casos de uso

- Producción de sprites de personaje para videojuegos 2D: el adaptador permite generar hojas de sprites coherentes de un personaje concreto en varias vistas (frontal, trasera, lateral) con una sola ejecución del modelo base, reduciendo el trabajo manual de dibujo de animaciones estáticas o poses base.
- Generación de retratos de personaje para diálogos: con el encuadre `portrait` y variantes de vestuario, se obtienen retratos de 32×32 reutilizables en cajas de texto, fichas de personaje o menús, manteniendo el mismo rostro entre expresiones y conjuntos.
- Prototipado rápido de videojuegos indie: el modelo base de 62 millones de parámetros y el adaptador pueden ejecutarse en GPU de consumo, lo que permite iterar en local sobre el diseño de un personaje sin acceso a modelos de miles de millones de parámetros.
- Generación de material promocional retro: combinando `film proportions` y los outfits etiquetados, se pueden crear ilustraciones de estilo pixel art para capturas de prensa, banners o carátulas con un coste de cómputo reducido.
- Educación y demostración de ajuste fino con LoRA: el repositorio publica la configuración de entrenamiento (`train-config.json`), los prompts exactos (`prompts.txt`) y comparativas frente al modelo base, lo que lo convierte en un caso de estudio reproducible de adaptación de un modelo de difusión de tamaño reducido.
- Integración en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite incluir el adaptador en grafos de generación por lotes, por ejemplo para producir variaciones controladas por semilla de un personaje a través de varios vestuarios y vistas.
- Exploración de embeddings y pesos: los enlaces a LoRA Atlas y Embedding Atlas del autor permiten inspeccionar los pesos del adaptador y las representaciones del prompt para análisis de qué captura realmente el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card ofrece únicamente comparativas visuales cualitativas frente al modelo base (con y sin el nombre del personaje en los prompts) y descripciones de comportamiento en las vistas y vestuarios. No hay métricas numéricas de FID, CLIP score, similitud facial ni evaluaciones estándar de text-to-image.

## Requisitos de hardware

- El adaptador en sí es muy ligero: el repositorio ocupa 0,0 GB reportados, y los ficheros publicados son `max-caulfield.safetensors` (fp32) y `max-caulfield.bf16.safetensors` (bf16, la mitad de tamaño). El coste real de inferencia recae en el modelo base Solstice 62M.
- El modelo base tiene 62 millones de parámetros, por lo que la inferencia en fp32 requiere del orden de unos cientos de megabytes de memoria para los pesos, holgadamente dentro de cualquier GPU de consumo; el requisito exacto de VRAM no está especificado en la información disponible.
- GPU recomendadas: no hay recomendaciones explícitas del autor. Por tamaño, cualquier GPU de consumo contemporánea (por ejemplo, de la gama RTX 30/40 o superiores) debería poder ejecutar el modelo base en fp32 o bf16; no se dispone de datos para confirmar el rendimiento en GPUs de datacenter como A100 o H100.
- Opciones de despliegue: `generate.py` del checkout del modelo base (con opciones `--text-encoder prism-60m` o `t5gemma` y `--lora path/to/max-caulfield.safetensors`), o el nodo LoRA de Pixel Art Nodes (`github.com/thalismind/comfyui-pixel-art-nodes`) en ComfyUI. No se menciona compatibilidad explícita con vLLM, Ollama o TGI, que además no son herramientas orientadas a modelos de difusión.
- Latencia y throughput: no disponibles. La configuración Turbo con 20 pasos se describe como la opción más rápida, y la Regular con T5Gemma 2B se describe como de mayor calidad pero más lenta, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Base / especialización | Contexto o resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Max Caulfield LoRA | LoRA de difusión text-to-image | No disponible (rango 16 sobre base de 62M) | Solstice 62M (pixel art) | Sprites de 32×32 | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice 62M (`ThalisAI/solstice-62m-pixel-art`) | Modelo de difusión text-to-image | 62M | Pixel art general | Sprites de 32×32 | No disponible en la información proporcionada | Hugging Face |
| Solstice Prism 60M (`ThalisAI/solstice-prism-60m-t5gemma2b`) | Codificador de texto | 60M | Destilado de T5Gemma 2B | No aplica | No disponible en la información proporcionada | Hugging Face |
| Modelos de difusión generalistas (p. ej. Stable Diffusion) | Difusión text-to-image | Miles de millones | Fotografía y arte general | 512×512 o superior | Diversas licencias según versión | Amplia disponibilidad |

Los modelos alternativos relevantes para una comparación directa serían otros LoRA sobre el mismo modelo base dentro del ecosistema Solstice, de los cuales esta ficha no dispone de datos concretos. Los benchmarks comparativos entre el adaptador y el modelo base solo se presentan en forma cualitativa (imágenes de comparación), no numérica.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al tratarse de un personaje de videojuego y de un dataset sintético generado por Krea 2, la diversidad de estilos queda acotada al estilo pixel art del modelo base.
- Riesgo de alucinación visual: como modelo de difusión, pueden aparecer artefactos, detalles inconsistentes entre vistas y fallos de anatomía en resoluciones de 32×32; la model card reconoce que algunos accesorios (por ejemplo, una cámara en las manos) funcionan mejor en encuadres de medio cuerpo que en sprites de cuerpo completo.
- Limitaciones de prompt: el adaptador puede activarse correctamente solo si escribe "Max Caulfield" al principio del prompt; sin el nombre, los efectos sobre prompts no relacionados son residuales pero existentes (la model card menciona cambios de tono de pelo en mujeres con vestido verde y detalles pequeños en otros prompts).
- Longitud de contexto e idioma: no hay información publicada sobre el comportamiento con prompts en castellano; los ejemplos y etiquetas de control están en inglés, y no se garantiza que los modificadores en castellano funcionen.
- Licencia: Apache 2.0 para el adaptador; el uso del modelo base y del codificador T5Gemma 2B (que la model card describe como descarga con gating) puede estar sujeto a sus propias condiciones, no detalladas en la información disponible.
- Caveat de producción: el modelo es experimental, con 0 descargas registradas en el momento de la consulta y un tamaño de repositorio de 0,0 GB; conviene validar la calidad cualitativa antes de integrarlo en flujos de trabajo dependientes de consistencia de personaje.
- La configuración Regular con T5Gemma 2B proporciona mayor calidad pero es más lenta y requiere un codificador de texto que es una descarga con control de acceso, lo que puede complicar la reproducibilidad en entornos restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-max-caulfield-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=max-caulfield
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
