# wilwil2468/siglip2-base-patch32-256-ONNX-w8

## Resumen

SigLIP 2 Base/32 (256 px) ONNX w8 es una version cuantizada a 8 bits (weight-only) del export ONNX del modelo de vision-lenguaje google/siglip2-base-patch32-256, publicada por el usuario wilwil2468. Se trata de un modelo de clasificacion de imagenes zero-shot basado en la arquitectura SigLIP 2, que combina un codificador de vision y un codificador de texto para calcular similitudes entre imagenes y descripciones textuales. El modelo original fue desarrollado por Google y esta disponible bajo licencia Apache 2.0.

El problema que resuelve esta variante concreta es la degradacion de precision que sufre el export int8 convencional en CPUs sin instrucciones i8mm (como el Snapdragon 695), donde los vectores de vision promedian una similitud coseno de 0.75 frente al modelo fp32. Esta version aplica cuantizacion simetrica en bloques de 32 sobre los pesos de las operaciones MatMul, manteniendo las activaciones cuantizadas por bloque en tiempo de ejecucion mediante MatMulNBits con accuracy_level 4 en ONNX Runtime 1.32. El resultado es una similitud coseno media de 0.999 en vision y 0.9998 en texto, con un rendimiento practicamente identico (114 ms frente a 117 ms por foto).

La relevancia actual reside en que permite desplegar un modelo de clasificacion zero-shot de calidad cercana a fp32 en dispositivos moviles y CPUs sin aceleracion int8 nativa, con un tamano de repositorio de 0.4 GB y pesos de 116 MB (vision) y 296 MB (texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision encoder + text encoder con atencion por pares) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 weight-only, bloques de 32 simetricos, activaciones por bloque en runtime (MatMulNBits, accuracy_level 4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (vision_model_w8.onnx, text_model_w8.onnx) + tokenizer.json |

## Arquitectura y entrenamiento

El modelo base google/siglip2-base-patch32-256 es un modelo SigLIP 2 con parches de 32x32 pixeles y resolucion de entrada de 256x256. SigLIP 2 emplea una funcion de perdida sigmoidea sobre pares imagen-texto en lugar de la softmax contrastiva de CLIP, lo que permite entrenar con lotes mas grandes y mejora el rendimiento en tareas de clasificacion zero-shot y recuperacion multimodal. El codificador de vision procesa la imagen en parches y el codificador de texto procesa la descripcion; ambos producen embeddings que se comparan mediante similitud coseno.

Esta variante concreta no reentrena el modelo: parte de los ficheros fp32 del export ONNX de onnx-community/siglip2-base-patch32-256-ONNX y aplica cuantizacion weight-only a 8 bits en bloques de 32 sobre los pesos de las MatMul. La tabla de palabras del modelo de texto se almacena como int8 con una escala por fila y se desquantiza tras la busqueda. No se modifica ningun otro componente. La validacion reportada por el autor muestra una similitud coseno media de 0.999 (peor caso 0.998) en vision sobre 38 fotos de movil en un Snapdragon 695, y 0.9998 (peor caso 0.997) en texto sobre 92 frases de busqueda.

## Capacidades

- Clasificacion de imagenes zero-shot: asigna etiquetas textuales arbitrarias a una imagen sin entrenamiento adicional.
- Recuperacion imagen-texto y texto-imagen mediante embeddings comparables por similitud coseno.
- Codificacion de imagenes con el codificador de vision (vision_model_w8.onnx, 116 MB).
- Codificacion de texto con el codificador de texto (text_model_w8.onnx, 296 MB) y tokenizer.json incluido.
- Ejecucion en CPU y dispositivos moviles mediante ONNX Runtime 1.32 con MatMulNBits.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo discriminativo de embeddings, no generativo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Clasificacion automatica de fotos en galerias moviles: el modelo asigna etiquetas zero-shot a cada imagen en aproximadamente 114 ms por foto en un Snapdragon 695, adecuado para indexacion local sin conexion.
- Moderacion de contenido en el dispositivo: comparar imagenes contra un conjunto de descripciones textuales de contenido no permitido usando similitud coseno, sin enviar datos a la nube.
- Busqueda semantica de imagenes: generar embeddings de vision y de consultas textuales con los dos codificadores y recuperar las imagenes mas cercanas por similitud coseno.
- Etiquetado de productos en comercio electronico: clasificar fotos de productos contra catalogos de categorias textuales sin reentrenamiento, aprovechando la naturaleza zero-shot.
- Filtrado de imagenes en pipelines de datos: descartar o priorizar imagenes segun criterios textuales antes de un entrenamiento posterior, con un coste de 0.4 GB de repositorio.
- Clasificacion en aplicaciones de accesibilidad: describir o categorizar escenas para usuarios con discapacidad visual mediante comparacion contra vocabularios predefinidos.
- Despliegue en entornos con CPU sin i8mm: esta variante mantiene una fidelidad de 0.999 de similitud coseno frente a fp32 donde el int8 convencional cae a 0.75, lo que la hace adecuada para hardware movil de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, ImageNet zero-shot, etc.) en la informacion disponible. El autor reporta unicamente metricas de fidelidad frente al modelo fp32:

