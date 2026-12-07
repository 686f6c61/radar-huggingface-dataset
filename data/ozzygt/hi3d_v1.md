# OzzyGT/hi3d_v1

## Resumen

Hi3D v1.0 es un modelo de refinamiento de mallas 3D (image-to-3D) que toma como entrada una imagen del objeto y una malla gruesa sin texturas, y devuelve una malla refinada de mayor calidad geométrica. Lo desarrolla el usuario OzzyGT como un repackaging del modelo original hi3d-official/Hi3Dv1.0 en formato Diffusers, en precisión float16, junto con los dos codificadores de imagen que utiliza: facebook/dinov2-large y la torre visual de openai/clip-vit-large-patch14.

El modelo no genera geometría desde cero: parte de una forma aproximada producida por otro sistema (el ejemplo de la model card usa Hunyuan3D-2mini turbo) y la refina guiada por la imagen de referencia. Se distribuye como pipeline Modular Diffusers con bloques personalizados y requiere diffusers>=0.41.0 y pyfqmr, además de trimesh para cargar y guardar las mallas.

Es relevante para flujos de reconstrucción 3D por etapas, donde un primer modelo rápido produce una malla tosca y un segundo modelo más costoso la mejora. El repo ocupa 8,8 GB y la licencia es la Hi3D Open License Agreement 1.0, distinta de las licencias de los codificadores (DINOv2 Apache-2.0, CLIP MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para refinamiento de mallas 3D, con codificadores de imagen DINOv2-large y CLIP ViT-L/14; empaquetado como pipeline Modular Diffusers |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada imagen + malla) |
| Tipos de cuantizacion | Pesos en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | hi3d-open-license-1.0 (Hi3D Open License Agreement Version 1.0) |
| Formato de pesos | safetensors (repo de 8,8 GB), integrado en diffusers |
| Modelo base | hi3d-official/Hi3Dv1.0 |
| Libreria | diffusers (>=0.41.0) |
| Dependencias | pyfqmr, trimesh (ejemplo), diffusers>=0.41.0 |
| Pipeline | image-to-3d |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original mas alla de que se trata de un modelo de difusion que opera sobre representaciones de malla 3D y que usa dos codificadores de imagen preentrenados: DINOv2-large y la torre visual de CLIP ViT-L/14. El repackaging de OzzyGT convierte los pesos a float16 y los integra en el ecosistema Modular Diffusers mediante bloques personalizados (OzzyGT/hi3d_v1_custom_blocks) que cargan el codigo del modelo desde el repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El modelo base es hi3d-official/Hi3Dv1.0, y este repo es un finetune/repackaging del mismo.

## Capacidades

