# ThalisAI/solstice-snow-globe-lora

## Resumen

Solstice Snow Globe LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes Solstice 62M Pixel Art, desarrollado por ThalisAI (thalismind). Su funcion es convertir cualquier sujeto descrito en un prompt en una escena de bola de nieve (snow globe): una cupula de cristal redonda con nieve cayendo sobre una base de madera torneada, con una version reducida del sujeto en su interior. Se activa anteponiendo la expresion "snow globe" al pie de foto, sin necesidad de reescribir el prompt.

El adaptador tiene rango 16, 2,5 millones de parametros en fp32 y se distribuye en formato safetensors. Esta entrenado especificamente sobre los pesos d62-1211 del modelo base Solstice 62M (version Regular), y tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso. La licencia es Apache 2.0.

Su relevancia es practica: permite generar conjuntos coherentes de adornos navidenos con estilo pixel art de 32x32 pixeles sin reentrenar el modelo base, manteniendo los colores del sujeto descritos en el prompt y una cupula y base consistentes entre generaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; rango 16 en todas las capas lineales de atencion y MLP y en las capas de pixeles |
| Parametros totales | 2,5 millones (adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible; el adaptador se publica en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`snow-globe.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las capas lineales de atencion y MLP del modelo base Solstice 62M, ademas de las capas de pixeles. El modelo base es un text-to-image de 62 millones de parametros orientado a pixel art de 32x32 pixeles. El LoRA solo encaja con los pesos d62-1211 del modelo base.

El entrenamiento partio de 239 sprites planos generados por el modelo base a partir de pies de foto simples. Cada sprite se amplio y se redibujo con Krea 2 usando el LoRA de pixel art del autor (image-to-image a fuerza 0,9), con un prompt que pedia una bola de nieve conteniendo una version diminuta de su pie de foto, y despues se releyo como imagen de 32x32. El LoRA se entreno sobre el sprite redibujado de cada par usando el pie de foto original (incluidas las palabras de color) con el trigger delante. Los sprites planos con los mismos pies de foto sin trigger constituyen el conjunto previo (prior). Se reservaron 24 pares para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo esta en el conjunto de entrenamiento.

La receta emplea AdamW con tasa de aprendizaje 2e-4, batch de 16, 1.500 pasos y espejado (mirroring) activado. La mitad de cada batch es el conjunto previo. Se guardo cada 250 pasos: la perdida de validacion en los pares reservados bajo de 0,1386 (modelo base) a 0,0880 a 250 pasos, 0,0846 a 750 y 0,0804 a 1.500. Los guardados de 750 y 1.500 pasos dibujan la misma bola de nieve; se eligio el de 750 pasos por inspeccion visual porque mantiene la nieve dentro del cristal a fuerzas mayores. Sobre 256 sprites ordinarios reservados sin trigger, su perdida es un 2,0% superior a la del modelo base. El muestreo de las imagenes de ejemplo uso 30 pasos Heun, guidance 4,0 y semillas 42 y 43.

## Capacidades

- Generacion text-to-image con estilo pixel art de 32x32 pixeles, heredada del modelo base Solstice 62M.
- Activacion mediante trigger: anteponer "snow globe" al pie de foto sella el sujeto dentro de una bola de nieve.
- Efecto de interruptor: la bola de nieve ya es completa a fuerza 0,5 y entre 0,5 y 1,0 el resultado es practico identico; por encima de 1,0 el cristal vira a lila y aparecen copos sueltos fuera de la cupula.
- Preservacion de colores del sujeto descritos en el prompt (manzana roja, pez azul, rana verde), mientras la cupula es siempre cristal azul palido sobre base marron.
- Consistencia de cupula, nieve y base entre generaciones, lo que permite crear conjuntos emparejados de adornos con distintos sujetos.
- Los prompts sin trigger se mantienen cercanos al modelo base.
- Compatibilidad con las variantes Regular y Turbo del modelo base (en Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza).
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Casos de uso

- Generacion de adornos navidenos en lote: anteponiendo "snow globe" a una lista de sujetos se obtiene un conjunto coherente de bolas de nieve con la misma cupula y base, ideal para colecciones de sprites o decoracion digital.
- Prototipado rapido de assets para videojuegos pixel art: el LoRA produce sprites de 32x32 listos para usar como objetos decorativos o coleccionables dentro de un juego.
- Creacion de tarjetas y felicitaciones personalizadas: cada usuario describe su sujeto (mascota, objeto, personaje) y obtiene una bola de nieve con sus colores, sin editar manualmente la imagen.
- Ilustracion de catalogo o merchandising: generar variantes de un mismo producto dentro de una bola de nieve para bocetos de tazas, postales o pegatinas.
- Experimentacion artistica y demos interactivas: la simplicidad del trigger ("snow globe, ...") permite construir una interfaz sencilla donde el usuario solo escribe el sujeto.
- Educacion y divulgacion sobre LoRA y difusion: el caso documenta con detalle el proceso de entrenamiento (datos sinteticos, conjunto previo, validacion), util como ejemplo didactico de ajuste fino de adaptadores.
- Generacion de conjuntos tematicos coherentes: al mantener fija la cupula y la base, se pueden producir series de sujetos distintos que se leen como una coleccion uniforme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos cuantitativos son las perdidas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion, modelo base | 0,1386 |
| Perdida de validacion, 250 pasos | 0,0880 |
| Perdida de validacion, 750 pasos (publicado) | 0,0846 |
| Perdida de validacion, 1.500 pasos | 0,0804 |
| Perdida en 256 sprites reservados sin trigger (vs. base) | +2,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU usando el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`), segun la model card.
- El codificador de texto por defecto esta restringido (gated); usar Prism 60M evita esa descarga y reduce el consumo de memoria.
- GPU recomendadas: no disponible de forma explicita; por el rango de VRAM (1,0-1,4 GB) cabe en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M con flags `--lora` y `--lora-strength`; integracion en ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponible.
- Muestreo de referencia: 30 pasos Heun, guidance 4,0.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables equivalentes en la informacion proporcionada. Como referencia estructural, el propio modelo base Solstice 62M Pixel Art (62M de parametros, licencia Apache 2.0) es la alternativa directa: sin el LoRA no genera bolas de nieve salvo en algunos sujetos (bota, silla, pez, arbol). El LoRA de pixel art de Krea 2 del mismo autor se uso como herramienta en el pipeline de datos, no como alternativa de inferencia.

## Limitaciones y advertencias

- Los sujetos pequenos pierden detalle: un escudo de caballero o un arco de arquero ocupan solo unos pocos pixeles dentro del cristal.
- Todo sujeto se dibuja pequeno (aproximadamente 12 a 16 pixeles) y de pie sobre un suelo de nieve blanco, lo que limita la fidelidad de detalles finos.
- Por encima de fuerza 1,0 el cristal vira a lila y aparecen copos sueltos fuera de la cupula; conviene mantenerse en el rango 0,5-1,0.
- El LoRA solo encaja con los pesos d62-1211 del modelo base; no es compatible con otras versiones.
- En las variantes Turbo el efecto puede ser mas intenso y requerir reducir la fuerza.
- El codificador de texto por defecto del modelo base esta restringido (gated); es necesario usar `--text-encoder prism-60m` o solicitar acceso.
- Los prompts sin trigger se mantienen cercanos al modelo base, pero el LoRA introduce una ligera degradacion (+2,0% de perdida) en sprites ordinarios sin trigger.
- No hay informacion sobre sesgos, alucinaciones o cobertura idiomatica del modelo base en la documentacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; no se indican restricciones adicionales.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-snow-globe-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
