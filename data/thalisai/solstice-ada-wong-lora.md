# ThalisAI/solstice-ada-wong-lora

## Resumen

Solstice Ada Wong LoRA es un adaptador LoRA de bajo rango (rank 16) desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagenes Solstice 62M, una red text-to-image especializada en sprites pixel art de 32x32 pixeles. El adaptador anade la capacidad de generar al personaje Ada Wong (de la saga Resident Evil) con su caracteristico corte bob negro y sus atuendos canonicos, manteniendo la estetica pixel art del modelo base.

El LoRA fue entrenado sobre 182 sprites sinteticos de 32x32 RGBA generados con Krea 2 Turbo y el LoRA de pixel art del mismo autor. Su interes practico radica en que permite controlar dos proporciones distintas (estilo videojuego clasico y estilo cinematografico) mediante palabras clave en el prompt, algo poco comun en adaptadores de este tamano. El adaptador ocupa un espacio minimo y esta pensado para ejecutarse en GPU de consumo.

La relevancia actual del modelo es limitada pero especifica: se trata de un adaptador de nicho para generacion de sprites de personajes concretos, con licencia Apache 2.0 en los pesos (aunque la propiedad intelectual del personaje pertenece a Capcom). Es util como ejemplo de LoRA de bajo coste sobre modelos pequenos de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre modelo base text-to-image Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA de rank 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a la titularidad de Capcom |
| Formato de pesos | safetensors (`ada-wong.safetensors` en fp32 y `ada-wong.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base Solstice 62M (release d62-1211, variante Regular). El modelo base es un text-to-image de 62 millones de parametros especializado en sprites pixel art de 32x32 pixeles. El LoRA se aplica unicamente a los pesos de la release d62-1211; segun la model card tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza.

El entrenamiento se realizo con 208 sprites 32x32 RGBA generados localmente con Krea 2 Turbo text-to-image y el LoRA de pixel art del propio autor, a partir de prompts que nombran al personaje. De ellos, 182 se usaron para entrenar el adaptador. Las captions de entrenamiento incluyen palabras clave de atuendo y de proporcion (`game proportions` y `film proportions`), lo que permite condicionar la silueta del sprite. No se dispone de informacion sobre el numero de pasos, learning rate, funcion de perdida ni si hubo etapas de RLHF o DPO (no aplica en un LoRA de difusion).

## Capacidades

- Generacion de sprites pixel art de 32x32 del personaje Ada Wong a partir de prompts en texto.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto, estilo sprite clasico) y `film proportions` (figura esbelta, cabeza pequena).
- Soporte de cuatro atuendos de entrenamiento: vestido rojo con abertura lateral, mono de cuero negro con bufanda roja, vestido de punto rojo con cuello alto y gabardina beige.
- Vistas frontales, tres cuartos, laterales y traseras, tanto en cuerpo completo como en retrato de cabeza y hombros.
- Funciona en combinacion con el modelo base Solstice 62M Regular y Turbo.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas (es un modelo de generacion de imagen, no de texto).

## Casos de uso

- Prototipado rapido de sprites para videojuegos indie: el LoRA permite generar variantes de un personaje concreto en segundos, con control de proporcion y atuendo, para iterar sobre disenos antes de pasar a pixel art manual.
- Creacion de assets para juegos de rol o aventuras conversacionales: se pueden generar retratos de cabeza y hombros del personaje con distintas expresiones o encuadres para dialogos.
- Generacion de hojas de personaje (character sheets) en multiples vistas: combinando vistas frontales, laterales y traseras con el mismo prompt se obtienen referencias coherentes para modelado o animacion.
- Pruebas de concepto de pipelines text-to-image sobre modelos pequenos: sirve como caso de estudio para evaluar LoRAs de bajo rango sobre modelos de 62M en entornos con recursos limitados.
- Educacion y demos de fine-tuning: el adaptador es un ejemplo compacto y reproducible de como entrenar un LoRA de personaje sobre un modelo de difusion pequeno con datos sinteticos.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes, para flujos de trabajo de generacion de sprites por lotes con control de semilla y fuerza del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta una metrica cualitativa: sobre 256 sprites ordinarios no vistos, el LoRA incrementa la perdida del modelo base en un 2,72 % cuando el prompt no nombra al personaje, lo que indica cierto grado de deriva (drift) sobre prompts no relacionados.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU si se usa el text encoder `prism-60m` (Solstice Prism 60M) en lugar del text encoder por defecto, que esta restringido (gated).
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM es suficiente; el modelo base de 62M y el LoRA de rank 16 son muy ligeros.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, incluso integradas con suficiente memoria).
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; nodo LoRA de Pixel Art Nodes para ComfyUI. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (LoRAs de personaje sobre modelos text-to-image de pixel art de ~62M). Como referencia interna, el propio autor publica otros LoRAs para Solstice 62M bajo la misma etiqueta `base_model:adapter:ThalisAI/solstice-62m-pixel-art`, pero no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con datos sinteticos de un unico personaje, el adaptador puede sesgar la generacion hacia rasgos de Ada Wong incluso en prompts no relacionados.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si en el de fidelidad visual; las vistas traseras pueden salir mirando al espectador y los detalles pequenos varian entre semillas.
- Deriva sobre prompts no relacionados: en 256 sprites no vistos sin el nombre del personaje, el LoRA aumenta la perdida del modelo base un 2,72 %.
- Limitaciones de contexto o idioma: los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, pero el personaje Ada Wong es propiedad intelectual de Capcom; el uso comercial de imagenes generadas con la identidad del personaje puede estar sujeto a restricciones ajenas a la licencia del modelo.
- Caveat para produccion: el LoRA solo encaja con los pesos de la release d62-1211 de Solstice 62M; en las variantes Turbo el efecto puede ser mas fuerte y requiere bajar la fuerza del adaptador. El text encoder por defecto esta restringido (gated), por lo que en entornos sin acceso hay que usar `prism-60m`.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-ada-wong-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio del autor: https://github.com/thalismind
- Listado de todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
