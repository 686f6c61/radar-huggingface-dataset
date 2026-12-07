# OzzyGT/idol_custom_blocks

## Resumen

Idol Modular Diffusers es un conjunto de bloques modulares para la librería diffusers que implementa el pipeline de inferencia del modelo speridlabs/idol, un sistema de reconstrucción 3D a partir de una única imagen mediante Gaussian splatting. El repositorio, publicado por el usuario OzzyGT, no contiene pesos del modelo, sino el código de los bloques personalizados (transformador, decodificador de octree y decodificador gaussiano) necesarios para ejecutar el modelo original dentro del ecosistema diffusers. Los pesos convertidos se distribuyen por separado en OzzyGT/idol_diffusers.

El modelo subyacente, speridlabs/idol, transforma una imagen preparada de 1024x1024 en un conjunto de gaussianas 3D (hasta 1.048.576) junto con la cámara de entrada predicha, lo que permite generar representaciones 3D explícitas a partir de una sola vista. La arquitectura se apoya en DINOv3 para la codificación de imagen, según indica la model card, y emplea un esquema de decodificación por octree para muestrear las posiciones de las gaussianas.

Este repositorio es relevante para desarrolladores que quieran integrar generación image-to-3D dentro de pipelines diffusers estándar, con soporte para `ModularPipeline`, `trust_remote_code=True` y exportación a ficheros `.ply` estándar de 3DGS mediante las recetas oficiales. La licencia Apache-2.0 facilita su uso comercial, aunque conviene revisar el aviso NOTICE por el código adaptado del SDK original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular diffusers con transformador, decodificador de octree y decodificador gaussiano; codificador de imagen DINOv3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de una sola imagen de 1024x1024) |
| Tipos de cuantizacion | no disponible; la inferencia de ejemplo usa bfloat16 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos en OzzyGT/idol_diffusers); este repositorio solo contiene código |

## Arquitectura y entrenamiento

El pipeline se compone de tres bloques principales: un transformador que procesa las características de la imagen, un decodificador de octree que muestrea las posiciones de las gaussianas de forma jerárquica y un decodificador gaussiano que predice los atributos de cada gaussiana (`xyz`, `features_dc`, `scaling`, `rotation`, `opacity`). La codificación de imagen se realiza con DINOv3, según la model card. La salida incluye además `camera_latents`, la cámara de entrada predicha, con coordenadas normalizadas y orientación Z-up.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base speridlabs/idol es el que aporta los pesos entrenados; este repositorio únicamente adapta su código de inferencia al formato de bloques modulares de diffusers. La conversión de pesos se realiza con el script `convert_idol_to_diffusers.py`, que genera las carpetas `transformer`, `octree_decoder` y `gaussian_decoder` del repositorio de pesos.

## Capacidades

