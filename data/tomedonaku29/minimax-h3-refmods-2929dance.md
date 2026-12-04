# tomedonaku29/Minimax-H3-RefMods-2929Dance

## Resumen

Minimax-H3-RefMods-2929Dance es un repositorio de artefactos de acondicionamiento visual (RefMods) para el modelo generativo de vídeo MiniMax H3, publicado por el usuario tomedonaku29. No se trata de un modelo de lenguaje ni de pesos entrenados, sino de dos ficheros `.safetensors` que encapsulan pilas de imágenes de referencia de dos personajes ficticios (Mio y Runa) para mantener su identidad reconocible a lo largo de generaciones de vídeo con MiniMax H3. Cada fichero contiene latentes de referencia codificados para el modelo, no LoRAs ni pesos del modelo base.

El interés del repositorio es práctico: ofrece un formato reutilizable de condicionamiento por personaje que se integra en flujos de ComfyUI mediante la extensión ComfyUI-MiniMaxH3Mod. El autor documenta el procedimiento de carga, el cableado de nodos y la estructura de prompt de referencia completa que exige MiniMax H3 (definiciones de sujeto, análisis de retención, descripción detallada por plano, paisaje sonoro y música no diegética).

La relevancia es acotada: se trata de un recurso de terceros para un modelo propietario de vídeo, con licencia comunitaria de MiniMax y sin métricas de rendimiento publicadas. Su valor reside en la reproducibilidad de personajes en generación de vídeo, no en capacidades de razonamiento o texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RefMod: latentes de referencia visual codificados para MiniMax H3 (no es un modelo con parámetros propios) |
| Parametros totales | no disponible (los ficheros son bundles de referencia, no pesos de modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (RefMod bundle con metadatos embebidos) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Cada `.safetensors` es un RefMod bundle: un conjunto de latentes de referencia visual codificados por el codificador de MiniMax H3 a partir de una pila de imágenes fijas. Mio se construyó a partir de 9 imágenes de referencia y Runa a partir de 8. El autor declara explícitamente que la creación de RefMods codifica imágenes de referencia y no entrena ni ajusta los pesos del modelo.

Técnicamente, cada personaje se codifica como un único RefMod de tipo vídeo, de modo que aporta una etiqueta de referencia `<Video N>` y no una etiqueta `<Picture N>` por imagen. El índice de la etiqueta depende del resto de referencias de vídeo presentes en el flujo de trabajo. Las imágenes originales fueron generadas con Grok Imagine 2.0 según la declaración del autor, que afirma tener los derechos necesarios para su uso.

## Capacidades

- Condicionamiento de identidad de personaje en generación de vídeo con MiniMax H3: mantiene rasgos faciales, peinado y tono de piel de Mio y Runa a lo largo de planos.
- Integración con ComfyUI mediante los nodos Load H3 RefMods y Apply H3 RefMod de la extensión ComfyUI-MiniMaxH3Mod.
- Soporte de múltiples personajes simultáneos: ambos RefMods pueden cargarse como sujetos separados (`<Subject 1>`, `<Subject 2>`) y referenciarse de forma consistente en el prompt.
- Estructura de prompt de referencia completa: definiciones de sujeto, resumen, análisis de retención por plano, descripción detallada, paisaje sonoro y música no diegética.
- Ajuste de intensidad del RefMod en el flujo de trabajo para equilibrar fidelidad del personaje frente a la escena solicitada.
- No incluye capacidades de texto, razonamiento, código, matemáticas, tool calling ni agentes: es un artefacto de acondicionamiento visual.

## Casos de uso

- Producción de vídeo narrativo con personaje recurrente: cargar `mio_refMod.safetensors` en `ComfyUI/models/refmods/` y encadenarlo al condicionamiento positivo del sampler para mantener la identidad de Mio en una secuencia de varios planos.
- Series episódicas con continuidad visual: reutilizar el mismo RefMod en distintas sesiones de generación para conservar el diseño del personaje entre episodios sin reentrenar nada.
- Escenas con dos personajes interactuando: cargar ambos RefMods y definir `<Subject 1>` y `<Subject 2>` con sus etiquetas de vídeo correspondientes, usando cada etiqueta de forma consistente en resumen, retención y descripción por plano.
- Pruebas de concepto de anuncios o cortometrajes: generar un vídeo cinematográfico corto (por ejemplo, una calle nocturna con neones y lluvia) con un personaje estable y paisaje sonoro definido en el prompt.
- Iteración de vestuario y entorno sin perder la cara: al ajustar la fuerza del RefMod, el personaje se mantiene mientras la ropa y el fondo pueden variar según la escena solicitada.
- Flujos de trabajo reproducibles en estudio: almacenar los RefMods en subcarpetas organizadas por personaje y compartirlos con el equipo para que todos generen con la misma referencia visual.
- Evaluación de la estabilidad de identidad en H3: comparar generaciones con y sin RefMod para medir cuánto se preserva el personaje bajo distintas descripciones de plano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo MiniMax H3 y del flujo de ComfyUI, no de los RefMods (el repositorio ocupa 0.0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI local con la extensión ComfyUI-MiniMaxH3Mod; no está previsto para la web alojada ni para la API de MiniMax según el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minimax-H3-RefMods-2929Dance | RefMods de personaje para MiniMax H3 | no aplica (bundles de referencia) | no disponible | MiniMax H3 Community License | Hugging Face, 21 descargas |
| LoRA de personaje para difusión | Pesos de ajuste fino | variable | no aplica | variable | Hugging Face, ecosistema amplio |
| ControlNet / IP-Adapter | Acondicionamiento visual | variable | no aplica | variable | Hugging Face, ecosistema amplio |

La comparación directa no es posible: este repositorio no es un modelo con parámetros ni benchmarks, sino un formato de referencia específico de MiniMax H3. Frente a una LoRA de personaje, la diferencia clave es que aquí no hay entrenamiento de pesos, solo codificación de imágenes; frente a IP-Adapter o ControlNet, el mecanismo es propietario del modelo H3 y no exportable a otros modelos.

## Limitaciones y advertencias

- Los RefMods condicionan la generación, pero no garantizan una coincidencia exacta con el personaje; otros detalles visuales como ropa o fondo pueden verse influidos por las referencias.
- Si el personaje aparece demasiado débil o la referencia domina la escena, es necesario ajustar la fuerza del RefMod en el flujo de trabajo.
- Los nombres de fichero y las descripciones de metadatos no son palabras de activación (trigger words).
- El índice de la etiqueta `<Video N>` depende del resto de referencias de vídeo del flujo; un etiquetado incorrecto rompe la coherencia del prompt.
- Uso restringido a ComfyUI local con soporte de MiniMax H3; no está pensado para la web alojada ni la API de MiniMax.
- La distribución está sujeta a la MiniMax H3 Community License Agreement; conviene revisar las condiciones de uso comercial antes de emplearlo en producción.
- Los personajes son ficticios según el autor y las imágenes de referencia se generaron con Grok Imagine 2.0; la responsabilidad sobre derechos de uso recae en el publicador.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque el artefacto no es un modelo de lenguaje.
- Repositorio con 0 likes y 21 descargas: sin validación comunitaria significativa ni métricas de calidad publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tomedonaku29/Minimax-H3-RefMods-2929Dance
- Extensión ComfyUI-MiniMaxH3Mod: https://github.com/Luisacaotica/ComfyUI-MiniMaxH3Mod
- Guía de prompt de referencia completa de MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md
- Guía de generación de vídeo de MiniMax: https://platform.minimax.io/docs/guides/video-generation
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
