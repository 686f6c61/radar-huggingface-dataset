# ThalisAI/solstice-psychedelic-poster-lora

## Resumen
Solstice Psychedelic Poster LoRA es un adaptador de bajo rango (LoRA, rank 16, 0,9 M de parámetros) desarrollado por ThalisAI para el modelo de generación de imágenes pixel art Solstice 62M (release d62-1211). El adaptador convierte cualquier caption en una escena de póster psicodélico de los años 60, con olas de arcoíris, rizos, motivos paisley o patrones caleidoscópicos que llenan por completo el lienzo de 32×32 píxeles, manteniendo el sujeto centrado con su forma y coloresoriginales. Se invoca anteponiendo la etiqueta `psychedelic poster` al prompt, con una fuerza recomendada de 0,75 a 1,0, y no se activa si se omite dicha etiqueta, permaneciendo el modelo base. El adaptador se entrenó sobre sprites redibujados por Krea 2 a partir de los propios sprites del modelo base, y se distribuye en formato safetensors bajo licencia Apache 2.0, con variantes fp32 y bf16. Es relevante para quienes trabajan generación de imágenes pixel art de estilo retro controlado mediante prompts y necesitan añadir un estilo de póster sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusión text-to-image |
| Parametros totales | 0,9 M (rank 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | fp32 (original) y bf16 (versión reducida a la mitad) |
| Idiomas soportados | no disponible (prompts en inglés según ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`psychedelic-poster.safetensors`, `psychedelic-poster.bf16.safetensors`) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 16 aplicado sobre las capas lineales de cross-attention del modelo base Solstice 62M, además de todas las capas lineales de atención y MLP de las capas de píxel. El entrenamiento se realizó con AdamW a 2e-4, batch de 16, 1.500 pasos, con mirroring activado. El conjunto de datos se generó redibujando sprites existentes del modelo base mediante Krea 2 con un LoRA de pixel art, usando image-to-image a fuerza 0,9 y prompts que describían un póster psicodélico de los años 60 con variantes de olas, círculos, paisley o caleidoscopio. Se retuvieron un 10 % de los pares para validación y ningún sujeto de las imágenes aparece en el conjunto. La mitad de cada batch correspondió al conjunto previo (sprites sin redibujar y sin la etiqueta trigger) para mitigar el olvido catastrófico. El guardado a 750 pasos se elige por llenar el lienzo con menor deriva; el guardado a 1.500 pasos añade poco.

## Capacidades
- Generación de imágenes pixel art de 32×32 píxeles con estilo de póster psicodélico de los años 60.
- Activación explícita mediante la etiqueta `psychedelic poster` antepuesta al caption.
- Control de intensidad del estilo mediante el parámetro `--lora-strength` (recomendado 0,75 a 1,0; a 1,0 el lienzo queda completamente lleno).
- Preservación del sujeto centrado, su tamaño y colores originales del modelo base.
- Variedad de fondos según el sujeto: paisley en remolino, anillos de arcoíris o estallido caleidoscópico.
- Paleta sesgada a magenta, naranja y lima; se pueden pedir otros colores en el prompt.
- No existe fondo transparente a fuerza 0,75 o superior: el sprite es un mosaico opaco completo.
- Prompts sin la etiqueta trigger producen resultados cercanos al modelo base (sin efecto psicodélico).

## Casos de uso
- Creación de tarjetas de escena y avatares estilizados: al llenar el mosaico de forma opaca, el resultado sirve como ilustración de fondo completo en videojuegos o interfaces con estética retro, sustituyendo sprites transparentes.
- Generación rápida de fondos para sprites de personajes pixel art: el sujeto conserva su forma y color, y el LoRA añade el fondo psicodélico automáticamente, evitando composición manual en editores de píxeles.
- Prototipado de estética para proyectos indie: los desarrolladores pueden experimentar con 1.000 combinaciones de prompt y semilla en cuestión de minutos con un modelo de 62M, evaluando paletas y estilos antes de invertir en ilustración profesional.
- Producción de iconos temáticos para aplicaciones retro: con fuerza 0,75 a 1,0 se obtienen mosaicos de 32×32 listos para escalar con interpolación nearest-neighbor.
- Investigación sobre control de estilo en modelos pequeños de difusión: el LoRA documenta su receta (rank 16, 1.500 pasos, preservación con datos previos) y sirve como referencia reproducible para adaptar el modelo base a otros estilos.
- Generación de material para juegos educativos de pixel art con temática de los años 60: las olas de arcoíris y mosaicos caleidoscópicos encajan con temáticas de cultura visual retro.
- Pruebas de integración con ComfyUI: el LoRA se carga mediante el nodo de LoRA de Pixel Art Nodes, permitiendo flujos visuales para artistas sin conocimientos de programación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El modelo base Solstice 62M es un modelo de 62 M de parámetros y el LoRA añade 0,9 M, por lo que la huella de memoria es muy baja.
- Con el text encoder `prism-60m` (modelo Prism 60M, sin gate) el conjunto de la inferencia cabe en 1,0 a 1,4 GB de GPU, según indica la model card.
- Con el text encoder por defecto cerrado (gated), el requisito de VRAM es mayor, aunque no se especifica el valor exacto en la información proporcionada.
- Cabe en cualquier GPU de consumo: GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.; dado el tamaño reducido, también es viable en CPU.
- Despliegue: el propio `generate.py` del repositorio base, y en ComfyUI con el nodo de LoRA de Pixel Art Nodes; no se mencionan vLLM, llama.cpp ni Ollama porque es un modelo de imagen, no de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se pueden realizar comparativas numéricas con alternativas como porque no se dispone de datos de benchmarks ni de modelos comparables de pixel art con LoRA de póster psicodélico en la información proporcionada. La principal alternativa documentada es el LoRA de pixel art empleado durante el entrenamiento (Krea 2 Pixel Art LoRAs), pero pertenece a otro modelo base y no se compara numéricamente.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Psychedelic Poster LoRA | 0,9 M (LoRA) | no disponible | sin benchmarks | Apache 2.0 | Hugging Face (0 descargas, 0 likes a 2026-12-24) |
| Alternativas de LoRA de estilo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; aunque funciona en las variantes Turbo, en estas el efecto puede ser más fuerte y conviene reducir la fuerza.
- La paleta por defecto sesga hacia magenta, naranja y lima; sin especificar otros colores en el prompt, los resultados son predecibles en tono.
- No produce fondos transparentes a fuerza 0,75 o superior, lo que impide usarlo como sprite recortable.
- El entrenamiento usa prompts y captions en inglés; no hay datos sobre su comportamiento con prompts en castellano u otros idiomas.
- No se han publicado benchmarks cuantitativos ni evaluaciones de fidelidad estructural del sujeto.
- Los prompts sin la etiqueta `psychedelic poster` no activan el estilo, lo que puede confundir si se olvida la etiqueta.
- Aunque la licencia es Apache 2.0, el modelo base puede tener restricciones adicionales; conviene revisar la licencia del repositorio base antes de uso comercial.
- El repositorio tenía 0 descargas y 0 likes en la fecha de consulta, por lo que la comunidad de usuarios es incipiente y el soporte podría ser limitado.

## Enlaces
- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-psychedelic-poster-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Modelo de encoder de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=psychedelic-poster
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de GitHub: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Todos los LoRA de Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
