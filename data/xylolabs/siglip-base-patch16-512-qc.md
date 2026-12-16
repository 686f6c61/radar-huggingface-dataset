# Xylolabs/siglip-base-patch16-512-QC

## Resumen

siglip-base-patch16-512-QC es una version cuantizada de google/siglip-base-patch16-512, una de las variantes del modelo SigLIP (Sigmoid Loss for Language-Image Pre-training) de Google, preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm. El modelo mantiene la arquitectura dual-encoder original: un codificador de vision que procesa imagenes de 512x512 píxeles con parches de 16x16 y un codificador de texto que maneja secuencias de hasta 64 tokens, ambos compilados en formato QNN con cuantizacion W8A16.

La relevancia de esta version radica en que permite ejecutar clasificacion zero-shot de imagenes en hardware de borde con NPU integrada, como el QCS6490 DragonWing, sin necesidad de GPU dedicada. Los binarios QNN ocupan 152,4 MB para el codificador de vision y 97,1 MB para el de texto, lo que facilita el despliegue en dispositivos con recursos limitados.

El modelo esta orientado a tareas de zero-shot-image-classification y se distribuye bajo licencia Apache-2.0, heredada del modelo base de Google. Es un proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder SigLIP (vision transformer + text encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (codificador de texto) |
| Tipos de cuantizacion | W8A16 (QNN context binaries) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base google/siglip-base-patch16-512 emplea la arquitectura SigLIP, que sustituye la perdida contrastiva softmax clasica por una perdida sigmoide independiente por par imagen-texto, lo que permite entrenar con lotes mas pequenos y sin necesidad de normalizacion global. El codificador de vision procesa imagenes de 512x512 con parches de 16x16, y el codificador de texto maneja hasta 64 tokens.

Esta version concreta no ha sido reentrenada: es una cuantizacion del modelo base a W8A16 compilada para la NPU Hexagon de Qualcomm (QNN). La cuantizacion se aplica a ambos encoders por separado, generando dos binarios independientes: uno para vision (152,4 MB) y otro para texto (97,1 MB). No se dispone de informacion sobre el proceso de calibracion ni sobre la composicion del dataset de entrenamiento original en la informacion proporcionada.

## Capacidades

- Clasificacion zero-shot de imagenes: el modelo puede asignar etiquetas arbitrarias definidas en texto a imagenes sin entrenamiento especifico para esas clases.
- Emparejamiento imagen-texto: genera embeddings alineados de imagen y texto para calcular similitud.
- Procesamiento de imagenes a resolucion 512x512 con parches de 16x16.
- Procesamiento de texto en ingles hasta 64 tokens.
- Ejecucion en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto ni imagenes.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Clasificacion de imagenes en dispositivos de borde: el modelo puede etiquetar imagenes capturadas por camaras en dispositivos con NPU Qualcomm (como el QCS6490) sin conexion a la nube, gracias a los binarios QNN de 152,4 MB y 469,62 ms de latencia por imagen.
- Moderacion de contenido visual: permite filtrar imagenes en tiempo real comparandolas contra descripciones textuales de categorias prohibidas, con un throughput de 2,1 FPS en el hardware de referencia.
- Organizacion automatica de bibliotecas de imagenes: el modelo puede clasificar fotos en categorias definidas por el usuario mediante zero-shot, sin necesidad de reentrenamiento.
- Sistemas de busqueda visual: generando embeddings de imagen y texto alineados, se puede implementar busqueda por descripcion textual en catalogos de productos o archivos fotograficos.
- Deteccion de productos en retail: clasificacion de articulos en estanterias o lineas de produccion usando etiquetas textuales definidas por el operador.
- Accesibilidad: descripcion de escenas o identificacion de objetos para aplicaciones asistivas en dispositivos moviles con NPU, procesando imagenes de 512x512 en menos de medio segundo.
- Control de calidad industrial: inspeccion visual automatizada en lineas de fabricacion donde se compara cada pieza contra descripciones textuales de defectos conocidos.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Vision (512x512) | QCS6490 DragonWing | W8A16 | 152,4 MB | 469,62 ms (2,1 FPS) | cos 0,9973 |
| Texto (64 tokens) | QCS6490 DragonWing | W8A16 | 97,1 MB | 18,39 ms (54,4 QPS) | cos 0,9973 |

La paridad coseno de 0,9973 indica una degradacion minima respecto al modelo original en precision flotante. No se han publicado resultados de benchmarks estandar (MMLU, ImageNet zero-shot, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en NPU; el modelo esta disenado para ejecutarse en la NPU Hexagon de Qualcomm, no en GPU.
- GPU recomendadas: no aplica; el formato QNN es especifico para NPU Hexagon.
- Hardware de referencia: QCS6490 DragonWing con Hexagon HTP v68.
- No cabe en GPU consumer porque los binarios son QNN context binaries, no pesos en formato estandar.
- Opciones de despliegue: onnxruntime-qnn (requiere el runtime de Qualcomm), con dependencias onnxruntime, numpy, tokenizers y huggingface-hub.
- Latencia: 469,62 ms por imagen (2,1 FPS) y 18,39 ms por consulta de texto (54,4 QPS) en el hardware de referencia.
- Throughput: limitado por el codificador de vision a 2,1 imagenes por segundo en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip-base-patch16-512-QC | no disponible | 64 tokens texto | ONNX/QNN W8A16 | Apache-2.0 | Hugging Face |
| google/siglip-base-patch16-512 | no disponible | 64 tokens texto | safetensors | Apache-2.0 | Hugging Face |
| CLIP ViT-B/16 | ~150M | 77 tokens texto | safetensors/ONNX | MIT | Hugging Face |

La diferencia clave frente al modelo base es la cuantizacion W8A16 y la compilacion para NPU Hexagon, que reduce el tamano a binarios de 152,4 MB y 97,1 MB y permite ejecucion en hardware de borde. Frente a CLIP, SigLIP emplea perdida sigmoide en lugar de softmax, lo que suele mejorar el rendimiento en zero-shot con menos recursos de entrenamiento, aunque no se dispone de numeros comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles en el codificador de texto; las etiquetas en otros idiomas pueden degradar el rendimiento.
- La ventana de contexto de texto es de solo 64 tokens, lo que limita la longitud de las descripciones de clase.
- La cuantizacion W8A16 introduce una degradacion minima (cos 0,9973) pero no nula respecto al modelo en precision flotante.
- Los binarios QNN son especificos para NPU Hexagon de Qualcomm; no son portables a GPU ni CPU sin conversion.
- El throughput de vision es bajo (2,1 FPS en QCS6490), lo que limita aplicaciones en tiempo real con video.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas cuando las etiquetas textuales son ambiguas o las imagenes contienen conceptos fuera de la distribucion de entrenamiento.
- Es un proyecto comunitario independiente; no hay soporte oficial de Qualcomm ni de Google para esta version cuantizada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- No se dispone de informacion sobre sesgos del modelo base en la documentacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip-base-patch16-512-QC
- Modelo base: https://huggingface.co/google/siglip-base-patch16-512
- Benchmarks detallados: https://huggingface.co/Xylolabs/siglip-base-patch16-512-QC/blob/main/BENCHMARKS.md
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
