# ThalisAI/solstice-desert-landscape-lora

## Resumen

Solstice Desert Landscape LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es convertir cualquier sprite generado por el modelo base en una escena completa de desierto: dunas de arena, cactus saguaro y matorral bajo un cielo azul o naranja, manteniendo el sujeto centrado con su forma y colores originales. Se activa anteponiendo la expresion "desert landscape" al pie de foto (caption).

El adaptador tiene rango 16 y 2,51 millones de parametros en fp32 (con variante bf16 de la mitad de tamano), y funciona sobre las versiones Regular y Turbo de Solstice 62M, asi como con los tres codificadores de texto soportados por el modelo base: Prism 60M, Prism 140M y T5Gemma 2B. Es relevante para creadores de sprites y fondos pixel art que necesiten escenas de desierto coherentes sin entrenar un modelo desde cero.

La version actual es d62-1224 (30 de diciembre de 2026), compatible exclusivamente con los pesos 1.0 de Solstice 62M; la version beta para d62-1211 se conserva en el subdirectorio `d62-1211/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,51 M (rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (archivo principal), bf16 (variante `desert-landscape.bf16.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 acoplado al modelo base Solstice 62M (release d62-1224, 1.0). Funciona con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B, lo que permite usarlo tanto en la configuracion Turbo de 20 pasos (Prism 60M) como en la configuracion Regular de mayor calidad (T5Gemma 2B). Las imagenes de salida son mosaicos opacos de 32x32 pixeles que ocupan la totalidad del tile.

Los datos de entrenamiento proceden del propio conjunto prior publico del modelo base 1.0 (ThalisAI/solstice-prior-d62-1224-dataset): sprites del modelo base redibujados por un modelo de imagen para anadir el fondo desierto. La version beta se entreno con sprites planos generados desde captions por el modelo beta. No se documenta el numero de pasos totales ni la composicion exacta del dataset mas alla de esta descripcion. Los archivos solo son compatibles con los pesos d62-1224 (1.0); los de `d62-1211/` corresponden a la beta.

## Capacidades

- Generacion text-to-image en estilo pixel art a 32x32 con escena de desierto completa (dunas, cactus, matorral, cielo azul o naranja).
- Control de intensidad del efecto mediante `--lora-strength` entre 0,5 y 1,0.
- Composicion de escena manteniendo el sujeto centrado, con el mismo tamano y colores que sin el LoRA.
- Compatibilidad con los tres codificadores de texto de Solstice 62M (Prism 60M, Prism 140M y T5Gemma 2B).
- Funcionamiento sobre modelos Regular y Turbo; en Turbo el efecto puede ser mas intenso y requiere bajar la intensidad.
- Integracion con ComfyUI medianto el nodo LoRA de Pixel Art Nodes.
- Sin tool calling, sin modo thinking, sin vision ni audio: es un adaptador generativo de imagen.

## Casos de uso

- Produccion de sprites con fondo para juegos 2D: anteponiendo "desert landscape" al caption habitual se obtiene un tile de 32x32 completamente opaco con el personaje sobre un fondo de desierto, listo para usarse como tarjeta de escena o icono con fondo.
- Generacion de fondos de pantalla de niveles: el LoRA anade cielo, arena y a menudo cactus tras el sujeto, adecuado para tiles de transicion en mapas deserticos sin modelar el fondo por separado.
- Creacion rapida de variantes tematicas de un mismo sprite: al mantener semilla y caption, cambiar de LoRA de estilo permite explorar escenarios (desierto, otros estilos) sin rediseñar el sprite.
- Prototipado de arte para juegos indie: con el modelo Turbo de 20 pasos y Prism 60M el coste de inferencia es bajo, adecuado para iterar paletas y composiciones antes del arte final.
- Catalogos y posters de personajes: los tiles opacos con escena integrada funcionan como iconos o tarjetas de personaje en interfaces y promociones.
- Pruebas de coherencia estilistica en datasets: evaluar con semillas fijas (42, 43) como varia el fondo segun sujeto y semilla antes de fijar un set de arte para un proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 2,51 M de parametros en fp32 (unos 10 MB) o la mitad en bf16; la mayoria de la VRAM la consume el modelo base Solstice 62M y el codificador de texto elegido (Prism 60M, Prism 140M o T5Gemma 2B), cuyos requisitos exactos no se detallan.
- GPU recomendadas: no disponible; por el tamano del modelo base (62M) es esperable que funcione en GPUs consumer, aunque no se especifica.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M (configuracion Turbo 20 pasos con Prism 60M o Regular con T5Gemma 2B) y ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles; la configuracion Turbo usa 20 pasos frente a la Regular, que es mas lenta.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Desert Landscape LoRA | LoRA (rango 16) | 2,51 M | no disponible | Apache 2.0 | Hugging Face (ThalisAI) |
| Solstice 62M | Modelo base text-to-image | 62 M | no disponible | no disponible | Hugging Face (ThalisAI) |
| Otros LoRA de Solstice 62M | LoRA de estilo | no disponible | no disponible | no disponible | Hugging Face (base_model:adapter:ThalisAI/solstice-62m-pixel-art) |

No se dispone de datos de rendimiento ni de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- A intensidad 1,0 el sprite es un tile completamente opaco: no produce fondo transparente ni recorte (cut-out).
- A intensidad 0,75 algunos sujetos solo reciben una franja de arena o quedan sin escena (por ejemplo, el arbol y la silla en la semilla 43); a 0,5 la escena es parcial.
- Partes finas o verdes (capa y arco del arquero, respaldo de la silla) pueden fundirse con cactus y dunas.
- Sin la palabra de activacion "desert landscape" el resultado se mantiene proximo al modelo base; usar solo la activacion sin el LoRA tine algunos detalles de color arena e no dibuja escena.
- Los archivos solo encajan con los pesos d62-1224 (1.0); usar los de `d62-1211/` con la beta.
- En los modelos Turbo el efecto puede amplificarse y sobreactuar: conviene reducir la intensidad.
- T5Gemma 2B es una descarga con control de acceso (gated), lo que afecta a la configuracion Regular de calidad maxima.
- No hay datos sobre idiomas, sesgos ni resultados de evaluacion; la licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base.
- No se han publicado benchmarks; no es posible cuantificar la calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-desert-landscape-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset prior del modelo base: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=desert-landscape
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
