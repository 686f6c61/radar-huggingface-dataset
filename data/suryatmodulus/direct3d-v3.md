# suryatmodulus/Direct3D-v3

## Resumen

Direct3D-v3 es un modelo de difusion para reconstruccion 3D a partir de una sola imagen (image-to-3D), desarrollado por el usuario wushuang98 y reempaquetado aqui por suryatmodulus en formato de archivo unico para ComfyUI. El repositorio original se distribuye bajo licencia MIT y emplea como codificador visual DINOv3 ViT-H/16+, cuyos pesos estan sujetos a la licencia propia de DINOv3 de Meta. La version aqui publicada no introduce cambios en los pesos: es un repackaging orientado a simplificar el despliegue dentro de ComfyUI.

El modelo se ofrece en tres resoluciones de generacion (512, 1024 y 1536) y en dos familias de pesos: la version base en fp16 y la version 1.1 en bf16, cada una acompanada de una variante cuantizada a int8 con "convrot". El repositorio ocupa 27,1 GB e incluye los 12 safetensors de difusion mas el checkpoint del codificador DINOv3. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica en un modelo de difusion) ni los idiomas soportados.

La relevancia de este modelo radica en su integracion directa en pipelines de generacion 3D dentro de ComfyUI, un ecosistema muy extendido entre artistas tecnicos y desarrolladores que necesitan prototipar assets 3D a partir de referencias 2D sin salir del grafo de nodos. Al ser un repackaging, su valor practico esta en la disponibilidad de variantes cuantizadas listas para usar y en la organizacion de ficheros por resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion para image-to-3D (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion) |
| Tipos de cuantizacion | fp16, bf16 (v1.1), int8 con convrot |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos de difusion); DINOv3 License para el codificador visual |
| Formato de pesos | safetensors (archivo unico para ComfyUI) |
| Resoluciones de generacion | 512, 1024, 1536 |
| Variantes incluidas | base (fp16/int8) y v1.1 (bf16/int8) |
| Codificador visual | DINOv3 ViT-H/16+ (dino_v3_vit_h_bf16.safetensors) |
| Tamano del repositorio | 27,1 GB |

## Arquitectura y entrenamiento

No se dispone de informacion publica en la model card sobre la arquitectura interna del modelo de difusion (tipo de backbone, numero de parametros, mecanismo de atencion ni estrategia de representacion 3D). Lo unico documentado es que se trata de un pipeline image-to-3D que utiliza DINOv3 ViT-H/16+ como extractor de caracteristicas visuales, un ViT de gran tamano preentrenado por Meta con el dataset LVD-1689M. La combinacion de un codificador visual de ese calibre con un modelo de difusion sugiere un esquema de condicionamiento por imagen de referencia para generar la representacion 3D.

Tampoco se detallan los datos de entrenamiento (numero de tokens o imagenes, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas como decodificacion especulativa. La distincion entre la version base y la version 1.1 (esta ultima en bf16) indica al menos una iteracion de mejora, pero la model card no describe que cambios introduce. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa.

## Capacidades

- Generacion de geometria 3D a partir de una unica imagen de entrada (image-to-3D).
- Soporte de tres resoluciones de salida: 512, 1024 y 1536.
- Integracion nativa con ComfyUI mediante archivos de difusion en formato unico.
- Variantes cuantizadas int8 (convrot) para reducir huella de memoria en GPU.
- Uso de DINOv3 ViT-H/16+ como codificador visual para el condicionamiento por imagen.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision general, audio ni modo thinking.
- No se documenta soporte multilingue (no aplica a la tarea).

## Casos de uso

- Prototipado rapido de assets 3D en ComfyUI: un artista tecnico puede cargar una imagen de referencia y obtener una malla o representacion 3D dentro del mismo grafo de nodos, acelerando la iteracion conceptual antes de modelar en herramientas DCC.
- Generacion de props para videojuegos indie: a partir de concept art 2D se obtienen borradores 3D que sirven como base para retopologia y texturizado, reduciendo el tiempo inicial de modelado.
- Previsualizacion en comercio electronico: convertir fotos de producto en vistas 3D aproximadas para fichas interactivas, usando la resolucion 1024 como compromiso entre calidad y coste.
- Reconstruccion para escaneo y patrimonio: digitalizacion preliminar de objetos fisicos a partir de una sola fotografia cuando no es posible un escaneo fotogrametrico completo, como paso previo a un refinamiento manual.
- Generacion de variantes en pipelines por lotes: la variante int8 permite procesar lotes de imagenes con menor VRAM, util para catalogos o datasets de entrenamiento sintetico.
- Integracion en herramientas de diseno 3D asistido: plugins o scripts que llamen al modelo para sugerir geometria base a partir de bocetos, con la resolucion 512 para respuestas rapidas y 1536 para salidas finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el repositorio completo ocupa 27,1 GB y el codificador DINOv3 ViT-H/16+ en bf16 es un componente pesado; la variante int8 reduce la huella frente a fp16/bf16, pero no se publican cifras exactas de VRAM en inferencia.
- GPU recomendadas: no especificadas por el autor. Por el tamano del codificador y de los safetensors, se requiere una GPU con memoria abundante; no hay datos para confirmar que quepa en GPUs de consumo.
- GPU de consumo: no confirmado. La existencia de variantes int8 sugiere que el autor busca viabilidad en hardware mas modesto, pero no se documenta.
- Opciones de despliegue: ComfyUI (soporte nativo mediante la carpeta `models/diffusion_models` y `models/clip_vision`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (image-to-3D) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de calidad; se desconoce el comportamiento ante imagenes fuera de distribucion.
- Riesgo de alucinacion geometrica: al generar 3D desde una sola vista, las partes no visibles del objeto se infieren y pueden no corresponder con la realidad.
- No se especifican idiomas ni limitaciones linguisticas (la tarea no es textual, pero no hay datos).
- Licencia: los pesos de difusion son MIT, pero el codificador DINOv3 esta bajo la DINOv3 License de Meta, que impone condiciones adicionales; es imprescindible revisarla antes de un uso comercial.
- Este repositorio es un reempaquetado de terceros (suryatmodulus) del modelo original de wushuang98; no hay garantia de que los pesos coincidan bit a bit con el original ni de mantenimiento futuro.
- No se documentan requisitos minimos de VRAM ni latencias, lo que dificulta planificar un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face (repackaging): https://huggingface.co/suryatmodulus/Direct3D-v3
- Repositorio original del modelo: https://huggingface.co/wushuang98/Direct3D-V3
- Codificador visual DINOv3: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Texto de la licencia MIT: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/mit.md
