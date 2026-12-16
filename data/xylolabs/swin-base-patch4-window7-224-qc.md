# Xylolabs/swin-base-patch4-window7-224-QC

## Resumen

`Xylolabs/swin-base-patch4-window7-224-QC` es una build cuantizada y compilada del clasificador de imagenes `microsoft/swin-base-patch4-window7-224` (Swin Transformer, ImageNet-1K, entrada `1x3x224x224`) empaquetada como context binaries de QNN para ejecutarse sobre la NPU Hexagon de Qualcomm. El autor, Xylolabs, no es el desarrollador original de la arquitectura: se trata de un proyecto comunitario independiente que redistribuye los pesos transformados para el runtime `onnxruntime-qnn`.

La relevancia practica reside en el formato: no es un modelo generativo ni un LLM, sino un artefacto de inferencia de vision por computador precompilado para aceleracion NPU en dispositivos edge (referencia medida sobre QCS6490 DragonWing, Hexagon HTP v68). El repositorio ocupa 0,2 GB y la build concreta es estatica `W8A16` (activaciones en 16 bits, pesos en 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (hierarchical vision transformer con shifted windows, patch 4, window 7, resolucion 224) |
| Parametros totales | no disponible (el modelo base `microsoft/swin-base-patch4-window7-224` es de escala "base", ~88 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija `1x3x224x224`) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), build estatico |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin etiquetas de idioma) |
| Licencia | Apache-2.0 (heredada de `microsoft/swin-base-patch4-window7-224`) |
| Formato de pesos | ONNX / QNN context binary (`.onnx` compilado para HTP v68), tamano del binario 147,90 MB |

## Arquitectura y entrenamiento

El modelo subyacente es un Swin Transformer de Microsoft: un transformer jerarquico de vision que aplica self-attention por ventanas desplazadas (shifted windows) sobre tokens derivados de parches de 4x4, con resolucion de ventana 7 y entrada 224x224. Esta diseno reduce el coste cuadratico de la atencion respecto a un ViT plano al restringirla a ventanas locales y desplazar su particion entre bloques.

Los pesos originales se entrenaron para clasificacion en ImageNet-1K (1000 clases). La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de ajuste adicionales. Sobre esos pesos, Xylolabs aplica cuantizacion post-entrenamiento a W8A16 y compila el grafo a un context binary QNN estatico dirigido a Hexagon HTP v68; el binario resultante mide 147,90 MB.

## Capacidades

- Clasificacion de imagenes en 1000 clases (ImageNet-1K) con entrada RGB de 224x224.
- Inferencia puramente discriminativa: no genera texto, no razona y no produce descripciones.
- Ejecucion acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn` (context binary QNN).
- Modo de ejecucion `burst` en HTP v68, segun la medicion publicada.
- Sin soporte de tool calling, function calling, agentes ni capacidades multilingues.
- Sin modo de razonamiento ni capacidades de audio o video.

## Casos de uso

- Clasificacion en tiempo real en dispositivos edge: sobre QCS6490 el modelo entrega 10,59 FPS con 94,466 ms de latencia mediana, suficiente para etiquetado continuo de fotogramas en camaras industriales o IoT con presupuesto de ~100 ms por inferencia.
- Control de calidad visual en linea de produccion: clasificar piezas o defectos en 1000 categorias predefinidas en una NPU de bajo consumo, sin depender de la nube.
- Filtrado y enrutado de imagenes en camaras inteligentes: descartar o etiquetar capturas antes de subirlas, reduciendo ancho de banda y coste de almacenamiento.
- Preetiquetado para pipelines de anotacion: usar las predicciones ImageNet-1K como etiqueta inicial en un flujo de curación de datos, con revision humana posterior.
- Clasificacion de bajo consumo en wearables y dispositivos de bolsillo con SoC Qualcomm: el binario de 147,90 MB cabe en memoria de dispositivo y evita cargar un runtime de vision completo en CPU.
- Prototipado de vision en entornos Windows on ARM / Snapdragon: validar la precision del modelo cuantizado (coseno 0,990529 frente a FP32) antes de portar a otro hardware Hexagon.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x224x224`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A16 | 147,90 MB | 10,59 FPS | 94,466 ms | 0,990529 |

No se han publicado en la informacion disponible resultados de accuracy top-1/top-5 sobre ImageNet-1K para esta build cuantizada, ni comparativas con el modelo FP32 original.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing es la plataforma de referencia medida); no es un artefacto para GPU de escritorio ni para CPU generica.
- VRAM/RAM: no disponible como cifra de VRAM; el context binary ocupa 147,90 MB y el repo completo 0,2 GB.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU. En ausencia de Hexagon no hay ruta de ejecucion documentada en la informacion proporcionada.
- Cabe en dispositivo edge (SoC Qualcomm), no en el sentido de "consumer GPU": no se documenta soporte para RTX 4090, A100 ni H100.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_edge_vision_qc.py` incluido en el repo y descarga via `huggingface-hub`.
- Latencia y throughput medidos: 94,466 ms medianos y 10,59 FPS en QCS6490 con `--iters 100`; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/swin-base-patch4-window7-224-QC | no disponible (~88 M en el base, no confirmado) | 1x3x224x224 | ONNX + QNN context binary (HTP v68) | Apache-2.0 | Hugging Face, 0 descargas |
| microsoft/swin-base-patch4-window7-224 | no disponible (~88 M, no confirmado) | 1x3x224x224 | PyTorch / safetensors (modelo original) | Apache-2.0 | Hugging Face, modelo de referencia |
| Otras builds QNN de clasificadores de vision | no disponible | no disponible | ONNX + QNN | variable | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Es un artefacto de inferencia especifico de hardware: sin NPU Hexagon HTP v68 no hay ruta de ejecucion documentada; no es portable a GPU ni CPU sin reconvertir.
- La cuantizacion W8A16 introduce deriva respecto a FP32 (coseno 0,990529); no se publica la caida de accuracy top-1, por lo que el impacto real en calidad de clasificacion no esta cuantificado.
- Entrada fija `1x3x224x224`: no admite resoluciones variables ni tareas distintas de clasificacion.
- Modelo de vision sin capacidades de texto, razonamiento, agentes ni multilingues; no debe confundirse con un LLM.
- Riesgo de sesgo y alucinacion heredado del backbone ImageNet-1K: las 1000 clases son fijas y no cubren categorias fuera de ese vocabulario.
- Licencia Apache-2.0 heredada del modelo original; el proyecto es comunitario e independiente, no afiliado ni patrocinado por Qualcomm, y las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes: sin validacion externa ni soporte comunitario documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/swin-base-patch4-window7-224-QC
- Modelo original: https://huggingface.co/microsoft/swin-base-patch4-window7-224
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Aviso de licencia: `NOTICE` dentro del repositorio de Hugging Face
