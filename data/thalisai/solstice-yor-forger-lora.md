# ThalisAI/solstice-yor-forger-lora

## Resumen

Solstice Yor Forger LoRA es un adaptador LoRA de bajo rango (rank 16) desarrollado por ThalisAI para el modelo de generación de imágenes Solstice 62M, especializado en sprites pixel-art de 32×32 píxeles. El adaptador permite generar representaciones del personaje Yor Forger (de la serie Spy × Family) con su pelo negro largo y diadema dorada, controlando la indumentaria, la pose y el ángulo de visión mediante indicaciones textuales.

El modelo resuelve un problema muy concreto: los modelos de difusión genéricos no conocen personajes específicos de franquicias, y los modelos de pixel-art de 62 millones de parámetros tampoco. Este LoRA inyecta ese conocimiento con solo 177 sprites sintéticos de entrenamiento, lo que lo convierte en un ejemplo interesante de adaptación eficiente de modelos pequeños para tareas de nicho. Es relevante ahora porque demuestra que con modelos de 62M parámetros y adaptadores de rango 16 se pueden obtener resultados controlables en dominios muy acotados, sin necesidad de modelos de miles de millones de parámetros.

La versión publicada es d62-1211 (16 de diciembre de 2026) y está diseñada específicamente para los pesos d62-1211 del modelo base Solstice 62M, tanto en su variante Regular como en las variantes Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image |
| Parametros totales | No disponible (adaptador de rango 16 sobre base de 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros: `yor-forger.safetensors` y `yor-forger.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a la sección "Sources and rights" |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se aplica sobre los pesos del modelo base Solstice 62M en su release d62-1211. El modelo base es un text-to-image de 62 millones de parámetros orientado a pixel-art de 32×32 píxeles, con un codificador de texto por defecto que está restringido (gated) y una alternativa abierta, Solstice Prism 60M, que permite ejecutar la inferencia en 1,0–1,4 GB de memoria GPU.

El entrenamiento del LoRA se realizó sobre 177 sprites sintéticos del personaje, con captions que describen indumentaria, proporciones, encuadre y dirección de la vista. La model card indica que el adaptador solo encaja con los pesos d62-1211 y que también funciona sobre las variantes Turbo, donde el efecto puede ser más intenso y conviene bajar la fuerza si se sobrepasa. El entrenamiento incluye dos palabras clave de proporciones (`game proportions` para cabeza grande y cuerpo corto, `film proportions` para figura esbelta con cabeza pequeña) y cuatro conjuntos de indumentaria documentados en la model card.

## Capacidades

- Generación de sprites pixel-art de 32×32 píxeles del personaje Yor Forger a partir de prompts en texto.
- Control de proporciones mediante las palabras clave `game proportions` y `film proportions`.
- Control de indumentaria mediante descripciones textuales; la model card documenta cuatro conjuntos (vestido negro de rosas, vestido de cóctel burdeos, jersey rojo, cárdigan crema con falda verde) y señala que otras indumentarias también funcionan.
- Control de encuadre: sprites de cuerpo completo y retratos de cabeza y hombros.
- Control de ángulo: vistas frontal, tres cuartos, lateral y trasera.
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con las variantes Regular y Turbo del modelo base.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas (es un modelo de imagen).

## Casos de uso

- Generación de assets para videojuegos indie: el modelo produce sprites de 32×32 píxeles listos para hojas de sprites, con control de vista (frontal, lateral, trasera) y proporciones de juego, lo que permite poblar un prototipo con un personaje consistente sin trabajo de pixel-art manual.
- Creación de fan-art y contenido derivado: la combinación de palabras clave de indumentaria y encuadre permite generar retratos y sprites de cuerpo completo del personaje en distintos atuendos, útil para comunidades de fans y proyectos personales.
- Prototipado rápido de personajes en pipelines de diseño: al ser un LoRA de rango 16 sobre un modelo de 62M, se puede iterar sobre variaciones de vestuario y pose en segundos, lo que acelera la exploración de direcciones visuales antes de encargar arte final.
- Integración en flujos de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se puede encadenar con otros nodos de posprocesado, escalado o composición para generar escenas o animaciones a partir de los sprites.
- Docencia y experimentación con LoRA: el caso es un ejemplo compacto y reproducible de cómo un adaptador de bajo rango inyecta un concepto concreto (un personaje) en un modelo pequeño, útil para explicar fine-tuning eficiente en cursos y talleres.
- Generación de material para mods y ROM hacks: los sprites de 32×32 con proporciones de juego encajan en proyectos de modding que requieren assets de baja resolución con un personaje reconocible.
- Evaluación de robustez de adaptadores: la model card documenta comportamientos observados (deriva en prompts no entrenados, cambio de color de pelo en el conjunto de cárdigan, vistas traseras que salen frontales), lo que lo convierte en un caso de estudio para analizar los límites de los LoRA de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye comparativas visuales cualitativas (el modelo base sin LoRA, prompts sin la palabra clave de activación con y sin LoRA) pero no métricas numéricas como FID, CLIP score ni evaluaciones de fidelidad al personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0–1,4 GB de memoria GPU si se usa el codificador de texto abierto Solstice Prism 60M (`--text-encoder prism-60m`). Con el codificador de texto por defecto (restringido) el requisito no está especificado en la información disponible.
- GPU recomendadas: no se especifican modelos concretos en la model card. Por el tamaño del modelo base (62M) y del adaptador (rango 16), cabe en GPUs de consumo convencionales.
- Cabe en GPU de consumo: sí, según el rango de 1,0–1,4 GB indicado para el codificador abierto.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de imagen).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Yor Forger LoRA | LoRA sobre text-to-image | Base 62M, LoRA rango 16 | No aplica | No disponible (sin benchmarks) | Apache 2.0 (pesos) | Hugging Face, 0 descargas, 0 likes |
| Solstice 62M (base) | Text-to-image pixel-art | 62M | No aplica | No disponible | No disponible en la información | Hugging Face |
| Otros LoRA para Solstice 62M | LoRA sobre text-to-image | No disponible | No aplica | No disponible | No disponible | Listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

No se dispone de datos de benchmarks ni de comparativas numéricas con alternativas de la misma categoría en la información proporcionada. La comparativa se limita a la relación con el modelo base y con el resto de LoRA publicados para ese mismo base.

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos d62-1211 del modelo base; no es compatible con otras versiones.
- En las variantes Turbo el efecto puede ser más intenso y requiere reducir la fuerza del adaptador.
- A fuerza 0,5 el conjunto de cárdigan es menos fiable; la fuerza recomendada es 1,0.
- El conjunto de cárdigan puede teñir el pelo de verde al recoger el color de la falda.
- Las vistas traseras pueden salir mirando al espectador, y los detalles pequeños varían entre semillas.
- Se documenta deriva en prompts no entrenados (la model card menciona 256 prompts retenidos, aunque el texto está truncado en la información disponible).
- Los prompts sin la palabra clave `Yor Forger` no dibujan al personaje: el modelo base mantiene su comportamiento y el LoRA introduce cambios parciales (figura más esbelta, pelo más claro, capa roja en un caballero) que no corresponden al personaje.
- Los derechos del personaje (Yor Forger, de Spy × Family) están sujetos a la sección "Sources and rights" de la model card; la licencia Apache 2.0 cubre los pesos, no necesariamente el uso comercial del personaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria del adaptador.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación (no aplica en el sentido habitual a un modelo de imagen, pero no hay datos de fidelidad al personaje).

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-yor-forger-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
