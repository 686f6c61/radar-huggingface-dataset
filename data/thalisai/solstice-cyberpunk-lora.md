# ThalisAI/solstice-cyberpunk-lora

## Resumen

Solstice Cyberpunk LoRA es un adaptador de estilo (LoRA) para el modelo de generacion text-to-image Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar cualquier sprite pixel art generado por el modelo base a una estetica ciberpunk: cuerpos oscuros con tiras luminosas de neon en cian y rosa intenso a lo largo de los bordes.

El adaptador tiene rango 4 y apenas 0,63 millones de parametros, y se aplica anadiendo el prefijo "cyberpunk neon glow style" al prompt. La version publicada, d62-1224 (2026-12-28), es la sucesora del Cyberpunk LoRA de la release l62-1204 y se entrena especificamente sobre los pesos de Solstice 62M 1.0; existe una version beta en el subdirectorio `d62-1211/` para los modelos d62-1211.

Es relevante porque demuestra un flujo de trabajo de adaptacion de estilos muy economicos: el LoRA pesa una fraccion minima del modelo base y permite cambiar la estetica visual sin reentrenar el modelo completo, integrándose en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre el modelo base Solstice 62M (text-to-image) |
| Parametros totales | 0,63M (rango 4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 (archivo principal), bf16 (archivo `cyberpunk.bf16.safetensors`) |
| Idiomas soportados | No disponible (el modelo es text-to-image; los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | ThalisAI/solstice-62m-pixel-art |
| Pipeline | text-to-image |
| Version | d62-1224 (2026-12-28), compatible con Solstice 62M 1.0 (d62-1224) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 4 (0,63M de parametros) que se inyecta sobre los pesos del modelo base Solstice 62M, un modelo text-to-image de pixel art de 62 millones de parametros. El adaptador aplica una transformacion de estilo de forma aditiva sobre las capas del modelo base y no modifica la arquitectura del mismo. Funciona sobre los modelos Regular 1.0 y, segun la model card, tambien sobre las variantes Turbo, donde el efecto puede ser mas fuerte y conviene reducir la fuerza de aplicacion.

Los datos de entrenamiento son los sprites del propio modelo base, redibujados en el estilo ciberpunk por un modelo de imagenes. Para la version 1.0 se usaron todos los sprites del conjunto publico previo de Solstice 62M 1.0 (`ThalisAI/solstice-prior-d62-1224-dataset`, generados por d62-1224), descartando los redibujados que perdian o alteraban el sujeto original. La version beta se entreno con sprites simples generados por el modelo beta a partir de captions simples. No se indica en la informacion disponible el numero de pasos, el dataset de redibujado ni si se aplico RLHF o DPO (no aplica a un LoRA de difusion).

## Capacidades

- Aplicacion de estilo ciberpunk a sprites pixel art generados por Solstice 62M: cuerpos negros con lineas de neon cian y rosa.
- Uso mediante trigger textual: prefijar cualquier caption con "cyberpunk neon glow style".
- Control de intensidad del estilo: fuerza 0.5 aplica ya el aspecto en la mayoria de sujetos; 0.75 es casi completo; 1.0 produce en muchos sujetos dibujos de lineas de neon sobre cuerpo oscuro.
- Conserva la forma y silueta del modelo base para la misma semilla: poses, posturas y props se mantienen.
- Funciona en sujetos organicos (arboles, peces, ranas, setas) y en objetos (manzana, tetera, silla, espada, bota).
- Compatible con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Sin trigger, los sprites se mantienen cercanos al modelo base con pequenos cambios.

## Casos de uso

- Generacion de assets para videojuegos independientes con estetica ciberpunk: el LoRA permite crear sprites de objetos, personajes y props con un estilo coherente sin reentrenar el modelo base, manteniendo el control por semilla.
- Creacion de variantes de estilo a partir de un set de sprites existente: partiendo de los sprites del modelo base, aplicar el LoRA a distintas fuerzas (0.5/0.75/1.0) para obtener variantes de un mismo sujeto con distinto grado de efecto neon.
- Prototipado rapido de direccion de arte: probar la estetica ciberpunk sobre cientos de captions en una sola pasada de inferencia con un LoRA de 0,63M de parametros.
- Integracion en pipelines ComfyUI: el LoRA se carga con el nodo LoRA de Pixel Art Nodes dentro de flujos de generacion mas complejos (upscaling, recoloreado, composicion).
- Generacion de iconos y decorados ciberpunk a 32px: el modelo base anade el prefijo "pixel art, 32px," y el LoRA aplica el estilo, adecuado para menus, items y tiles de baja resolucion.
- Experimentacion de investigacion en adaptacion de estilos: caso de estudio de como un LoRA de rango 4 cambia la paleta y el tratamiento de bordes de un modelo de difusion muy pequeno.
- Demonstrasion y docencia: mostrar el efecto de la fuerza del LoRA (0.5, 0.75, 1.0) y su interaccion con el trigger en un modelo de 62M ejecutable en 1,0-1,4 GB de VRAM con el encoder alternativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta observaciones cualitativas: a fuerza 1.0 el sujeto pierde sus colores propios (manzana roja, tetera blanca, pato amarillo salen oscuros con trazos cian y rosa); a 0.5 se conserva parte del color original (la manzana sigue roja, el arbol conserva copa verde, la rana mantiene borde verde); a 0.75 se acerca al efecto completo; la bota mantiene el marron a todas las fuerzas.

## Requisitos de hardware

- VRAM estimada para el modelo base mas el LoRA: 1,0 a 1,4 GB de GPU usando el encoder alternativo `--text-encoder prism-60m` (Solstice Prism 60M); el encoder de texto por defecto esta restringido (gated) y requiere descarga autorizada.
- El LoRA en si ocupa muy poco: 0,63M de parametros en fp32, la mitad en la variante bf16.
- GPU recomendadas: al tratarse de un modelo de 62M con LoRA de 0,63M, es viable en GPUs de consumo, incluidas RTX 3060/4060/4090, y tambien en entornos con GPU integrada o incluso CPU si el modelo base lo permite (no disponible en la informacion).
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M con `--lora` y `--lora-strength`; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento. Como referencia dentro del mismo ecosistema, existe la version beta del propio LoRA en `d62-1211/` (para el modelo d62-1211) y el Cyberpunk LoRA de la release l62-1204, que comparte trigger.

## Limitaciones y advertencias

- A fuerza 1.0 los sujetos suelen convertirse en dibujos de lineas de neon sobre cuerpo oscuro (gato, cangrejo, rana, arquero, mago); los objetos como manzana, tetera, calavera y pez se quedan mas solidos con bordes neon. Para conservar color original hay que bajar la fuerza.
- Los colores propios del sujeto se pierden a fuerza alta: manzana roja, tetera blanca y pato amarillo salen oscuros.
- El detalle interior fino se simplifica a unas pocas tiras de luz.
- Aunque está auspiciado por el modelo base 1.0, en las variantes Turbo el efecto puede ser mas fuerte y puede sobregirar; conviene reducir la fuerza.
- El trigger "cyberpunk neon glow style" es el mismo que el del Cyberpunk LoRA de l62-1204, por lo que hay que vigilar posibles conflictos si se combina con otros LoRA del mismo ecosistema.
- Los archivos de `d62-1211/` solo encajan con los pesos beta; el LoRA principal solo funciona con los pesos d62-1224 (1.0).
- Sin trigger, los sprites se mantienen cerca del modelo base con pequenos cambios en el dibujo de algunos sujetos.
- Licencia Apache 2.0: permite uso comercial y modificaciones, con atribucion; no se indica ninguna restriccion adicional en la informacion disponible.
- No se especifican sesgos ni evaluacion cuantitativa; no hay datos sobre idiomas de prompt soportados.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-cyberpunk-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset de sprites previo: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- Encoder de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=cyberpunk
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Autores: https://github.com/thalismind
- Licencia: https://huggingface.co/ThalisAI/solstice-cyberpunk-lora/blob/main/LICENSE
