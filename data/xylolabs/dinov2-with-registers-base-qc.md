# Xylolabs/dinov2-with-registers-base-QC

## Resumen
`Xylolabs/dinov2-with-registers-base-QC` es una versión cuantizada del backbone de visión `facebook/dinov2-with-registers-base`, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm y ejecutable mediante `onnxruntime-qnn`. El modelo original es un ViT-base auto-supervisado de DINOv2 con 4 tokens de registro, orientado a extracción de características de imagen (no a generación de texto ni a clasificación con cabezal). La versión QC mantiene la tarea de `image-feature-extraction` con entrada fija de 224x224 y cuantización W8A16.

Su relevancia radica en el despliegue en el borde: permite ejecutar un backbone de visión de tamaño base (~86 M de parámetros) sobre hardware Qualcomm con aceleración NPU, con un binario de 162,9 MB y una latencia medida de 107,5 ms (9,3 FPS) en un QCS6490 DragonWing en modo `burst`. Es un proyecto comunitario independiente, no afiliado a Qualcomm, y hereda la licencia Apache-2.0 del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-base) auto-supervisado DINOv2 con 4 tokens de registro |
| Parámetros totales | no disponible (el modelo base ViT-base ronda ~86 M, dato no confirmado en la ficha) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija 224x224) |
| Tipos de cuantización | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN para Hexagon NPU, ejecutables con ONNX Runtime (`onnxruntime-qnn`) |

## Arquitectura y entrenamiento
El modelo base `facebook/dinov2-with-registers-base` es un ViT-base entrenado de forma auto-supervisada con el método DINOv2, que combina destilación auto-supervisada y objetivos de tipo discriminativo para aprender representaciones visuales densas sin etiquetas. La variante "with-registers" añade 4 tokens de registro al conjunto de tokens de entrada, una técnica introducida para eliminar artefactos de alta norma en los tokens de parche y mejorar la calidad de los mapas de características y la atención.

La versión `-QC` no reentrena el modelo: cuantiza los pesos a 8 bits con activaciones en 16 bits (W8A16) y compila el grafo a binarios de contexto QNN para la NPU Hexagon (HTP v68 en el hardware de referencia). No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento del modelo base, número de tokens vistos ni proceso de ajuste posterior.

## Capacidades
- Extracción de características de imagen: genera embeddings por imagen (token CLS) y por parche a partir de entradas de 224x224.
- Backbone para tareas downstream: sirve como extractor congelado o base para fine-tuning en clasificación, segmentación, detección o recuperación visual.
- Representaciones densas de alta calidad gracias a los tokens de registro, adecuadas para correspondencia visual y segmentación.
- Sin capacidades de generación de texto, razonamiento lingüístico, código ni matemáticas.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (modelo puramente visual).
- Ejecución acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.

## Casos de uso
- Búsqueda y recuperación visual en el borde: extraer embeddings CLS de imágenes en un dispositivo Qualcomm y usarlos para búsqueda por similitud en una base vectorial local, con 9,3 FPS suficientes para indexación en tiempo casi real.
- Clasificación de imágenes con cabezal ligero: usar el backbone congelado y entrenar una cabeza lineal o MLP sobre los embeddings para tareas específicas de dominio en dispositivos de bajo consumo.
- Segmentación semántica densa: aprovechar los mapas de parches (con tokens de registro) para alimentar decodificadores ligeros en aplicaciones de inspección industrial o agrícola en campo.
- Detección de anomalías visuales: comparar embeddings de parche frente a una referencia para identificar defectos en líneas de producción, ejecutando la inferencia en la NPU del dispositivo.
- Preprocesado visual en pipelines de robótica o drones: obtener representaciones compactas de fotogramas a 224x224 para navegación o reconocimiento de escena con latencia de ~100 ms.
- Prototipado de modelos de visión en hardware Qualcomm: validar el rendimiento y la paridad numérica (coseno CLS 0,9974, parche 0,9959) antes de integrar el backbone en un producto final.

## Benchmarks y rendimiento
Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precisión | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Codificador de visión (224x224) | QCS6490 DragonWing | W8A16 | 162,9 MB | 107,5 ms (9,3 FPS) | CLS 0,9974 / parche 0,9959 (similitud coseno) |

No se han publicado en la información disponible resultados de benchmarks estándar (ImageNet top-1, MMLU, etc.) ni comparativas numéricas con otras implementaciones.

## Requisitos de hardware
- NPU Qualcomm Hexagon: hardware objetivo; el benchmark de referencia usa un QCS6490 DragonWing con HTP v68.
- VRAM/RAM: no disponible explícitamente; el binario de contexto ocupa 162,9 MB, por lo que la huella de memoria es reducida.
- GPU: no aplica; los binarios QNN están orientados a la NPU Hexagon, no a GPU de escritorio.
- ¿Cabe en GPU de consumo? No es el caso de uso; para ejecución en GPU habría que usar el modelo base en ONNX/PyTorch, no estos binarios.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con script de ejemplo `run_dinov2_qc.py` incluido en el repositorio.
- Latencia y throughput: 107,5 ms por imagen de 224x224 (9,3 FPS) en el hardware de referencia en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/dinov2-with-registers-base-QC | ViT-base (~86 M, no confirmado) | Imagen 224x224 | 107,5 ms / 9,3 FPS en QCS6490 (W8A16) | Apache-2.0 | Hugging Face, ONNX Runtime QNN |
| facebook/dinov2-with-registers-base | ViT-base (~86 M, no confirmado) | Imagen 224x224 | No disponible en esta ficha | Apache-2.0 | Hugging Face, PyTorch |
| Otras variantes cuantizadas de DINOv2 (ONNX/INT8) | ViT-base | Imagen 224x224 | No disponible | Apache-2.0 (según origen) | No disponible |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias
- Modelo exclusivamente visual: no procesa texto ni genera respuestas; su salida son embeddings.
- Entrada fija de 224x224: no admite resoluciones arbitrarias sin recompilar o adaptar el grafo.
- Cuantización W8A16: introduce una pérdida mínima pero medible de paridad (coseno 0,9974 en CLS y 0,9959 en parches) frente al modelo original en precisión completa.
- Dependencia de hardware Qualcomm Hexagon: los binarios QNN no son portables a GPU NVIDIA/AMD ni a CPU genérica sin conversión.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Sesgos: no se documentan sesgos específicos en la información disponible; el modelo base DINOv2 puede heredar sesgos de sus datos de entrenamiento no especificados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios muy alejados de la distribución de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; consultar el archivo NOTICE del repositorio.
- Sin datos de entrenamiento ni de evaluación downstream en la ficha: validar el rendimiento en la tarea concreta antes de producción.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/dinov2-with-registers-base-QC
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-base
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en el repositorio de Hugging Face)
- Aviso de licencia: NOTICE (referenciado en el repositorio de Hugging Face)
