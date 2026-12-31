# ThalisAI/solstice-elizabeth-lora

## Resumen
Elizabeth es una LoRA de pixel art para el modelo base Solstice 62M, publicada por ThalisAI. Añade un personaje concreto, Elizabeth, al generador de sprites 32×32, de modo que el modelo base pueda dibujar una misma figura de forma consistente en distintas vistas, proporciones y atuendos. La relevancia práctica está en que resuelve uno de los problemas habituales de los modelos de imagen pequeños: la falta de identidad coherente entre generaciones. El pipeline declarado es text-to-image y la licencia es Apache 2.0.

La LoRA funciona tanto con el modelo Regular como con el Turbo de Solstice y es compatible con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B. El repositorio pesa 0,1 GB e incluye variantes en fp32 y bf16. La model card indica que la fuerza recomendada es 1.0 y que la palabra «Elizabeth» debe ir al principio del prompt.

El modelo se orienta a prototipado de videojuegos, generación de retratos y sprites y experimentación con adaptadores sobre un modelo de 62M de parámetros, no a generación fotorrealista. Los datos de idioma no están disponibles y el modelo base no documenta benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de rango bajo) sobre el difusor pixel-art Solstice 62M; rango y alpha 16 en capas de atención y MLP, incluidas dos bloques de píxel 32×32 |
| Parametros totales | 62M en el modelo base; adaptador de tamaño no disponible (el peso fp32 ocupa parte de un repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repo ofrece fp32 (`elizabeth.safetensors`) y bf16 (`elizabeth.bf16.safetensors`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento
La LoRA se aplica sobre el difusor Solstice 62M, un pipeline text-to-image de pixel art que genera sprites y retratos a 32×32. El adaptador se entrenó con rango 16 y alpha 16 en las capas de atención y MLP, incluyendo los dos bloques de píxel de 32×32, por lo que afecta tanto a la composición global como al detalle del sprite.

La versión 1.0 (identificador interno d62-1224) se entrenó con sprites sintéticos generados con Krea 2, con cuerpo completo y retratos, dejando aproximadamente un 10 % apartado para validación. El entrenamiento usa un 50 % de preservación de prior (sprites ordinarios generados por el modelo base), AdamW con learning rate 2e-4 (100 pasos de warmup y después constante), batch 16 y mirroring activado. Cada caption de entrenamiento se codificó con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B en la mitad de las filas y Prism 60M y Prism 140M al 25 % cada uno. La pérdida de validación pasó de 0,1326 a 0,0716, mínima alcanzada en el paso 5.000 de 5.000, y el adaptador se publicó con su rango completo de entrenamiento.

## Capacidades
- Generación text-to-image de sprites y retratos pixel art a 32×32 con el personaje Elizabeth.
- Consistencia de personaje entre vistas: cuerpo completo y retrato, vista frontal, trasera y lateral, en proporciones de juego o de cine.
- Control de atuendo mediante prompts: la model card documenta siete conjuntos, como «white blouse and black pencil skirt», «blue bolero and white dress», «brown trench coat», «red gown», «cream blouse and blue skirt», «red winter coat» y «yellow raincoat».
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M y con los codificadores Prism 60M, Prism 140M y T5Gemma 2B.
- Transferencia parcial a prompts no relacionados: según la model card, sin la palabra «Elizabeth» una mujer con blusa blanca y falda negra tiende a convertirse en Elizabeth, mientras que una manzana solo añade destellos verdes.
- Integración con ComfyUI mediante Pixel Art Nodes y con el script `generate.py` del modelo base.
- No dispone de tool calling, modo thinking, visión, audio ni capacidades de agente.

## Casos de uso
- Generación de hojas de sprites para videojuegos 2D: un desarrollador puede pedir el personaje en vistas frontal, trasera y lateral con un formato uniforme de 32×32, algo útil para prototipos de RPG o aventuras.
- Variantes de atuendo para narrativa: generar el mismo personaje con ropa de lluvia, de invierno o de gala permite ilustrar distintas escenas de una historia sin perder la identidad visual.
- Retratos de interfaz de diálogo: los prompts de retrato con expresiones como «smiling» producen retratos cuadrados para cajas de diálogo, siempre a 32×32.
- Prototipado de dirección de arte: comparar proporciones de juego (cabeza más grande y cuerpo más corto) y de cine (figura más alta) con la misma semilla ayuda a decidir el estilo del proyecto.
- Experimentación con LoRA en un modelo pequeño: los 62M del base hacen viable entrenar y probar adaptadores de personaje en hardware modesto, y la LoRA sirve como ejemplo reproducible con configuración de entrenamiento publicada.
- Integración en ComfyUI: los flujos con Pixel Art Nodes permiten insertar la LoRA en un pipeline de generación por lotes para producir variantes de semillas y prompts sin escribir código.
- Investigación sobre sesgo de adaptadores: la documentación compara el modelo base con la LoRA en prompts no relacionados, lo que sirve para estudiar cómo un adaptador de personaje contamina la generación fuera de su dominio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica objetiva documentada es la pérdida de validación del entrenamiento: 0,1326 inicial frente a 0,0716 en el paso 5.000.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Con un modelo base de 62M y un adaptador safetensors que ocupa parte de 0,1 GB, el conjunto completo debería caber en cualquier GPU de consumo; la variante fp32 ocupa el doble que la bf16.
- GPU recomendadas: no se indica una GPU concreta en la información. Por tamaño del modelo, cualquier GPU de consumo reciente (por ejemplo, series RTX) debería ser suficiente, pero es una estimación basada en el tamaño y no un dato publicado.
- Despliegue: ComfyUI con Pixel Art Nodes, o el script `generate.py` del repositorio del modelo base Solstice 62M.
- Opciones alternativas como vLLM, llama.cpp, Ollama o TGI: no aplican a un difusor de imagen y no están documentadas.
- Latencia y throughput: no disponibles. La model card indica que el modo Regular con T5Gemma 2B es más lento, y que el codificador T5Gemma 2B es una descarga con acceso restringido (gated).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Elizabeth LoRA (este) | LoRA de personaje sobre difusor 62M | Base 62M; adaptador no disponible | no disponible | Apache 2.0 | Hugging Face |
| Solstice 62M pixel art | Difusor text-to-image pixel art | 62M | no disponible | no disponible en la información | Hugging Face: ThalisAI/solstice-62m-pixel-art |
| Solstice Prism 60M | Codificador de texto para Solstice | 60M | no disponible | no disponible en la información | Hugging Face: ThalisAI/solstice-prism-60m-t5gemma2b |
| Solstice Prism 140M | Codificador de texto para Solstice | 140M | no disponible | no disponible en la información | no disponible (citado en la model card) |
| T5Gemma 2B | Codificador de texto alternativo | 2B | no disponible | no disponible en la información | Descarga con acceso restringido |

No se dispone de comparación con LoRA de personajes de otros difusores de pixel art en la información proporcionada.

## Limitaciones y advertencias
- Al ser una LoRA de un personaje, contamina prompts no relacionados: la model card reconoce que sin el nombre una mujer con blusa blanca y falda negra tiende a convertirse en Elizabeth.
- La palabra de activación «Elizabeth» debe colocarse primero en el prompt para el comportamiento documentado; no se documenta qué ocurre si se omite o se coloca en otra posición.
- Las vistas de espalda en tres cuartos salen más cercanas a una vista lateral, según la model card.
- El retrato sonriente es un primer plano cerrado y puede perder detalle de la forma de la onda del pelo.
- Los sprites están limitados a 32×32 píxeles, lo que descarta uso fotorrealista o detalles finos.
- Los datos de entrenamiento son sintéticos (Krea 2) y el conjunto no se publica; no se documentan sesgos específicos.
- El entrenamiento combinó tres codificadores de texto, de modo que el comportamiento puede variar según el codificador y el modo (Regular o Turbo) elegidos.
- No se documentan idiomas soportados, benchmarks ni requisitos de hardware; cualquier uso en producción debería validarse empíricamente.
- La licencia Apache 2.0 permite uso comercial, pero debe atenderse a la licencia del modelo base Solstice 62M y del codificador T5Gemma 2B, cuyo acceso está restringido.

## Enlaces
- [LoRA en Hugging Face](https://huggingface.co/ThalisAI/solstice-elizabeth-lora)
- [Modelo base Solstice 62M](https://huggingface.co/ThalisAI/solstice-62m-pixel-art)
- [Codificador Solstice Prism 60M](https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b)
- [Solstice LoRA Atlas](https://thalismind.github.io/solstice-lora-atlas/#lora=elizabeth)
- [Solstice Embedding Atlas](https://thalismind.github.io/solstice-embedding-atlas/)
- [ComfyUI Pixel Art Nodes](https://github.com/thalismind/comfyui-pixel-art-nodes)
- Configuración de entrenamiento: `train-config.json` (en el repositorio)
- Prompts exactos de las muestras: `prompts.txt` (en el repositorio)
