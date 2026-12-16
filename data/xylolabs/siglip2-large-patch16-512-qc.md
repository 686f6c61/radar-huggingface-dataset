# Xylolabs/siglip2-large-patch16-512-QC

## Resumen

`Xylolabs/siglip2-large-patch16-512-QC` es una version cuantizada del modelo de vision-lenguaje `google/siglip2-large-patch16-512` de Google, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo resuelve tareas de clasificacion de imagenes zero-shot y recuperacion imagen-texto, y su relevancia radica en que permite ejecutar un SigLIP 2 de escala "large" en hardware de borde con aceleracion NPU propietaria, algo no cubierto por los pesos originales en safetensors.

El paquete incluye dos componentes separados: un codificador visual de 512x512 y un codificador de texto multilingue de 64 tokens, ambos en precision W8A16 (pesos de 8 bits, activaciones de 16 bits). La libreria declarada es `onnxruntime` con el backend `onnxruntime-qnn`, y el repositorio ocupa 1.3 GB. Se distribuye bajo licencia Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (SigLIP 2, base `google/siglip2-large-patch16-512`), empaquetado como binarios QNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de texto; imagenes de 512x512 con patch de 16 |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN para Hexagon NPU (via `onnxruntime-qnn`); tamano del repo 1.3 GB |
| Libreria | onnxruntime |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-large-patch16-512 (revision `49488218e802`) |

## Arquitectura y entrenamiento

El modelo deriva de SigLIP 2, una familia de codificadores duales imagen-texto de Google mejorada respecto a CLIP/SigLIP con objetivos de entrenamiento tipo sigmoid loss, preentrenamiento multilingue y mejoras en tareas densas. En esta distribucion concreta no se reentrena nada: se toma el checkpoint base y se cuantiza a W8A16 para ejecutarse sobre la NPU Hexagon.

El paquete separa el codificador visual (512x512, 441.3 MB) del codificador de texto (64 tokens, 333.6 MB). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base a partir de la informacion proporcionada.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de embeddings imagen-texto.
- Recuperacion imagen-texto y texto-imagen (image-text retrieval).
- Codificacion de texto multilingue con ventana de 64 tokens.
- Procesamiento de imagenes a resolucion 512x512 con patch de 16.
- Ejecucion acelerada en NPU Qualcomm Hexagon (HTP v68 y compatibles) via `onnxruntime-qnn`.
- No dispone de generacion de texto, tool calling ni capacidades de agente: es un modelo de representacion, no un modelo generativo.

## Casos de uso

- Clasificacion zero-shot en dispositivos de borde: etiquetar imagenes de camaras o sensores IoT sin entrenamiento especifico, ejecutando el codificador visual en la NPU Hexagon de un SoC Qualcomm.
- Busqueda visual en local: indexar un catalogo de imagenes y recuperar las mas similares a una consulta textual sin enviar datos a la nube, aprovechando el codificador de texto multilingue.
- Moderacion de contenido en camaras inteligentes: filtrar imagenes por categorias definidas en tiempo de despliegue con 1.0 FPS en QCS6490, suficiente para flujos de baja cadencia.
- Etiquetado automatico de activos en pipelines de vision industrial: preetiquetar lotes de imagenes para revision humana antes de entrenar un clasificador supervisado.
- Filtrado en dispositivos moviles o wearables: usar el modelo como componente de un pipeline mayor donde el coste energetico de la NPU es menor que el de la CPU/GPU.
- Prototipado de sistemas de recuperacion multimodal en hardware Qualcomm: validar arquitecturas de embedding antes de portar a produccion, con paridad coseno de 0.9951 (vision) y 0.9994 (texto) frente al modelo original.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Precision | Binario | Latencia / velocidad | Paridad (coseno) |
|---|---|---:|---|---:|
| Vision (512x512) | W8A16 | 441.3 MB | 955.00 ms (1.0 FPS) | 0.9951 |
| Texto (64 tokens) | W8A16 | 333.6 MB | 50.76 ms (19.7 QPS) | 0.9994 |

No se han publicado resultados de benchmarks estandar (ImageNet zero-shot, COCO retrieval, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, validado en QCS6490 DragonWing con HTP v68 en modo `burst`.
- No esta pensado para GPU de consumo: los binarios QNN no son portables a CUDA/ROCm sin reconversion.
- Tamano en disco: 1.3 GB para el repositorio completo (441.3 MB vision + 333.6 MB texto mas ficheros auxiliares).
- Despliegue: `onnxruntime` con el proveedor `onnxruntime-qnn`; el repositorio incluye el script `run_siglip2_qc.py`.
- Dependencias declaradas: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `pillow`, `huggingface-hub`.
- Throughput observado: 1.0 FPS en vision y 19.7 QPS en texto sobre QCS6490; no hay datos para otros SoC.
- No cabe en GPU consumer en su formato actual; para ejecucion en GPU habria que usar el modelo base `google/siglip2-large-patch16-512` en safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/siglip2-large-patch16-512-QC | no disponible | 64 tokens | QNN (W8A16) | Apache-2.0 | NPU Hexagon |
| google/siglip2-large-patch16-512 | no disponible | no disponible | safetensors | Apache-2.0 | GPU/CPU |
| SigLIP 2 base (google/siglip2-base-patch16-512) | no disponible | no disponible | safetensors | Apache-2.0 | GPU/CPU |
| CLIP ViT-L/14 (openai/clip-vit-large-patch14) | no disponible | 77 tokens | safetensors | MIT (segun repo original) | GPU/CPU |

Los datos de parametros y benchmarks de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de texto muy corta (64 tokens): no apta para descripciones largas ni prompts complejos.
- Solo ejecutable en NPU Qualcomm Hexagon; no es portable a otras plataformas sin reconversion del grafo.
- La cuantizacion W8A16 introduce perdida de precision (paridad coseno 0.9951 en vision, 0.9994 en texto), aceptable para retrieval pero a considerar en tareas sensibles.
- No es un modelo generativo: no produce texto, codigo ni respuestas; solo embeddings.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; revisar `NOTICE` del repositorio para atribuciones adicionales.
- Riesgo de sesgo y alucinacion heredado del modelo base SigLIP 2, no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip2-large-patch16-512-QC
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Revision base referenciada: https://huggingface.co/google/siglip2-large-patch16-512/tree/49488218e802
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Aviso de licencia: NOTICE (en el repositorio de Hugging Face)
- Repositorio Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
