# Xylolabs/siglip2-base-patch16-224-QC

## Resumen

SigLIP 2 Base Patch16-224 QC es una version cuantizada del modelo de vision-lenguaje google/siglip2-base-patch16-224, publicada por Xylolabs y empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo conserva la doble torre original (encoder de vision y encoder de texto) en precision W8A16 y se distribuye en formato ONNX Runtime con el proveedor de ejecucion onnxruntime-qnn, pensado para inferencia en el borde (edge) sobre hardware Qualcomm.

Su proposito es ejecutar clasificacion de imagenes zero-shot y tareas de alineacion imagen-texto directamente en la NPU Hexagon, reduciendo el consumo energetico y la latencia frente a ejecutar el modelo en CPU o GPU. El repositorio ocupa 0,7 GB e incluye dos binarios: el encoder de vision (153,1 MB) y el encoder de texto (97,0 MB).

Es relevante porque permite desplegar un modelo SigLIP 2 en dispositivos con NPU Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing) sin necesidad de reentrenar ni reexportar, manteniendo una paridad coseno de 0,9904 en vision y 0,9982 en texto respecto al modelo FP32 original. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble torre (vision + texto), base SigLIP 2 con patch 16 y resolucion 224 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de texto (encoder de texto) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN para Hexagon NPU |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint google/siglip2-base-patch16-224 (commit 75de2d55ec2d). SigLIP 2 emplea una arquitectura de doble torre con un encoder de vision tipo ViT con parches de 16x16 a resolucion 224x224 y un encoder de texto independiente, alineados mediante una funcion de perdida sigmoidea sobre pares imagen-texto. En esta version, ambos encoders se han convertido a binarios de contexto QNN y cuantizado a W8A16 para ejecutarse sobre la NPU Hexagon (HTP v68) en modo burst.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card solo documenta el proceso de cuantizacion y los resultados de paridad. La innovacion tecnica destacable es la exportacion a onnxruntime-qnn con binarios QNN especificos para Hexagon, lo que permite ejecutar ambos encoders en la NPU con una perdida de fidelidad muy baja respecto a FP32.

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas textuales arbitrarias.
- Alineacion imagen-texto (similitud coseno entre embeddings de vision y de texto).
- Generacion de embeddings de imagen (224x224) y de texto (hasta 64 tokens).
- Soporte multilingue en el encoder de texto (etiquetas en varios idiomas).
- Ejecucion en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de vision-lenguaje de doble torre, no un modelo generativo.
- No dispone de modo thinking, vision generativa, audio ni capacidades conversacionales.

## Casos de uso

- Clasificacion de imagenes en el borde: el modelo permite etiquetar imagenes en dispositivos con NPU Qualcomm usando etiquetas textuales definidas en tiempo de ejecucion, sin reentrenamiento, con latencias de 77,6 ms por imagen (12,9 FPS) en QCS6490.
- Filtrado y moderacion de contenido visual: comparar imagenes contra descripciones textuales de categorias prohibidas o permitidas directamente en el dispositivo, evitando enviar imagenes a la nube.
- Organizacion automatica de galerias y archivos fotograficos: generar embeddings de imagen y texto para agrupar o buscar fotos por descripcion en lengua natural, aprovechando el soporte multilingue del encoder de texto.
- Busqueda visual en aplicaciones moviles o industriales: indexar imagenes por embeddings y recuperar las mas similares a una consulta textual, con 18,4 ms por consulta de texto (54,5 QPS).
- Vision por computador en robotica o IoT: integrar el modelo en pipelines de inspeccion o navegacion asistida donde la NPU Hexagon ofrece bajo consumo y latencia determinista.
- Deteccion zero-shot de defectos o categorias en linea de produccion: definir etiquetas textuales de defectos y clasificar imagenes de camara en tiempo real sin reentrenar el modelo.
- Clasificacion de documentos escaneados o tickets: combinar el encoder de texto (64 tokens) con el de vision para asignar categorias a imagenes de documentos en dispositivos de punto de venta.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst) segun la model card:

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Vision (224x224) | QCS6490 DragonWing | W8A16 | 153,1 MB | 77,6 ms (12,9 FPS) | 0,9904 cos vs FP32 |
| Texto (64 tokens) | QCS6490 DragonWing | W8A16 | 97,0 MB | 18,4 ms (54,5 QPS) | 0,9982 cos vs FP32 |

No se han publicado resultados de benchmarks estandar (MMLU, ImageNet, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon (HTP v68 o compatible), con onnxruntime-qnn instalado.
- Tamano en disco: 0,7 GB para el repositorio completo; 153,1 MB el encoder de vision y 97,0 MB el de texto.
- No cabe en GPU consumer en el sentido habitual: esta disenado para ejecutarse en la NPU Hexagon, no en CUDA.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el repositorio incluye el script run_siglip2_qc.py para inferencia.
- Latencia y throughput estimados en QCS6490: 77,6 ms por imagen (12,9 FPS) y 18,4 ms por consulta de texto (54,5 QPS) en modo burst.
- Dependencias: onnxruntime, onnxruntime-qnn, numpy, tokenizers, pillow y huggingface-hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SigLIP 2 Base Patch16-224 QC (este) | no disponible | 64 tokens | Apache-2.0 | Hugging Face (ONNX/QNN) | Cuantizado W8A16 para NPU Hexagon |
| google/siglip2-base-patch16-224 | no disponible | 64 tokens | Apache-2.0 | Hugging Face (PyTorch/safetensors) | Modelo base en FP32/FP16, sin cuantizar |
| CLIP ViT-B/16 | no disponible | 77 tokens | MIT (segun repositorio original) | Hugging Face | Alternativa clasica de doble torre, sin version QNN oficial |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de doble torre para clasificacion y alineacion imagen-texto: no genera texto ni mantiene conversaciones.
- La ventana de texto esta limitada a 64 tokens, lo que restringe etiquetas y descripciones largas.
- La cuantizacion W8A16 introduce una perdida de fidelidad respecto a FP32 (paridad coseno 0,9904 en vision y 0,9982 en texto); en tareas sensibles a pequenas diferencias de embedding puede ser relevante.
- Requiere hardware Qualcomm Hexagon y el proveedor onnxruntime-qnn; no es portable a GPU NVIDIA o CPU sin reexportar.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- No se documentan sesgos especificos del modelo base en la informacion disponible; como todo modelo de vision-lenguaje, puede heredar sesgos de los datos de entrenamiento de SigLIP 2.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip2-base-patch16-224-QC
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224/tree/75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Repositorio de assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
