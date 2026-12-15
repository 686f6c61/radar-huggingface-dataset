# ThalisAI/solstice-light-slider

## Resumen

Solstice Light Slider es un adaptador LoRA de doble direccion para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es controlar la luminosidad de los sprites generados mediante un unico LoRA: las fuerzas negativas oscurecen la imagen y las positivas la aclaran, manteniendo la forma, el contorno y los colores del sujeto. No requiere palabra de activacion; la fuerza del adaptador es el unico control.

El adaptador tiene rango 16, 2,5 millones de parametros en fp32 y se distribuye en formato safetensors, con licencia Apache 2.0. Esta disenado especificamente para los pesos d62-1211 del modelo base Solstice 62M (version Regular/teacher), un modelo de difusion de 62 millones de parametros orientado a pixel art de 32 px. Es relevante porque ofrece un control fino y casi lineal de la iluminacion sin necesidad de reentrenar ni de cambiar el prompt, algo util para pipelines de generacion de assets consistentes.

El rango de fuerza recomendado va de -1,5 a +1,5, siendo 0 el modelo base sin modificacion. A ±1 el sujeto se mantiene fiel (misma pose, contorno y colores) y a ±1,5 se redibujan mas detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M |
| Parametros totales | 2,5 millones (adaptador); modelo base: 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Rango de fuerza | -1,5 a +1,5 (0 = modelo base) |
| Rango (ComfyUI) | -8 a 8 mediante Pixel Art Nodes |
| Modelo base | ThalisAI/solstice-62m-pixel-art (d62-1211, Regular/teacher) |
| Version | d62-1211 (2026-12-15) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP, ademas de las capas de pixeles del modelo base Solstice 62M. El modelo base es un modelo de difusion text-to-image de 62 millones de parametros especializado en pixel art de 32 px, con un codificador de texto por defecto gated y una alternativa abierta (Solstice Prism 60M).

El entrenamiento se realizo con datos sinteticos derivados del propio modelo base: 239 sujetos, cada uno editado dos veces mediante una transformacion exacta de color (una version mas oscura y otra mas clara, manteniendo el tono y fijando negro y blanco). Cada par conserva el pie de foto original. Se reservaron 24 sujetos para validacion. El adaptador se entreno en ambos extremos simultaneamente: los sprites claros con fuerza +1 y los oscuros con fuerza -1, mitad de cada lote, emparejados por sujeto con el mismo ruido. Se uso AdamW con tasa 2e-4, lote de 16 (8 claros + 8 oscuros), 750 pasos (guardado de una ejecucion de 1500), con mirroring activado y sin prior set, de modo que la fuerza 0 reproduce el modelo base por construccion. La perdida de validacion en los sprites claros a +1 bajo de 0,1234 (modelo base) a 0,1124, y en los oscuros a -1 de 0,1173 a 0,1056, estabilizandose tras 750 pasos.

## Capacidades

- Control de luminosidad de sprites pixel art mediante un unico LoRA de doble direccion: fuerzas negativas oscurecen, positivas aclaran.
- Mantenimiento de forma, contorno y colores del sujeto en el rango ±0,5 a ±1.
- Cambio casi lineal y equilibrado entre ambos lados del slider (verificado sobre 16 pies de foto de test en dos semillas).
- Funcionamiento sin palabra de activacion: cualquier fuerza distinta de cero modifica todos los prompts.
- Compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes (fuerzas de -8 a 8).
- Generacion text-to-image heredada del modelo base Solstice 62M (pixel art de 32 px).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de variantes dia/noche de assets: con la misma semilla y el mismo prompt, aplicar fuerza -1 y +1 produce dos versiones del mismo sprite (nocturna y soleada) que comparten pose y contorno, ideal para tilesets y personajes con ciclo de iluminacion.
- Consistencia de paleta en pipelines de videojuego: usar el slider para ajustar la luminosidad de sprites individuales sin alterar su dibujo, manteniendo coherencia visual entre assets de un mismo conjunto.
- Creacion de estados de animacion o efectos de transicion: interpolar fuerzas entre -1 y +1 sobre una misma semilla para generar fotogramas intermedios de un sprite que se ilumina o se oscurece.
- Produccion de assets para temas oscuros o claros de interfaz: generar sprites base y derivar versiones adaptadas a fondos oscuros (fuerza negativa) o claros (fuerza positiva) sin redibujar.
- Edicion rapida en flujos ComfyUI: integrar el nodo LoRA entre el cargador de modelo y el sampler para ajustar la iluminacion de forma interactiva durante la exploracion creativa.
- Generacion de conjuntos de datos aumentados: crear pares claro/oscuro del mismo sprite para entrenar otros modelos o para pruebas de robustez frente a cambios de iluminacion.
- Prototipado de sprites para juegos indie: obtener variantes de iluminacion de un mismo sujeto en segundos con una unica pasada de inferencia, reduciendo el trabajo manual de recoloreado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un adaptador de generacion de imagenes. Los unicos datos cuantitativos aportados son de validacion del entrenamiento:

