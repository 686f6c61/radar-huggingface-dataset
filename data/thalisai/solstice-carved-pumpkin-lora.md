# ThalisAI/solstice-carved-pumpkin-lora

## Resumen

Solstice Carved Pumpkin LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar cualquier sujeto descrito en un prompt en una calabaza tallada al estilo jack-o'-lantern, manteniendo la silueta y la pose originales del sujeto en lugar de sustituirlo por una calabaza generica. El adaptador se activa anteponiendo la palabra clave `carved pumpkin` al caption.

El modelo base, Solstice 62M, es un modelo de difusion de texto a imagen de 62 millones de parametros especializado en pixel art de 32x32 pixeles. El LoRA tiene rango 16, 2,5 millones de parametros y se distribuye en formato safetensors (fp32 y bf16). Su relevancia radica en que demuestra un caso de uso muy concreto en modelos pequenos: control fino de estilo mediante LoRA sobre un modelo de difusion compacto que puede ejecutarse en 1,0-1,4 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion de texto a imagen Solstice 62M |
| Parametros totales | 2,5 millones (LoRA), rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a imagen, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | fp32 y bf16 (archivos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`carved-pumpkin.safetensors` en fp32; `carved-pumpkin.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre las capas lineales de atencion y MLP, ademas de las capas de pixel, del modelo base Solstice 62M (release d62-1211, variante Regular). El adaptador tiene rango 16 en todas esas capas y un total de 2,5 millones de parametros. Solo es compatible con los pesos de la release d62-1211 del modelo base; tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza.

Los datos de entrenamiento se generaron a partir de sprites del propio modelo base redibujados por un modelo de imagen (Krea 2) con un LoRA de pixel art del mismo autor, en modo imagen a imagen con fuerza 0,9. Cada sprite se amplio, se redibujo con una superficie de calabaza naranja acanalada, cara tallada con ojos y sonrisa brillantes y tallo verde, y se volvio a leer como 32x32. Se descartaron los redibujados en los que el sujeto fue sustituido por una calabaza plana, para que el LoRA aprendiera a tallar el sujeto y no a reemplazarlo. El entrenamiento uso AdamW con tasa de aprendizaje 2e-4, batch 16, 1.500 pasos, mirroring activado, y la mitad de cada batch era el conjunto previo (sprites planos sin la palabra clave). Un 10% de los pares se reservo para validacion. La perdida de validacion bajo de 0,1309 (modelo base) a 0,1126 a los 500 pasos y 0,1129 a los 750, subiendo ligeramente a 0,1142 a los 1.500. Se eligio el checkpoint de 750 pasos por permanecer mas cerca del modelo base cuando no se usa la palabra clave; en sprites ordinarios sin la palabra clave, su perdida es un 1,9% superior a la del modelo base.

## Capacidades

- Generacion de imagenes de pixel art a 32x32 pixeles con estilo de calabaza tallada (jack-o'-lantern) aplicado al sujeto descrito.
- Control de estilo mediante palabra clave: anteponer `carved pumpkin` al caption activa la transformacion.
- Ajuste de intensidad del efecto mediante `--lora-strength`: entre 0,75 y 1,0 se obtiene el aspecto completo; a 0,5 la mayoria de sujetos ya tienen cara tallada; a 1,25 mas parte del sujeto se convierte en corteza.
- Preservacion de silueta y pose: objetos y animales reciben la corteza y la cara de calabaza manteniendo su forma; figuras humanas y con armadura reciben cabeza de jack-o'-lantern conservando ropa y props.
- Comportamiento controlado sin la palabra clave: los prompts sin el trigger permanecen cercanos al modelo base.
- Compatibilidad con las variantes Regular y Turbo del modelo base Solstice 62M.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de generacion de imagenes).

## Casos de uso

- Generacion de sprites tematicos de Halloween para videojuegos: el LoRA permite producir en lote sprites de 32x32 con sujetos arbitrarios (animales, objetos, personajes) convertidos en calabazas talladas, manteniendo la silueta original para que encajen en el estilo pixel art del juego.
- Creacion de assets estacionales para tiendas o promociones: anteponiendo `carved pumpkin` a captions de productos (por ejemplo, una tetera o una bota) se obtienen versiones tematicas de Halloween sin redibujar manualmente cada asset.
- Prototipado rapido de variaciones de personaje: para figuras humanas o con armadura, el LoRA genera cabezas de jack-o'-lantern conservando ropa y props, util para bocetos de NPCs o avatares tematicos.
- Pruebas de concepto de control de estilo en modelos pequenos: sirve como referencia para desarrolladores que quieran evaluar como un LoRA de rango 16 sobre un modelo de 62M puede imponer un estilo concreto sin degradar el comportamiento base sin trigger.
- Generacion de ilustraciones para contenido editorial o redes sociales con tematica de Halloween: el modelo cabe en 1,0-1,4 GB de VRAM usando el codificador de texto Prism 60M, lo que permite ejecutarlo en GPUs de consumo para producir imagenes tematicas bajo demanda.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador con otros nodos de pixel art para generar conjuntos de sprites coherentes en un flujo de trabajo automatizado.
- Experimentacion academica con LoRA sobre modelos de difusion compactos: el repositorio incluye `train-config.json` con todos los hiperparametros, lo que facilita reproducir o adaptar la receta de entrenamiento a otros estilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente metricas de perdida de validacion del entrenamiento:

| Metrica | Modelo base | 500 pasos | 750 pasos | 1.500 pasos |
|---|---|---|---|---|
| Perdida de validacion (pares retenidos) | 0,1309 | 0,1126 | 0,1129 | 0,1142 |
| Perdida en sprites sin trigger | referencia | no disponible | +1,9% sobre base | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB de GPU usando el codificador de texto Prism 60M (`--text-encoder prism-60m`); el codificador de texto por defecto esta restringido (gated) y no se especifica su requisito de memoria.
- GPU recomendadas: cualquier GPU con al menos 1,5 GB de VRAM libre; el modelo base de 62M parametros es lo suficientemente pequeno para GPUs de consumo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluidas GTX/RTX de gama baja) gracias al reducido tamano del modelo base y del LoRA.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponible. La model card indica 30 pasos Heun con guidance 4,0 para las imagenes de muestra, pero no reporta tiempos.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio autor publica otros LoRA para el mismo modelo base (listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) y un conjunto de LoRA de pixel art para Krea 2, pero no se incluyen metricas comparativas.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos de la release d62-1211 de Solstice 62M; no funciona con otras versiones del modelo base.
- En las variantes Turbo del modelo base el efecto puede ser mas intenso y sobresalir; se recomienda reducir la fuerza del LoRA.
- El color tiende al naranja en todos los sujetos; los detalles azules o verdes (aletas de pez, tapa de tetera) se conservan solo como acentos.
- Las figuras con barba o capucha cambian menos: el mago conserva su cara y solo adquiere tonos naranjas.
- Los sujetos redondos (manzana, sombrero de seta) se convierten en calabazas redondas conservando tallo o manchas.
- Sin la palabra clave, los prompts permanecen cercanos al modelo base, pero la perdida en sprites ordinarios sin trigger es un 1,9% superior a la del modelo base en el checkpoint elegido.
- Riesgo de alucinacion o artefactos: no se documenta explicitamente, pero al ser un modelo de difusion de 62M y 32x32 pixeles, la fidelidad de detalles finos es limitada por resolucion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El codificador de texto por defecto del modelo base esta restringido (gated); para evitar la descarga restringida hay que usar `--text-encoder prism-60m`.
- No se especifican idiomas soportados ni sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio del LoRA en Hugging Face: https://huggingface.co/ThalisAI/solstice-carved-pumpkin-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Repositorio GitHub del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
