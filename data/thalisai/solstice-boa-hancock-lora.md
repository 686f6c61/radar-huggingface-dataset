# ThalisAI/solstice-boa-hancock-lora

## Resumen

Solstice Boa Hancock LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, desarrollado por ThalisAI sobre su modelo base Solstice 62M Pixel Art. El adaptador especializa al modelo base en la generacion de sprites de 32x32 pixeles y bustos del personaje Boa Hancock, con multiples atuendos y vistas (frontal, trasera, tres cuartos, perfil y busto).

El modelo resuelve un problema muy concreto: generar representaciones consistentes de un personaje concreto en estilo pixel art, manteniendo rasgos caracteristicos (pelo largo negro, pendientes dorados) a traves de distintos prompts de vestuario. Es relevante porque demuestra que un adaptador LoRA de rango 16 puede transferir identidad de personaje sobre un modelo generativo de solo 62 millones de parametros, algo poco comun en el ecosistema actual de difusion, dominado por modelos de miles de millones.

El adaptador es compatible con las variantes Regular y Turbo del modelo base, asi como con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B), lo que facilita su integracion en distintos pipelines de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32 y bf16) |
| Idiomas soportados | No disponible (prompts de texto libre, no se documentan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP (bloques "all") del modelo base Solstice 62M Pixel Art, un modelo de difusion para generacion de pixel art. El entrenamiento se realizo con datos sinteticos generados por Krea 2 (sprites de cuerpo completo, medio cuerpo, busto y retrato), reservando aproximadamente un 10% para validacion.

Se aplico un 50% de preservacion previa (prior preservation) usando las propias generaciones del modelo base sin el nombre del personaje, con AdamW a tasa 2e-4 (100 pasos de calentamiento y luego constante), batch de 16 y espejo activado. Cada pie de foto de entrenamiento fue codificado por uno de tres codificadores de texto elegido al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el resto. Los pesos se publican con su rango completo de entrenamiento.

## Capacidades

- Generacion de sprites pixel art de 32x32 pixeles del personaje Boa Hancock en multiples vistas: frontal, trasera, tres cuartos, perfil y busto.
- Control de encuadre mediante palabras clave: `portrait`, `bust`, `waist-up`, `full body`.
- Control de proporciones mediante `game proportions` (cabeza mas grande, cuerpo mas corto) o su ausencia (figura mas alta, estilo "film").
- Generacion de multiples atuendos: kimono rojo, vestido blanco con flores, top turquesa, vestido morado con capa, abrigo blanco y bikini morado; tambien generaliza a atuendos no entrenados como sudadera gris o impermeable amarillo.
- Compatible con los modelos base Regular y Turbo, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- No soporta tool calling, agentes ni capacidades multilingues documentadas (es un adaptador de generacion de imagen).

## Casos de uso

- Generacion de sprites para videojuegos retro: el adaptador produce sprites de 32x32 con vistas frontal y trasera coherentes, listas para integrarse en hojas de sprites de juegos 2D con estetica pixel art.
- Creacion de retratos y bustos de personaje para dialogos: usando las palabras clave `bust` o `portrait`, se obtienen imagenes de cabeza y hombros adecuadas para cuadros de dialogo en juegos de rol o novelas visuales.
- Prototipado rapido de vestuario: el modelo generaliza a atuendos no entrenados (sudadera, impermeable), lo que permite explorar variaciones de vestuario sin reentrenar el adaptador.
- Generacion de assets para fichas de personaje: combinando vistas frontal, trasera y tres cuartos con el mismo seed se obtienen conjuntos consistentes para documentacion de personajes.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se puede encadenar con otros nodos de postprocesado o upscaling en flujos de trabajo de arte 2D.
- Experimentacion academica con LoRA de bajo rango: al ser un adaptador de rango 16 sobre un modelo de 62M, sirve como caso de estudio reproducible para investigar transferencia de identidad en modelos generativos pequenos.
- Generacion de fan art en pixel art: con prompts descriptivos y el token `Boa` al inicio, se pueden producir ilustraciones estilizadas del personaje para proyectos personales o comunitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparativas visuales (imagenes de muestra con y sin el adaptador, y controles sin el nombre del personaje) pero no metricas cuantitativas como FID, CLIP score o similitud de identidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un LoRA sobre un modelo base de 62M de parametros, el consumo es muy bajo y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; tambien funciona en CPU, aunque con mayor latencia.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano reducido del modelo base.
- Opciones de despliegue: script `generate.py` del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion de este tipo).
- Latencia y throughput estimados: no disponibles. La model card menciona que la variante Regular con T5Gemma 2B es "mas lenta" que Turbo 20-step con Prism 60M, pero sin cifras concretas.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el adaptador se compara internamente con el modelo base Solstice 62M sin LoRA (la model card muestra comparativas visuales), pero no con otros adaptadores de personaje de la misma categoria.

## Limitaciones y advertencias

- Colision semantica con "boa" (serpiente): un prompt que describa una serpiente boa con el LoRA cargado produce una serpiente con el pelo y los pendientes del personaje. Es necesario descargar el adaptador para generar serpientes.
- Los tops se dibujan abiertos en el cuello, incluso en prendas como una sudadera; los bustos con top turquesca, abrigo blanco y bikini muestran mayoritariamente piel desnuda bajo el cuello.
- El bikini con `game proportions` en vista frontal anade una capa morada no solicitada, y el vestido blanco genera extremos rojos junto al pelo.
- En Turbo con Prism 60M, las vistas traseras con `game proportions` salen casi tan altas como sin esa palabra clave, y falta la capa en una vista trasera del vestido morado.
- Algunos bustos dibujan una nariz larga con lineas duras.
- La fuerza del LoRA debe mantenerse en 1.0; a 0.5 el personaje degenera en una mujer generica de pelo oscuro.
- No se ha entrenado con `film proportions`; usarlo suele reintroducir la cabeza grande.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero al ser un modelo de pixel art de 62M entrenado con datos sinteticos, la fidelidad a detalles finos es limitada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el codificador T5Gemma 2B tienen sus propias condiciones (T5Gemma 2B es una descarga con acceso restringido).
- El adaptador solo esta entrenado para el personaje Boa Hancock; su uso con otros personajes no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-boa-hancock-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=boa-hancock
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
