# ThalisAI/solstice-white-outline-lora

## Resumen

Solstice White Outline LoRA es un adaptador de estilo (LoRA) para el modelo generativo de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es anadir un borde blanco limpio alrededor de los sprites generados, con un efecto de pegatina, sin alterar los colores, el sombreado ni el contorno oscuro del sprite original. El adaptador se activa anteponiendo la frase `white outline` al pie de foto (caption) que se pasa al modelo.

El LoRA tiene rango 16 y 2,5 millones de parametros en precision fp32, y se distribuye en formato safetensors compatible con el flujo de generacion del modelo base Solstice 62M (release d62-1211). Esta disenado para cargarse con el nodo LoRA de Pixel Art Nodes en ComfyUI o mediante el script `generate.py` del repositorio base.

Es relevante porque demuestra un caso de uso muy concreto y controlable de adaptacion de estilo en modelos de difusion pequenos: el efecto solo se dispara con el token de activacion y, sin el, los prompts no relacionados apenas se ven afectados, lo que permite mantener el LoRA cargado en produccion sin degradar otras generaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M de text-to-image |
| Parametros totales | 2,5 millones (rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos en fp32 |
| Idiomas soportados | No disponible (el modelo es text-to-image, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`white-outline.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno con AdamW a una tasa de aprendizaje de 2e-4, batch de 16 y 750 pasos (guardado intermedio de una ejecucion de 1.500 pasos), con mirroring activado. El conjunto de datos se construyo a partir de los propios sprites del modelo base: 253 sujetos dibujados desde captions simples, a los que se les anadio un anillo blanco de un pixel por fuera del contorno mediante una edicion de imagen exacta. Se descartaron los sprites que tocaban el borde del marco por falta de espacio para el anillo, quedando 233 pares. De ellos, 23 se reservaron para validacion.

La receta incluye un conjunto previo (prior set) que ocupa la mitad de cada batch: los 233 sprites planos sin el token de activacion, bajo los mismos captions sin `white outline`. Esto explica que los prompts sin el disparador queden practicamente intactos. La perdida de validacion en los pares reservados bajo de 0,1993 (modelo base) a 0,1371 en el paso 750. Entre los guardados de 750 y 1.500 pasos, el de 750 se publico porque altera menos los prompts sin disparador. El LoRA solo encaja con los pesos d62-1211 del modelo base.

## Capacidades

- Generacion de sprites de pixel art con borde blanco tipo pegatina al anteponer `white outline` al caption.
- Efecto controlable por fuerza: a 1.0 se obtiene el estilo completo; fuerzas menores reducen la intensidad del anillo.
- El anillo sigue de cerca el contorno del sujeto, incluidos huecos entre patas y alrededor de objetos sostenidos.
- El sprite interior (colores, sombreado y contorno oscuro) permanece igual al del modelo base, aunque la pose puede variar ligeramente con la misma semilla.
- Compatibilidad con el modelo base Regular y con los modelos Turbo, donde el efecto puede ser mas fuerte y conviene bajar la fuerza.
- Los prompts sin el token de activacion no se ven afectados de forma apreciable, por lo que el LoRA puede permanecer cargado para otras generaciones.
- No dispone de capacidades de lenguaje, tool calling, agentes ni multilingues: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Generacion de sprites tipo pegatina para juegos: anteponiendo `white outline` a cualquier caption se obtienen sprites con borde blanco listo para usar como icono o sticker en interfaces y tiendas.
- Creacion de assets para catálogos de stickers y emojis: el efecto de borde blanco es exactamente el que se necesita para separar el sprite del fondo en packs comerciales.
- Prototipado rapido de personajes en pipelines de pixel art: manteniendo el LoRA cargado y usando el token solo en los prompts que lo requieran, se pueden generar tanto sprites con borde como sin el en la misma sesion.
- Integracion en ComfyUI para artistas: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se conecta al flujo de generacion del modelo base sin cambiar el pipeline.
- Generacion de iconos y miniaturas para documentacion o README: el borde blanco mejora la legibilidad de sprites pequenos sobre fondos oscuros o variados.
- Experimentacion con control de estilo en modelos de difusion pequenos: sirve como caso de estudio reproducible para investigar como un token de activacion y un prior set permiten anadir un efecto sin degradar el comportamiento base.
- Produccion de variantes de un mismo sujeto con y sin borde: al no requerir recarga del modelo, se pueden generar dos versiones del mismo sprite cambiando solo el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de evaluacion es la perdida de validacion en los pares reservados: 0,1993 para el modelo base frente a 0,1371 en el paso 750 del LoRA.

## Requisitos de hardware

- VRAM estimada: el modelo base con el text encoder opcional Solstice Prism 60M puede ejecutarse en 1,0 a 1,4 GB de GPU; el LoRA anade 2,5 millones de parametros en fp32, un coste despreciable.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente para la configuracion con `--text-encoder prism-60m`; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, gracias al tamano reducido del modelo base (62M) y al text encoder ligero opcional.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M con los flags `--lora` y `--lora-strength`; nodo LoRA de Pixel Art Nodes en ComfyUI.
- Latencia y throughput: no disponibles. La generacion de las imagenes de muestra uso 30 pasos Heun con guidance 4.0 y semillas 42 y 43.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros adaptadores LoRA comparables para el mismo modelo base ni de modelos de pixel art alternativos con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- El efecto del anillo aparece de forma gradual segun el sujeto: aproximadamente la mitad de los sujetos lo muestran a fuerza 0.5 y todos a 0.75-1.0 en las semillas evaluadas (42 y 43).
- En los modelos Turbo el efecto puede ser mas fuerte de lo deseado; se recomienda reducir la fuerza si se sobrepasa.
- La pose del sprite puede variar ligeramente con la misma semilla respecto al modelo base.
- El modelo base, sin el LoRA, puede volver blancos o palidos algunos sujetos solo por las palabras `white outline`, aunque no dibuja el anillo.
- El entrenamiento excluyo los sprites que tocan el borde del marco, por lo que el comportamiento en sujetos que ocupan todo el encuadre no esta cubierto.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribucion y las condiciones de la licencia.
- Al ser un modelo de generacion de imagen, no dispone de capacidades de texto, razonamiento ni multilingues; no debe evaluarse como modelo de lenguaje.
- No se han publicado benchmarks estandar, por lo que la evaluacion cualitativa se limita a las imagenes de muestra del repositorio.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-white-outline-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder opcional Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
