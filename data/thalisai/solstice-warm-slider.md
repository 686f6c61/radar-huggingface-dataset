# ThalisAI/solstice-warm-slider

## Resumen

Solstice Warm Slider es un adaptador LoRA de doble extremo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es actuar como un dial de balance de blancos: las intensidades negativas enfrían la paleta del sprite hacia el azul y las positivas la calientan hacia el naranja y el dorado, manteniendo la luminosidad, la forma y el contorno originales. No requiere palabra de activacion: la intensidad del LoRA es el unico control.

El adaptador tiene rango 16, 2,5 millones de parametros en fp32 y se distribuye en formato safetensors, con licencia Apache 2.0. Se entrena sobre el modelo base Solstice 62M (release d62-1211, modelo Regular/teacher) mediante pares de sprites editados con una transformacion exacta de color en espacio perceptivo, lo que garantiza que la unica variable que cambia entre el extremo frio y el calido sea el tono de color.

Es relevante porque ofrece un mecanismo de control continuo y determinista del color en generacion pixel art sin necesidad de reentrenar ni de modificar prompts, algo poco comun en adaptadores LoRA de text-to-image, donde el control de atributos suele requerir palabras clave o prompts especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M (text-to-image) |
| Parametros totales | 2,5 millones (adaptador); modelo base: 62 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (rank 16, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entrena con AdamW a tasa 2e-4, batch de 16 (8 muestras calidas y 8 frias), 750 pasos (guardado de una ejecucion de 1.500 pasos) y mirroring activado. No se usa prior set: la intensidad 0 corresponde exactamente al modelo base por construccion.

Los datos de entrenamiento son sprites generados por el propio modelo base para 239 sujetos, cada uno editado dos veces mediante una transformacion exacta de color: una version mas fria y otra mas calida. Cada color del sprite se mapea a un nuevo color desplazado hacia el azul o hacia el naranja en un espacio de color perceptivo, con un desplazamiento que crece con la luminosidad (de modo que los contornos negros permanecen neutros) y manteniendo la luminosidad. Los pares solo difieren en el tono de color y cada pixel permanece en su posicion. Se reservaron 24 sujetos para validacion y ninguno de los 16 sujetos de las imagenes de muestra esta en el conjunto de entrenamiento.

La receta entrena un unico adaptador en ambos extremos: los sprites calidos con el adaptador a +1 y los frios a -1, mitad de cada batch, emparejados por sujeto con el mismo ruido. La perdida de validacion en sprites calidos reservados a +1 bajo de 0,1174 (modelo base) a 0,1106, y en sprites frios a -1 de 0,1176 a 0,1102; la perdida combinada minima se alcanzo a los 750 pasos. Al escanear intensidades de -1,5 a 1,5, los sprites calidos puntuan mejor a +1 y los frios a -1.

## Capacidades

- Control continuo del balance de color en generacion text-to-image de pixel art, con intensidades de -1,5 a +1,5.
- Intensidad negativa: enfria la paleta hacia azul (a -1,5 los blancos se vuelven azul hielo, los verdes teal y los rojos rosa).
- Intensidad positiva: calienta la paleta hacia naranja y dorado (a +1,5 los blancos se vuelven crema, los verdes oliva y los azules gris).
- Intensidad 0: reproduce el modelo base pixel a pixel.
- Preserva la luminosidad media del sprite dentro de 0,003 respecto al base a ±1 (escala 0 a 1).
- Mantiene el sujeto como el mismo sprite a ±0,5 y ±1; a ±1,5 algunos detalles se redibujan.
- No requiere palabra de activacion: cualquier intensidad distinta de cero afecta a todos los prompts.
- Compatible con ComfyUI mediante el nodo LoRA de Pixel Art Nodes (rango de intensidad -8 a 8).
- No soporta tool calling, agentes, vision ni audio (es un adaptador de generacion de imagen).

## Casos de uso

- Iluminacion atmosferica en sprites de videojuego: aplicar intensidades negativas para escenas nocturnas o invernales y positivas para atardeceres o luz de velas, manteniendo el mismo sprite y la misma semilla para conservar la consistencia del personaje entre variantes.
- Generacion de variantes de paleta para assets: producir versiones fria y calida de un mismo conjunto de sprites con una sola pasada y sin cambiar el prompt, util para kits de arte con iluminacion dinamica.
- Consistencia de personajes entre escenas: al mantener forma, contorno y luminosidad a ±1, el adaptador permite reutilizar el mismo sprite en distintos contextos de iluminacion sin redibujar el diseno.
- Control de balance de blancos en pipelines de pixel art: integrar el LoRA en ComfyUI con el nodo de Pixel Art Nodes para ajustar el tono de color de forma interactiva en un rango de -8 a 8.
- Prototipado rapido de direccion de arte: explorar el efecto de luces calidas y frias sobre un catalogo de sprites antes de fijar la paleta definitiva del proyecto.
- Generacion de conjuntos de datos aumentados: crear pares de imagenes del mismo sujeto con distinto tono de color para entrenar otros modelos de correccion de color o de estilo.
- Edicion controlada de color sin reentrenamiento: ajustar el tono de color de sprites existentes generados por Solstice 62M sin modificar el prompt ni la estructura de la imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las perdidas de validacion del entrenamiento:

| Metrica | Modelo base | Adaptador |
|---|---|---|
| Perdida en sprites calidos reservados a +1 | 0,1174 | 0,1106 |
| Perdida en sprites frios reservados a -1 | 0,1176 | 0,1102 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador ocupa 2,5 millones de parametros en fp32 (unos 10 MB), por lo que el requisito dominante es el del modelo base Solstice 62M.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M con `--lora` y `--lora-strength`; ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Ajuste de pesos: el LoRA solo es compatible con los pesos d62-1211 del modelo base.
- Parametros de muestreo usados en las imagenes de muestra: 30 pasos Heun, guidance 4.0, semillas 42 y 43.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Solo se ha probado con el modelo Regular (teacher) de Solstice 62M; no hay datos de compatibilidad con otras variantes.
- El LoRA solo encaja con los pesos d62-1211; no es portable a otras versiones del modelo base.
- A intensidad ±1,5 algunos detalles del dibujo se redibujan; para ediciones que deban permanecer cerca del sprite base se recomienda ±1.
- Los colores opuestos al tono aplicado pierden saturacion, como bajo luz real coloreada: los azules se vuelven gris-azulados en el extremo calido y los rojos rosados en el frio.
- No tiene palabra de activacion: cualquier intensidad distinta de cero modifica todos los prompts, por lo que debe cargarse solo cuando se desee el cambio.
- El modelo base usa por defecto un text encoder con acceso restringido (gated); se puede evitar con `--text-encoder prism-60m` (Solstice Prism 60M).
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de la licencia.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-warm-slider
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Documentacion de fine-tuning y LoRA del modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art/blob/main/docs/fine-tuning.md#loras