| Metrica | Vision (38 fotos, Snapdragon 695) | Texto (92 frases) |
|---|---|---|
| Similitud coseno media vs fp32 | 0.999 | 0.9998 |
| Similitud coseno peor caso vs fp32 | 0.998 | 0.997 |
| Latencia por foto | 114 ms (vs 117 ms del int8 convencional) | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0.4 GB; los pesos cuantizados son 116 MB (vision) y 296 MB (texto), mas el tokenizer de 34 MB. La inferencia cabe en menos de 1 GB de RAM en CPU.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y dispositivos moviles con ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM, aunque el caso de uso principal es CPU.
- Dispositivos validados: Snapdragon 695 (probado por el autor con 114 ms por foto).
- Opciones de despliegue: ONNX Runtime 1.32 o superior con soporte de MatMulNBits y accuracy_level 4; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: 114 ms por foto en Snapdragon 695; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| wilwil2468/siglip2-base-patch32-256-ONNX-w8 | no disponible | no disponible | ONNX int8 weight-only | Apache 2.0 | Fidelidad 0.999 vs fp32 en CPU sin i8mm |
| onnx-community/siglip2-base-patch32-256-ONNX | no disponible | no disponible | ONNX fp32 | Apache 2.0 | Referencia fp32; mayor tamano |
| Export int8 convencional de SigLIP 2 | no disponible | no disponible | ONNX int8 | Apache 2.0 | Similitud coseno 0.75 en Snapdragon 695 segun el autor |
| google/siglip2-base-patch32-256 | no disponible | no disponible | PyTorch/safetensors | Apache 2.0 | Modelo base original de Google |

## Limitaciones y advertencias

- Es un modelo discriminativo de embeddings: no genera texto ni responde preguntas; no debe usarse para tareas generativas.
- La cuantizacion introduce una perdida minima pero no nula de fidelidad (peor caso 0.997 en texto, 0.998 en vision frente a fp32).
- Las metricas de fidelidad reportadas se obtuvieron sobre conjuntos pequenos (38 fotos y 92 frases) en un unico dispositivo (Snapdragon 695); no hay validacion en otros hardware ni en benchmarks estandar.
- No se dispone de informacion sobre sesgos, idiomas soportados ni rendimiento multilingue en la model card.
- Requiere ONNX Runtime 1.32 o superior con soporte de MatMulNBits y accuracy_level 4; versiones anteriores pueden no ejecutar correctamente la cuantizacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base y los exports de origen deben cumplir tambien sus terminos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wilwil2468/siglip2-base-patch32-256-ONNX-w8
- Modelo base: https://huggingface.co/google/siglip2-base-patch32-256
- Export ONNX fp32 de referencia: https://huggingface.co/onnx-community/siglip2-base-patch32-256-ONNX
