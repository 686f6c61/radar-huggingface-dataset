# ThalisAI/solstice-summer-beach-lora

## Resumen

Solstice Summer Beach LoRA es un adaptador de estilo (LoRA) para el modelo de generación de imágenes Solstice 62M, desarrollado por ThalisAI (también conocido como thalismind). Su función es concreta: anteponer el disparador `summer beach` a cualquier caption hace que el sujeto representado aparezca con gafas de sol oscuras y una corona de flores hawaiana de tonos rosa, amarillo y rojo, manteniendo la forma y los colores originales del sprite en estilo pixel art.

El adaptador se distribuye en formato safetensors con rango 16 y 2,5 millones de parámetros, en precisión fp32 (con una variante bf16 de la mitad de tamaño). Está entrenado específicamente sobre los pesos de la release d62-1211 del modelo base Solstice 62M (un modelo de 62 millones de parámetros para pixel art a 32×32 píxeles) y no es compatible con otras versiones de dicho modelo.

Es relevante porque ilustra un caso de personalización ligera y reproducible: un LoRA de estilo de bajo coste (2,5 M de parámetros sobre un modelo de 62 M) que añade un motivo visual estacional concreto sin degradar apreciablemente el comportamiento del modelo base en prompts sin disparador. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de generación de sprites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusion Solstice 62M |
| Parametros totales | 2,5 M (adaptador LoRA, rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 y bf16) |
| Idiomas soportados | no disponible (el prompt es texto en ingles segun los ejemplos de la model card; el modelo es text-to-image) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`summer-beach.safetensors` en fp32; `summer-beach.bf16.safetensors` en bf16) |

Datos adicionales del adaptador: rango 16 aplicado a todas las capas lineales de atención y MLP, además de las capas de píxel; versión d62-1211 (2026-12-16); repo de 0,0 GB; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 insertado en todas las capas lineales de atención y MLP del modelo base, más en las capas de píxel. Se entrenó solo sobre los pesos de la release d62-1211 (modelo Regular) de Solstice 62M, por lo que no es compatible con otras versiones. Según la model card, también funciona sobre las variantes Turbo, donde el efecto puede ser más intenso y conviene reducir la intensidad.

El conjunto de datos se construyó a partir de sprites del propio modelo base, redibujados con un modelo de imagen (Krea 2) usando un LoRA de pixel art del mismo autor: cada sprite simple, generado a partir de un caption plano, se ampliaba y redibujaba con image-to-image a fuerza 0,9 con el prompt "caption + gafas de sol oscuras + corona hawaiana de flores", y se volvía a leer a 32×32 píxeles. Los pares con sujeto perdido bajo los accesorios se descartaron. La receta: AdamW con learning rate 2e-4, batch 16, 1.500 pasos, mirroring activado, con la mitad de cada batch formada por el conjunto previo (sprites simples sin disparador) para preservar el comportamiento base. Un 10 % de los pares se reservó para validación. Los checkpoints se guardaron cada 250 pasos; la pérdida de validación bajó de 0,2172 (modelo base) a 0,1737 en 750 pasos y 0,1727 en 1.500. Se eligió el checkpoint de 1.500 pasos por inspección visual (añade gafas a sujetos delgados como la espada o la bota). En sprites corrientes con el conjunto de retención sin disparador, la pérdida queda un 3,8 % por encima de la del modelo base. El muestreo de las imágenes de muestra usó 30 pasos Heun y guidance 4,0.

## Capacidades

