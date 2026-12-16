# Xylolabs/convnext-large-384-QC

## Resumen

`Xylolabs/convnext-large-384-QC` es una compilación cuantizada del modelo de clasificación de imágenes `facebook/convnext-large-384` de Meta, empaquetada como context binaries de QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El autor es Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm. El modelo resuelve la inferencia de clasificación de imágenes ImageNet-1K en hardware de borde con entrada fija de 1x3x384x384, y su relevancia radica en que permite ejecutar una ConvNeXt-Large de 384 px directamente en aceleradores NPU de bajo consumo (plataforma QCS6490 DragonWing, Hexagon HTP v68) sin depender de GPU.

El artefacto se distribuye como binario ONNX de contexto compilado con cuantización estática W8A16 (pesos de 8 bits, activaciones de 16 bits) y se carga mediante `onnxruntime-qnn`. El repositorio ocupa 0,3 GB y el binario principal mide 255,42 MB. La licencia heredada del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Large (red convolucional pura con diseño modernizado tipo transformer), modelo base `facebook/convnext-large-384` |
| Parametros totales | no disponible (no se indica en la model card; el modelo base ConvNeXt-Large ronda los 198 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1x3x384x384) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), compilacion estatica para QNN |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | Apache-2.0 (heredada de `facebook/convnext-large-384`) |
| Formato de pesos | ONNX context binary para QNN (`convnext-large-384_w8a16_htpv68_ctx.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ConvNeXt-Large en su variante de 384 px de resolución de entrada, un modelo de clasificación de imágenes ImageNet-1K. ConvNeXt es una red convolucional que adopta decisiones de diseño propias de los transformers (convoluciones depthwise de kernel grande, normalización LayerNorm, activación GELU y proporciones de bloques invertidas). El repositorio no aporta detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esos datos deben consultarse en la model card de `facebook/convnext-large-384`.

La aportación técnica de esta ficha es la compilación: el modelo se convierte a un context binary estático de QNN dirigido al Hexagon Tensor Processor v68 en modo `burst`, con cuantización W8A16. La fidelidad numérica frente al modelo FP32 se mide con similitud coseno de 0,999044, lo que indica una degradación mínima por la cuantización. No se mencionan innovaciones adicionales como decodificación especulativa o atención lineal, ya que no aplican a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes ImageNet-1K con entrada fija de 1x3x384x384 píxeles.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Ejecución en modo `burst` sobre la plataforma QCS6490 DragonWing.
- Cuantización W8A16 con fidelidad coseno de 0,999044 frente a FP32.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo se ejecuta sobre la NPU Hexagon de un QCS6490 con 5,50 FPS y 181,838 ms de latencia mediana, adecuado para cámaras industriales o IoT donde no hay GPU disponible y el consumo energético es crítico.
- Inspección visual en fábrica: con entrada fija de 384x384 y un binario de 255,42 MB, se puede desplegar en equipos embebidos para clasificar piezas o detectar defectos en líneas de producción con latencia inferior a 200 ms por imagen.
- Vigilancia y analítica de vídeo en el borde: al procesar 5,5 imágenes por segundo en la NPU, permite clasificar fotogramas de cámaras de seguridad localmente sin enviar vídeo a la nube, reduciendo ancho de banda y cumpliendo requisitos de privacidad.
- Automatización de inventario y logística: clasificación de productos o paquetes en dispositivos móviles o terminales industriales con NPU Qualcomm, aprovechando la licencia Apache-2.0 para integrarlo en productos comerciales.
- Prototipado de visión en robótica de bajo consumo: el binario QNN se integra en robots o drones con SoC Qualcomm para tareas de reconocimiento de escena o navegación asistida por clasificación.
- Evaluación comparativa de cuantización: el repositorio incluye un script `run_edge_vision_qc.py` y un fichero `convnext-large-384_eval.npz` para medir precisión y latencia, útil como referencia para validar pipelines de compilación QNN en otros modelos de visión.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x384x384):

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A16 | 255.42 MB | 5.50 FPS | 181.838 ms | 0.999044 |

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible; la model card remite a `BENCHMARKS.md` para el desglose completo de precisión, que no se ha incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica VRAM de GPU; el modelo se ejecuta en NPU Hexagon. El binario QNN ocupa 255,42 MB.
- GPU recomendadas: no aplica; el artefacto está compilado específicamente para la NPU Hexagon HTP v68 de Qualcomm.
- Compatibilidad con GPU de consumo: no; requiere hardware Qualcomm con Hexagon NPU (plataforma QCS6490 DragonWing validada).
- Opciones de despliegue: `onnxruntime` junto con `onnxruntime-qnn`, más `numpy` y `huggingface-hub` para la descarga. El script de ejecución es `run_edge_vision_qc.py` con los parámetros `--ctx-onnx`, `--eval-npz` e `--iters`.
- Latencia y throughput estimados: 5,50 FPS y 181,838 ms de latencia mediana en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/convnext-large-384-QC | no disponible (base ConvNeXt-Large) | 1x3x384x384 | no aplica | Apache-2.0 | Hugging Face, formato QNN ONNX | W8A16, NPU Hexagon HTP v68, 5,50 FPS en QCS6490 |
| facebook/convnext-large-384 | no disponible | 1x3x384x384 | no aplica | Apache-2.0 | Hugging Face, PyTorch/safetensors | Modelo base sin cuantizar; requiere GPU/CPU |
| Otros clasificadores ImageNet en QNN | no disponible | variable | no aplica | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está compilado para un hardware concreto (Hexagon HTP v68, plataforma QCS6490 DragonWing); no es portable a otras NPU o GPU sin recompilación.
- La entrada es fija (1x3x384x384); no admite resoluciones variables sin recompilar el binario.
- La cuantización W8A16 introduce una degradación numérica (coseno 0,999044 frente a FP32), aceptable pero no idéntica al modelo original.
- No se han publicado métricas de precisión top-1/top-5 en la información disponible; debe consultarse `BENCHMARKS.md` antes de usarlo en producción.
- Es un clasificador ImageNet-1K de propósito general; no está entrenado para dominios específicos (médico, industrial, etc.) y puede presentar sesgos heredados del dataset de entrenamiento del modelo base.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente y no está avalado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/convnext-large-384-QC
- Modelo base: https://huggingface.co/facebook/convnext-large-384/tree/7f40923b33a5
- Repositorio del autor (assets y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, no enlazado directamente)
- Aviso legal: NOTICE (referenciado en la model card, no enlazado directamente)
