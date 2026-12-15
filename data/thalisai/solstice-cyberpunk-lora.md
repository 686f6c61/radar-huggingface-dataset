# ThalisAI/solstice-cyberpunk-lora

## Resumen

Solstice Cyberpunk LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar cualquier sprite generado por el modelo base a una estetica cyberpunk: cuerpo oscuro con lineas de neon cian y rosa intenso en los bordes, activada mediante el prefijo de prompt `cyberpunk neon glow style`.

El adaptador corresponde a la version d62-1211 (14 de diciembre de 2026) y es el sucesor del Cyberpunk LoRA de la release l62-1204. Se distribuye como un unico archivo `cyberpunk.safetensors` de rango 16 con 2,5 millones de parametros en fp32, compatible exclusivamente con los pesos d62-1211 del modelo base. Su relevancia radica en que permite controlar el estilo visual de un modelo de difusion pequeno (62M de parametros) sin reentrenar el modelo completo, manteniendo la silueta y composicion del sprite original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (adaptador); modelo base: 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | fp32 (formato de publicacion); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base Solstice 62M es un modelo de difusion text-to-image especializado en sprites pixel art de 32x32 pixeles. El LoRA se entrena con AdamW a tasa de aprendizaje 2e-4, batch de 16, 1.500 pasos y aumento de espejo (mirroring) activado. Cada batch se compone al 50% de un conjunto previo (prior set) formado por 239 sprites planos sin el trigger, para preservar el comportamiento del modelo base cuando no se usa la palabra activadora.

Los datos de entrenamiento consisten en 239 sprites generados por el propio modelo base a partir de captions planos, que despues se redibujaron en estilo cyberpunk mediante el modelo de imagen Krea 2 con el pixel-art LoRA de ThalisAI (image-to-image a fuerza 0,85 y 0,9). El prompt de redibujado eliminaba las palabras de color del caption original, y se conservaba el redibujado con mas neon que mantuviera el tamano de la fuente. El LoRA se entreno sobre el sprite redibujado bajo el caption original (con palabras de color) y el trigger antepuesto, de modo que el trigger aprende a sobrescribir los colores del caption. Se reservaron 24 pares para validacion. La perdida de validacion bajo de 0,1703 (modelo base) a 0,1470 a los 500 pasos y se mantuvo estable (0,1472 a los 1.500 pasos); se publica el checkpoint de 1.500 pasos.

## Capacidades

- Generacion de sprites pixel art de 32x32 en estilo cyberpunk neon (cuerpo oscuro con lineas de neon cian y rosa).
- Control de intensidad del estilo mediante el parametro de fuerza del LoRA: 1,0 aplica el aspecto completo; 0,5 conserva los colores originales del sujeto y anade ribete de neon; 0,75 se aproxima al oscurecimiento total; por encima de 1,0 los rellenos se adelgazan y los sujetos pequenos quedan como contornos de neon.
- Preservacion de la silueta y la pose del modelo base para la misma semilla.
- Funciona tanto en sujetos inorganicos (espadas, sillas) como organicos (ranas, peces, arboles, setas), que se convierten en dibujos de lineas de neon sobre negro.
- Compatible con los modelos Regular y Turbo del base; en Turbo el efecto puede ser mas intenso y requiere reducir la fuerza.
- Activacion mediante el prefijo de prompt `cyberpunk neon glow style`; sin el trigger, la salida se mantiene cercana al modelo base con pequenos desplazamientos en algunos casos.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Casos de uso

- Generacion de assets para videojuegos indie de estetica cyberpunk: el LoRA produce sprites de 32x32 coherentes en estilo neon a partir de captions descriptivos, listos para importar en un motor 2D sin postprocesado.
- Prototipado rapido de direccion artistica: para evaluar una paleta cyberpunk sobre un catalogo de objetos (armas, muebles, personajes) manteniendo la silueta del modelo base y comparando variantes con distintas fuerzas de LoRA.
- Creacion de conjuntos de sprites tematicos para tiendas o packs: un mismo caption genera variantes de estilo con semillas distintas, y la fuerza 0,5 permite ofrecer una version con colores originales y ribete neon como alternativa.
- Integracion en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con el modelo base y automatizar la generacion por lotes de sprites con el prefijo de trigger.
- Generacion de iconografia y avatares retro: el modelo base y el LoRA caben en 1,0 a 1,4 GB de VRAM usando el text encoder Prism 60M, lo que permite generar avatares pixel art en equipos modestos.
- Experimentacion en investigacion sobre adaptadores de estilo: el LoRA documenta receta completa (rango, pasos, composicion del dataset, prior set) y curvas de validacion, lo que lo hace util como referencia reproducible para estudiar el control de estilo en modelos de difusion pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. El unico dato cuantitativo de evaluacion es la perdida de validacion sobre 24 pares reservados:

| Metrica | Modelo base | LoRA a 500 pasos | LoRA a 1.500 pasos |
|---|---|---|---|
| Perdida de validacion | 0,1703 | 0,1470 | 0,1472 |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder Prism 60M (`--text-encoder prism-60m`); con el text encoder por defecto (gated) el consumo es mayor, aunque no se especifica la cifra exacta.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente para el modelo base de 62M con el text encoder ligero; no se documentan requisitos para GPU de datacenter.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. La model card indica los parametros de muestreo usados para las imagenes de muestra: 30 pasos Heun, guidance 4,0, semillas 42 y 43.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales del propio ecosistema Solstice:

| Modelo | Tipo | Parametros | Licencia | Compatibilidad |
|---|---|---|---|---|
| Solstice Cyberpunk LoRA (d62-1211) | LoRA de estilo | 2,5 M (adaptador) | Apache 2.0 | Solo pesos d62-1211 del base |
| Cyberpunk LoRA (l62-1204) | LoRA de estilo | no disponible | no disponible | Release l62-1204 del base |
| Solstice 62M (base) | Modelo text-to-image | 62 M | no disponible en la informacion | Modelo base |
| Krea 2 Pixel Art LoRAs | LoRA de estilo | no disponible | no disponible | Krea 2 |

## Limitaciones y advertencias

- A fuerza 1,0 el LoRA elimina los colores propios del sujeto: una manzana roja, una tetera blanca o un pato amarillo salen oscuros con trazos cian y rosa. Para conservar color original hay que bajar la fuerza (0,5 conserva colores y anade ribete neon).
- Por encima de fuerza 1,0 los rellenos se adelgazan y los sujetos pequenos pueden quedar reducidos a contornos de neon.
- El detalle interior fino se simplifica en unas pocas tiras de luz, lo que puede degradar sprites con mucha textura interna.
- El LoRA solo es compatible con los pesos d62-1211 del modelo base; no funciona con otras releases.
- En los modelos Turbo el efecto puede ser mas intenso de lo esperado y requiere reducir la fuerza.
- Sin el trigger, la salida no es identica al modelo base: algunos sujetos muestran pequenos desplazamientos en el dibujo.
- El modelo base tiene solo 62M de parametros, por lo que la fidelidad a captions complejos esta limitada por el propio base.
- El text encoder por defecto esta gated; para evitar la descarga restringida hay que usar Prism 60M.
- La evaluacion se limita a 24 pares de validacion y a dos semillas (42 y 43) en las imagenes de muestra; no hay benchmarks publicos.
- Aunque la licencia es Apache 2.0, la model card no detalla condiciones adicionales sobre el modelo base ni sobre el text encoder gated, que deben revisarse antes de uso comercial.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-cyberpunk-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Pixel Art LoRAs para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio GitHub de thalismind: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