- Generación text-to-image de sprites en pixel art 32×32 con el modelo base Solstice 62M.
- Aplicación de un estilo estacional mediante el disparador `summer beach` antepuesto al caption.
- Añade gafas de sol oscuras a sujetos con cara (animales, calaveras, personas) y al frontal de la mayoría de objetos.
- Añade una corona de flores hawaiana (rosa, amarillo y rojo) alrededor del cuello o de la base de cualquier sujeto, incluidos objetos.
- Control de intensidad (strength): 0,5 produce pocas flores en la base; 0,75 coloca la corona y gafas a la mayoría de caras; 1,0 las añade a casi todo; a 1,25 la corona crece y cubre la mitad inferior de sujetos pequeños.
- Preserva forma y colores del sujeto al aplicar el estilo.
- Los prompts sin disparador permanecen cerca del modelo base.
- Funciona sobre las variantes Turbo del modelo base (con efecto potencialmente más fuerte).
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Ejecución con el encoder de texto gated por defecto o con Solstice Prism 60M entre 1,0 y 1,4 GB de VRAM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Generación de sprites temáticos de verano para videojuegos: aplicar `summer beach,` al caption de cada personaje u objeto y obtener variantes estacionales (animales, calaveras, objetos) con gafas y corona de flores en 32×32, listas para el atlas de sprites.
- Eventos y campañas estacionales: producir de forma masiva sets de sprites playeros para un evento de verano en un juego 2D sin reentrenar el modelo base.
- Ajuste de estilo por facciones o escenarios: combinar el LoRA con captions que reprueben sujetos concretos (gato naranja, rana verde, calavera blanca) para mantener coherencia visual en packs completos.
- Diseño de merchandising y web: crear ilustraciones pixel art con temática playera para banners, descuentos o landing pages de verano usando el mismo pipeline de generación local.
- Dataset sintético para entrenamiento de clasificadores o detectores: generar pares con y sin accesorios controlando el disparador y la intensidad, útil para data augmentation etiquetada automáticamente.
- Prototipado rápido en ComfyUI: probar la intensidad del estilo en un flujo visual con el nodo LoRA de Pixel Art Nodes antes de fijar parámetros para una producción por lotes.
- Evaluación de técnicas de adaptación low-rank: caso reproducible (rango 16, 2,5 M parámetros, 1.500 pasos) para estudiar cómo un LoRA pequeño sobre un modelo de 62 M modifica estilos sin degradar el comportamiento base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Pérdida de validación (modelo base) | 0,2172 |
| Pérdida de validación (checkpoint 750 pasos) | 0,1737 |
| Pérdida de validación (checkpoint 1.500 pasos) | 0,1727 |
| Incremento de pérdida en sprites sin disparador (checkpoint final vs. base) | 3,8 % |

## Requisitos de hardware

- VRAM estimada: entre 1,0 y 1,4 GB de GPU usando el encoder de texto alternativo Solstice Prism 60M (`--text-encoder prism-60m`), que evita la descarga del encoder gated por defecto.
- El encoder de texto por defecto es gated; su requisito de memoria no está detallado en la información disponible.
- Cabe en GPU de consumo: con 1,0–1,4 GB de VRAM, es apta para tarjetas de gama media y baja (el modelo base es de 62 M de parámetros; no se especifican modelos de GPU concretos).
- Opciones de despliegue: `generate.py` del repo Solstice 62M (con flags `--lora`, `--lora-strength`, `--seed`, `--output`); ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el LoRA pesa 2,5 M de parámetros; la versión bf16 ocupa la mitad que la fp32.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Summer Beach LoRA | LoRA de estilo sobre Solstice 62M | 2,5 M (rango 16) | no disponible | apache-2.0 | Hugging Face (ThalisAI/solstice-summer-beach-lora) |
| Solstice 62M Pixel Art (base) | Modelo text-to-image pixel art | 62 M | no disponible | no disponible en la información proporcionada | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Otros LoRA de Solstice 62M (p. ej. Krea-2 Pixel Art LoRAs) | LoRA de estilo | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparado con alternativas externas de la misma categoría (LoRA de estilo sobre modelos de generación de imágenes), por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Compatibilidad estricta: el LoRA solo encaja con los pesos del modelo base en su release d62-1211; no funciona con otras versiones de Solstice 62M.
- Sobre los modelos Turbo el efecto puede ser más fuerte y requiere bajar la intensidad.
- Las gafas de sol solo aparecen donde hay una cara o en el frontal de objetos; sujetos delgados como una espada o una silla a veces llevan solo flores.
- A intensidad 1,25 la corona crece y puede cubrir la mitad inferior de sujetos pequeños.
- La corona de flores es la parte más fiable del estilo; las gafas no se aplican de forma tan consistente.
- Entrenado con sprites redibujados por un modelo de imagen (Krea 2), por lo que el estilo puede heredar sesgos y artefactos de esa redibujado.
- Riesgo de alucinación visual: no aplica de forma directa (es text-to-image), pero puede alterar la forma del sujeto si el estilo tapa partes del mismo; la model card indica que se descartaron redibujados con sujeto perdido, lo que sugiere que ocurre.
- El encoder de texto por defecto está gated y requiere aceptar condiciones de acceso; la alternativa Prism 60M reduce el consumo de VRAM a 1,0–1,4 GB.
- Los prompts de ejemplo y la documentación están en inglés; no se documenta soporte multilingüe.
- Sin resultados de benchmarks ni medidas de latencia publicadas; el rendimiento real depende del modelo base y del hardware.
- Licencia Apache 2.0: uso comercial permitido; no se indican restricciones adicionales en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-summer-beach-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas (explorador de LoRA de Solstice): https://thalismind.github.io/solstice-lora-atlas/#lora=summer-beach
- Embedding Atlas (explorador de embeddings): https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea-2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Perfil del autor en GitHub: https://github.com/thalismind
- Lista de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
