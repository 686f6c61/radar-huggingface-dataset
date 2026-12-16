# Xylolabs/dinov2-with-registers-small-QC

## Resumen

DINOv2-with-registers-small-QC es una version cuantizada en W8A16 del backbone de vision autosupervisado facebook/dinov2-with-registers-small, empaquetada como binarios de contexto QNN para la NPU Qualcomm Hexagon. El modelo lo publica Xylolabs, proyecto comunitario independiente no afiliado a Qualcomm, y se distribuye bajo licencia Apache-2.0 heredada del modelo base.

Se trata de un ViT-small con 4 tokens de registro, pensado para extraccion de caracteristicas de imagen con entrada de 224x224. Su relevancia radica en que permite ejecutar el encoder de DINOv2 en hardware movil y de borde con aceleracion NPU: en un QCS6490 DragonWing (Hexagon HTP v68, modo burst) alcanza 41,7 ms por imagen (24,0 FPS) con una paridad coseno de 0,9966 en el token CLS y 0,9949 en los parches respecto al modelo original.

El repositorio ocupa 0,1 GB y el binario del encoder pesa 59,6 MB. No es un modelo generativo: no produce texto ni respuestas, solo embeddings de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-small (DINOv2 con 4 tokens de registro), encoder de vision |
| Parametros totales | no disponible (el modelo base es ViT-small; no se indica cifra exacta en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija de 224x224) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones int16) para QNN |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN para Hexagon NPU, con despliegue via onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo base es DINOv2-with-registers-small de Meta/Facebook, un Vision Transformer pequeno entrenado de forma autosupervisada con el objetivo DINOv2 (destilacion autosupervisada con discriminacion de instancias). La variante "with registers" anade 4 tokens de registro al conjunto de tokens de entrada, una tecnica que reduce artefactos en los mapas de atencion y mejora la calidad de las caracteristicas extraidas. La entrada es una imagen de 224x224 y la salida son embeddings por parche mas un token CLS global.

La version QC no reentrena el modelo: cuantiza los pesos a int8 y las activaciones a int16 (W8A16) y compila el grafo a binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm mediante el proveedor de ejecucion onnxruntime-qnn. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings globales (token CLS) y por parche para imagenes de 224x224.
- Vision por computador de proposito general: las caracteristicas de DINOv2 son utiles como backbone congelado para clasificacion, recuperacion, segmentacion y deteccion.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn, con latencia de 41,7 ms por imagen en QCS6490.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un encoder de vision.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad conversacional.

## Casos de uso

- Recuperacion de imagenes por similitud en dispositivo: se extraen embeddings CLS con el encoder y se indexan en una base vectorial local; los 24 FPS en QCS6490 permiten indexar catalogos de productos o fotos en un dispositivo de borde sin enviar imagenes a la nube.
- Clasificacion de imagenes con backbone congelado: se usa la salida del token CLS como entrada a un clasificador ligero entrenado aparte (por ejemplo, regresion logistica o MLP) para tareas como control de calidad industrial o clasificacion de residuos.
- Segmentacion y deteccion asistida: los embeddings por parche alimentan cabezales ligeros de segmentacion semantica o deteccion en pipelines de camaras inteligentes con NPU integrada.
- Busqueda visual en aplicaciones moviles: integracion en apps Android o Linux embebido con onnxruntime-qnn para busqueda por imagen en tiempo real a 24 FPS.
- Filtrado y deduplicacion de datasets de vision: el encoder procesa lotes de imagenes en hardware de borde para detectar duplicados o imagenes near-duplicate antes de subirlas a un pipeline de entrenamiento.
- Analisis de video en el borde: al procesar 24 FPS, el modelo puede generar un embedding por fotograma en tiempo real para tareas de seguimiento, deteccion de cambios de escena o resumen de video.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder de vision (224x224) | QCS6490 DragonWing | W8A16 | 59,6 MB | 41,7 ms (24,0 FPS) | CLS 0,9966 / patch 0,9949 cos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, ImageNet, etc.) en la informacion disponible. La paridad indicada es la similitud coseno frente al modelo original en precision completa.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para ejecutarse en NPU Hexagon, no en GPU. El binario ocupa 59,6 MB.
- GPU recomendadas: no aplica para el despliegue QNN; el modelo esta compilado especificamente para Hexagon HTP v68 (QCS6490 DragonWing). Para ejecutar el modelo base en GPU se usaria facebook/dinov2-with-registers-small en su formato original, no esta version.
- Cabe en consumer GPU: no es el objetivo de esta version; el despliegue previsto es en SoC con NPU Qualcomm.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; la model card incluye un script `run_dinov2_qc.py` y el comando de descarga via `huggingface-hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de vision).
- Latencia y throughput: 41,7 ms por imagen (24,0 FPS) en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs/dinov2-with-registers-small-QC | ViT-small (cifra no disponible) | 224x224 | W8A16 | NPU Hexagon QCS6490 | Apache-2.0 |
| facebook/dinov2-with-registers-small | ViT-small (cifra no disponible) | 224x224 | FP32/FP16 | GPU/CPU | Apache-2.0 |
| facebook/dinov2-small | ViT-small (cifra no disponible) | 224x224 | FP32/FP16 | GPU/CPU | Apache-2.0 |

La diferencia clave frente al modelo base es la cuantizacion W8A16 y el empaquetado para NPU, con una perdida de paridad coseno de aproximadamente 0,0034 en CLS y 0,0051 en parches. No se dispone de datos de latencia del modelo base en la misma plataforma para comparar directamente.

## Limitaciones y advertencias

- Es un encoder de vision, no un modelo de lenguaje: no genera texto ni responde preguntas.
- La cuantizacion W8A16 introduce una perdida de paridad coseno de ~0,0034 (CLS) y ~0,0051 (parches) frente al modelo original; en tareas sensibles a pequenas diferencias de embedding conviene validar el impacto.
- El despliegue esta restringido a hardware Qualcomm Hexagon compatible con QNN (probado en QCS6490 DragonWing, HTP v68); no es portable a GPU o CPU sin usar el modelo base original.
- Entrada fija de 224x224: no soporta resoluciones arbitrarias sin adaptar el pipeline.
- Licencia Apache-2.0, permisiva para uso comercial, heredada del modelo base; consultar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- No hay informacion disponible sobre sesgos del modelo base ni sobre evaluaciones en dominios especificos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los embeddings pueden producir resultados erroneos en tareas downstream si el dominio de imagenes difiere del de entrenamiento de DINOv2.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/dinov2-with-registers-small-QC
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-small
- Repositorio de assets y benchmarks: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/dinov2-with-registers-small-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/dinov2-with-registers-small-QC/blob/main/NOTICE
