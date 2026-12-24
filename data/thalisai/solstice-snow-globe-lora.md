# ThalisAI/solstice-snow-globe-lora

## Resumen

Solstice Snow Globe LoRA es un adaptador de bajo rango (LoRA) desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagenes Solstice 62M, especializado en pixel art. Su funcion es convertir cualquier capitulo de texto en una imagen de un globo de nieve: una cupula de cristal redonda con nieve cayendo sobre una base de madera torneada, con una version en miniatura del sujeto indicado en el interior. Actua como un interruptor estilistico: basta anteponer la expresion "snow globe" al prompt para activar el efecto.

El adaptador tiene rango 16 y 2,5 millones de parametros en fp32 (o la mitad en bf16), con licencia Apache 2.0. Se publico el 15 de diciembre de 2026 y esta orientado a la generacion de conjuntos coherentes de adornos navidenos en pixel art de 32x32 pixeles, con una cupula, nieve y base identicas entre imagenes para que distintos sujetos formen un conjunto visual homogeneo.

Su relevancia radica en que demuestra un flujo de entrenamiento de LoRA sobre un modelo de difusion pequeno (62M) utilizando datos sinteticos generados a partir de los propios sprites del modelo base, con un coste computacional muy reducido y un formato compatible con ComfyUI mediante nodos especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (rango 16 en capas de atencion, MLP y capas de pixeles) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (formatos publicados del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`snow-globe.safetensors`, `snow-globe.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP, asi como sobre las capas de pixeles del modelo base Solstice 62M (release d62-1211, variante Regular). Se entreno con AdamW a tasa 2e-4, tamano de lote 16, durante 1.500 pasos, con aumento por espejo activado. La mitad de cada lote consistia en el conjunto previo (prior set): 239 sprites planos del modelo base sin el disparador, para preservar el comportamiento original cuando no se usa la palabra clave.

Los datos de entrenamiento se generaron de forma sintetica: 239 sprites planos dibujados por el modelo base a partir de capitulos sin disparador fueron ampliados y redibujados por Krea 2 con un LoRA de pixel art propio, en modo imagen-a-imagen con fuerza 0,9, solicitando un globo de nieve con una version diminuta del sujeto, y releidos a 32x32. El LoRA se entreno sobre el sprite redibujado de cada par usando el capitulo plano (incluidas las palabras de color) con el disparador delante. Se reservaron 24 pares para validacion. La perdida de validacion paso de 0,1386 en el modelo base a 0,0880 a los 250 pasos, 0,0846 a los 750 y 0,0804 a los 1.500. Se publico el checkpoint de 750 pasos por mantener la nieve dentro del cristal a fuerzas altas. Sobre 256 sprites ordinarios reservados sin disparador, su perdida es un 2,0 % superior a la del modelo base.

## Capacidades

- Generacion de imagenes text-to-image en estilo pixel art de 32x32 pixeles.
- Transformacion estilistica: anteponer "snow globe" al capitulo encierra el sujeto en una cupula de cristal con nieve sobre base de madera.
- Control de intensidad: el efecto esta completo a fuerza 0,5 y se mantiene estable entre 0,5 y 1,0; por encima de 1,0 el cristal vira a lila y aparecen copos fuera de la cupula.
- Preservacion de colores del sujeto indicados en el capitulo (manzana roja, rana verde, pez azul), mientras la cupula es siempre de cristal azul palido y base marron.
- Consistencia de conjunto: cupula, nieve y base son identicos entre imagenes, lo que permite generar colecciones de adornos emparejados.
- Modo de compatibilidad: los capitulos sin el disparador se mantienen cercanos al modelo base.
- Soporte en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, vision ni audio (es un adaptador de generacion de imagenes).

## Casos de uso

- Generacion de colecciones de adornos navidenos: anteponer "snow globe" a una lista de capitulos (rana, mago, manzana) produce un conjunto homogeneo de globos con cupula y base identicas, adecuado para merchandising o assets de videojuego.
- Assets para juegos pixel art: sprites de 32x32 listos para incluir en juegos con tematica invernal, con un formato y estilo consistentes.
- Ilustracion de tarjetas y felicitaciones: generar imagenes de regalo personalizadas con un sujeto concreto (un animal, un objeto) dentro del globo para tarjetas digitales.
- Prototipado rapido de conceptos visuales: explorar variantes de un mismo sujeto dentro del globo cambiando solo el capitulo, utiles como referencia para ilustradores.
- Integracion en flujos de ComfyUI: uso del nodo LoRA dentro de pipelines de generacion por lotes para producir series tematicas automatizadas.
- Demostracion educativa de LoRA: ejemplo de bajo coste (2,5M parametros, 1.500 pasos) para ensenar entrenamiento de adaptadores y datos sinteticos en modelos de difusion pequenos.
- Pruebas de evaluacion de estilos: comparar el comportamiento del modelo base con y sin disparador para estudiar como un LoRA afecta a la fidelidad al prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de perdida de validacion durante el entrenamiento:

| Metrica | Modelo base | LoRA 250 pasos | LoRA 750 pasos | LoRA 1.500 pasos |
|---|---|---|---|---|
| Perdida de validacion (pares reservados) | 0,1386 | 0,0880 | 0,0846 | 0,0804 |
| Perdida en 256 sprites sin disparador | referencia | no disponible | +2,0 % | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU usando el codificador de texto no restringido Solstice Prism 60M (`--text-encoder prism-60m`); el codificador por defecto esta restringido por acceso.
- El adaptador en si ocupa muy poco (fp32 de 2,5M parametros; bf16 a la mitad), pero el modelo base Solstice 62M y el codificador de texto determinan el consumo.
- Cabe en GPUs consumer de gama media y baja con al menos 2 GB de VRAM libre; no se especifican modelos concretos de GPU recomendados.
- Opciones de despliegue: script `generate.py` del modelo base, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Parametros de muestreo recomendados: 30 pasos Heun, guidance 4,0, semillas 42 y 43.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Snow Globe LoRA | LoRA sobre difusion 62M | 2,5M (adaptador) | no disponible | Apache 2.0 | Hugging Face, ComfyUI via Pixel Art Nodes |
| Solstice 62M (base) | Difusion text-to-image | 62M | no disponible | no disponible en esta ficha | Hugging Face |
| Krea 2 + LoRA Pixel Art | Difusion text-to-image | no disponible | no disponible | no disponible | Hugging Face |
| Otros LoRA de Solstice 62M | Adaptadores LoRA | no disponible | no disponible | Apache 2.0 (segun el listado) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los sujetos pequenos pierden detalle: un escudo de caballero o un arco de arquero ocupan solo unos pocos pixeles dentro del cristal.
- El LoRA solo encaja con los pesos d62-1211 del modelo base; con las variantes Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza.
- Por encima de fuerza 1,0 el cristal vira a lila y aparecen copos de nieve fuera de la cupula, degradando el resultado.
- El modelo base ya dibuja un globo para algunos sujetos (bota, silla, pez, arbol) cuando se usa el disparador sin LoRA, por lo que el efecto no es completamente nuevo en esos casos.
- El codificador de texto por defecto es de acceso restringido; es necesario usar Solstice Prism 60M para evitar la descarga restringida.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion en la informacion disponible; al ser un modelo de imagenes, el riesgo principal es la fidelidad al prompt.
- El uso comercial esta permitido por la licencia Apache 2.0 del adaptador, aunque las condiciones del modelo base y del codificador de texto deben verificarse por separado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy reciente y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-snow-globe-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=snow-globe
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Configuracion de entrenamiento: `train-config.json` (en el repositorio)
