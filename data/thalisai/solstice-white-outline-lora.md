# ThalisAI/solstice-white-outline-lora

## Resumen

Solstice White Outline LoRA es un adaptador de baja graduación (LoRA) de estilo para el modelo de generación de imágenes a partir de texto Solstice 62M, desarrollado por ThalisAI (thalismind). Su función concreta es añadir un borde blanco de un píxel alrededor de los sprites de pixel art generados, con efecto de pegatina, sin modificar los colores, el sombreado ni el contorno oscuro del sprite original. Se activa anteponiendo el disparador `white outline` al caption.

El adaptador tiene rango 16, 2,5 millones de parámetros y se distribuye en safetensors (fp32 y bf16) bajo licencia Apache 2.0. Está ajustado exclusivamente a los pesos de la release d62-1211 del modelo base Solstice 62M, un modelo de difusión de 62 millones de parámetros orientado a pixel art de 32 píxeles. Es relevante porque demuestra un patrón de especialización mediante LoRA sobre un modelo pequeño: permite obtener un estilo consistente con un coste de inferencia mínimo (entre 1,0 y 1,4 GB de VRAM usando el codificador de texto ligero Solstice Prism 60M).

La versión publicada es d62-1211 (2026-12-14) y el repositorio tiene un tamaño de 0,0 GB según los metadatos de Hugging Face, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de baja graduación) sobre un modelo de difusión text-to-image de 62M de parámetros |
| Parametros totales | 2,5 millones de parámetros (rango 16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se documentan cuantizaciones del adaptador; se distribuye en fp32 y bf16 |
| Idiomas soportados | No disponible (los captions de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`white-outline.safetensors` en fp32 y `white-outline.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atención y MLP, además de las capas de píxeles, del modelo base Solstice 62M. El modelo base es un generador text-to-image de difusión con un backbone de 62 millones de parámetros especializado en sprites de pixel art de 32 píxeles; el LoRA se integra en el muestreo del modelo base sin alterar el codificador de texto.

Los datos de entrenamiento proceden de los propios sprites del modelo base a los que se aplicó una edición de imagen exacta: se generaron 253 sujetos a partir de captions planos y a cada sprite se le añadió un anillo blanco de un píxel fuera de su contorno; los sprites que tocaban el borde del marco se descartaron por falta de espacio, quedando 233 pares. El LoRA se entrenó con el sprite con anillo bajo el caption plano con el disparador antepuesto, y cada lote incluyó al 50 % un conjunto previo de 233 sprites planos sin disparador para preservar el comportamiento del modelo base. Se reservaron 23 pares para validación y ninguno de los 16 sujetos de las imágenes de muestra está en el conjunto de entrenamiento.

La receta usa AdamW con tasa de aprendizaje 2e-4, tamaño de lote 16, 750 pasos (correspondiente a un guardado de una ejecución de 1.500 pasos) y duplicación especular activada. La pérdida de validación sobre los pares reservados bajó de 0,1993 en el modelo base a 0,1371 en el paso 750; el guardado de 750 pasos se eligió por alterar menos los prompts sin disparador que el de 1.500 pasos.

## Capacidades

- Generación de sprites de pixel art de 32 píxeles con borde blanco de un píxel añadido de forma consistente cuando el caption incluye el disparador `white outline`.
- Preservación del contenido del sprite: colores, sombreado y contorno oscuro permanecen iguales a los del modelo base, aunque la pose puede variar ligeramente con la misma semilla.
- Control de intensidad del efecto mediante la fuerza del LoRA (0,25 a 1,0), de modo que valores bajos aplican un borde más tenue.
- Convivencia con otros sprites: los prompts sin el disparador se alteran mínimamente, lo que permite mantener el LoRA cargado durante sesiones mixtas.
- Compatibilidad con las variantes Regular y Turbo del modelo base (en Turbo el efecto puede ser más intenso y quizá requiera reducir la fuerza).
- Integración con ComfyUI mediante el nodo LoRA del paquete comfyui-pixel-art-nodes.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio, matemáticas ni multilingüismo más allá de los captions de ejemplo en inglés.

## Casos de uso

- Generación de assets para videojuegos 2D: el adaptador produce sprites con contorno blanco tipo pegatina, útil para iconos de inventario y elementos de interfaz que necesitan separarse visualmente del fondo.
- Prototipado rápido de sprites en pipelines de arte: se antepone `white outline` al caption de cada sujeto y se generan variantes con el mismo LoRA cargado, manteniendo coherencia de estilo en una hoja de sprites.
- Producción de stickers y fichas imprimibles: el borde blanco de un píxel permite recortar el sprite para impresión sin añadir un paso de edición manual.
- Escenas de interfaz en motores tipo Godot o Unity: el contorno blanco mejora la legibilidad de sprites sobre fondos oscuros y detallados en HUDs y menús.
- Flujos de trabajo en ComfyUI: el nodo LoRA del paquete Pixel Art Nodes permite encadenar el modelo base Solstice 62M, el adaptador y pasos de postprocesado en un grafo reproducible.
- Experimentación de investigación en adaptadores de estilo: el caso sirve como ejemplo reproducible de LoRA de bajo coste (2,5 M de parámetros, entrenamiento con 233 pares y edición exacta de imágenes) aplicable a otros estilos sobre modelos pequeños.
- Generación por lotes con requisitos de memoria reducidos: con el codificador de texto Solstice Prism 60M la inferencia cabe en 1,0 a 1,4 GB de VRAM, lo que permite desplegar el conjunto en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica cuantitativa de la model card es la pérdida de validación sobre 23 pares reservados: 0,1993 para el modelo base y 0,1371 para el LoRA en el paso 750.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de memoria GPU para inferencia completa usando el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`); no se especifica el consumo con el codificador de texto por defecto, que está restringido.
- GPU recomendadas: no se indican modelos concretos; por el consumo de memoria, cualquier GPU de consumo con al menos 2 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, con el codificador Prism 60M; no se documentan cifras con el codificador por defecto.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M con los parámetros `--lora`, `--lora-strength`, `--prompt`, `--seed` y `--output`; ComfyUI mediante el nodo LoRA de comfyui-pixel-art-nodes. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusión).
- Latencia y throughput estimados: no disponibles. Los ajustes de muestreo de las imágenes de muestra son 30 pasos de Heun y guía (guidance) 4,0.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (LoRAs de estilo para pixel art) ni datos de rendimiento que permitan una comparación. La alternativa más cercana mencionada es la propia familia de LoRAs para Solstice 62M, accesible en Hugging Face mediante el filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art`, y los modelos base Solstice 62M Regular y Turbo.

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice White Outline LoRA | Adaptador LoRA de estilo (borde blanco) | 2,5 M (rango 16) | No disponible | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice 62M (d62-1211) | Modelo base text-to-image | 62 M | No disponible | No disponible | Hugging Face |
| Otros LoRAs de Solstice 62M | Alternativas de estilo de la misma familia | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El LoRA está ajustado exclusivamente a los pesos de la release d62-1211 del modelo base; no es compatible con otras releases de Solstice 62M.
- El borde blanco aparece de forma gradual: con fuerza 0,5 alrededor de la mitad de los sujetos muestran el anillo, y es en el rango 0,75 a 1,0 donde todos los sujetos de las muestras lo tienen (semillas 42 y 43).
- Puede haber un ligero cambio de pose en el sprite a la misma semilla al activar el LoRA.
- En las variantes Turbo el efecto puede sobrepasarse; se recomienda reducir la fuerza del LoRA.
- El modelo base tiende a blanquear o aclarar algunos sujetos solo por efecto de las palabras del disparador, sin el LoRA cargado; conviene verificar los resultados cuando se usa el disparador con otros adaptadores.
- Los sprites que tocan el borde del marco no pueden recibir el anillo y quedaron fuera del entrenamiento, por lo que no hay garantía de comportamiento en ese caso.
- Riesgo de sesgos y de alucinación: no se documenta ninguna evaluación al respecto; los captions de entrenamiento son descripciones planas de sujetos, lo que puede limitar la generalización a prompts complejos.
- Idioma: los ejemplos de la model card están en inglés y no se documenta soporte multilingüe para los captions.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base y la del codificador de texto por defecto (restringido) deben verificarse por separado; la model card indica que el codificador por defecto tiene acceso restringido.
- Para producción: el repositorio declara 0 descargas y 0 likes en el momento de la consulta, no hay benchmarks publicados y la archivo principal pesa, según los metadatos, 0,0 GB; hay que descargar también los archivos del modelo base (`generate.py`, `model.py`, `config.json`, `configs/` y `pytorch/d62-1211/teacher.safetensors`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-white-outline-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Atlas de LoRAs de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=white-outline
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Autor (GitHub): https://github.com/thalismind
- Todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Hoja de muestra con semilla 43: images/showcase-seed43.png (dentro del repositorio)
- Configuración de entrenamiento: train-config.json (dentro del repositorio)
