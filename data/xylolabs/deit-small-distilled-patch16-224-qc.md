# Xylolabs/deit-small-distilled-patch16-224-QC

## Resumen

`Xylolabs/deit-small-distilled-patch16-224-QC` es una build cuantizada en formato QNN context binary del modelo `facebook/deit-small-distilled-patch16-224`, un Vision Transformer (DeiT-Small) destilado para clasificacion de imagenes en ImageNet-1K con entrada fija de `1x3x224x224`. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y esta empaquetado para ejecutarse sobre la NPU Hexagon (HTP v68) de los SoC Qualcomm mediante `onnxruntime-qnn`.

El interes practico del modelo no esta en la arquitectura en si, sino en el empaquetado: es un binario precompilado en precision `W8A16` (pesos en int8, activaciones en fp16) de 43,68 MB que alcanza 43,70 FPS con 22,884 ms de latencia mediana en un QCS6490 DragonWing, manteniendo una similitud coseno de 0,997925 frente al modelo FP32 de referencia. Esto lo convierte en una pieza util para inferencia de vision en el borde (edge) sobre hardware Qualcomm, donde el despliegue tradicional de ONNX Runtime con backend QNN requiere compilar el grafo para la version concreta de HTP.

El repo ocupa 0,1 GB e incluye el contexto ONNX, un fichero `eval.npz` y un script `run_edge_vision_qc.py` para ejecutar la evaluacion. La licencia es Apache-2.0, heredada del modelo base de Facebook.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-Small, patch 16, 224x224) |
| Parametros totales | no disponible (el modelo base DeiT-Small tiene ~22 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones fp16), binario QNN estatico |
| Idiomas soportados | no disponible (tarea de vision, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binary (`.onnx` para onnxruntime-qnn), 43,68 MB |

## Arquitectura y entrenamiento

El modelo subyacente es DeiT-Small destilado (`deit-small-distilled-patch16-224`), un Vision Transformer con tokenizacion por parches de 16x16 sobre imagenes de 224x224, entrenado originalmente por Facebook con destilacion de un teacher (RegNet) para reducir la dependencia de datos etiquetados. La ficha no aporta detalles adicionales sobre el dataset de entrenamiento, el numero de tokens o el proceso de destilacion; esos datos pertenecen a la model card del modelo base y no se reproducen aqui.

La innovacion tecnica de esta publicacion concreta es el pipeline de cuantizacion y compilacion: se toma el modelo base, se cuantiza a W8A16 y se compila como QNN context binary estatico para Hexagon HTP v68 en modo `burst`. El resultado es un grafo ejecutable directamente sobre la NPU sin necesidad de compilacion en tiempo de despliegue, lo que reduce el tiempo de arranque y el consumo en dispositivos con SoC Qualcomm.

## Capacidades

- Clasificacion de imagenes en ImageNet-1K (1000 clases) con entrada fija `1x3x224x224`.
- Inferencia acelerada en NPU Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Ejecucion en modo `burst` para maximizar throughput en el SoC QCS6490 DragonWing.
- Evaluacion reproducible con el fichero `eval.npz` y el script `run_edge_vision_qc.py`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes en camaras de borde: el modelo procesa fotogramas de 224x224 a ~43 FPS en QCS6490, suficiente para tareas de reconocimiento de objetos o escenas en tiempo real sobre dispositivos con NPU Hexagon.
- Control de calidad industrial en lineas de produccion: integrado en un SoC Qualcomm dentro de una camara industrial, clasifica piezas o defectos con latencia de ~23 ms por imagen, sin depender de la nube.
- Clasificacion de documentos escaneados en dispositivos moviles: al ser un binario de 43,68 MB ejecutable en NPU, permite categorizar formularios o tickets en el propio dispositivo, preservando la privacidad de los datos.
- Sistemas de vigilancia con deteccion de eventos: el throughput de 43,70 FPS permite analizar flujos de video a resolucion reducida en camaras IP con SoC Qualcomm, filtrando escenas antes de enviar alertas.
- Prototipado de pipelines de vision en edge: el script `run_edge_vision_qc.py` y el `eval.npz` permiten validar la precision del binario cuantizado frente al modelo FP32 antes de desplegarlo en produccion.
- Investigacion en cuantizacion W8A16 para NPU: el binario sirve como referencia reproducible para comparar tecnicas de cuantizacion y compilacion QNN en hardware Hexagon, con metricas publicadas de latencia, throughput y similitud coseno.
- Clasificacion de imagenes medicas de bajo coste en dispositivos portatiles: en escenarios donde se requiere inferencia local sin conectividad, el modelo puede clasificar imagenes de 224x224 en un dispositivo con NPU Qualcomm con consumo reducido.

## Benchmarks y rendimiento

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, modo burst, 1x3x224x224) | W8A16 | 43,68 MB | 43,70 FPS | 22,884 ms | 0,997925 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible; al ser un clasificador de vision, esos benchmarks no aplican.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible; el binario pesa 43,68 MB y esta pensado para ejecutarse en NPU Hexagon, no en GPU.
- GPU recomendadas: no aplica; el modelo esta compilado para Hexagon HTP v68 (QCS6490 DragonWing) y no para CUDA/ROCm.
- Cabe en consumer GPU: no es el objetivo; el formato QNN context binary es especifico de Qualcomm.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con el binario `deit-small-distilled-patch16-224_w8a16_htpv68_ctx.onnx`; el script `run_edge_vision_qc.py` facilita la ejecucion.
- Latencia y throughput estimados: 22,884 ms de latencia mediana y 43,70 FPS en QCS6490 DragonWing en modo burst (datos medidos por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/deit-small-distilled-patch16-224-QC | no disponible (~22 M segun DeiT-Small, no confirmado) | 1x3x224x224 | QNN context binary (W8A16) | Apache-2.0 | Hugging Face, 0 descargas |
| facebook/deit-small-distilled-patch16-224 | no disponible (~22 M) | 1x3x224x224 | PyTorch / safetensors | Apache-2.0 | Hugging Face |
| DeiT-Tiny / DeiT-Base (familia DeiT) | no disponible | 1x3x224x224 | PyTorch / ONNX | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a variantes de la familia DeiT; no se dispone de datos de benchmarks comparativos entre esta build QNN y otras builds en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador de vision puro: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- La entrada es fija (`1x3x224x224`); no admite resoluciones variables sin recompilar.
- El binario esta compilado especificamente para Hexagon HTP v68 (QCS6490 DragonWing) en modo burst; no es portable a otras versiones de HTP ni a GPU sin recompilacion.
- La cuantizacion W8A16 introduce una perdida de precision frente a FP32 (coseno 0,997925), aceptable para clasificacion pero no despreciable en aplicaciones sensibles.
- Riesgo de sesgo y alucinacion heredado del modelo base DeiT entrenado en ImageNet-1K; no se documentan analisis de sesgo en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente, no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.
- No se documentan limitaciones de idioma porque la tarea no implica texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/deit-small-distilled-patch16-224-QC
- Modelo base: https://huggingface.co/facebook/deit-small-distilled-patch16-224/tree/3559f915da87
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Licencia: NOTICE (referenciado en la model card, sin URL directa disponible)
