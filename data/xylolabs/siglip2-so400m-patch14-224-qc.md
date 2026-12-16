# Xylolabs/siglip2-so400m-patch14-224-QC

## Resumen

Xylolabs/siglip2-so400m-patch14-224-QC es una cuantizacion W8A16 del modelo SigLIP2 SO400M de Google, empaquetada como binarios de contexto QNN para ejecutarse sobre la NPU Hexagon de Qualcomm mediante onnxruntime-qnn. Se trata de un modelo dual-encoder de recuperacion imagen-texto y clasificacion zero-shot: un encoder de vision que procesa imagenes de 224x224 y un encoder de texto con 64 tokens de contexto y dimension de embedding 1152.

El modelo base, google/siglip2-so400m-patch14-224, es la variante SO400M (aproximadamente 400 millones de parametros) de la familia SigLIP2, que mejora SigLIP original con entrenamiento contrastivo y mejoras en el manejo de texto y resolucion. Esta version cuantizada reduce los pesos a 8 bits con activaciones en 16 bits (W8A16) para habilitar inferencia en hardware movil y edge con aceleracion NPU.

Es relevante porque permite desplegar un modelo de vision-lenguaje de 400M en dispositivos con Snapdragon/Hexagon sin necesidad de GPU, con latencias medidas de 295,5 ms por imagen (3,4 FPS) y 69,1 ms por texto (14,5 QPS) en un QCS6490 DragonWing, manteniendo alta paridad numerica frente a FP32 (coseno 0,9921 en vision y 0,9987 en texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder transformer (vision encoder + text encoder), familia SigLIP2 |
| Parametros totales | Aproximadamente 400M (variante SO400M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64 tokens en el encoder de texto; imagenes de 224x224 con patch 14 |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en binarios QNN |
| Idiomas soportados | Ingles y multilingue (segun metadatos del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon) para onnxruntime-qnn; repo de 1,6 GB |

## Arquitectura y entrenamiento

SigLIP2 es un modelo dual-encoder de tipo contrastivo: un encoder de vision (ViT con patch de 14 y entrada de 224x224) y un encoder de texto independiente que proyectan imagenes y textos a un espacio comun de dimension 1152. La similitud entre embeddings permite clasificacion zero-shot y recuperacion imagen-texto mediante comparacion coseno o producto escalar. La variante SO400M corresponde a un ViT de tamano "shape-optimized" de aproximadamente 400 millones de parametros.

El entrenamiento del modelo base SigLIP2 (Google) emplea objetivos contrastivos tipo sigmoid loss sobre pares imagen-texto a gran escala, con mejoras respecto a SigLIP en el tratamiento de textos largos y en la calidad de las representaciones. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF/DPO (en modelos de vision-lenguaje contrastivos no suele aplicarse RLHF). Esta version concreta de Xylolabs no reentrena el modelo: unicamente cuantiza los pesos a W8A16 y los compila a binarios de contexto QNN para la NPU Hexagon.

La innovacion destacable de esta ficha es el empaquetado para NPU: los binarios de vision (495,1 MB) y texto (450,2 MB) se ejecutan en modo `burst` sobre Hexagon HTP v68, con paridad coseno superior a 0,99 frente a FP32.

## Capacidades

- Clasificacion zero-shot de imagenes: asignar etiquetas arbitrarias en texto a una imagen sin reentrenamiento.
- Recuperacion imagen-texto y texto-imagen mediante embeddings en espacio comun de dimension 1152.
- Procesamiento de imagenes de 224x224 con patch de 14.
- Codificacion de textos de hasta 64 tokens.
- Soporte multilingue segun metadatos del modelo base (principalmente ingles, con capacidad multilingue).
- Ejecucion en NPU Qualcomm Hexagon via onnxruntime-qnn.
- No dispone de generacion de texto, tool calling, agentes, modo thinking, vision generativa ni audio: es un modelo de representacion, no un LLM.

## Casos de uso

- Clasificacion zero-shot en edge: en una camara o dispositivo IoT con Snapdragon, el modelo etiqueta imagenes capturadas contra un conjunto de prompts definidos en tiempo de ejecucion, sin reentrenar, con 3,4 FPS en QCS6490.
- Busqueda visual en galerias locales: indexar embeddings de imagenes (295,5 ms por imagen) y consultar con texto (69,1 ms por consulta) para recuperacion semantica en aplicaciones de fotos o archivos en dispositivo.
- Moderacion de contenido en movil: comparar imagenes subidas por el usuario contra prompts de categorias sensibles antes de enviarlas a la nube, reduciendo latencia y coste de red.
- Filtrado y organizacion automatica de inventario: en aplicaciones de retail o logistica con dispositivos rugged, clasificar fotos de productos contra catalogos textuales sin conexion.
- Accesibilidad: describir o etiquetar imagenes para usuarios con discapacidad visual en tiempo real en dispositivos moviles, aprovechando la NPU para no agotar bateria.
- Preprocesado en pipelines de vision: generar embeddings de imagen para alimentar un sistema de recomendacion o deduplicacion en el propio dispositivo antes de sincronizar con servidor.
- Verificacion de coincidencia imagen-texto: comprobar si una imagen corresponde a una descripcion dada en aplicaciones de comercio o aseguradoras, con inferencia local.

## Benchmarks y rendimiento

Datos proporcionados por el autor, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Tamano binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder de vision (224x224) | QCS6490 DragonWing | W8A16 | 495,1 MB | 295,5 ms (3,4 FPS) | 0,9921 cos vs FP32 |
| Encoder de texto (64 tokens) | QCS6490 DragonWing | W8A16 | 450,2 MB | 69,1 ms (14,5 QPS) | 0,9987 cos vs FP32 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (ImageNet zero-shot, COCO retrieval, MMLU, etc.) para esta version cuantizada ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 1,6 GB; los binarios QNN de vision (495,1 MB) y texto (450,2 MB) se cargan en memoria del dispositivo. En NPU Hexagon se usa memoria compartida del SoC, no VRAM dedicada.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm Hexagon (HTP v68 en QCS6490). No es un modelo pensado para GPU NVIDIA/AMD en este formato.
- Cabe en consumer GPU: no en el formato QNN distribuido. Para GPU habria que usar el modelo base google/siglip2-so400m-patch14-224 en PyTorch/ONNX estandar, que si cabe en GPUs consumer de 8-16 GB.
- Opciones de despliegue: onnxruntime-qnn sobre dispositivos Qualcomm con Hexagon (QCS6490 y compatibles); el modelo base puede desplegarse con PyTorch, ONNX Runtime estandar, Transformers o TGI para entornos servidor.
- Latencia y throughput estimados: 295,5 ms por imagen (3,4 FPS) y 69,1 ms por texto (14,5 QPS) en QCS6490 DragonWing segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Xylolabs/siglip2-so400m-patch14-224-QC | ~400M | 64 tokens | Apache-2.0 | Binarios QNN para Hexagon | Cuantizado W8A16, edge NPU |
| google/siglip2-so400m-patch14-224 | ~400M | 64 tokens | Apache-2.0 | PyTorch/safetensors | Modelo base FP32/BF16, GPU/CPU |
| SigLIP original (so400m-patch14-384) | ~400M | 64 tokens | Apache-2.0 | PyTorch/safetensors | Version previa, resolucion 384 |
| CLIP ViT-L/14 | ~428M | 77 tokens | MIT (segun variante) | PyTorch/safetensors | Alternativa clasica de dual-encoder |

La ventaja diferencial de esta ficha es el despliegue en NPU Hexagon con cuantizacion W8A16 y paridad superior a 0,99 frente a FP32; el modelo base ofrece mayor precision numerica pero requiere GPU/CPU.

## Limitaciones y advertencias

- Es un modelo de representacion (embeddings), no un generador: no produce texto ni responde preguntas de forma generativa.
- Ventana de texto limitada a 64 tokens, lo que restringe prompts y etiquetas largas.
- Resolucion de imagen fija en 224x224 en esta version; objetos pequenos o detalles finos pueden perderse.
- La cuantizacion W8A16 introduce una pequena perdida de paridad (coseno 0,9921 en vision), aceptable para retrieval pero no identica a FP32.
- Sesgos heredados del dataset de entrenamiento del modelo base (principalmente datos web en ingles); el rendimiento multilingue puede ser desigual.
- Riesgo de alucinacion en clasificacion zero-shot: etiquetas ambiguas o fuera de distribucion pueden producir asignaciones erroneas con confianza alta.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el NOTICE y respetar las marcas de Qualcomm (proyecto comunitario no afiliado a Qualcomm).
- Dependencia de hardware Qualcomm Hexagon: no es portable a otras NPUs sin recompilacion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip2-so400m-patch14-224-QC
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-224
- Repositorio Tensix BFP GPTQ de Xylolabs (assets y contexto): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de onnxruntime-qnn: no disponible en la informacion proporcionada
- BENCHMARKS.md del repo: referenciado en la model card, no disponible como URL directa en la informacion proporcionada
