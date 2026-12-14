# ThalisAI/solstice-frozen-lora

## Resumen

Solstice Frozen LoRA es un adaptador LoRA de rango 16 (2,41 millones de parámetros en fp32) desarrollado por ThalisAI para el modelo de difusión Solstice 62M, especializado en generación de sprites pixel-art de 32×32. Su función concreta es introducir dos identidades de personaje —Elsa y Anna— mediante dos disparadores de nombre independientes en el prompt, permitiendo controlar vestuario, pose, encuadre y punto de vista sin que el adaptador imponga las vestimentas vistas en entrenamiento.

El adaptador se entrenó sobre 112 sprites sintéticos de 32×32 RGBA generados localmente con Krea 2 Turbo y el LoRA de pixel-art del mismo autor, con 64 sprites por personaje balanceados entre cuatro grupos de vestuario, ocho direcciones y dos encuadres (cuerpo completo y retrato de cabeza y hombros). La relevancia de este lanzamiento radica en que demuestra que un único adaptador de rango 16 puede retener dos identidades distintas con separación limpia, comparable a usar dos LoRAs de personaje separados, y que el control de vestuario novedoso (abrigo rojo de invierno para Elsa, impermeable amarillo para Anna) funciona sin que las vestimentas de entrenamiento reaparezcan.

El modelo base, Solstice 62M, es un modelo de difusión text-to-image de 62 millones de parámetros en su versión d62-1211. El adaptador está publicado bajo licencia Apache 2.0 para los pesos, aunque los personajes representados tienen derechos de terceros que el autor documenta aparte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image |
| Parámetros totales | 2,41 M (adaptador); 62 M (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | fp32 (formato de publicación); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); derechos de personajes documentados aparte |
| Formato de pesos | safetensors (`frozen.safetensors`) |
| Rango LoRA | 16, alpha 16, aplicado a todas las capas lineales de atención y MLP (`all`) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211, Regular model) |
| Pipeline | text-to-image |
| Resolución de salida | 32×32 sprites RGBA |
| Versión | d62-1211 (2026-12-14) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre todas las capas lineales de atención y MLP del modelo base Solstice 62M. El archivo `frozen.safetensors` contiene 2,41 millones de parámetros en fp32, el mismo formato que los LoRAs propios del release del modelo base. El adaptador solo es compatible con los pesos d62-1211.

El entrenamiento utilizó 112 sprites de 32×32 RGBA (de un total de 128, con 16 reservados para validación: ocho por personaje, cubriendo todas las direcciones, ambos encuadres y todos los vestuarios). Los datos se generaron localmente con Krea 2 Turbo text-to-image y el LoRA de pixel-art del autor, sin fotogramas de película, imágenes online, imágenes privadas ni LoRAs de personajes de terceros. Cada caption comienza con el nombre correcto del personaje y describe vestuario visible, encuadre y dirección; no se añadió un disparador global. Los captions se revisaron contra los píxeles renderizados.

La receta de entrenamiento emplea AdamW a 2e-4 con 100 pasos de warmup, batch 16, 2.000 pasos (el menor loss de validación de la ejecución, evaluado cada 250 pasos), con una pérdida de validación de 0,095364 sobre el holdout balanceado de 16 sprites. Se aplicó preservación de prior en la mitad de cada batch: 400 sprites ordinarios con sus propios captions y sin nombres de personaje. El espejado horizontal estaba activado, con intercambio izquierda/derecha en el caption. El entrenamiento se ejecutó en una NVIDIA RTX A6000 compartida. El autor señala que la ejecución seleccionada (2e-4) tenía mejor validación y una ligera ventaja visual frente a la ejecución emparejada a 1e-4, que derivó un 3,64 % (frente al 4,46 % de la seleccionada) en 256 sprites ordinarios held-out sin disparadores.

## Capacidades

- Generación de sprites pixel-art de 32×32 RGBA con dos identidades de personaje controladas por nombre (`Elsa` o `Anna`).
- Dos disparadores de nombre independientes en un único adaptador, con separación de identidad limpia y sin sustitución cruzada consistente en las pruebas controladas.
- Control de vestuario bajo demanda: el prompt define la ropa y el adaptador no reimpone los vestuarios de entrenamiento.
- Control de pose, acción, encuadre y dirección: cubre vistas frontal, tres cuartos, lateral y trasera, con sprites de cuerpo completo y retratos de cabeza y hombros.
- Fuerza de LoRA recomendada de 1,0 para la separación de identidad más limpia; a 0,5 algunos retratos de Elsa derivan hacia pelo castaño.
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de imagen, no de texto).

