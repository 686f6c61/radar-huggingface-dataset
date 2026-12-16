# Xylolabs/swin-small-patch4-window7-224-QC

## Resumen

`Xylolabs/swin-small-patch4-window7-224-QC` es una compilación cuantizada en formato QNN context binary del modelo de clasificación de imágenes `microsoft/swin-small-patch4-window7-224`, orientada a ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo original es un Swin Transformer de tipo "small" con parches de 4x4 y ventanas de atención de 7x7, entrenado sobre ImageNet-1K para clasificación de imágenes con entrada fija de 1x3x224x224.

El repositorio lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm, y ofrece un artefacto compilado estático en precisión W8A16 (pesos de 8 bits, activaciones de 16 bits) listo para ejecutarse mediante `onnxruntime-qnn`. Su relevancia radica en que permite desplegar visión por computador en hardware edge con aceleración NPU, con un binario de 103,41 MB y un rendimiento medido de 14,23 FPS (70,292 ms de latencia mediana) en un QCS6490 DragonWing con Hexagon HTP v68.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (jerárquica, atención por ventanas desplazadas), patch 4, window 7, entrada 224x224 |
| Parametros totales | no disponible (el modelo base `swin-small` ronda los ~49,6 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión con entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 estático (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes; etiquetas de ImageNet-1K en inglés) |
| Licencia | Apache-2.0 (heredada de microsoft/swin-small-patch4-window7-224) |
| Formato de pesos | QNN context binary (`.onnx` compilado para Hexagon HTP v68), ejecutable con `onnxruntime-qnn` |

## Arquitectura y entrenamiento

El modelo subyacente es un Swin Transformer, una arquitectura de visión jerárquica que particiona la imagen en parches no solapados (4x4 en esta variante) y aplica auto-atención restringida a ventanas locales de 7x7 con desplazamiento entre bloques, lo que reduce el coste computacional frente a un ViT estándar y produce representaciones multiescala. La variante "small" corresponde al tamaño intermedio de la familia Swin y se entrenó sobre ImageNet-1K para clasificación de 1000 clases.

El artefacto publicado no es un modelo entrenado desde cero, sino una compilación estática del modelo de Microsoft para el backend QNN de Qualcomm, con cuantización W8A16. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original, número de tokens o imágenes vistas, ni sobre técnicas de ajuste (RLHF/DPO no aplican a un clasificador de visión). La innovación técnica relevante es la compilación a context binary de QNN que permite descargar el grafo completo a la NPU Hexagon y ejecutarlo sin recompilación en tiempo de ejecución.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1K con entrada fija de 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Ejecución en modo `burst` sobre QCS6490 DragonWing según los benchmarks publicados.
- No soporta generación de texto, razonamiento, código ni matemáticas (es un clasificador de visión).
- No soporta tool calling, function calling ni agentes.
- No dispone de capacidades multilingües más allá de las etiquetas de clase de ImageNet.
- No incluye modo de razonamiento explícito ni capacidades de audio o vídeo.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el modelo se ejecuta a 14,23 FPS en un QCS6490, lo que permite clasificar fotogramas o imágenes capturadas por cámaras integradas en dispositivos IoT, cámaras de seguridad o terminales industriales sin depender de la nube.
- Control de calidad visual en línea de producción: con 70,292 ms de latencia mediana por imagen, el modelo puede inspeccionar piezas en una cinta transportadora a velocidad moderada y clasificar defectos o categorías de producto en el propio equipo.
- Clasificación de contenido en aplicaciones móviles o de escritorio: al ser un binario de 103,41 MB, puede integrarse en aplicaciones que necesiten etiquetar imágenes localmente por privacidad, sin enviar datos a servidores externos.
- Filtrado y organización automática de galerías de imágenes: el modelo asigna una de las 1000 clases de ImageNet a cada imagen, lo que sirve como paso previo de etiquetado para indexación o búsqueda.
- Prototipado de pipelines de visión en hardware Qualcomm: el repositorio incluye un script `run_edge_vision_qc.py` con evaluación sobre un `.npz`, útil para validar la precisión y el rendimiento del despliegue antes de integrarlo en producción.
- Benchmarking de cuantización y compilación QNN: el artefacto sirve como referencia para comparar la fidelidad de la cuantización W8A16 frente al modelo FP32 (cosine de 0,995586) y para medir el impacto de la compilación estática en el throughput.
- Clasificación como etapa previa en sistemas de visión más complejos: puede actuar como extractor o clasificador rápido en un pipeline que combine detección y clasificación, aprovechando que la NPU queda libre para otras tareas.

## Benchmarks y rendimiento

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A16 | 103.41 MB | 14.23 FPS | 70.292 ms | 0.995586 |

Los datos provienen de la model card y se midieron en un QCS6490 DragonWing con Hexagon HTP v68 en modo `burst` y entrada 1x3x224x224. No se han publicado en la información disponible resultados de precisión top-1/top-5 sobre ImageNet-1K para este artefacto cuantizado.

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM de GPU; el binario ocupa 103,41 MB y se ejecuta en la NPU Hexagon del SoC.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing es el hardware de referencia medido). No se confirma compatibilidad con otras versiones de HTP en la información disponible.
- Cabe en hardware edge: sí, está diseñado específicamente para SoCs Qualcomm con NPU Hexagon; no requiere GPU dedicada.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` (backend QNN), con descarga vía `huggingface-hub` y script `run_edge_vision_qc.py` incluido en el repositorio. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput: 70,292 ms de latencia mediana y 14,23 FPS en QCS6490 DragonWing con W8A16 y modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/swin-small-patch4-window7-224-QC | no disponible (base Swin-small) | 1x3x224x224 | 14,23 FPS / 70,292 ms en QCS6490; cosine 0,995586 vs FP32 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| microsoft/swin-small-patch4-window7-224 | no disponible | 1x3x224x224 | no disponible en la información | Apache-2.0 | Hugging Face (modelo base FP32) |
| Otras compilaciones QNN de clasificadores de visión | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base de Microsoft del que deriva: el artefacto QC es una compilación W8A16 para NPU Hexagon, mientras que el original es el modelo FP32 de referencia. No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de visión con entrada fija 1x3x224x224; no admite otras resoluciones ni tareas distintas de la clasificación en 1000 clases de ImageNet-1K.
- La cuantización W8A16 introduce una pérdida de fidelidad frente al FP32 (cosine de 0,995586), que puede traducirse en degradación de precisión top-1/top-5 no cuantificada en la información disponible.
- El binario está compilado para Hexagon HTP v68; no se garantiza su funcionamiento en otras versiones de HTP o SoCs Qualcomm sin recompilación.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Licencia Apache-2.0 heredada del modelo base; se debe consultar el archivo NOTICE del repositorio para obligaciones de atribución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria del artefacto.
- Riesgo de sesgos heredados del entrenamiento en ImageNet-1K (sesgos de representación de clases y contextos), no evaluados en la información disponible.
- No se han publicado métricas de precisión del modelo cuantizado sobre ImageNet-1K, por lo que la idoneidad para producción debe validarse con el conjunto de evaluación incluido (`swin-small-224_eval.npz`).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/swin-small-patch4-window7-224-QC
- Modelo base: https://huggingface.co/microsoft/swin-small-patch4-window7-224
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en el repositorio de Hugging Face)
- Aviso legal: NOTICE (referenciado en el repositorio de Hugging Face)
