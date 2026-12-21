# ThalisAI/solstice-pooh-lora

## Resumen

Solstice Pooh LoRA es un adaptador LoRA de bajo rango (rank 16) desarrollado por ThalisAI (thalismind) para el modelo base Solstice 62M, un generador de texto a imagen especializado en sprites pixel art de 32×32 píxeles. El adaptador introduce el personaje de Winnie the Pooh con las proporciones y el estilo de las ilustraciones de E. H. Shepard para el primer libro de 1926, activándose mediante la frase "winnie the pooh" en el prompt. El modelo base tiene 62 millones de parámetros y el LoRA añade 2,5 millones de parámetros entrenables.

El adaptador se entrenó sobre 19 sprites de Pooh redibujados a pixel art a partir de ilustraciones de dominio público, con descripciones de pose, vista y orientación. Es relevante porque demuestra un flujo completo de personalización de un modelo de difusión pequeño (62M) mediante LoRA de rango bajo, con preservación de conocimiento previo (prior preservation) para minimizar el olvido catastrófico: en 256 sprites ordinarios sin el trigger, el LoRA solo incrementa la pérdida del modelo base un 2,2%.

La versión publicada es d62-1211 (14 de diciembre de 2026) y funciona únicamente con los pesos d62-1211 del modelo base. Se distribuye en formato safetensors (fp32 y bf16) bajo licencia Apache 2.0 para los pesos, con consideraciones adicionales sobre los derechos del personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 16) sobre atención, MLP y capas de píxel (`all+pix`) del modelo base Solstice 62M |
| Parametros totales | 2,5 millones (LoRA); modelo base: 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 y bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); ver consideraciones sobre el personaje |
| Formato de pesos | safetensors (`pooh.safetensors` en fp32, `pooh.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre todas las capas lineales de atención y MLP del modelo base, además de las capas específicas de píxel (`all+pix`). El modelo base Solstice 62M es un generador texto-a-imagen de 62 millones de parámetros orientado a sprites pixel art de 32×32. El LoRA se entrenó con AdamW a una tasa de aprendizaje de 2e-4, 100 pasos de warmup, batch de 16 y 300 pasos totales (seleccionados como el punto de menor pérdida de validación de una ejecución de 800 pasos).

Los datos de entrenamiento consisten en 22 dibujos de Pooh extraídos de las ilustraciones de E. H. Shepard, redibujados como pixel art de 32×32 mediante un modelo de imagen (Krea 2 con el LoRA de pixel art del propio autor, image-to-image a fuerza 0,85). Cuatro dibujos se descartaron por salir blancos o rosas y tres se reservaron para validación, dejando 19 para entrenamiento. Las descripciones cubren pose, vista y orientación. Se aplicó preservación de conocimiento previo: la mitad de cada batch consistió en 400 sprites ordinarios generados por el modelo base sin el trigger. También se activó el espejado horizontal con intercambio de izquierda y derecha en la descripción.

## Capacidades

- Generación de sprites pixel art de 32×32 del personaje Winnie the Pooh con proporciones y estilo de E. H. Shepard (1926).
- Activación mediante el trigger "winnie the pooh"; los prompts sin el trigger se dejan prácticamente intactos, permitiendo mantener el LoRA cargado para otros sprites.
- Vistas soportadas: frontal, lateral (izquierda y derecha), tres cuartos y trasera (el conjunto de entrenamiento incluye cinco vistas traseras).
- Poses vistas: de pie, caminando, sentado, inclinado, a cuatro patas, estirándose, abrazando o comiendo de una olla de miel.
- Ropa: por defecto sin ropa (como en los dibujos de Shepard); la ropa solicitada se añade (sombrero, bufanda) y la camiseta roja debe pedirse explícitamente.
- Retratos: "head and shoulders portrait" produce una cara grande con la expresión solicitada.
- Props: las ollas de miel funcionan bien; un globo se representa como una bola roja cerca de la cabeza, no como globo con cuerda.
- Compatible con modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser más fuerte; reducir la fuerza si se excede).
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, agentes, visión ni capacidades multilingües (es un adaptador de texto a imagen).

## Casos de uso

- Generación de sprites de personaje para videojuegos: el LoRA produce sprites consistentes de Pooh en 32×32 con vistas frontal, lateral, tres cuartos y trasera, adecuados para hojas de sprites de un juego 2D con estilo retro.
- Creación de assets para prototipos rápidos: con 2,5 millones de parámetros y ejecución en 1,0 a 1,4 GB de VRAM usando el codificador de texto Prism 60M, se pueden generar variantes de pose y orientación en segundos para iterar sobre el diseño.
- Ilustración editorial o fan art de dominio público: al basarse en las ilustraciones de 1926 de E. H. Shepard (dominio público), el LoRA permite generar escenas con el personaje en poses concretas (sentado, caminando, con olla de miel) para proyectos editoriales o educativos.
- Integración en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se puede encadenar con otros nodos de postprocesado o generación por lotes para producir conjuntos de sprites de forma automatizada.
- Generación de retratos de personaje: la capacidad de "head and shoulders portrait" permite crear avatares o iconos de cara grande con expresión controlada, útiles para interfaces o material promocional.
- Experimentación con personalización de modelos pequeños: el LoRA sirve como caso de estudio reproducible de entrenamiento LoRA con preservación de conocimiento previo sobre un modelo de difusión de 62M, útil para investigadores que quieran replicar la receta en otros personajes.
- Generación mixta manteniendo el LoRA cargado: como los prompts sin el trigger apenas se alteran (2,2% de aumento de pérdida en sprites ordinarios), se puede usar el mismo pipeline para generar otros sprites pixel art y, cuando se necesite, activar a Pooh con la frase trigger.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos proporcionados son: en 256 sprites ordinarios retenidos, el LoRA incrementa la pérdida del modelo base un 2,2% sin el trigger; y el adaptador tiene 2,5 millones de parámetros (rank 16, fp32) con un tamaño de repo de 0,0 GB (probablemente redondeado).

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el codificador de texto Prism 60M (`--text-encoder prism-60m`); el codificador de texto por defecto está restringido (gated) y no se especifica su requisito de memoria.
- GPU recomendadas: no disponible; el rango de 1,0 a 1,4 GB permite ejecución en GPUs de consumo con al menos 2 GB de VRAM.
- Cabe en GPU de consumo: sí, con el codificador Prism 60M; no se detallan modelos concretos.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRA o modelos comparables de pixel art con los que contrastar parámetros, contexto, rendimiento o licencia. El propio autor enlaza otros LoRA para Solstice 62M (listado en Hugging Face con el filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art`), pero no se incluyen sus especificaciones en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento se limita a 19 sprites de un único personaje y estilo (Shepard, 1926), por lo que la generalización a otras poses o expresiones fuera de las vistas puede ser limitada.
- Riesgo de alucinación: el modelo base puede generar criaturas inconsistentes sin el trigger; con el LoRA, los prompts sin trigger muestran una deriva pequeña (2,2% de aumento de pérdida), que en la práctica se manifiesta como destellos o artefactos ocasionales (por ejemplo, una manzana que gana cuatro destellos).
- Limitaciones de contexto o idioma: no disponible; el modelo es texto a imagen y no se especifican idiomas soportados. Los prompts de entrenamiento están en inglés.
- Restricciones de licencia: los pesos se distribuyen bajo Apache 2.0, pero la model card remite a la sección "Sources and rights" para los derechos del personaje; el uso comercial de la imagen de Winnie the Pooh puede estar sujeto a derechos de marca o personaje según jurisdicción, aunque las ilustraciones originales de 1926 son de dominio público.
- Caveats para producción: el LoRA solo es compatible con los pesos d62-1211 del modelo base; en los modelos Turbo el efecto puede ser más fuerte y requiere reducir la fuerza. El codificador de texto por defecto está restringido (gated), lo que puede complicar despliegues automatizados; se recomienda usar Prism 60M para evitar la descarga restringida. El globo no se genera correctamente (sale como bola roja). La camiseta roja debe solicitarse explícitamente. La fuerza recomendada es 1,0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-pooh-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=pooh
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio GitHub del autor: https://github.com/thalismind
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
