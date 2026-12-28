# Sapiensinteticos/Sint-Angle-FLUX-3-Klein-LoRA

## Resumen

Sint Angle es un LoRA de edición de imagen desarrollado por Sapiensinteticos que se acopla al modelo base FLUX.3 Klein (black-forest-labs/flux-3-image-klein). Su función es reencuadrar una imagen existente cambiando el ángulo de cámara respecto al sujeto: giros de 90 y 180 grados alrededor del sujeto, vistas cenitales (bird's-eye) y contrapicados extremos (worm's-eye), manteniendo la identidad del sujeto y el estilo visual de la escena original.

El adaptador se distribuye como LoRA en formato diffusers, con un repositorio de apenas 0,1 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo base. Se invoca mediante frases de activación en inglés incrustadas en el prompt (por ejemplo, "Orbit the camera 90 degrees to the right around the subject..."), combinadas con una referencia de imagen marcada como `<ref_image_1>` y una descripción textual de la escena. La licencia es la sint-fyi-model-license, propia del autor, y no se publican datos de idiomas soportados.

Su relevancia actual radica en que cubre una tarea concreta de edición 3D-consistente (cambio de punto de vista) sin necesidad de reconstrucción explícita de la escena, algo útil para generación de hojas de personaje, previsualización de producto y pipelines de contenido visual. No se dispone de información sobre benchmarks ni sobre el número de parámetros del adaptador o del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion FLUX.3 Klein; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (tamano del repositorio: 0,1 GB, solo pesos del adaptador) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los prompts de activacion de la model card estan en ingles) |
| Licencia | sint-fyi-model-license (identificador `other`, con enlace a LICENSE.md) |
| Formato de pesos | Diffusers (repositorio con libreria `diffusers`); no se indica si hay safetensors o GGUF |

## Arquitectura y entrenamiento

Sint Angle es un adaptador LoRA que se aplica sobre FLUX.3 Klein, un modelo de difusion para edicion de imagen a imagen (pipeline `image-to-image`). El LoRA introduce en el modelo base la capacidad de interpretar instrucciones de movimiento de cámara junto a una imagen de referencia. La model card no detalla la arquitectura interna del modelo base, ni el rango del LoRA, ni los módulos concretos sobre los que se aplica.

Tampoco se publican datos sobre el entrenamiento: no se indica el número de imágenes, la composición del dataset, el número de pasos, la tasa de aprendizaje ni si se emplearon técnicas de ajuste por preferencias. Lo único documentado son las frases de activación (trigger phrases) que el adaptador reconoce, todas en inglés y con formulaciones cerradas: giro de 90 grados a izquierda y derecha, giro de 180 grados, vista cenital, contrapicado y alejamiento a plano general. Los ejemplos de la model card muestran que el LoRA funciona tanto con fotorrealismo como con render 3D estilizado e ilustración de estilo cel shading.

## Capacidades

- Edición de imagen a imagen con control de ángulo de cámara alrededor de un sujeto existente.
- Frases de activación documentadas para: giro de 90 grados a la derecha, giro de 90 grados a la izquierda, giro de 180 grados (vista trasera), vista cenital (bird's-eye), contrapicado (worm's-eye) y plano general amplio (wide shot).
- Conservación de la apariencia del sujeto y del estilo visual definidos en el prompt y en la imagen de referencia `<ref_image_1>`.
- Soporte de múltiples estilos: fotografía realista, render de personaje 3D y ilustración digital con sombreado plano.
- Compatibilidad con el ecosistema diffusers.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión analítica ni audio: el adaptador solo produce imágenes.

## Casos de uso

- Hojas de personaje para videojuegos: generar vistas de perfil, trasera, cenital y contrapicado de un personaje 3D a partir de una única pose A-pose, como muestran los ejemplos de la model card con la ranger estilizada.
- Previsualización de producto: obtener ángulos alternativos de un objeto fotografado una sola vez para catálogos o fichas de e-commerce, evitando una segunda sesión de fotografía.
- Storyboard y previsualización cinematográfica: cambiar el punto de vista de una escena manteniendo el vestuario, la iluminación y la localización descritos en el prompt.
- Ilustración editorial y cómic: derivar viñetas con distintos ángulos de cámara de un mismo personaje y entorno a partir de una ilustración base con sombreado cel.
- Prototipado de assets para entornos 3D: producir vistas de referencia coherentes que sirvan como guía para modeladores antes de construir la geometría.
- Exploración de encuadres en fotografía sintética: probar planos cenitales o contrapicados de una escena antes de decidir la composición final, manteniendo la identidad del sujeto.
- Generación de variaciones de contenido visual: obtener un plano general amplio a partir de un primer plano para reutilizar una misma escena en distintos formatos editoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base FLUX.3 Klein, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es diffusers; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Licencia | Contexto / parametros | Disponibilidad |
|---|---|---|---|---|---|
| Sint-Angle-FLUX-3-Klein-LoRA | LoRA de edición de imagen | black-forest-labs/flux-3-image-klein | sint-fyi-model-license | No disponible (repo de 0,1 GB) | Hugging Face, 2451 descargas, 2 likes |
| Otros LoRA de cambio de ángulo sobre modelos de difusión | LoRA de edición de imagen | Distintos modelos de difusión | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables concretos en la documentación facilitada; la comparativa queda limitada a la categoría genérica.

## Limitaciones y advertencias

- La licencia sint-fyi-model-license es una licencia propia del autor con identificador `other`; no se han detallado sus términos en la información disponible, por lo que el uso comercial debe verificarse en el archivo LICENSE.md del repositorio.
- El adaptador depende del modelo base FLUX.3 Klein y hereda sus restricciones de uso y sus requisitos de hardware, no documentados aquí.
- Las frases de activación están en inglés y son formulaciones cerradas; no se documenta el comportamiento con instrucciones en castellano ni con ángulos intermedios distintos de los listados (90, 180, cenital, contrapicado, plano general).
- No hay datos sobre sesgos, fidelidad de identidad más allá de los ejemplos de la model card ni tasas de fallo en escenas complejas.
- Al ser un modelo de generación de imagen, existe riesgo de artefactos y de deriva de identidad del sujeto en ediciones sucesivas; no se han publicado métricas al respecto.
- No se documenta compatibilidad con cuantizaciones ni con pipelines alternativos a diffusers.
- El número de descargas (2451) y de likes (2) indica una adopción reducida y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Sint-Angle-FLUX-3-Klein-LoRA
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Receta en AItag Connect: https://www.aitag.app/connect/klein-sint-angle?utm_source=huggingface&utm_medium=card&utm_campaign=klein-sint-angle
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
