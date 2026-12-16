# Xylolabs/siglip-large-patch16-384-QC

## Resumen

`Xylolabs/siglip-large-patch16-384-QC` es una version cuantizada del modelo de vision-lenguaje SigLIP de Google (`google/siglip-large-patch16-384`), preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN. El modelo resuelve la tarea de clasificacion de imagenes zero-shot: dado un par de imagen y una lista de etiquetas textuales, devuelve la probabilidad de cada etiqueta sin necesidad de reentrenamiento.

La contribucion principal de esta publicacion no es el modelo base, sino el empaquetado en binarios de contexto QNN (QNN context binaries) con cuantizacion W8A16 (pesos de 8 bits, activaciones de 16 bits), que permite desplegar el codificador de vision y el codificador de texto directamente sobre hardware Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) con latencias medidas de 570,50 ms por imagen y 50,15 ms por consulta de texto. El repositorio ocupa 0,8 GB e incluye un script de ejecucion (`run_siglip2_qc.py`) e instrucciones de instalacion.

Es relevante para desarrolladores que necesitan llevar modelos de vision-lenguaje a dispositivos embebidos o de borde con aceleracion NPU, donde las librerias estandar de PyTorch no son viables y se requiere un formato de ejecucion especifico del fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (vision transformer con patch de 16x16 y resolucion 384x384, mas codificador de texto de 64 tokens) |
| Parametros totales | no disponible (el modelo base SigLIP large ronda los 880 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens para el codificador de texto |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | binarios de contexto QNN (QNN context binaries) para ONNX Runtime con backend QNN |

## Arquitectura y entrenamiento

El modelo base es SigLIP (`google/siglip-large-patch16-384`), un modelo de vision-lenguaje que combina un codificador de imagenes tipo vision transformer con patch de 16x16 y resolucion de entrada 384x384, y un codificador de texto limitado a 64 tokens. SigLIP emplea una funcion de perdida sigmoidea sobre pares imagen-texto en lugar de la softmax contrastiva clasica, lo que permite entrenar con pares independientes y es la base de su buen rendimiento en clasificacion zero-shot.

Esta publicacion concreta no reentrena el modelo: lo cuantiza y lo compila para la NPU Hexagon de Qualcomm. Los binarios incluidos son el codificador de vision (449,8 MB, W8A16) y el codificador de texto (333,6 MB, W8A16). La cuantizacion se aplica a pesos en 8 bits manteniendo activaciones en 16 bits, con una paridad medida frente al modelo original de coseno 0,9978 en vision y 0,9994 en texto. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Clasificacion de imagenes zero-shot: empareja una imagen con un conjunto arbitrario de etiquetas textuales y devuelve probabilidades.
- Recuperacion imagen-texto y texto-imagen mediante la similitud entre embeddings de ambos codificadores.
- Codificacion de imagenes a 384x384 con patches de 16x16.
- Codificacion de texto hasta 64 tokens en ingles.
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN (`onnxruntime-qnn`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de emparejamiento, no un modelo generativo.
- No dispone de modo de razonamiento (thinking mode), vision generativa ni audio.

## Casos de uso

- Clasificacion zero-shot en dispositivos de borde: el modelo permite etiquetar imagenes capturadas por una camara en un dispositivo con NPU Qualcomm (por ejemplo, QCS6490) sin reentrenar, usando un conjunto de etiquetas textuales definido en tiempo de ejecucion. La latencia medida de 570,50 ms por imagen (1,8 FPS) es adecuada para aplicaciones de inspeccion o monitorizacion no critica en tiempo real.
- Filtrado y moderacion de contenido visual: se pueden definir etiquetas como "contenido seguro", "violencia", "desnudos" y clasificar imagenes entrantes en el propio dispositivo antes de enviarlas a un servidor, reduciendo el trafico y los costes de nube.
- Busqueda semantica de imagenes en local: indexando los embeddings de imagen generados por el codificador de vision y consultando con texto en ingles (hasta 64 tokens), se puede construir un buscador de imagenes sin conexion en dispositivos con NPU.
- Organizacion automatica de bibliotecas fotograficas: clasificar fotos por escena, objeto o persona con etiquetas predefinidas y agruparlas automaticamente, aprovechando la ventana de 64 tokens del codificador de texto para consultas cortas.
- Sistemas de control de calidad industrial: en lineas de produccion con camaras y hardware Qualcomm, clasificar piezas como "correcta", "defectuosa", "rayada" o "fuera de tolerancia" sin necesidad de un modelo supervisado especifico.
- Asistencia a personas con discapacidad visual: un dispositivo portatil con NPU puede describir el entorno comparando la imagen capturada contra un vocabulario de etiquetas predefinido, con latencias de decenas de milisegundos para el texto y algo mas de medio segundo para la imagen.
- Prototipado rapido de clasificadores: permite validar en hardware real si un conjunto de etiquetas textuales separa correctamente las clases de un dominio antes de invertir en entrenamiento supervisado.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, realizadas en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
| --- | --- | --- | ---: | --- | ---: |
| Vision (384x384) | QCS6490 DragonWing | W8A16 | 449,8 MB | 570,50 ms (1,8 FPS) | cos 0,9978 |
| Texto (64 tokens) | QCS6490 DragonWing | W8A16 | 333,6 MB | 50,15 ms (19,9 QPS) | cos 0,9994 |

No se han publicado resultados de benchmarks estandar (ImageNet zero-shot, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los binarios suman aproximadamente 783 MB (449,8 MB de vision + 333,6 MB de texto), mas el overhead de ONNX Runtime y del runtime QNN.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Hexagon de Qualcomm (HTP v68 en el caso medido). No se ha validado en GPU NVIDIA o AMD en la informacion proporcionada.
- Cabe en hardware de borde con NPU Qualcomm (QCS6490 DragonWing y plataformas compatibles con Hexagon HTP v68). No se especifica compatibilidad con otras versiones de HTP.
- Opciones de despliegue: ONNX Runtime con backend QNN (`onnxruntime-qnn`), segun las instrucciones de la model card. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de emparejamiento).
- Latencia y throughput medidos: 570,50 ms por imagen (1,8 FPS) y 50,15 ms por consulta de texto (19,9 QPS) en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/siglip-large-patch16-384-QC | no disponible (base SigLIP large) | 64 tokens | Binarios QNN (W8A16) | Apache-2.0 | Hugging Face |
| google/siglip-large-patch16-384 | no disponible (base SigLIP large) | 64 tokens | PyTorch/safetensors | Apache-2.0 | Hugging Face |
| google/siglip-base-patch16-384 | no disponible (base SigLIP base) | 64 tokens | PyTorch/safetensors | Apache-2.0 | Hugging Face |
| openai/clip-vit-large-patch14-336 | no disponible | 77 tokens | PyTorch/safetensors | MIT (segun el repositorio original) | Hugging Face |

La diferencia clave frente al modelo base es el formato de ejecucion: esta version esta compilada para NPU Qualcomm, mientras que el original requiere PyTorch o un runtime generico. Frente a SigLIP base, la version large ofrece mayor capacidad a cambio de mas memoria y latencia. CLIP es una alternativa con ventana de texto algo mayor (77 tokens) pero con una funcion de perdida contrastiva distinta.

## Limitaciones y advertencias

- El codificador de texto esta limitado a 64 tokens y solo soporta ingles; las etiquetas en otros idiomas pueden degradar la precision.
- Es un modelo de emparejamiento, no generativo: no produce texto libre, no razona y no admite tool calling ni agentes.
- Riesgo de alucinacion entendido como falsos positivos en la clasificacion: las etiquetas textuales mal formuladas o ambiguas pueden producir puntuaciones poco fiables.
- La cuantizacion W8A16 introduce una perdida de paridad medida de coseno 0,9978 (vision) y 0,9994 (texto) frente al modelo original; en dominios sensibles conviene validar el impacto.
- Los binarios estan compilados para Hexagon HTP v68 (QCS6490 DragonWing); no se garantiza su funcionamiento en otras versiones de HTP ni en otros SoC Qualcomm.
- La licencia Apache-2.0 permite uso comercial, pero se debe revisar el archivo NOTICE incluido en el repositorio.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip-large-patch16-384-QC
- Modelo base: https://huggingface.co/google/siglip-large-patch16-384
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks (BENCHMARKS.md, referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
