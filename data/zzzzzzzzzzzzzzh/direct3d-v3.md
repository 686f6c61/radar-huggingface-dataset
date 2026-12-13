# zzzzzzzzzzzzzzh/Direct3D-v3

## Resumen

Direct3D-v3 es un modelo de difusion para reconstruccion 3D a partir de una sola imagen (image-to-3D), desarrollado originalmente por el autor wushuang98. Esta ficha concreta corresponde a un reempaquetado de los pesos originales en formato de archivo unico para ComfyUI, publicado por el usuario zzzzzzzzzzzzzzh. El modelo genera geometria y apariencia 3D a partir de una imagen de entrada, una tarea relevante para pipelines de contenido 3D, prototipado y videojuegos.

El repositorio incluye variantes a tres resoluciones de salida (512, 1024 y 1536) en dos versiones (v3 y v3.1), cada una en precision fp16 o bf16 y en cuantizacion int8 con rotacion de convoluciones. Tambien se distribuye el codificador visual DINOv3 ViT-H que el modelo utiliza como extractor de caracteristicas de la imagen de entrada.

La relevancia de este reempaquetado es practica: permite cargar el modelo directamente en ComfyUI sin necesidad de convertir pesos ni gestionar la arquitectura original, con opciones de cuantizacion que reducen el consumo de VRAM. La licencia es MIT, lo que facilita su uso comercial, si bien el componente DINOv3 tiene su propia licencia de Meta que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para image-to-3D (detalles de la red no disponibles); usa DINOv3 ViT-H/16+ como codificador de imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16, bf16 e int8 con rotacion de convoluciones (int8_convrot) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT (pesos originales); DINOv3 bajo DINOv3 License de Meta |
| Formato de pesos | safetensors (archivo unico para ComfyUI) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo de difusion mas alla de su naturaleza image-to-3D. Por los archivos distribuidos se deduce que emplea un codificador visual DINOv3 ViT-H/16+ preentrenado (variante con adaptacion de bajo rango, segun el sufijo "plus") para extraer caracteristicas de la imagen de entrada, y un modulo de difusion que genera la representacion 3D. Existen variantes a resoluciones de 512, 1024 y 1536, lo que sugiere que la resolucion del volumen o malla generada es configurable.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del proceso de difusion. La version 3.1 incorpora pesos en bf16 ademas de fp16, lo que apunta a una revision de entrenamiento o de precision numerica respecto a v3.

## Capacidades

- Reconstruccion 3D a partir de una unica imagen (image-to-3D).
- Generacion de geometria y apariencia a resoluciones de 512, 1024 y 1536.
- Dos versiones de pesos (v3 y v3.1) con precision fp16/bf16 e int8.
- Integracion nativa con ComfyUI mediante archivos de modelo en formato unico.
- Extraccion de caracteristicas de imagen mediante DINOv3 ViT-H/16+.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo puramente visual-generativo 3D.

## Casos de uso

- Prototipado rapido de assets 3D: a partir de un concepto 2D se obtiene una malla o representacion 3D inicial para iterar en herramientas de modelado, gracias a la variante de 512 para pruebas rapidas y 1536 para mayor detalle.
- Pipeline de contenido para videojuegos: generar borradores de props y personajes desde arte conceptual, reduciendo el tiempo de modelado manual antes del retopologizado.
- E-commerce y visualizacion de producto: convertir fotografias de producto en modelos 3D para visores web o configuradores, usando la variante de 1024 como compromiso entre calidad y coste.
- Realidad aumentada y virtual: crear modelos 3D ligeros a partir de fotos para escenas AR/VR, donde la cuantizacion int8 permite desplegar en hardware con VRAM limitada.
- Flujos creativos en ComfyUI: integrar el nodo image-to-3D en grafos existentes de generacion de imagen para encadenar texto-a-imagen y luego imagen-a-3D sin salir de la interfaz.
- Investigacion en reconstruction 3D: usar las distintas resoluciones y precisiones como linea base reproducible para comparar metodos de image-to-3D, dado que los pesos estan disponibles en safetensors.
- Generacion de assets para impresion 3D: obtener geometria inicial desde una foto que luego se repare y prepare en software de slicing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 27,1 GB en total, incluyendo todas las variantes; cada archivo individual pesa una fraccion de ese total. Las variantes int8_convrot reducen el consumo frente a fp16/bf16.
- GPU recomendadas: no disponible. Por el tamano de los pesos y la presencia de DINOv3 ViT-H, se requiere una GPU con VRAM suficiente para cargar el archivo elegido; las variantes de 512 e int8 son las mas ligeras.
- Compatibilidad con GPU de consumo: probable en las variantes de 512 e int8 en GPUs con 16-24 GB, aunque no hay confirmacion oficial.
- Opciones de despliegue: ComfyUI (soporte nativo mediante los archivos en `models/diffusion_models/` y `models/clip_vision/`); otros runners no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resoluciones | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|
| Direct3D-v3 (este repo) | image-to-3D por difusion | 512, 1024, 1536 | MIT (DINOv3 aparte) | safetensors para ComfyUI | Hugging Face |
| wushuang98/Direct3D-V3 (original) | image-to-3D por difusion | 512, 1024, 1536 | MIT | pesos originales | Hugging Face |
| Otros modelos image-to-3D | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un reempaquetado de pesos, no un modelo entrenado por el autor del repositorio; los meritos y posibles defectos corresponden al modelo original.
- No hay informacion sobre sesgos, tasa de alucinacion geometrica ni calidad de reconstruccion en categorias de objetos concretas.
- La calidad de la reconstruccion 3D dependera de la imagen de entrada; no se documentan limitaciones al respecto.
- La licencia MIT cubre los pesos de Direct3D, pero el codificador DINOv3 incluido se rige por la DINOv3 License de Meta, con posibles restricciones adicionales para uso comercial. Es necesario revisar ambas licencias antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre la integridad o el comportamiento de estos archivos.
- No se documentan requisitos minimos de VRAM ni compatibilidad con versiones concretas de ComfyUI.
- El campo "idiomas" no aplica; no debe interpretarse como soporte multilingue.

## Enlaces

- Repositorio de este reempaquetado: https://huggingface.co/zzzzzzzzzzzzzzh/Direct3D-v3
- Modelo original: https://huggingface.co/wushuang98/Direct3D-V3
- Codificador DINOv3 ViT-H/16+: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Licencia MIT: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/mit.md
