# Xylolabs/siglip2-base-patch16-512-QC

## Resumen

`siglip2-base-patch16-512-QC` es una version cuantizada y empaquetada para aceleracion NPU de Qualcomm Hexagon del modelo `google/siglip2-base-patch16-512`, publicado por el usuario Xylolabs. No es un modelo nuevo: se trata de un artefacto de despliegue que convierte los pesos originales en binarios de contexto QNN para ejecutarse con `onnxruntime-qnn` sobre hardware DragonWing/Hexagon, manteniendo el pipeline de zero-shot image classification.

El paquete incluye dos encoders cuantizados en W8A16: un encoder de vision a 512x512 (152,3 MB) y un encoder de texto multilingue de 64 tokens (97,0 MB). La relevancia practica radica en que permite ejecutar SigLIP2 en dispositivos edge con NPU Qualcomm, con latencias de 477 ms por imagen y 18,33 ms por consulta de texto en un QCS6490 DragonWing, y una paridad coseno frente al modelo original de 0,9916 (vision) y 0,9990 (texto).

La licencia es Apache-2.0, heredada de `google/siglip2-base-patch16-512`. El repositorio ocupa 0,7 GB y esta etiquetado con `en` y `multilingual`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 (vision transformer con patch 16 a 512x512 y encoder de texto multimodal); empaquetado como binarios QNN para Hexagon NPU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto; vision a 512x512 |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN (QNN context binaries) para `onnxruntime-qnn`; libreria `onnxruntime` |

## Arquitectura y entrenamiento

El modelo base es `google/siglip2-base-patch16-512`, un modelo de vision-lenguaje de tipo SigLIP2 con encoder de vision basado en transformer y parches de 16x16 sobre imagenes de 512x512, y un encoder de texto que produce embeddings alineados con las imagenes para clasificacion zero-shot. Esta version no reentrena el modelo: aplica cuantizacion W8A16 y compila los grafos a binarios QNN especificos para Hexagon HTP v68, con soporte para el modo `burst`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esos detalles corresponden a la model card de `google/siglip2-base-patch16-512` y no se incluyen en la informacion proporcionada. La innovacion tecnica de este artefacto es el empaquetado para NPU con paridad numerica verificada (coseno 0,9916 en vision y 0,9990 en texto) y latencias medidas en hardware concreto.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de embeddings de imagen y texto.
- Generacion de embeddings de vision para imagenes de 512x512.
- Generacion de embeddings de texto multilingue con ventana de 64 tokens.
- Ejecucion en NPU Qualcomm Hexagon mediante `onnxruntime-qnn` (QNN context binaries).
- Soporte de despliegue edge en hardware DragonWing (QCS6490, HTP v68).
- No se documentan capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generativa ni audio.

## Casos de uso

- Clasificacion zero-shot en dispositivos edge: el modelo permite etiquetar imagenes contra un conjunto arbitrario de descripciones textuales sin reentrenamiento, ejecutandose en la NPU de un QCS6490 con 477 ms por imagen y 18,33 ms por consulta de texto.
- Moderacion de contenido en camaras o dispositivos IoT: al caber en el presupuesto de memoria de un SoC con NPU Hexagon (152,3 MB de encoder de vision), se puede filtrar imagenes localmente antes de enviarlas a la nube.
- Busqueda visual en bibliotecas de imagenes: el encoder de vision produce embeddings de 512x512 que se indexan y se consultan con el encoder de texto multilingue para recuperacion semantica.
- Automatizacion de inventario o control de calidad industrial: clasificacion de imagenes de producto en linea de produccion con etiquetas definidas en texto, sin necesidad de reentrenar un clasificador por categoria.
- Asistencia a personas con discapacidad visual en dispositivos portatiles: descripcion por etiquetas zero-shot de escenas capturadas por camara, ejecutando inferencia local en la NPU.
- Prototipado de pipelines multimodales en entornos Qualcomm: validacion de integracion `onnxruntime-qnn` y comparacion de paridad numerica frente al modelo original antes de desplegar en produccion.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| Vision (512x512) | QCS6490 DragonWing | W8A16 | 152,3 MB | 476,94 ms (2,1 FPS) | cos 0,9916 |
| Texto (64 tokens) | QCS6490 DragonWing | W8A16 | 97,0 MB | 18,33 ms (54,6 QPS) | cos 0,9990 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas estandar (MMLU, ImageNet zero-shot, etc.) para este artefacto cuantizado.

## Requisitos de hardware

- VRAM/memoria: los binarios QNN ocupan 152,3 MB (vision) y 97,0 MB (texto); el repo completo pesa 0,7 GB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, probado en QCS6490 DragonWing en modo `burst`.
- No esta pensado para GPU consumer (RTX 4090, etc.) ni para ejecucion en CUDA; el formato es QNN context binary.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers`, `pillow` y `huggingface-hub`; script de ejemplo `run_siglip2_qc.py`.
- Latencia medida: 476,94 ms por imagen (2,1 FPS) y 18,33 ms por consulta de texto (54,6 QPS) en QCS6490.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/siglip2-base-patch16-512-QC` | no disponible | 64 tokens texto / 512x512 vision | 2,1 FPS vision, 54,6 QPS texto en QCS6490 | Apache-2.0 | Hugging Face, formato QNN |
| `google/siglip2-base-patch16-512` | no disponible | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face, pesos originales |
| Otras variantes SigLIP2 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Es un artefacto de despliegue especifico para NPU Qualcomm Hexagon; no es portable a GPU o CPU sin reconversion.
- La cuantizacion W8A16 introduce una perdida de paridad frente al modelo original (coseno 0,9916 en vision, 0,9990 en texto), que puede afectar a tareas sensibles.
- La ventana de texto esta limitada a 64 tokens, lo que restringe descripciones largas o prompts complejos.
- El modelo es de clasificacion zero-shot, no generativo: no produce texto libre ni respuestas conversacionales.
- Riesgo de sesgos y alucinacion heredado del modelo base `google/siglip2-base-patch16-512`; no se documentan evaluaciones de sesgo en la informacion disponible.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 permite uso comercial, pero se debe revisar el archivo `NOTICE` del repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip2-base-patch16-512-QC
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Revision del modelo base citada: https://huggingface.co/google/siglip2-base-patch16-512/tree/a89f5c5093f9
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Aviso de licencia: NOTICE (en el repositorio de Hugging Face)
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
