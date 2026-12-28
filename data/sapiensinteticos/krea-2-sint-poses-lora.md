# Sapiensinteticos/Krea-2-Sint-Poses-LoRA

## Resumen

Krea-2-Sint-Poses-LoRA es un conjunto de tres adaptadores LoRA para el modelo de difusion de texto a imagen Krea-2-Turbo, publicado por Sapiensinteticos. Cada adaptador ensena al modelo base una unica pose corporal de ejecucion dificil: acostado boca abajo con la barbilla apoyada en las manos, aterrizaje de superheroe con una rodilla en el suelo y estiramiento sentado con las piernas abiertas. El modelo resuelve el problema de que Krea-2-Turbo falla al representar poses complejas cuando se describen solo con texto.

Los LoRA no aportan identidad ni escenario: el prompt del usuario conserva el personaje, la ropa, el estilo y el entorno, y el adaptador anade unicamente la configuracion corporal. Se distribuyen como archivos `.safetensors` de 218 MB compatibles con diffusers y ComfyUI, y se activan con palabras disparadoras especificas (`sintpose_debrucos`, `sintpose_pouso` y `sintpose_alongamento`). La licencia es `sint-fyi-model-license`, una licencia propia del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion de texto a imagen (Krea-2-Turbo) |
| Parametros totales | no disponible (peso de cada adaptador: 218 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | sint-fyi-model-license |
| Formato de pesos | safetensors (LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado sobre el modelo base krea/Krea-2-Turbo, segun la relacion `adapter` declarada en la model card. No se publica informacion sobre el metodo de entrenamiento, el dataset, el numero de pasos, la tasa de aprendizaje ni si hubo tecnicas de alineacion como RLHF o DPO.

La innovacion practica del modelo es la separacion estricta entre pose y contenido: cada archivo cubre una unica pose y se activa con una palabra disparadora. La model card recomienda usar fuerza 1,0, 10 pasos de inferencia, CFG 1, muestreador euler simple y resolucion 1536x1024 para poses anchas. Tambien indica que no deben anadirse palabras descriptivas de la pose en el prompt, porque compiten con la palabra disparadora.

## Capacidades

- Generacion de imagenes de texto a imagen mediante adaptadores LoRA sobre Krea-2-Turbo.
- Tres poses especificas: `sintpose_debrucos` (tumbado boca abajo, barbilla en las manos, espinillas levantadas), `sintpose_pouso` (aterrizaje de superheroe, una rodilla en el suelo, un puno en el suelo y el otro brazo hacia atras) y `sintpose_alongamento` (sentado con piernas rectas y abiertas, inclinado lateralmente sobre una pierna).
- Compatible con acabados fotografico, anime, 3D y comic.
- Apto para un personaje por imagen.
- Soporte de union con el modelo base en diffusers y ComfyUI.
- No ofrece generacion de texto, codigo, tool calling ni capacidades agenticas: es un modelo puramente de imagen.

## Casos de uso

- Ilustracion de personajes en poses dinamicas de accion: usar `sintpose_pouso` para escenas de superheroes o guerreros aterrizando, manteniendo el diseno del personaje en el prompt y cambiando solo el entorno.
- Editorial y moda: generar figuras humanas en posturas de estiramiento o yoga con `sintpose_alongamento`, util para maquetas de articulos, libros o catalogos.
- Diseno de personajes para videojuegos: crear variantes de un mismo personaje en poses concretas para hojas de referencia (model sheets) con el mismo estilo visual.
- Concept art de fantasia: representar guerreros, elfos u orcos tumbados en escenarios, usando `sintpose_debrucos` sin tener que describir la anatomia de la pose.
- Prototipado rapido en ComfyUI: integrar los archivos en `models/loras` y encadenar prompts con el disparador para generar lotes de pruebas de direccion artistica.
- Doblaje y localizacion visual de estilos: cambiar el acabado (foto, anime, 3D, comic) mientras se conserva la misma pose gracias a la independencia entre adaptador y prompt.
- Generacion editorial de escenas dramaticas: escenas nocturnas, lluvia o interiores donde la pose exacta es critica para la composicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 218 MB por archivo; el requisito real de VRAM depende del modelo base Krea-2-Turbo, cuyo tamano no se detalla en la informacion disponible.
- No hay datos publicados sobre GPUs recomendadas, VRAM minima ni compatibilidad con GPU de consumo.
- Opciones de despliegue: diffusers (libreria declarada), ComfyUI colocando el archivo en `models/loras` y generacion online mediante Civitai o AItag Connect.
- No se dispone de datos de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La categoria (LoRA de pose especifica sobre un modelo de difusion) es comun, pero no se han facilitado datos de alternativas concretas.

## Limitaciones y advertencias

- La model card limita el uso a un personaje por imagen.
- Las palabras descriptivas de la pose en el prompt interfieren con el disparador; deben omitirse.
- La fuerza recomendada es 1,0; otros valores pueden degradar la fidelidad de la pose.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni comportamiento en idiomas distintos del ingles (los idiomas figuran como no disponibles).
- La licencia `sint-fyi-model-license` es propia y su texto completo esta en `LICENSE.md`; deben revisarse las restricciones de uso comercial antes de integrarlo en produccion.
- El modelo hereda las limitaciones del modelo base Krea-2-Turbo.
- No se garantiza que las poses funcionen con prompts muy largos o muy especificos sin ajustar la fuerza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Poses-LoRA
- Pagina en Civitai: https://civitai.com/models/3069226
- AItag Connect (recipe): https://www.aitag.app/connect/krea-2-sint-poses
- Licencia: LICENSE.md dentro del repositorio de Hugging Face.
