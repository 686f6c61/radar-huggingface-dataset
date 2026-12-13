# ntc-ai/minimax-music3-particle-sliders

## Resumen

MiniMax Music 3 particle sliders es una colección de adaptadores LoRA publicada por ntc-ai sobre el modelo base MiniMaxAI/MiniMax-Music3, orientado a la generación de música a partir de texto. No se trata de un modelo fundacional nuevo, sino de un conjunto de dieciséis LoRA de control (voz y género musical) que actúan sobre el modelo de lenguaje que planifica la composición musical dentro del pipeline de MiniMax Music 3. El repositorio se distribuye bajo licencia MIT y con la librería diffusers, con un tamaño de 7,7 GB.

El problema que resuelve es el control fino sobre características musicales concretas —voz femenina, metal, house, piano, entre otras— sin necesidad de reentrenar el modelo base ni de reformular los prompts. Cada adaptador funciona como un "slider": con fuerza 0 se obtiene la salida del modelo base y con fuerza +1 se aplica el control seleccionado, manteniendo el prompt, la letra y la semilla constantes entre pares de muestras.

Es relevante ahora porque la versión de septiembre de 2026 incorpora dieciséis LoRA de voz y género reentrenados, con checkpoints seleccionados mediante una auditoría por slider (pasos 1000, 2000, 3000 o 3400 según el control) y exportaciones específicas para ComfyUI, lo que facilita su integración tanto en entornos nativos de PyTorch y Diffusers como en flujos de trabajo de nodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptadores LoRA sobre el modelo de lenguaje de planificación musical de MiniMax Music 3 (text-to-audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | adaptadores LoRA en formato diffusers, con sidecar JSON y exportación convertida para ComfyUI |
| Modelo base | MiniMaxAI/MiniMax-Music3 (relación: adapter) |
| Tamaño del repositorio | 7,7 GB |
| Pipeline | text-to-audio |
| Fuerza recomendada | 0 (off) a +1 (on) según control |

## Arquitectura y entrenamiento

Los adaptadores son LoRA que modifican el modelo de lenguaje encargado de planificar la música dentro de MiniMax Music 3, no el decodificador de audio. Según la model card, cada control se entrenó con runs de cuatro prompts y los checkpoints finales se seleccionaron mediante una auditoría por slider, quedándose con los pasos 1000, 2000, 3000 o 3400 en función del control. La liberación de septiembre de 2026 incluye dieciséis LoRA de voz y género reentrenados, con muestras de audio pareadas (off/on) y referencias de caption objetivo para cada uno.

La integración se plantea por dos vías: carga nativa en un entorno PyTorch y Diffusers mediante la clase `LoRANetwork` incluida, adjuntando el adaptador y su sidecar JSON; o bien mediante la exportación convertida para ComfyUI, que requiere un text encoder de Music 3 con proyecciones query, key y value separadas. En ComfyUI se recomienda fijar la fuerza del modelo a 0 y la fuerza de CLIP a 1 para los controles de voz y género seleccionados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de música a partir de texto (text-to-music) mediante el modelo base MiniMax Music 3.
- Control de características vocales, como la dirección hacia una voz femenina en la voz principal.
- Control de género y arreglo musical: metal, house y otros estilos incluidos en el conjunto de dieciséis LoRA.
- Modulación continua del efecto mediante la fuerza del adaptador (de 0 a +1), manteniendo prompt, letra y semilla.
- Compatibilidad con flujos nativos de PyTorch y Diffusers mediante `LoRANetwork`.
- Compatibilidad con ComfyUI mediante adaptadores convertidos y text encoder con proyecciones separadas.
- Producción de muestras de audio con niveles y duraciones originales conservados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Producción musical asistida por prompt: un compositor parte de una descripción textual y una letra, y aplica el LoRA de voz femenina con fuerza +1 para dirigir la interpretación vocal sin reescribir el prompt.
- Exploración de géneros en preproducción: aplicar el adaptador de metal sobre un arreglo liderado por piano permite evaluar rápidamente una versión con riffs pesados manteniendo la misma semilla y estructura.
- Creación de variantes controladas: gracias a que las muestras off/on comparten prompt, letra y semilla, se pueden generar pares A/B para comparar decisiones artísticas antes de fijar una dirección.
- Integración en pipelines de ComfyUI: estudios y creadores pueden encadenar nodos de generación musical con los adaptadores convertidos, usando fuerza de modelo 0 y fuerza de CLIP 1 para los controles de voz y género.
- Generación de bandas sonoras para prototipos: aplicar el control de house para obtener una base con pulso de club en demos de vídeo, juegos o aplicaciones interactivas.
- Automatización de catálogos musicales: generar múltiples variantes estilizadas de una misma pieza para pruebas internas de selección, usando los distintos LoRA como ejes de variación.
- Investigación sobre control condicionado en modelos generativos de audio: los pares off/on con semilla fija y la auditoría por pasos permiten estudiar la sensibilidad del modelo base a adaptadores de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye muestras de audio comparativas off/on y referencias de caption objetivo, pero no métricas cuantitativas de calidad musical, fidelidad al prompt ni comparaciones numéricas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base MiniMax Music 3 y del pipeline de audio completo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entorno nativo PyTorch y Diffusers con `LoRANetwork`, y ComfyUI con los adaptadores convertidos y un text encoder de Music 3 con proyecciones query, key y value separadas.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio de adaptadores: 7,7 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| ntc-ai/minimax-music3-particle-sliders | LoRA de control sobre text-to-music | MiniMax Music 3 | MIT | no disponible | Hugging Face, ComfyUI, Space |
| ntc-ai/yue2-particle-sliders | LoRA de control sobre text-to-music | YuE2 | no disponible en la información | no disponible | Hugging Face, Space |
| MiniMaxAI/MiniMax-Music3 | Modelo base text-to-audio | propio | no disponible en la información | no disponible | Hugging Face |

La comparación se limita a los proyectos citados en la propia model card; no se dispone de datos de rendimiento que permitan contrastar calidad musical con alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base MiniMax Music 3 y un pipeline de generación de audio operativo.
- La fuerza del adaptador modifica la salida, pero la composición y la fraseología pueden cambiar aunque se mantengan prompt, letra y semilla; no se garantiza una edición estrictamente localizada.
- En ComfyUI se exige un text encoder de Music 3 con proyecciones query, key y value separadas y una configuración concreta de fuerzas (modelo 0, CLIP 1); una configuración incorrecta puede degradar el resultado.
- No se documentan sesgos conocidos, riesgos de alucinación musical ni limitaciones idiomáticas; los idiomas soportados figuran como no disponibles.
- La licencia MIT del repositorio de adaptadores no exime de verificar las condiciones del modelo base MiniMax Music 3 para uso comercial.
- No se publican métricas objetivas de calidad ni comparativas con otros sistemas, por lo que la evaluación depende de escucha subjetiva.
- El repositorio registra 0 descargas en el momento de la consulta, lo que limita la evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ntc-ai/minimax-music3-particle-sliders
- Space de demostración: https://huggingface.co/spaces/ntc-ai/minimax-music3-particle-sliders
- Pesos de YuE2 particle sliders: https://huggingface.co/ntc-ai/yue2-particle-sliders
- Space de YuE2: https://huggingface.co/spaces/ntc-ai/yue2-particle-sliders
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3
- Ejemplo de carga nativa: usage.md (referenciado en la model card)
- Guía de carga en ComfyUI: comfyui/README.md (referenciada en la model card)