| Metrica | Modelo base | Con LoRA |
|---|---|---|
| Perdida de validacion, sprites claros a +1 | 0,1234 | 0,1124 |
| Perdida de validacion, sprites oscuros a -1 | 0,1173 | 0,1056 |

El autor indica que el cambio de luminosidad es casi lineal y equilibrado entre ambos lados, medido sobre 16 pies de foto de test en dos semillas, y que el extremo oscuro usa menos colores distintos mientras el claro usa algunos mas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador de 2,5 millones de parametros sobre un modelo base de 62 millones, el consumo adicional es minimo y el requisito dominante es el del modelo base Solstice 62M.
- GPU recomendadas: no disponible; por el tamano del modelo base (62M) es previsible que funcione en GPU consumer, aunque el autor no publica requisitos concretos.
- Cabe en GPU consumer: no disponible como dato confirmado; el tamano del modelo base sugiere que si, pero no se especifica.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y ComfyUI mediante Pixel Art Nodes (nodo LoRA, fuerzas de -8 a 8). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponible. El autor indica 30 pasos Heun y guidance 4,0 para las imagenes de muestra, sin tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de control de iluminacion para modelos de difusion de pixel art). Como referencia interna, el unico modelo relacionado citado es el propio modelo base ThalisAI/solstice-62m-pixel-art y el codificador de texto alternativo Solstice Prism 60M, pero no se ofrecen datos comparativos de rendimiento frente a terceros.

## Limitaciones y advertencias

- Solo se ha probado con el modelo Regular (teacher) de Solstice 62M, version d62-1211; el LoRA encaja unicamente con esos pesos.
- No tiene palabra de activacion: cualquier fuerza distinta de cero modifica todos los prompts, por lo que debe cargarse solo cuando se quiera aplicar el cambio.
- A ±1,5 se redibujan detalles (por ejemplo, un escudo se mueve o cambia el respaldo de una silla), por lo que para ediciones fieles al sprite base conviene usar ±1.
- El extremo oscuro reduce el numero de colores distintos al fusionarse las sombras, lo que puede perder detalle en zonas oscuras.
- El rango de fuerza en ComfyUI (-8 a 8) es mas amplio que el rango validado (-1,5 a 1,5); fuera de ese rango el comportamiento no esta documentado.
- Riesgo de alucinacion y sesgos: no disponible; no se documentan sesgos conocidos ni evaluaciones de fidelidad semantica del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el codificador de texto por defecto estan sujetos a sus propias condiciones (el codificador por defecto es gated; existe la alternativa abierta Solstice Prism 60M).
- El repositorio figura con 0,0 GB de tamano y 0 descargas en el momento de la consulta, lo que puede indicar una publicacion muy reciente o incompleta; conviene verificar la disponibilidad de los archivos antes de integrarlo en produccion.
- Idiomas soportados no disponibles; los prompts de ejemplo estan en ingles.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-light-slider
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Documentacion de fine-tuning y LoRAs del modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art/blob/main/docs/fine-tuning.md#loras
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-light-slider/blob/main/LICENSE
