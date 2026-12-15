# ThalisAI/solstice-pokemon-lora

## Resumen

Solstice Pokémon LoRA es un adaptador LoRA de bajo rango para el modelo de generación de imágenes Solstice 62M (variante pixel-art), desarrollado por ThalisAI. Su función es enseñar al modelo base a dibujar sprites de 32×32 píxeles de doce criaturas concretas (Pikachu, Bulbasaur, Charmander, Squirtle, Eevee, Gengar, Snorlax, Jigglypuff, Mewtwo, Charizard, Psyduck y Magikarp) a partir de su nombre como disparador textual.

El adaptador tiene rango 16 y 2,41 millones de parámetros en fp32, y se distribuye en un único archivo `pokemon.safetensors` compatible con el formato de los LoRA propios del modelo base. Se entrenó sobre 348 sprites sintéticos de 32×32 RGBA generados con Krea 2 Turbo y un LoRA de pixel-art del mismo autor, sin usar sprites de videojuegos ni material de terceros.

Es relevante como ejemplo de adaptación paramétricamente eficiente sobre modelos de difusión pequeños (62M de parámetros), donde un adaptador de 2,41M parámetros permite especializar el modelo en identidades concretas manteniendo el resto de capacidades, con un impacto medible en la pérdida del modelo base cuando no se usan los disparadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image Solstice 62M |
| Parámetros totales | 2,41M (adaptador LoRA); modelo base: 62M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | fp32 en el adaptador; el modelo base admite ejecución en 1,0–1,4 GB de VRAM con `--text-encoder prism-60m` |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; los personajes tienen derechos de terceros (ver sección de limitaciones) |
| Formato de pesos | safetensors (`pokemon.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre todas las capas lineales de atención y MLP (`all`) del modelo base Solstice 62M, release d62-1211. El entrenamiento usó AdamW con tasa de aprendizaje 2e-4, 100 pasos de warmup y batch de 16, durante 5.000 pasos (una ejecución de 2.000 pasos continuada desde su último guardado hasta 5.000). La pérdida de validación sobre el conjunto de holdout de 24 sprites fue 0,1172 frente a 0,1984 del modelo base.

Los datos de entrenamiento consisten en 372 sprites RGBA de 32×32 generados localmente con Krea 2 Turbo y el LoRA de pixel-art del autor, a partir solo de prompts de texto: 32 sprites por nombre (cuatro grupos de pose en ocho direcciones) y 20 para Magikarp, con 24 sprites reservados para validación, lo que deja 348 sprites de entrenamiento. Cada caption empieza por el nombre y describe pose, encuadre y dirección visibles; no hay disparador global. Se aplicó preservación de conocimiento previo (prior preservation) en la mitad de cada batch con 400 sprites ordinarios sin nombres de personaje, y se activó el espejado (mirroring) durante el entrenamiento.

## Capacidades

- Generación de sprites pixel-art de 32×32 píxeles de doce criaturas concretas mediante su nombre como disparador.
- Control de pose, encuadre y dirección mediante el prompt (vistas frontal, tres cuartos, lateral y trasera).
- Poses entrenadas específicas por criatura: de pie, primer plano de cabeza y dos poses adicionales adecuadas a cada una (Charizard volando y rugiendo, Snorlax dormido y sentado, Jigglypuff cantando y saltando).
- Añadidos pequeños no vistos en entrenamiento (por ejemplo, una bufanda roja en Eevee o un paraguas azul en Squirtle) que se dibujan sobre la criatura correcta.
- Compatibilidad con el nodo LoRA de ComfyUI mediante Pixel Art Nodes.
- Funciona también sobre las variantes Turbo del modelo base, con efecto potencialmente más fuerte (se recomienda bajar la fuerza si se sobrepasa).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de generación de imagen.

## Casos de uso

- Generación de sprites para prototipos de videojuegos: el adaptador produce sprites de 32×32 de las doce criaturas en distintas vistas y poses, útil para maquetas y pruebas de concepto antes de encargar arte final.
- Creación de hojas de personaje (character sheets): combinando prompts con vistas frontal, tres cuartos, lateral y trasera se obtienen conjuntos coherentes de un mismo personaje para animación o documentación de diseño.
- Pruebas de estilo pixel-art en pipelines de generación: el LoRA sirve para evaluar cómo responde el modelo base Solstice 62M a identidades concretas y comparar con la salida sin adaptador en las mismas semillas.
- Integración en ComfyUI: mediante Pixel Art Nodes se puede encadenar el LoRA en flujos de trabajo de generación por lotes con seeds fijas para reproducir resultados.
- Experimentación académica con LoRA de bajo rango: el adaptador es un caso reproducible (rank 16, 2,41M parámetros, receta documentada) para estudiar especialización de modelos de difusión pequeños y el coste de la preservación de conocimiento previo.
- Generación de variaciones con atributos añadidos: prompts como "Eevee, wearing a red scarf" muestran que el adaptador generaliza a elementos no presentes en el entrenamiento sin perder la identidad de la criatura.
- Evaluación de deriva (drift) en prompts no disparados: el autor documenta un aumento del 7,5% en la pérdida sobre 256 sprites ordinarios de holdout, lo que permite medir el impacto del adaptador cuando no se usan los nombres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible. Los únicos datos cuantitativos proporcionados por el autor son:

| Métrica | Valor |
|---|---|
| Pérdida de validación (24 sprites holdout) | 0,1172 (modelo base: 0,1984) |
| Aumento de pérdida en 256 sprites ordinarios sin disparador | +7,5% (LoRA de personaje más pequeño del autor: ~4,5%–5%) |
| Sprites de entrenamiento | 348 (de 372 generados) |
| Parámetros del adaptador | 2,41M (rank 16, alpha 16) |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0–1,4 GB de GPU con `--text-encoder prism-60m` (Solstice Prism 60M); el codificador de texto por defecto es gated y no se especifica su requisito de memoria.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño (62M de parámetros base más 2,41M de adaptador) cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, con el codificador de texto Prism 60M.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M; nodo LoRA de ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros LoRA de personajes ni con modelos de generación de pixel-art de terceros. El único punto de comparación interno es el propio modelo base Solstice 62M sin adaptador, y los LoRA de personaje más pequeños del mismo autor (con un aumento de pérdida de ~4,5%–5% frente al 7,5% de este adaptador).

## Limitaciones y advertencias

- Solo reconoce las doce criaturas entrenadas; otros nombres de Pokémon no están en el LoRA y producen lo que el modelo base interprete de la palabra.
- Deriva en prompts no disparados: sobre 256 sprites ordinarios de holdout, el LoRA aumenta la pérdida del modelo base un 7,5%. Conviene descargar el LoRA cuando se quiera la salida exacta del modelo base.
- Magikarp es la criatura más limitada: se entrenó solo con vistas frontal y lateral y con menos sprites que las demás.
- A fuerza 0,5 varias criaturas salen a medio formar (Snorlax oscuro, Mewtwo gris); el autor recomienda fuerza 1,0.
- Los resultados varían según la semilla: dirección y pose se siguen la mayoría de las veces, no siempre.
- El LoRA solo encaja con los pesos d62-1211 del modelo base.
- Restricciones de licencia: los pesos del adaptador son Apache 2.0, pero los personajes (Pokémon) son propiedad de terceros; la model card remite a la sección "Sources and rights" para los derechos sobre los personajes, no incluida en la información disponible.
- Los datos de entrenamiento son 100% sintéticos (generados con Krea 2 Turbo), sin sprites de juego ni imágenes de terceros, lo que reduce pero no elimina el riesgo de similitud con diseños protegidos.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera de los prompts en inglés documentados.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-pokemon-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel-art para Krea 2 Turbo: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI para pixel-art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
