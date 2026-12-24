# ThalisAI/solstice-warm-slider

## Resumen

Solstice Warm Slider es un adaptador LoRA de doble direccion para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). El adaptador actua como un control de balance de blancos: con fuerzas negativas enfria los colores del sprite hacia el azul y con fuerzas positivas los calienta hacia el naranja y el dorado, manteniendo la luminosidad, la forma y el contorno del dibujo.

Se trata de un LoRA de rango 16 con 2,5 millones de parametros en fp32, entrenado sobre los propios sprites del modelo base (239 sujetos editados mediante una transformacion exacta de color en ambas direcciones) y sin palabra de activacion: la fuerza del adaptador es el unico control. La version publicada es d62-1211 (15 de diciembre de 2026) y encaja exclusivamente con los pesos d62-1211 del modelo base.

Su relevancia practica es inmediata para quien genere sprites con Solstice 62M: permite ajustar la iluminacion de una escena con un unico fichero LoRA, sin reentrenar y sin modificar la geometria del sprite, algo util para variaciones estacionales, escenas nocturnas o cambios de hora del dia con la misma semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion text-to-image Solstice 62M; rango 16 en todas las capas lineales de atencion y MLP y en las capas de pixel |
| Parametros totales | 2,5 millones de parametros (solo el adaptador); el modelo base no se incluye en este repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos fp32 y bf16 del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`warm-slider.safetensors` en fp32 y `warm-slider.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 insertado en todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel (pixel layers). Su peculiaridad es que es "de doble extremo": un mismo adaptador se entrena simultaneamente para las dos direcciones, aplicando con fuerza +1 los sprites calidos y con fuerza -1 los sprites frios, mitad de cada lote por cada direccion, emparejados por sujeto con el mismo ruido.

Los datos de entrenamiento son los propios sprites del modelo base de 239 sujetos, cada uno editado dos veces mediante una transformacion exacta de color: cada color del sprite se mapea a un nuevo color desplazado hacia el azul o hacia el naranja en un espacio de color perceptual, con una magnitud que crece con la luminosidad (por lo que los contornos negros permanecen neutrales) y preservando la luminosidad. Los pares solo difieren en el tinte de color y cada pixel permanece en su posicion; ambos conservan la misma descripcion textual del sprite. Se reservaron 24 sujetos para validacion y ninguno de los 16 sujetos de los ejemplos publicados esta en el conjunto de entrenamiento.

La receta concreta es: AdamW con tasa de aprendizaje 2e-4, lote de 16 (8 calidos y 8 frios), 750 pasos (guardado de una ejecucion de 1.500 pasos), aumento de espejo activado y sin conjunto previo, de modo que la fuerza 0 reproduce exactamente el modelo base por construccion. La perdida de validacion sobre sprites calidos reservados a +1 bajo de 0,1174 (modelo base) a 0,1106, y sobre sprites frios a -1 de 0,1176 a 0,1102. Todos los ajustes estan en `train-config.json` del repositorio.

## Capacidades

- Generacion de imagenes pixel art (text-to-image) mediante el modelo base Solstice 62M, con el LoRA aplicado.
- Control direccional del tinte de color: fuerzas negativas hacia azul/frio (-1: luz de luna o invierno; -1,5: blancos azul hielo, verdes turquesa, rojos rosa) y fuerzas positivas hacia naranja/dorado (+1: luz de tarde o de vela; +1,5: blancos crema, verdes oliva, azules gris).
- Preservacion de la luz: sobre 16 descripciones de prueba y dos semillas, la luminosidad media del sprite se mantiene dentro de 0,003 respecto al modelo base a fuerza ±1 (escala 0 a 1), mientras el balance calido-frio se desplaza en cada direccion.
- Conservacion del sujeto: el sprite se mantiene a ±0,5 y ±1; a ±1,5 se redibujan algunos detalles.
- Desaturacion fisiologicamente coherente: los colores opuestos al tinte pierden saturacion, como bajo luz real coloreada.
- Compatibilidad con artefactos de la familia: funciona con todos los modelos turbo de Solstice 62M a ±1,5 (con el modelo de 2 pasos se recomienda ±1,0).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes (soporta fuerzas de -8 a 8).
- Sin palabra de activacion: cualquier fuerza distinta de 0 modifica todos los prompts.

## Casos de uso

- Iteracion de sprites para videojuegos: para un mismo sprite de semilla fija, el disenador genera variantes frias y calidas sin alterar la silueta y elige la que mejor encaja en la paleta del nivel, en lugar de redibujar el sprite en cada escena.
- Ambientacion por hora del dia: aplicar +1 para escenas de atardecer o iluminacion de velas y -1 para escenas nocturnas o invernales sobre un conjunto de sprites ya generados, manteniendo el aspecto coherente entre personajes de la misma escena.
- Variacion estacional de tilesets y props: generar versiones de invierno (tinte frio) y otono (tinte calido) de arboles, edificios u objetos con la misma semilla para que la estructura del pixel art se conserve entre estaciones.
- Edicion con fuerza reducida para cercania al original: usar ±0,5 cuando el prompt pide colores especificos ("teapot blue lid"), ya que a esa fuerza los colores del prompt se preservan.
- Flujos automatizados de produccion de assets: integrar el LoRA en un script de generacion por lotes para producir una hoja de sprites con dos tintes (dia y noche) a partir de la misma lista de descripciones, usando siempre la misma semilla por sujeto.
- Pruebas de iluminacion sobre sprites existentes en ComfyUI: insertar el nodo LoRA de Pixel Art Nodes entre el cargador del modelo y el sampler y ajustar la fuerza en un rango de -1,5 a 1,5 para evaluar el cambio de temperatura de color dentro de un grafo ya montado.
- Investigacion sobre control de atributos en modelos generativos pequenos: el adaptador sirve como caso reproducible de control continuo y bidireccional de un atributo global (tinte de color) sin condicionamiento textual adicional, con datos de validacion documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Como metrica propia del entrenamiento, la model card reporta la perdida de validacion sobre sprites reservados:

| Metrica | Modelo base | LoRA a fuerza +1 / -1 |
|---|---|---|
| Perdida de validacion en sprites calidos (+1) | 0,1174 | 0,1106 |
| Perdida de validacion en sprites frios (-1) | 0,1176 | 0,1102 |
| Desviacion media de luminosidad a ±1 (escala 0-1) | — | dentro de 0,003 |

## Requisitos de hardware

- El adaptador pesa 2,5 millones de parametros (fp32 y bf16 de la mitad de tamano), por lo que el consumo adicional de VRAM es minimo; el requisito real lo marca el modelo base Solstice 62M, preentrenado con encoder de texto por defecto gated (o alternativo Solstice Prism 60M sin gate).
- VRAM estimada para inferencia: no disponible en la documentacion del adaptador; el modelo base de 62 millones de parametros es de categoria pequena.
- GPU recomendadas: no disponible. No se han publicado cifras de latencia ni throughput.
- Opciones de despliegue documentadas: script `generate.py` del repositorio de Solstice 62M con los argumentos `--lora` y `--lora-strength`, y ComfyUI con el nodo LoRA de Pixel Art Nodes (`models/loras`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- El LoRA solo encaja con los pesos `pytorch/d62-1211/teacher.safetensors` del modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Warm Slider (este) | LoRA de control de color sobre Solstice 62M | 2,5 M (adaptador) | no disponible | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice 62M | Modelo base text-to-image pixel art | 62 M | no disponible | no disponible | Hugging Face |
| Otros LoRA de Solstice 62M | Adaptadores de la misma familia | no disponible | no disponible | no disponible | galeria `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Alternativas genericas de pixel art | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La fuerza 0 reproduce el modelo base exactamente; no hay palabra de activacion, por lo que cualquier fuerza distinta de 0 cambia todos los prompts: el adaptador debe cargarse solo cuando se desee el cambio.
- A fuerza ±1,5 algunos detalles del dibujo se redibujan; para ediciones que deban mantenerse fieles al sprite original hay que usar ±1 o menos.
- Los colores opuestos al tinte pierden saturacion (azules grises en el extremo calido, rojos rosa en el frio); a ±0,5 se conservan los colores indicados en el prompt.
- Con el modelo turbo de 2 pasos, a +1,5 el resultado es mas recargado y saturado; se recomienda ±1,0 en ese caso.
- El adaptador solo es valido para los pesos d62-1211 del modelo base Solstice 62M; no se garantiza su funcionamiento con otras versiones.
- La cuantizacion no esta documentada; solo se ofrecen pesos fp32 y bf16 del adaptador.
- El encoder de texto por defecto del modelo base esta gated; para evitar el acceso controlado hay que usar `--text-encoder prism-60m`.
- No se han publicado datos de idiomas soportados, sesgos, rendimiento en hardware ni evaluaciones con benchmarks; el adaptador tiene 0 descargas y 0 "likes" en el momento de la consulta, sin validacion externa conocida.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion de la licencia, sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-warm-slider
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Encoder de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio de nodos para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Galeria de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=warm
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Perfil del autor: https://github.com/thalismind
