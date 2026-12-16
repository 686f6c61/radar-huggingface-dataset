# Xylolabs/clip-vit-base-patch32-QC

## Resumen

`Xylolabs/clip-vit-base-patch32-QC` es una versión cuantizada del modelo CLIP ViT-B/32 de OpenAI (`openai/clip-vit-base-patch32`, revisión `3d74acf9a28c`), empaquetada como context binaries de QNN para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo resuelve tareas de clasificación de imágenes zero-shot: dado un conjunto de etiquetas en texto libre, asigna la más probable a una imagen sin necesidad de entrenamiento específico.

La relevancia de esta ficha radica en que traslada un modelo multimodal de referencia (ViT-B/32 con parche de 32x32, 224x224 de resolución de entrada y 77 tokens de contexto textual) a hardware de borde con aceleración NPU, con precisiones W8A16, latencias de 18,45 ms para el encoder visual y 14,87 ms para el textual sobre un QCS6490 DragonWing (Hexagon HTP v68). El repositorio ocupa 0,2 GB e incluye los binarios QNN y un script de ejemplo (`run_clip_qc.py`).

Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm, distribuido bajo licencia MIT heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (Vision Transformer con patch 32x32 + encoder de texto tipo transformer) |
| Parametros totales | no disponible (modelo base CLIP ViT-B/32; no se detalla el recuento en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens para el encoder de texto |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en binarios QNN |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | QNN context binaries (vision 100,5 MB; texto 50,6 MB) para Qualcomm Hexagon NPU, con runtime `onnxruntime-qnn` |
| Resolucion de entrada (vision) | 224x224 |
| Libreria | onnxruntime |
| Pipeline | zero-shot-image-classification |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura CLIP ViT-B/32 de OpenAI: un Vision Transformer que divide la imagen de 224x224 en parches de 32x32 y un encoder de texto que procesa hasta 77 tokens, ambos proyectados a un espacio latente compartido para calcular similitud coseno entre imagen y texto. La información disponible no detalla el dataset de entrenamiento del modelo base (CLIP se entrenó originalmente con pares imagen-texto a gran escala, pero no se especifican cifras en esta ficha) ni si hubo etapas de ajuste adicionales.

La innovación técnica de esta variante es la cuantización y compilación a context binaries de QNN para la NPU Hexagon (HTP v68), con precisión W8A16 en ambos encoders y una paridad coseno de 0,9865 (vision) y 0,9860 (texto) frente al modelo original. Se incluye un script `run_clip_qc.py` para ejecutar inferencia con `onnxruntime-qnn`.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas textuales arbitrarias.
- Generación de embeddings de imagen y de texto en un espacio compartido (útil para búsqueda y similitud).
- Procesamiento de texto en inglés (idioma declarado: en).
- Inferencia acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo puede etiquetar imágenes en tiempo real (54,2 FPS en vision, 67,2 QPS en texto sobre QCS6490) sin depender de la nube, adecuado para cámaras industriales o IoT.
- Filtrado y moderación de contenido visual: usar etiquetas textuales como "contenido seguro" / "contenido no seguro" para preclasificar imágenes en pipelines de moderación con baja latencia.
- Búsqueda semántica de imágenes: generar embeddings de imagen y texto para indexar y recuperar imágenes por descripción en inglés.
- Organización automática de bibliotecas fotográficas: clasificar imágenes por categorías definidas por el usuario (paisajes, documentos, productos) en dispositivos con NPU Qualcomm.
- Clasificación de productos en retail o logística: reconocer categorías de artículos en cámaras de borde con latencias de decenas de milisegundos.
- Prototipado de aplicaciones multimodales en hardware Qualcomm: validar pipelines zero-shot antes de invertir en modelos más grandes, aprovechando el tamaño reducido del repo (0,2 GB).

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---:|---:|
| Vision (224x224) | QCS6490 DragonWing | W8A16 | 100,5 MB | 18,45 ms (54,2 FPS) | cos 0,9865 |
| Texto (77 tokens) | QCS6490 DragonWing | W8A16 | 50,6 MB | 14,87 ms (67,2 QPS) | cos 0,9860 |

No se han publicado resultados de benchmarks estándar (MMLU, ImageNet zero-shot, etc.) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon (HTP v68, p. ej. QCS6490 DragonWing) para ejecutar los context binaries QNN.
- VRAM/RAM estimada: no disponible; los binarios suman aproximadamente 151 MB (100,5 MB vision + 50,6 MB texto).
- GPU recomendadas: no aplica; el modelo está compilado para NPU Hexagon, no para GPU convencional.
- No cabe en GPU consumer estándar como formato QNN; requeriría el modelo base en otro formato (no incluido en este repo).
- Opciones de despliegue: `onnxruntime-qnn` con `onnxruntime`, `numpy`, `tokenizers`, `pillow` y `huggingface-hub` (según el ejemplo de uso del autor).
- Latencia y throughput: 18,45 ms / 54,2 FPS (vision) y 14,87 ms / 67,2 QPS (texto) en QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clip-vit-base-patch32-QC | no disponible (base CLIP ViT-B/32) | 77 tokens (texto) | 54,2 FPS vision / 67,2 QPS texto en QCS6490 | MIT | Hugging Face (repo 0,2 GB) |
| openai/clip-vit-base-patch32 | no disponible en la información | 77 tokens | no disponible en la información | MIT | Hugging Face |
| Otras variantes cuantizadas de CLIP ViT-B/32 | no disponible | 77 tokens | no disponible | variable | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés en el encoder de texto (idioma declarado: en).
- Ventana de texto limitada a 77 tokens, lo que restringe descripciones largas.
- La cuantización W8A16 introduce una pérdida de paridad (coseno ~0,986), que puede afectar a clasificaciones finas.
- El modelo está compilado específicamente para NPU Qualcomm Hexagon (HTP v68); no es portable a GPU o CPU sin reconvertir.
- Riesgo de alucinación y sesgos heredados del modelo base CLIP de OpenAI (sesgos de género, raza y culturales documentados en CLIP); no se detallan evaluaciones de sesgo en esta ficha.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia MIT heredada del modelo base; se recomienda revisar el archivo NOTICE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clip-vit-base-patch32-QC
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch32/tree/3d74acf9a28c
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
- Aviso legal: NOTICE (referenciado en la model card del repositorio)
- Repositorio de assets del autor: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
