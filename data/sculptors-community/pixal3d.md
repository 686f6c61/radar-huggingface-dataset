# sculptors-community/Pixal3D

## Resumen

Pixal3D es un modelo de generacion 3D a partir de una sola imagen que produce una malla con texturas PBR alineada pixel a pixel con la imagen de entrada. El modelo original lo desarrolla TencentARC y esta disponible en el repositorio TencentARC/Pixal3D; el repositorio sculptors-community/Pixal3D es una conversion del layout de pesos original al formato de pipeline de la libreria sculptors, no un modelo nuevo. La conversion reorganiza los pesos en subcarpetas por componente y anade un indice sculptors_index.json que las nombra.

El modelo se compone de varios transformadores de flujo (structure_transformer, shape_transformer_512, shape_transformer_1024, texture_transformer_1024) junto con decodificadores especificos para estructura, forma y textura, y un upsampler NAF para caracteristicas. La condicion de entrada se obtiene mediante DINOv3 (facebook/dinov3-vitl16-pretrain-lvd1689m), que no se incluye en el repositorio por su licencia gated y se descarga por separado desde el Hub.

Es relevante para desarrolladores que necesitan reconstruccion 3D texturizada a partir de una unica imagen con fidelidad pixel a pixel, con pesos liberados bajo licencia MIT y un pipeline de inferencia reproducible en la libreria sculptors. El repositorio ocupa 24 GB y esta pensado para ejecucion en GPU, con soporte de offload a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformadores de flujo (structure, shape 512/1024, texture 1024) con decodificadores dedicados y upsampler NAF |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se cargan en bfloat16 (bloques de los flow transformers) y float16 (decodificadores), con opcion de float32 |
| Idiomas soportados | no disponible (modelo imagen-a-3D, sin interfaz de texto) |
| Licencia | MIT (pesos originales y conversion); NAF bajo Apache-2.0; DINOv3 bajo licencia propia |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de generacion 3D condicionada por imagen basada en transformadores de flujo. Se distinguen tres etapas: una estructura (structure_transformer mas structure_decoder), una forma a dos resoluciones (shape_transformer_512 y shape_transformer_1024 con shape_decoder) y una textura (texture_transformer_1024 con texture_decoder). Un upsampler NAF eleva las caracteristicas intermedias. La condicion visual proviene de un codificador DINOv3 ViT-L/16 preentrenado, que el pipeline carga desde el repositorio gated de Meta.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El articulo asociado es "Pixal3D: Pixel-Aligned 3D Generation from Images" (arXiv:2605.10922). La innovacion destacable es la alineacion pixel a pixel entre la imagen de entrada y la malla generada, junto con la produccion de texturas PBR.

## Capacidades

- Generacion de mallas 3D con texturas PBR a partir de una unica imagen RGBA recortada.
- Alineacion pixel a pixel entre la imagen de entrada y la geometria generada.
- Generacion de estructura, forma y textura en etapas separadas con resoluciones de forma 512 y 1024.
- Exportacion de la malla resultante a formato GLB mediante sc.export_to_glb.
- Ejecucion con offload de modelo a CPU (enable_model_cpu_offload) para reducir requisitos de VRAM.
- Soporte de semilla determinista mediante torch.Generator.
- No dispone de tool calling, function calling, capacidades de agente ni modo thinking.
- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones.

## Casos de uso

- Digitalizacion de productos: a partir de una fotografia recortada de un objeto se genera una malla texturizada lista para catalogos o visores 3D, aprovechando la alineacion pixel a pixel para conservar detalles de la imagen original.
- Creacion de assets para videojuegos: conversion rapida de concept art o fotografias en mallas GLB con texturas PBR que se importan directamente en motores como Unity o Unreal.
- Comercio electronico: generacion de modelos 3D de productos para vistas interactivas en tienda online a partir de una sola imagen de catalogo.
- Prototipado en diseno industrial: reconstruccion de maquetas 3D a partir de bocetos o renders para revision temprana de forma y textura.
- Realidad aumentada: produccion de mallas ligeras exportables a GLB para visualizacion en aplicaciones moviles de AR a partir de una captura del objeto.
- Investigacion en vision 3D: banco de pruebas reproducible para evaluar generacion condicionada por imagen, con pesos MIT y pipeline scriptable en Python.
- Preservacion de patrimonio: creacion de replicas 3D texturizadas de objetos fotografiados, con la fidelidad pixel a pixel como ventaja para detalles finos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 24 GB, por lo que la carga completa en GPU requiere una GPU con memoria suficiente o el uso de enable_model_cpu_offload("cuda").
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del repositorio se orienta a GPU de datacenter (A100, H100) o GPU de consumo de gama alta con offload.
- GPU de consumo: no se confirma compatibilidad; el offload a CPU permite reducir la VRAM necesaria, pero no se especifican minimos.
- Despliegue: libreria sculptors (sc.Pipeline.from_pretrained), con soporte de offload a CPU y seleccion de dtype (bfloat16/float16 por defecto, float32 para CPU).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixal3D (sculptors-community) | no disponible | no disponible | imagen | MIT (DINOv3 aparte) | Hugging Face |
| TencentARC/Pixal3D | no disponible | no disponible | imagen | MIT | Hugging Face |
| Alternativas de image-to-3D | no disponible | no disponible | imagen | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere aceptar la licencia de DINOv3 en el Hub y autenticarse (hf auth login) antes de la primera carga, ya que el codificador de imagen no esta incluido.
- El repositorio es una conversion de layout, no un modelo nuevo; cualquier problema de calidad debe atribuirse al modelo original de TencentARC.
- No se especifican sesgos conocidos ni tasas de alucinacion geometrica; la informacion disponible no los cubre.
- No hay datos sobre idiomas ni sobre rendimiento multilingue porque el modelo no procesa texto.
- La licencia MIT cubre los pesos, pero el uso de DINOv3 queda sujeto a su licencia propia, lo que puede condicionar el uso comercial del pipeline completo.
- El upsampler NAF esta bajo Apache-2.0, con obligaciones de atribucion distintas de las del resto.
- El tamano del repositorio (24 GB) y la mezcla de precisiones (bfloat16/float16) exigen gestion cuidadosa de memoria en produccion.
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible validar la calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sculptors-community/Pixal3D
- Modelo original: https://huggingface.co/TencentARC/Pixal3D
- Articulo: https://huggingface.co/papers/2605.10922
- Codificador DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Repositorio NAF: https://github.com/valeoai/NAF
