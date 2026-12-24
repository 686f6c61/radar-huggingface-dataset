# ThalisAI/solstice-art-nouveau-lora

## Resumen

Solstice Art Nouveau LoRA es un adaptador de bajo rango (LoRA) para el modelo de generación de imágenes Solstice 62M de ThalisAI, especializado en convertir sprites de pixel art en pequeñas láminas con estética Art Nouveau. El adaptador se activa anteponiendo la etiqueta `art nouveau` a cualquier caption y transforma el sujeto en una tarjeta cuadrada de fondo crema con marco ornamentado en tonos pastel y un halo o arco detrás de la figura. El modelo base es un text-to-image de 62 millones de parámetros orientado a sprites de 32 píxeles.

El LoRA tiene rango 16 y 2,5 millones de parámetros, se distribuye en safetensors (fp32 y bf16) y está publicado bajo licencia Apache 2.0. Su relevancia reside en que demuestra cómo un adaptador pequeño puede imponer un estilo visual coherente sobre un modelo generativo muy compacto, ejecutable en 1,0 a 1,4 GB de VRAM con el codificador de texto Prism 60M, lo que lo hace apto para entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre modelo de difusión text-to-image Solstice 62M |
| Parametros totales | 2,5 M (solo el adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atención y MLP del modelo base, además de las capas de píxel. El modelo base Solstice 62M es un generador text-to-image de 62 millones de parámetros cuyo muestreo recomendado emplea 30 pasos Heun con guidance 4,0. El LoRA se entrenó con AdamW a 2e-4, batch 16 y 1.500 pasos, con mirroring activado, y la mitad de cada batch se compuso de sprites "prior" del modelo base sin la etiqueta disparadora para preservar el comportamiento original cuando el LoRA no se activa.

El conjunto de entrenamiento consta de 249 sprites generados con Krea 2 y el LoRA de pixel art del propio autor a partir de los captions planos de 239 sujetos ordinarios y 28 figuras adultas vestidas, añadiendo términos de póster Art Nouveau al prompt de Krea. Se descartaron 18 sprites por rejilla de píxeles no limpia y se reservaron 25 para validación. La pérdida de validación bajó de 0,2920 en el modelo base a 0,1667 a los 750 pasos y 0,1602 a los 1.500; se eligió el checkpoint de 750 pasos porque altera menos el modelo base sin la etiqueta (2,4 % de aumento de pérdida frente al 3,5 % del de 1.500).

## Capacidades

- Generación de imágenes text-to-image con estilo Art Nouveau mediante la etiqueta `art nouveau` antepuesta al caption.
- Conversión de sprites de pixel art en tarjetas cuadradas opacas con marco ornamentado, borde pastel y halo o arco detrás del sujeto.
- Preservación de los colores y la forma del sujeto original dentro de la tarjeta.
- Control de intensidad del estilo mediante el parámetro de fuerza del LoRA (efecto completo a 1,0; transición parcial a 0,75; efecto casi nulo por debajo de 0,75).
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser más intenso y requiere reducir la fuerza).
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Generación de avatares y sprites estilizados: anteponiendo `art nouveau` a un caption de personaje se obtiene una tarjeta decorativa lista para usar como icono o retrato en juegos indie, con la ventaja de que el modelo cabe en 1,0 a 1,4 GB de VRAM.
- Creación de ilustraciones para tarjetas coleccionables o cartas de juego: el formato cuadrado opaco con marco y halo encaja directamente con el diseño de cartas, y el LoRA se aplica sobre el mismo pipeline de Solstice 62M con `--lora-strength 1.0`.
- Prototipado rápido de pósters temáticos: para un blog o una tienda, se pueden generar variantes de un mismo sujeto cambiando la semilla (por ejemplo, semillas 42 y 43) manteniendo el estilo Art Nouveau consistente.
- Pruebas de concepto en entornos con GPU consumer: al ejecutarse con el codificador de texto Prism 60M en 1,0 a 1,4 GB de VRAM, es viable en portátiles y GPUs de gama media para experimentación de estilos.
- Integración en flujos de ComfyUI: mediante Pixel Art Nodes se puede encadenar el LoRA con otros nodos de postprocesado para lotes de sprites con estética uniforme.
- Investigación sobre adaptadores de estilo de bajo rango: el repositorio incluye `train-config.json` y la receta completa, lo que permite reproducir el entrenamiento y estudiar el efecto de la fuerza del LoRA y del conjunto prior en la preservación del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de pérdida de validación durante el entrenamiento:

| Metrica | Modelo base | LoRA 750 pasos | LoRA 1.500 pasos |
|---|---|---|---|
| Pérdida de validación (sprites held-out) | 0,2920 | 0,1667 | 0,1602 |
| Aumento de pérdida sin trigger (256 sprites) | — | 2,4 % | 3,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU con el codificador de texto Prism 60M (`--text-encoder prism-60m`); con el codificador de texto por defecto (gated) el requisito es mayor pero no se especifica.
- GPU recomendadas: no se indica una GPU concreta; por el rango de VRAM, cabe en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: sí, según el rango de 1,0 a 1,4 GB indicado por el autor.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M, y ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles. El muestreo recomendado para las imágenes de ejemplo es de 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador está diseñado específicamente para los pesos d62-1211 de Solstice 62M y no es compatible con otros modelos base.

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos d62-1211 de Solstice 62M; no funciona con otras versiones del modelo base.
- La tarjeta generada es opaca: el sprite deja de estar recortado y ocupa todo el cuadrado con su marco.
- El sujeto se dibuja más pequeño para caber en el marco, por lo que se pierden detalles finos (por ejemplo, el escudo del caballero o el arco del arquero).
- Los sujetos largos y delgados (como una espada) se dibujan en diagonal sobre la ornamentación.
- No se genera texto en las tarjetas.
- En los modelos Turbo el efecto puede ser más intenso y overshootear; se recomienda reducir la fuerza del LoRA.
- Por debajo de 0,75 de fuerza casi no hay cambio; a 0,75 aproximadamente la mitad de los sujetos reciben la tarjeta.
- Riesgo de alucinación y sesgos: no se han documentado sesgos específicos, pero el conjunto de entrenamiento es reducido (249 sprites) y procede de un único generador (Krea 2), lo que puede limitar la diversidad de estilos y sujetos.
- La licencia Apache 2.0 permite uso comercial, pero el codificador de texto por defecto está gated y requiere aceptar sus condiciones; la alternativa Prism 60M evita esa descarga.
- No hay información sobre idiomas soportados; los ejemplos de prompt están en inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-art-nouveau-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=art-nouveau
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio GitHub del autor: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
