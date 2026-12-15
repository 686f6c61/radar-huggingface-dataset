# ThalisAI/solstice-square-frame-lora

## Resumen

Solstice Square Frame LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagenes pixel art Solstice 62M. Su funcion es convertir cualquier sprite generado en un icono de inventario: al anteponer la frase `square frame` al prompt, el sujeto se dibuja sobre una baldosa cuadrada oscura con un marco claro de dos pixeles, imitando una ranura de inventario. El adaptador pesa 2,5 millones de parametros en fp32 y se distribuye en un unico archivo `square-frame.safetensors`.

El LoRA funciona como un interruptor mas que como un regulador: la fuerza recomendada es 1.0, y por debajo de 0.5 el efecto es practicamente nulo. Los prompts sin la frase activadora apenas se ven alterados, lo que permite mantener el adaptador cargado mientras se generan otros sprites. Es relevante ahora porque demuestra un flujo de trabajo de ajuste fino muy ligero (95 pares de entrenamiento, 750 pasos) sobre un modelo base pequeno de 62M de parametros, ejecutable en GPU de consumo con menos de 1,5 GB de memoria si se usa el codificador de texto alternativo Solstice Prism 60M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image |
| Parametros totales | 2,5 millones (adaptador); el modelo base Solstice 62M tiene 62 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se publica en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`square-frame.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixeles. Se entreno con AdamW a una tasa de aprendizaje de 2e-4, tamano de lote 16 y 750 pasos (guardado de una ejecucion de 1.500 pasos), con espejado activado. La mitad de cada lote corresponde al conjunto previo (prior set): los 95 sprites sin marco, sin la frase activadora, para preservar el comportamiento del modelo base.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base: 253 sujetos dibujados con prompts planos, de los cuales 95 cabian en 26x26 pixeles y se copiaron sobre una baldosa oscura con marco mediante una edicion de imagen exacta. Cada par se entreno con el sprite enmarcado bajo el prompt plano con `square frame` antepuesto. Se reservaron 10 pares para validacion y ninguno de los 16 sujetos de las imagenes de muestra esta en el conjunto. La perdida de validacion bajo de 0,2020 en el modelo base a 0,0598 a 750 pasos y 0,0554 a 1.500 pasos; se publico el guardado de 750 pasos porque altera menos los prompts sin activador.

## Capacidades

- Generacion de imagenes pixel art mediante texto (pipeline text-to-image) heredada del modelo base Solstice 62M.
- Aplicacion de un estilo de marco cuadrado tipo ranura de inventario al anteponer `square frame` al prompt.
- Redimensionado automatico de sujetos grandes para encajar dentro de la baldosa, aunque el conjunto de entrenamiento solo contenia sprites pequenos.
- Preservacion del comportamiento base en prompts sin la frase activadora, lo que permite mantener el LoRA cargado.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas intenso y requiere reducir la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, modo de razonamiento, vision ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de iconos de inventario para videojuegos: anteponiendo `square frame` a cualquier prompt de objeto (botas, setas, sillas), el modelo produce un icono enmarcado listo para usar como ranura de inventario sin postprocesado.
- Creacion de conjuntos de sprites coherentes para RPG: al mantener el LoRA cargado y usar el activador solo en los objetos que se quieren enmarcar, se pueden generar en la misma sesion iconos enmarcados y sprites sueltos con fondo transparente.
- Prototipado rapido de interfaces de juego: con 30 pasos Heun y guidance 4.0 se obtienen iconos en segundos en una GPU de consumo, adecuado para iterar sobre el diseno de una UI antes de producir arte final.
- Generacion de assets para tiendas o menus dentro del juego: el marco de dos pixeles y la baldosa oscura dan un aspecto uniforme a objetos de distinta naturaleza sin necesidad de un artista para cada icono.
- Pruebas de concepto de ajuste fino ligero: el adaptador sirve como ejemplo reproducible de entrenamiento de un LoRA de estilo con 95 pares y 750 pasos sobre un modelo de 62M, util para investigadores que quieran replicar el flujo.
- Automatizacion de pipelines de arte en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar este adaptador con otros LoRA de Solstice 62M para aplicar varios estilos en un mismo grafo de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la informacion disponible. El unico dato cuantitativo de evaluacion es la perdida de validacion sobre 10 pares reservados:

| Metrica | Modelo base | LoRA 750 pasos | LoRA 1.500 pasos |
|---|---|---|---|
| Perdida de validacion | 0,2020 | 0,0598 | 0,0554 |
| Sujetos enmarcados (fuerza 1.0, seed 42) | 0 de 16 | 16 de 16 | 16 de 16 |
| Sujetos enmarcados (fuerza 0.75, seed 42) | 0 de 16 | 12 de 16 | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU si se usa el codificador de texto alternativo Solstice Prism 60M en lugar del codificador por defecto (que esta restringido por acceso).
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM es suficiente; no se requieren A100 ni H100.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M con los flags `--lora` y `--lora-strength`; en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput estimados: no disponibles. La generacion de las imagenes de muestra uso 30 pasos Heun con guidance 4.0.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros LoRA de estilo comparables para modelos text-to-image de 62M de parametros. Como referencia interna, el propio autor publica otros LoRA para Solstice 62M bajo la misma etiqueta `base_model:adapter:ThalisAI/solstice-62m-pixel-art`, pero no se detallan sus caracteristicas.

## Limitaciones y advertencias

- La baldosa es opaca: el sprite pierde el fondo transparente que genera el modelo base, lo que impide usar directamente el resultado como sprite con alfa.
- Solo existe un diseno de marco y un color de fondo; no hay variantes configurables.
- El LoRA esta ajustado exclusivamente a los pesos de la version d62-1211 del modelo base; no funciona con otras versiones.
- El efecto depende de la fuerza: a 0.5 no se activa, a 0.75 algunos sujetos quedan enmarcados y otros no, y a 1.0 se activa de forma consistente. En los modelos Turbo el efecto puede sobrepasarse y requiere bajar la fuerza.
- El conjunto de entrenamiento solo contenia sprites de hasta 26x26 pixeles; el comportamiento con sujetos grandes es una extrapolacion observada, no entrenada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el codificador de texto por defecto tienen sus propias condiciones; el codificador por defecto esta restringido por acceso.
- El repositorio del adaptador ocupa 0,0 GB segun la ficha de Hugging Face, lo que sugiere que el archivo de pesos podria no estar subido o ser de tamano minimo; conviene verificar antes de usarlo en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-square-frame-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
