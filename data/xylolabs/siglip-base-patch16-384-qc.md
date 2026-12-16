# Xylolabs/siglip-base-patch16-384-QC

## Resumen

Xylolabs/siglip-base-patch16-384-QC es una versión cuantizada del modelo de visión-lenguaje SigLIP de Google (siglip-base-patch16-384), empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original resuelve tareas de clasificación de imágenes zero-shot emparejando representaciones de imagen y texto en un espacio común, y esta variante lo adapta para ejecutarse en hardware móvil y de borde con aceleración por NPU mediante ONNX Runtime QNN.

La relevancia de esta ficha radica en que permite desplegar un modelo de visión-lenguaje de ~200 MB en dispositivos con NPU Hexagon (como el QCS6490 DragonWing) con latencias de ~198 ms por imagen a 384x384 y ~18 ms por consulta de texto de 64 tokens, manteniendo una paridad coseno de 0.9951 y 0.9973 respecto al modelo original. Es un ejemplo de cuantización W8A16 orientada a inferencia en el borde, no a entrenamiento ni a servidores de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP (vision encoder + text encoder, transformer) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (encoder de texto) |
| Tipos de cuantización | W8A16 (QNN context binaries) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (ONNX Runtime QNN) |

## Arquitectura y entrenamiento

El modelo base google/siglip-base-patch16-384 es un modelo SigLIP (Sigmoid Loss for Language Image Pre-Training) con un vision transformer de parches de 16x16 a resolución 384x384 y un text encoder de 64 tokens. SigLIP sustituye la pérdida contrastiva softmax por una pérdida sigmoide por pares, lo que permite entrenar con lotes más grandes y sin normalización global entre pares. La versión -QC conserva esta arquitectura y cuantiza ambos codificadores a W8A16 para su ejecución en la NPU Hexagon (HTP v68) mediante ONNX Runtime QNN.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base, ya que la model card de esta variante no los detalla. La innovación técnica destacable de esta ficha es el empaquetado como binarios de contexto QNN con cuantización W8A16 y la verificación de paridad coseno frente al modelo original.

## Capacidades

- Clasificación de imágenes zero-shot mediante emparejamiento imagen-texto.
- Generación de embeddings de imagen (384x384) y de texto (hasta 64 tokens).
- Búsqueda y recuperación imagen-texto por similitud coseno.
- Ejecución en NPU Hexagon de Qualcomm vía ONNX Runtime QNN.
- Soporte de inferencia en el borde con latencias de milisegundos.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo de texto).

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: el modelo puede etiquetar imágenes en el propio dispositivo usando la NPU Hexagon, con ~198 ms por imagen a 384x384, adecuado para aplicaciones de cámara o galería sin conexión.
- Búsqueda visual en el borde: generar embeddings de imagen y texto para recuperación por similitud coseno en aplicaciones de galería o catálogo local, aprovechando los ~18 ms por consulta de texto.
- Filtrado de contenido en tiempo real: clasificar fotos o vídeos en streaming en dispositivos con QCS6490 u otros SoC con Hexagon, con un throughput de ~5 FPS por imagen.
- Sistemas de recomendación visual embebidos: emparejar descripciones de producto con imágenes en dispositivos de punto de venta o kioscos con NPU.
- Automatización industrial en el borde: inspección visual zero-shot de piezas o defectos definidos por texto, sin reentrenamiento, en equipos con NPU Qualcomm.
- Moderación de imágenes en aplicaciones de mensajería: clasificar contenido sensible localmente antes de enviarlo, reduciendo la dependencia de la nube.
- Prototipado de visión-lenguaje en robótica de bajo consumo: usar el modelo como componente de percepción en robots o drones con SoC Qualcomm.

## Benchmarks y rendimiento

| Componente | Hardware | Precisión | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Visión (384x384) | QCS6490 DragonWing | W8A16 | 145.1 MB | 197.81 ms (5.1 FPS) | cos 0.9951 |
| Texto (64 tokens) | QCS6490 DragonWing | W8A16 | 97.1 MB | 18.46 ms (54.2 QPS) | cos 0.9973 |

## Requisitos de hardware

- VRAM/RAM estimada: ~242 MB en disco para los binarios QNN (145.1 MB visión + 97.1 MB texto); el repo completo ocupa 0.3 GB.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing) en modo burst; no está pensado para GPU de servidor.
- Cabe en dispositivos de borde con SoC Qualcomm que incluyan Hexagon NPU; no se especifica compatibilidad con GPU consumer.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (onnxruntime-qnn), junto con numpy, tokenizers, pillow y huggingface-hub.
- Latencia y throughput: 197.81 ms (5.1 FPS) para visión 384x384 y 18.46 ms (54.2 QPS) para texto de 64 tokens en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/siglip-base-patch16-384-QC | no disponible | 64 tokens (texto) | Apache-2.0 | Hugging Face, ONNX/QNN |
| google/siglip-base-patch16-384 | no disponible | 64 tokens (texto) | Apache-2.0 | Hugging Face (original) |
| CLIP ViT-B/16 | ~150M (estimado) | 77 tokens | MIT (según versión) | Hugging Face |
| SigLIP 2 base | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa con CLIP y SigLIP 2 es aproximada: no se dispone de datos de benchmarks comparativos en la información proporcionada para estos modelos en el mismo hardware.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La longitud de contexto del encoder de texto está limitada a 64 tokens, lo que restringe descripciones largas.
- La cuantización W8A16 introduce una pérdida de paridad coseno de ~0.005 y ~0.003 frente al modelo original, que puede afectar a tareas sensibles.
- No es un modelo generativo: no produce texto ni razonamiento, solo embeddings y clasificación zero-shot.
- Requiere hardware Qualcomm Hexagon para ejecutarse con el proveedor QNN; en otras plataformas habría que usar el modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se debe respetar el NOTICE del modelo base.
- El proyecto es independiente y no está afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Riesgo de sesgos heredados del dataset de entrenamiento de SigLIP (no detallado en la información disponible).
- Riesgo de alucinación en clasificación zero-shot cuando las etiquetas de texto son ambiguas o poco representativas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip-base-patch16-384-QC
- Modelo base: https://huggingface.co/google/siglip-base-patch16-384
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Script de ejecución: run_siglip2_qc.py (incluido en el repo)
