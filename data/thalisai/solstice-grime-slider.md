# ThalisAI/solstice-grime-slider

## Resumen

Solstice Grime Slider es un adaptador LoRA de rango 16 para el modelo de generación de imágenes pixel art Solstice 62M (versión d62-1224, 1.0), desarrollado por ThalisAI y publicado bajo licencia Apache 2.0. Su función es actuar como un deslizador (slider) de una sola dirección doble: con fuerzas positivas añade suciedad, grasa, óxido, musgo, pintura desconchada y mugre a las superficies de los sprites, y con fuerzas negativas los pule y abrillanta. En fuerza 0 se reproduce exactamente el modelo base, sin alteraciones.

El adaptador no requiere palabra de activación (trigger word): la intensidad se controla exclusivamente mediante el parámetro de fuerza del LoRA, mientras que el tipo de suciedad se selecciona mediante palabras en el prompt (por ejemplo, "rusty", "mossy", "greasy"). El LoRA fue entrenado de modo que la silueta, el contorno y las líneas internas de sección se mantienen intactos en todos los rangos de fuerza, aplicando la suciedad únicamente sobre las superficies interiores.

Es relevante porque ofrece un control continuo y reproducible sobre el acabado de sprites pixel art para pipelines de generación de activos en videojuegos, sin necesidad de volver a entrenar ni de cambiar el prompt, y está integrado con el ecosistema ComfyUI del autor mediante su nodo de LoRA para Pixel Art Nodes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión text-to-image de pixel art (Solstice 62M) |
| Parametros totales | 2.5M de parametros en el adaptador LoRA; el modelo base tiene 62M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (pesos del LoRA en ambos formatos) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`grime-slider.safetensors` en fp32 y `grime-slider.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 2.5M de parámetros que se inyecta sobre el modelo base Solstice 62M en su versión d62-1224 (1.0, modelo Regular/teacher). Los pesos se distribuyen en fp32 y bf16, con el mismo formato que los LoRA propios de la release base. El LoRA se aplica entre el cargador de modelo y el sampler en ComfyUI, o mediante la bandera `--lora` y `--lora-strength` en `generate.py`.

Los datos de entrenamiento proceden del conjunto prior de objetos fabricados de Solstice 62M 1.0 (ítems, herramientas, muebles, vehículos, armaduras, ropa y edificios). Para el extremo sucio, cada sprite se redibujó con distintos tipos de suciedad (mugre mixta, y por separado óxido, musgo, grasa, barro y pintura desconchada, añadiendo las palabras correspondientes a la caption) y se compuso de vuelta sobre el original conservando exactamente la transparencia y todos los píxeles de contorno y líneas de sección oscuros; en el interior se tomó el color del redibujado sobre la luminosidad del original, con un oscurecimiento limitado. Para el extremo pulido se usó un redibujado pulido con la misma máscara más contraste, color extra y un brillo blanco. Ambos extremos de cada par comparten la misma caption. El conjunto de pares está publicado como ThalisAI/solstice-grime-slider-dataset.

## Capacidades

- Generación de sprites pixel art con control continuo del acabado superficial mediante fuerza del LoRA (-1 pulido a +1.5 sucio; +2 mantiene la forma pero añade ruido de motas).
- Aplicación selectiva de tipos de suciedad mediante palabras en el prompt: "mossy" y "rusty" son los más efectivos; "greasy", "oily", "with chipped paint" y "dirty" son más suaves.
- Sin palabra de activación: cualquier fuerza distinta de 0 cambia todos los prompts, por lo que conviene cargar el LoRA solo cuando se desee el efecto.
- Preserva la silueta, el contorno y las líneas internas de sección en todos los rangos de fuerza mostrados.
- Funciona mejor sobre objetos fabricados (ítems, herramientas, muebles, vehículos, armaduras, ropa, edificios); personas y animales no fueron verificados.
- Compatible con ComfyUI mediante el nodo LoRA de Pixel Art Nodes, que acepta fuerzas de -8 a 8.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un adaptador de generación de imágenes.
- Capacidades multilingües: no disponibles (no se documentan idiomas para el modelo base ni para el adaptador).

## Casos de uso

- Generación de variantes de activos para videojuegos: con una misma seed y el mismo prompt se obtiene un sprite limpio y su versión envejecida cambiando solo la fuerza del LoRA, lo que permite producir sets coherentes de assets para distintos niveles o ambientaciones sin rediseñar el sprite.
- Creación de estados de desgaste progresivo: en un juego de gestión o supervivencia, el desgaste de herramientas, muebles o vehículos puede representarse con distintos valores de fuerza (+1, +1.5, +2) manteniendo la forma y la silueta del objeto original.
- Ilustración de objetos oxidados o con musgo: usando las palabras "rusty" o "mossy" junto con fuerza +1 o superior se obtienen manchas de óxido naranja-marrón o musgo verde en las juntas con control fino de la cantidad.
- Ajuste de materiales en pipelines de pixel art: el LoRA afecta de forma distinta a acero desnudo (menos), madera, pintura, cuero y latón (más), útil para diferenciar materiales en una hoja de sprites.
- Integración en ComfyUI para prototipado de assets: el nodo Pixel Art Nodes permite ajustar la fuerza de -1.5 a 2.0 por nodo, encajando entre el cargador de modelo y el sampler dentro de un flujo de generación batch.
- Reproducción determinista de variantes: fijando la seed y variando únicamente la fuerza en `generate.py` se obtienen diferencias auditables entre el resultado pulido (-1) y el sucio (+1.5) para el mismo objeto.
- Generación de sprites para roguelikes o RPG con ambientación decadente: el entrenamiento cubre ítems, armaduras y edificios, adecuados para mobiliario y equipo desgastado en escenarios post-apocalípticos o de ruinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa 2.5M de parámetros (fp32 y bf16), y el modelo base tiene 62M de parámetros, por lo que la huella es pequeña en comparación con modelos de difusión de miles de millones de parámetros.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible explícitamente en la información proporcionada.
- Opciones de despliegue: script `generate.py` del repositorio base Solstice 62M (requiere `model.py`, `config.json`, `configs/` y `pytorch/d62-1224/teacher.safetensors`) y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un adaptador de difusión de imágenes).
- Codificador de texto: por defecto gated; se puede evitar la descarga con gated mediante `--text-encoder prism-60m` (Solstice Prism 60M, T5Gemma2B).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de control de acabado superficial para pixel art) con datos de parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo está entrenado sobre objetos fabricados generados por el modelo base; personas y animales no fueron verificados, por lo que su comportamiento sobre esas categorías es desconocido.
- Riesgo de alucinación: como adaptador de difusión, el riesgo es la generación de artefactos visuales; en fuerza +2 se añade ruido de motas sobre madera y metal (por ejemplo, cofres y cubos). En fuerza +1.5 las formas se mantienen, pero se recomienda no superar +1.5 si se requiere fidelidad de superficie.
- El acero desnudo cambia menos que otros materiales; si se espera un cambio fuerte en superficies metálicas lisas, el efecto será sutil.
- No es un slider selectivo por prompt: cualquier fuerza distinta de 0 modifica todos los prompts, por lo que el LoRA debe cargarse solo cuando se desee el cambio.
- Los archivos de esta versión (d62-1224) solo encajan con los pesos 1.0; los archivos en `d62-1211/` son para la versión beta y no son intercambiables.
- Los modelos Turbo no fueron verificados con el archivo 1.0.
- La funcionalidad depende de que el modelo base y el codificador de texto estén disponibles; el codificador por defecto está gated.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas de uso comercial más allá de las obligaciones estándar de la licencia (incluir aviso y licencia).
- La versión del adaptador está etiquetada como versión d62-1224 (2026-12-27) y el repositorio se actualizó el 2026-12-28; conviene fijar la versión de los pesos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-grime-slider
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset de entrenamiento: https://huggingface.co/datasets/ThalisAI/solstice-grime-slider-dataset
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=grime
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Codificador de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