- Refinamiento de mallas 3D: recibe una imagen del objeto (preferiblemente con fondo transparente, en formato RGBA) y una malla gruesa sin texturas, y devuelve una malla refinada.
- Generacion de geometria guiada por imagen: la forma final se ajusta a la silueta y apariencia del objeto en la imagen de entrada.
- Integracion con pipelines de reconstruccion por etapas: pensado para encadenarse tras generadores de malla gruesa como Hunyuan3D-2mini.
- Control de reproducibilidad mediante semilla (generator con manual_seed) y numero de pasos de inferencia (el ejemplo usa 25 pasos).
- Salida en formato de malla exportable (vertices y caras, exportable a GLB mediante trimesh).
- No se documentan capacidades de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingues; el modelo es especifico de image-to-3D.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Reconstruccion 3D por etapas en produccion: usar un generador rapido (por ejemplo, Hunyuan3D-2mini turbo) para obtener una malla gruesa y pasar esta por Hi3D v1.0 para refinar la geometria antes de exportar a GLB. Adecuado porque el modelo esta disenado exactamente para esa segunda etapa.
- Digitalizacion de productos para e-commerce: a partir de una foto con fondo transparente y una malla aproximada, generar un modelo 3D refinado para visores web o configuradores de producto.
- Creacion de assets para videojuegos y realidad aumentada: refinar mallas base de baja calidad para obtener geometria mas limpia antes de texturizar y optimizar en el motor.
- Prototipado en diseno industrial: convertir bocetos o fotos de objetos fisicos en mallas refinadas para revision temprana de forma.
- Pipelines de investigacion en vision 3D: usar el modelo como componente de refinamiento dentro de experimentos de reconstruccion monocular, comparando distintas mallas gruesas de partida.
- Generacion de contenido 3D asistida: integrar el pipeline Modular Diffusers en herramientas internas que encadenen generacion de imagen, malla gruesa y refinamiento con control de semilla para resultados reproducibles.
- Automatizacion de catalogos 3D: procesar lotes de imagenes y mallas gruesas en un pipeline por lotes, con exportacion automatica a GLB para su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 8,8 GB en float16 y el ejemplo carga el pipeline completo en CUDA con dtype float16, por lo que se requiere una GPU con memoria suficiente para los pesos y las activaciones (no cuantificada en la informacion).
- GPU recomendadas: no se especifican; el ejemplo usa pipe.to("cuda") sin indicar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el tamano del repo (8,8 GB) sugiere que podria caber en GPUs con 12-16 GB o mas, pero no hay dato oficial.
- Opciones de despliegue: Diffusers (ModularPipelineBlocks) con diffusers>=0.41.0; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el ejemplo usa 25 pasos de inferencia y resolucion 1024, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hi3D v1.0 (este repo) | Refinamiento image-to-3D | no disponible | no aplica | hi3d-open-license-1.0 | Hugging Face (diffusers) |
| Hunyuan3D-2mini | Generacion image-to-3D (malla gruesa) | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Hi3Dv1.0 original (hi3d-official) | Refinamiento image-to-3D | no disponible | no aplica | hi3d-open-license-1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera mallas desde cero: necesita una malla gruesa de partida, por lo que su calidad depende del generador previo.
- La imagen de entrada debe mostrar el objeto sobre fondo transparente (RGBA); imagenes con fondos complejos pueden degradar el resultado.
- Solo se declara soporte de ingles en los metadatos; no hay informacion sobre otros idiomas.
- Licencia hi3d-open-license-1.0: es una licencia propia distinta de las licencias de los codificadores; es necesario revisar el texto de LICENSE y NOTICE antes de uso comercial.
- Los codificadores de imagen mantienen sus propias licencias: DINOv2 Apache-2.0 y CLIP MIT.
- El uso requiere trust_remote_code=True y trust_components_code=True, lo que ejecuta codigo Python descargado del Hub; solo debe usarse con repositorios de confianza y revisando el codigo.
- Riesgo de alucinacion geometrica: al ser un modelo generativo, puede inventar detalles no presentes en la imagen o en la malla original.
- No se documentan sesgos conocidos, latencia ni requisitos minimos de hardware; conviene validar el comportamiento en el caso de uso concreto antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzzyGT/hi3d_v1
- Modelo base original: https://huggingface.co/hi3d-official/Hi3Dv1.0
- Bloques personalizados: https://huggingface.co/OzzyGT/hi3d_v1_custom_blocks
- Codificador DINOv2: https://huggingface.co/facebook/dinov2-large
- Codificador CLIP: https://huggingface.co/openai/clip-vit-large-patch14
- Generador de malla gruesa de ejemplo: https://huggingface.co/OzzyGT/hunyuan3d_2mini_custom_blocks
- Licencia: https://huggingface.co/OzzyGT/hi3d_v1/blob/main/LICENSE
- Aviso legal: https://huggingface.co/OzzyGT/hi3d_v1/blob/main/NOTICE
- Licencia DINOv2: https://huggingface.co/OzzyGT/hi3d_v1/blob/main/LICENSE_DINOv2
- Licencia CLIP: https://huggingface.co/OzzyGT/hi3d_v1/blob/main/LICENSE_CLIP
- Dataset de ejemplos: https://huggingface.co/datasets/OzzyGT/diffusers-examples
