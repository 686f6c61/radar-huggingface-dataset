# ThalisAI/solstice-festive-lights-lora

## Resumen

Solstice Festive Lights LoRA es un adaptador de bajo rango (LoRA) desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagenes pixel art Solstice 62M (release d62-1211). Su funcion es aplicar un estilo navideno concreto: al anteponer el disparador `festive lights` a cualquier caption, el sujeto representado aparece decorado con una cadena de luces de Navidad de colores (rojo, verde, amarillo y azul) sin alterar su forma ni su paleta original. Es, por tanto, un adaptador de estilo de uso muy especifico orientado a la generacion de sprites de 32x32 pixeles.

El adaptador tiene rango 16 y 2,5 millones de parametros, se distribuye en formato safetensors (fp32 y bf16) y se publica bajo licencia Apache 2.0. Solo es compatible con los pesos d62-1211 del modelo base, aunque tambien funciona sobre las variantes Turbo, donde el efecto puede resultar mas intenso y conviene reducir la fuerza.

Su relevancia actual es limitada pero clara dentro del ecosistema de generacion de pixel art: demuestra un flujo de trabajo de destilacion sintetica de estilo (redibujado de sprites propios con un modelo de imagen externo y reentrenamiento como LoRA) y ofrece un ejemplo reproducible de adaptador de estilo con configuracion de entrenamiento publicada. El repositorio ocupa 0,0 GB segun los metadatos, coherente con un adaptador de 2,5M de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M, text-to-image |
| Parametros totales | 2,5 millones (rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no se especifica ventana de texto) |
| Tipos de cuantizacion | fp32 y bf16 en los ficheros publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no se documenta; las captions de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`festive-lights.safetensors` en fp32 y `festive-lights.bf16.safetensors` en bf16) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211) |
| Pipeline | text-to-image |
| Version | d62-1211 (2026-12-15) |
| Tamano del repo | 0,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP, ademas de las capas de pixeles del modelo base. El entrenamiento se realizo con AdamW a tasa 2e-4, batch de 16 y 1.500 pasos, con mirroring activado. La mitad de cada batch corresponde al conjunto prior: los 239 sprites planos originales sin el disparador, con el objetivo de conservar el comportamiento del modelo base cuando no se usa la palabra clave.

Los datos de entrenamiento son sinteticos y derivados del propio modelo base: se generaron 239 sprites planos a partir de captions simples, se ampliaron y redibujaron con Krea 2 y el LoRA de pixel art del autor (image-to-image a fuerza 0,9), con el prompt de la caption decorada con una cadena de luces navidenas, y se volvieron a leer como imagenes de 32x32. El LoRA se entreno con el sprite redibujado de cada par bajo la caption plana (incluyendo las palabras de color) precedida del disparador; los sprites planos bajo las mismas captions sin disparador forman el conjunto prior. Se reservaron 23 pares para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo pertenece al conjunto de entrenamiento. La seleccion del checkpoint se hizo por perdida de validacion sobre los pares reservados: 0,2202 para el modelo base, 0,1907 a 250 pasos, 0,1837 a 750 pasos y entre 0,1828 y 0,1831 de 1.000 a 1.500 pasos; se eligio el save de 750 pasos por inspeccion visual, al mantenerse mas cerca del modelo base sin disparador.

## Capacidades

- Aplicacion de estilo: decora cualquier sujeto del caption con una cadena de bombillas rojo, verde, amarillo y azul.
- Preservacion de la forma y la paleta del sujeto: el sprite mantiene su pose, props y colores; las luces se enroscan alrededor del cuerpo, la hoja de una espada, la copa de un arbol o la panza de una tetera.
- Control por fuerza: a 0,75-1,0 se obtiene el efecto completo; a 0,5 la mayoria de sujetos ya llevan algunas bombillas; a 1,25 las bombillas se densifican y empiezan a tapar detalles pequenos.
- Sensibilidad a prompts sin disparador: sin `festive lights` el resultado se mantiene cercano al modelo base; con disparador pero sin LoRA solo aparecen algunos puntos de color en ciertos sujetos, sin cadenas de luces.
- Compatibilidad con el prefijo automatico de `generate.py`, que anade `pixel art, 32px, ` antes del prompt.
- Compatibilidad con variantes Turbo del modelo base (efecto potencialmente mas fuerte; se recomienda bajar la fuerza).
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de generacion de imagen.

## Casos de uso