- Generación image-to-3D: produce un conjunto de gaussianas 3D a partir de una sola imagen de entrada.
- Control del número de gaussianas: parámetro `num_gaussians` configurable desde 32.768 hasta 1.048.576 en múltiplos de 32.
- Predicción de cámara: devuelve `camera_latents` con la cámara de entrada estimada.
- Salida estructurada: gaussianas con atributos `xyz`, `features_dc`, `scaling`, `rotation` y `opacity` ya activados.
- Exportación a `.ply` estándar de 3DGS mediante la receta de diffusers-recipes.
- Integración con `ModularPipeline` de diffusers 0.42.1 y carga con `trust_remote_code=True`.
- Soporte de semilla determinista mediante `torch.Generator` (el ejemplo usa seed 42).
- Capacidades multilingües: no disponibles; el modelo está etiquetado solo para inglés.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Prototipado rápido de activos 3D: a partir de una imagen de producto o personaje recortada sobre fondo negro, generar un splat 3D para previsualización en visores WebGL o de escritorio, exportando el resultado a `.ply`.
- Integración en pipelines de generación de contenido 3D: usar `ModularPipeline` dentro de un flujo diffusers existente para encadenar generación de imagen y reconstrucción 3D sin salir del ecosistema.
- Investigación en reconstrucción monocular: comparar la calidad de las gaussianas generadas con distintas semillas y números de gaussianas (32.768 frente a 1.048.576) para estudiar el compromiso entre fidelidad y coste.
- Creación de demos interactivas: generar splats en un servidor con GPU y servirlos a un visor web para experiencias de visualización 3D a partir de una foto.
- Aumento de datasets 3D: producir representaciones gaussianas sintéticas a partir de imágenes 2D etiquetadas para entrenar o evaluar otros modelos 3D.
- Automatización de conversión de pesos: usar `convert_idol_to_diffusers.py` para migrar checkpoints de speridlabs/idol a formato diffusers en entornos propios.
- Evaluación de la predicción de cámara: emplear `camera_latents` para tareas de estimación de pose intrínseca a partir de una sola vista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo oficial ejecuta el pipeline en `cuda` con `bfloat16`, lo que sugiere que se requiere una GPU con memoria suficiente para el transformador y los decodificadores, aunque no se especifica la cifra.
- GPU recomendadas: no disponible; por el uso de bfloat16 y DINOv3, se espera que GPUs con soporte bfloat16 nativo (A100, H100, RTX 30/40 series) sean adecuadas.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño real del modelo no se documenta, por lo que no se puede afirmar que quepa en tarjetas consumer concretas.
- Opciones de despliegue: diffusers 0.42.1 con `ModularPipeline`, `transformers==5.14.1`, `accelerate>=1.14`, `safetensors>=0.8`, `numpy` y `pillow`. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el ejemplo usa 50 pasos y 262.144 gaussianas, pero no se aportan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OzzyGT/idol_custom_blocks (este) | Bloques diffusers para image-to-3D | no disponible | no aplica | Apache-2.0 | Hugging Face |
| speridlabs/idol | Modelo base image-to-3D | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| OzzyGT/idol_diffusers | Pesos convertidos a diffusers | no disponible | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada; la comparativa se limita a las variantes del propio ecosistema idol.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo código; requiere descargar los pesos desde OzzyGT/idol_diffusers o convertir el checkpoint original.
- La entrada debe estar preparada manualmente: 1024x1024, objeto recortado con margen y compuesto sobre fondo negro; no hay eliminación automática de fondo ni recorte.
- Solo se soporta inglés como idioma declarado; no hay capacidades multilingües documentadas.
- `trust_remote_code=True` ejecuta código Python descargado del Hub; debe revisarse antes de usarlo y limitarse a repositorios de confianza.
- Riesgo de artefactos geométricos y alucinación de geometría no visible: al tratarse de reconstrucción monocular, las partes ocluidas se infieren y pueden ser incorrectas.
- Dependencias muy concretas (diffusers 0.42.1, transformers 5.14.1) que pueden romper la compatibilidad con versiones futuras.
- La salida no es un fichero directamente: hay que convertir las gaussianas a `.ply` con la receta externa de diffusers-recipes.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos no descritos, la calidad puede variar según el dominio de la imagen.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el NOTICE indica código adaptado del SDK de speridlabs bajo Apache-2.0; conviene conservar atribuciones.

## Enlaces

- Repositorio de bloques: https://huggingface.co/OzzyGT/idol_custom_blocks
- Pesos convertidos: https://huggingface.co/OzzyGT/idol_diffusers
- Modelo base: https://huggingface.co/speridlabs/idol
- SDK original: https://github.com/speridlabs/idol-sdk
- Receta diffusers para exportar a `.ply`: https://github.com/asomoza/diffusers-recipes/blob/main/models/idol/scripts/base_example.py
- Ejemplo en vídeo (dragon, seed 42): https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/idol/idol_dragon_seed42_fp16.mp4
- Imagen de entrada de ejemplo: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/idol/nb-dragon-anime_input.png
- Licencia: https://huggingface.co/OzzyGT/idol_custom_blocks/blob/main/LICENSE
- NOTICE: https://huggingface.co/OzzyGT/idol_custom_blocks/blob/main/NOTICE