## Casos de uso

- Generación de sprites para videojuegos 2D: el adaptador produce sprites de 32×32 con identidad de personaje consistente y control de dirección y encuadre, adecuado para prototipado rápido de assets en un pipeline de desarrollo indie.
- Creación de hojas de personaje (character sheets): combinando prompts con vistas frontal, lateral, trasera y tres cuartos se obtienen conjuntos coherentes de un mismo personaje para animación o referencia de arte.
- Control de vestuario en producción: pedir explícitamente "red winter coat" o "yellow raincoat" permite generar variantes de vestuario sin reentrenar, útil para contenido estacional o DLC.
- Retratos para diálogos o UI: el encuadre de cabeza y hombros está representado en el entrenamiento, por lo que sirve para avatares y retratos de diálogo en juegos narrativos.
- Prototipado de conceptos con ComfyUI: el nodo LoRA de Pixel Art Nodes permite integrar el adaptador en flujos de trabajo visuales existentes para iterar prompts y semillas rápidamente.
- Generación de assets para merchandising o contenido fan: sprites de los personajes en poses y vestuarios personalizados, siempre que se respeten los derechos de los personajes (ver limitaciones).
- Evaluación de técnicas de LoRA multi-identidad: el adaptador sirve como caso de estudio reproducible de un LoRA compartido que retiene dos identidades frente a dos LoRAs separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible. El autor reporta métricas internas de entrenamiento y evaluación:

| Métrica | Valor |
|---|---|
| Pérdida de validación (holdout de 16 sprites) | 0,095364 |
| Deriva en 256 sprites ordinarios held-out sin disparadores (LoRA seleccionado) | +4,46 % de loss respecto al base |
| Deriva en la ejecución emparejada a 1e-4 | +3,64 % de loss respecto al base |
| Pasos de entrenamiento | 2.000 (evaluación cada 250) |
| Fuerza de LoRA recomendada | 1,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el adaptador pesa 2,41 M de parámetros en fp32 (unos 9,6 MB) y se suma al modelo base de 62 M de parámetros, por lo que el consumo total es muy reducido y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA RTX A6000 compartida. Para inferencia, cualquier GPU con suficiente VRAM para el modelo base de 62 M es adecuada.
- Cabe en GPU consumer: sí, dado el tamaño reducido del modelo base más el adaptador.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base; ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Frozen LoRA | LoRA sobre difusión 62M | 2,41 M (adaptador) | no aplica | Apache 2.0 (pesos) | Hugging Face |
| LoRAs de personaje separados de Solstice 62M | LoRA sobre difusión 62M | no disponible | no aplica | no disponible | repositorio del modelo base |
| Krea 2 Turbo + pixel-art LoRA | Modelo de difusión + LoRA | no disponible | no aplica | no disponible | Hugging Face (ThalisAI) |

El autor compara el adaptador con LoRAs de personaje separados y reporta que, en pruebas con semilla fija, el adaptador compartido de rango 16 retuvo ambas identidades y ambos controles de vestuario novedoso. No se dispone de comparativas con otros modelos de difusión de pixel-art en la información proporcionada.

## Limitaciones y advertencias

- Deriva en prompts sin disparador: en 256 sprites ordinarios held-out, el LoRA seleccionado eleva la loss del modelo base un 4,46 % sin ninguno de los dos nombres.
- Prompts de princesa sin disparador: los prompts de princesa rubia o pelirroja sin `Elsa` o `Anna` son vecinos cercanos a los personajes entrenados y pueden adquirir rasgos de los personajes; el autor advierte que no deben tratarse como controles libres de fuga.
- Adherencia variable a dirección y pose según la semilla.
- A fuerza 0,5 algunos retratos de Elsa derivan hacia pelo castaño; se recomienda 1,0.
- Compatibilidad restringida: el LoRA solo encaja con los pesos d62-1211 del modelo base.
- Derechos de personajes: la licencia Apache 2.0 cubre los pesos, pero Elsa y Anna son personajes con derechos de terceros; el uso comercial de las representaciones puede estar restringido y el autor remite a la sección "Sources and rights".
- Sin datos de benchmarks estándar ni de latencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamaño del repo reportado como 0.0 GB, lo que sugiere que los archivos pueden no estar disponibles o el repo está vacío.
- Idiomas no disponibles (no aplica a un modelo de imagen).

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-frozen-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRAs de pixel-art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