- Generacion de sprites navidenos para videojuegos 2D: se usa el modelo base con el LoRA a fuerza 0,75-1,0 y captions del tipo `festive lights, <sujeto>, <pose>, <vista>` para obtener assets de 32x32 con decoracion festiva coherente con el resto del set, aprovechando que el sujeto conserva forma y colores.
- Creacion de packs de assets estacionales para tiendas de assets: el adaptador permite derivar una variante navidena de un catalogo de sprites existente sin redisenar cada pieza, manteniendo la coherencia de estilo pixel art entre sujetos.
- Prototipado rapido de decoraciones en escenas pixel art: para probar como queda un arbol, un escudo o una mascota con luces antes de invertir trabajo manual, con control de densidad mediante la fuerza del LoRA.
- Ilustraciones y tarjetas navidenas de baja resolucion: con `--text-encoder prism-60m` el flujo completo cabe en 1,0 a 1,4 GB de VRAM, lo que permite generar variantes en equipos modestos o en entornos de CI para previsualizaciones.
- Flujos en ComfyUI con nodos de pixel art: el LoRA se carga con el nodo LoRA de Pixel Art Nodes y se combina con el resto de LoRAs del mismo modelo base para composiciones de estilo encadenadas.
- Investigacion sobre destilacion sintetica de estilo: el repositorio documenta datos, receta (rango, optimizador, pasos, validacion por perdida) y criterio de seleccion, lo que sirve como referencia reproducible para entrenar adaptadores de estilo con pares generados por un modelo externo.
- Evaluacion comparativa de LoRAs de estilo: el LoRA Atlas del autor permite explorar adaptadores del mismo modelo base, y este sirve como caso de estudio de control por fuerza y de comportamiento con y sin disparador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de evaluacion es la perdida de validacion sobre 23 pares reservados:

| Checkpoint | Perdida de validacion |
|---|---|
| Modelo base | 0,2202 |
| 250 pasos | 0,1907 |
| 750 pasos (elegido) | 0,1837 |
| 1.000-1.500 pasos | 0,1828-0,1831 |

## Requisitos de hardware

- VRAM estimada: con el text encoder gated por defecto no se documenta cifra; usando `--text-encoder prism-60m` (Solstice Prism 60M) el flujo completo se ejecuta en 1,0 a 1,4 GB de GPU.
- GPU recomendadas: no se especifican modelos concretos. Por la memoria requerida (1,0-1,4 GB con Prism 60M), cabe en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, incluida la gama integrada compatible con PyTorch.
- Cabe en consumer GPU: si, con el text encoder Prism 60M; el repo del LoRA ocupa 0,0 GB y los pesos del adaptador suman 2,5 millones de parametros.
- Opciones de despliegue: `generate.py` del repo de Solstice 62M con `--lora` y `--lora-strength`; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un flujo text-to-image de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados de otros adaptadores de estilo del mismo modelo base ni de modelos comparables. El unico contexto es que existen otros LoRAs para Solstice 62M listados en Hugging Face bajo la etiqueta `base_model:adapter:ThalisAI/solstice-62m-pixel-art`, pero no se detallan sus especificaciones ni rendimiento.

## Limitaciones y advertencias

- El LoRA esta ajustado exclusivamente a los pesos d62-1211 del modelo base; no funciona con otras releases salvo las variantes Turbo, donde el efecto puede sobrepasar y hay que bajar la fuerza.
- A fuerza 1,25 o superior las bombillas se densifican y cubren detalles pequenos del sujeto.
- El cable que une las bombillas solo se sugiere a 32 pixeles: se lee como una cadena de pixeles de color, con una linea oscura entre ellos solo en sujetos grandes.
- Los colores provienen del caption y el sujeto conserva su paleta; las bombillas funcionan mejor sobre sujetos lisos y peor sobre sujetos con mucho detalle.
- Los prompts sin el disparador se mantienen cerca del base, pero no se garantiza ausencia total de cambios; conviene validar en produccion.
- El entrenamiento se hizo con captions en ingles y no se documentan idiomas soportados; se recomienda usar prompts en ingles.
- Datos de entrenamiento sinteticos generados con Krea 2 y un LoRA externo: posibles sesgos y artefactos heredados de ese pipeline, no evaluados en la model card.
- Riesgo de alucinacion y de artefactos propios de modelos text-to-image de baja resolucion; no hay evaluacion cuantitativa de calidad fuera de la perdida de validacion.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribucion y aviso de cambios; el modelo base se distribuye bajo su propia licencia, que debe verificarse (no disponible en la informacion proporcionada).
- El text encoder por defecto es gated; para evitarlo hay que indicar `--text-encoder prism-60m`.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia comunitaria de calidad en produccion.

## Enlaces

- Repositorio del LoRA: https://huggingface.co/ThalisAI/solstice-festive-lights-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=festive-lights
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRAs para el modelo base: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
