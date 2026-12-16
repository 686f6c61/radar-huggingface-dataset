# Xylolabs/siglip2-base-patch16-256-QC

## Resumen

Xylolabs/siglip2-base-patch16-256-QC es una version cuantizada del modelo de vision-lenguaje SigLIP 2 de Google, en concreto del checkpoint `google/siglip2-base-patch16-256` (revision `3f9f96cb90da`). El modelo original es un encoder dual (imagen y texto) entrenado con perdida sigmoidea, pensado para clasificacion de imagenes zero-shot y recuperacion imagen-texto. Esta variante ha sido convertida a binarios de contexto QNN de Qualcomm para ejecutarse en la NPU Hexagon de chips como el QCS6490 DragonWing.

La relevancia de esta ficha radica en que permite desplegar un modelo de vision-lenguaje de 256x256 en hardware edge de Qualcomm con aceleracion NPU, algo que el checkpoint original en PyTorch no ofrece de forma directa. Incluye dos encoders cuantizados en W8A16: uno de vision (256x256) y otro de texto (hasta 64 tokens), con tamanos de 135.9 MB y 97.1 MB respectivamente. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder dual imagen-texto (SigLIP 2), ViT patch16 con proyeccion de texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (segun model card) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones int16) en binarios QNN |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (repo de 0.7 GB) |

## Arquitectura y entrenamiento

El modelo base `google/siglip2-base-patch16-256` es un encoder dual de vision y lenguaje de la familia SigLIP 2. La rama de vision procesa imagenes de 256x256 con parches de 16x16, y la rama de texto codifica hasta 64 tokens. Ambas ramas producen embeddings en un espacio compartido que se comparan mediante producto escalar para tareas de clasificacion zero-shot y recuperacion. El entrenamiento original de SigLIP 2 utiliza una perdida sigmoidea sobre pares imagen-texto, en lugar de la softmax contrastiva clasica, lo que permite escalar el entrenamiento con pares independientes.

Esta variante QC no modifica la arquitectura: es una cuantizacion post-entrenamiento a W8A16 compilada a binarios de contexto QNN para la NPU Hexagon (HTP v68 en el hardware de referencia). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en la model card proporcionada. La innovacion tecnica destacable es la propia conversion a QNN, que habilita inferencia en NPU con latencias de decenas de milisegundos.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de embeddings imagen-texto.
- Recuperacion imagen-texto y texto-imagen en el espacio compartido del encoder dual.
- Codificacion de imagenes de 256x256 con parches de 16x16.
- Codificacion de texto multilingue hasta 64 tokens.
- Ejecucion en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso, vision generativa ni modo thinking; el modelo es un encoder discriminativo, no un generador.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge: el encoder de vision en W8A16 ocupa 135.9 MB y corre a 14.1 FPS en QCS6490, lo que permite etiquetar imagenes en camaras o dispositivos IoT sin conexion a la nube.
- Filtrado de contenido en tiempo real: con 55.0 QPS en el encoder de texto (64 tokens), se pueden evaluar descripciones o consultas contra un conjunto de etiquetas predefinidas en un pipeline de moderacion.
- Busqueda visual en galerias locales: los embeddings de imagen y texto permiten indexar y recuperar imagenes por descripcion textual en dispositivos con NPU Qualcomm.
- Automatizacion industrial con camaras: clasificacion zero-shot de piezas o defectos usando etiquetas textuales sin reentrenamiento, aprovechando la latencia de 71.10 ms por imagen.
- Asistencia a personas con discapacidad visual: descripcion de escenas mediante comparacion con vocabulario predefinido en un dispositivo portatil con chip Qualcomm.
- Clasificacion multilingue en comercio electronico: el encoder de texto multilingue permite etiquetar productos con descripciones en varios idiomas y compararlas contra imagenes de catalogo.
- Prototipado rapido de modelos de vision: al ser un formato ONNX/QNN ligero, sirve para validar pipelines de clasificacion zero-shot antes de invertir en entrenamiento especifico.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`), segun la model card:

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Vision (256x256) | QCS6490 DragonWing | W8A16 | 135.9 MB | 71.10 ms (14.1 FPS) | cos 0.9841 |
| Texto (64 tokens) | QCS6490 DragonWing | W8A16 | 97.1 MB | 18.19 ms (55.0 QPS) | cos 0.9991 |

No se han publicado resultados de benchmarks estandar (MMLU, ImageNet zero-shot, etc.) en la informacion disponible. Los datos de paridad son similitud coseno frente al modelo original, no exactitud de tarea.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los binarios QNN suman aproximadamente 233 MB (135.9 MB vision + 97.1 MB texto); el repo completo ocupa 0.7 GB.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Hexagon de Qualcomm (HTP v68 en QCS6490 DragonWing).
- No cabe en GPU consumer en el sentido habitual: no es un modelo para CUDA; requiere hardware Qualcomm con soporte QNN.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, numpy, tokenizers, pillow y huggingface-hub. El script de ejemplo es `run_siglip2_qc.py`.
- Latencia y throughput estimados: 71.10 ms por imagen (14.1 FPS) y 18.19 ms por consulta de texto de 64 tokens (55.0 QPS) en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/siglip2-base-patch16-256-QC | no disponible | 64 tokens | QNN (onnxruntime-qnn) | Apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-256 | no disponible | no disponible | PyTorch/safetensors | Apache-2.0 | Hugging Face |
| Otros encoders SigLIP 2 (variantes base/large) | no disponible | no disponible | PyTorch/safetensors | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a variantes de la misma familia, ya que no se dispone de datos de modelos alternativos cuantizados para NPU Qualcomm en la informacion proporcionada. La diferencia clave frente al checkpoint original es el formato QNN y la cuantizacion W8A16, que habilitan ejecucion en NPU a costa de una ligera perdida de paridad (cos 0.9841 en vision, cos 0.9991 en texto).

## Limitaciones y advertencias

- La cuantizacion W8A16 introduce perdida de paridad frente al modelo original (cos 0.9841 en vision), lo que puede degradar la exactitud en tareas sensibles.
- La longitud de contexto de texto esta limitada a 64 tokens, insuficiente para descripciones largas o prompts complejos.
- El modelo es un encoder discriminativo, no un generador: no produce texto libre ni razonamiento.
- Requiere hardware Qualcomm con NPU Hexagon y el runtime onnxruntime-qnn; no es portable a GPU NVIDIA o CPU sin reconversion.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez en la model card proporcionada.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas erroneas con alta confianza si las etiquetas no estan bien definidas.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip2-base-patch16-256-QC
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: BENCHMARKS.md (referenciado en la model card, no se proporciona URL directa)
- Licencia y avisos: NOTICE (referenciado en la model card, no se proporciona URL directa)
