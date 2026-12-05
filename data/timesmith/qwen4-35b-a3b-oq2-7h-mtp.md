# timesmith/Qwen4-35B-A3B-oQ2.7h-mtp

## Resumen

Qwen4-35B-A3B-oQ2.7h-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, publicado por el usuario timesmith en Hugging Face. El checkpoint original es un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B. La cuantizacion se ha realizado con la herramienta oQ de oMLX v0.8.5, orientada a pesos en formato MLX para ejecucion en hardware Apple Silicon.

El checkpoint resultante almacena 27.444 millones de parametros logicos en 26,5 GiB, con un promedio efectivo de 8,306 bits por peso en el conjunto del checkpoint, o 18,028 bits por peso si se excluye la tabla de embeddings N-gram. Esta estructura revela que buena parte del modelo original se ha sustituido por una tabla de embeddings N-gram cuantizada a 4 bits (20.480 millones de pesos, el 74,6% del total), mientras que el modelo de lenguaje propiamente dicho conserva solo 5.659 millones de pesos logicos. Ademas, el checkpoint incorpora una cabeza MTP (multi-token prediction) y un modulo de vision.

La relevancia de esta publicacion es limitada pero ilustrativa: muestra tecnicas de cuantizacion mixta agresiva con componentes N-gram para reducir el coste de almacenamiento y memoria en entornos MLX, e incluye decodificacion especulativa mediante la cabeza MTP. No obstante, el modelo no cuenta con descargas ni likes, no declara licencia ni idiomas, y no se ha publicado pipeline ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con cabeza MTP y modulo de vision |
| Parametros totales | 27.444.443.795 (checkpoint cuantizado); modelo original 35B segun nombre |
| Parametros activos | ~3B (segun sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El checkpoint deriva de un modelo Qwen4-35B-A3B de tipo mixture of experts, con un modulo de vision y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. La cuantizacion aplicada por oQ distribuye precision de forma no uniforme: el modelo de lenguaje (5.659 millones de pesos logicos) se almacena en 14,290 GB, la tabla de embeddings N-gram (20.480 millones de pesos) en 12,800 GB a 4 bits con grupo 32, el modulo de vision (0.447 millones de pesos) en 0,893 GB y la cabeza MTP (0.859 millones de pesos) en 0,510 GB. El resultado es un checkpoint de 28,493 GB en disco (26,536 GiB).

No se dispone de informacion sobre el dataset de entrenamiento del modelo original, el numero de tokens procesados, ni si se aplicaron tecnicas de RLHF o DPO. La model card solo documenta el proceso de cuantizacion, no el entrenamiento base. La innovacion tecnica destacable es la combinacion de cuantizacion mixta con una tabla N-gram de gran tamano para representar el vocabulario o patrones de secuencia, junto con la cabeza MTP para generacion especulativa.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque la cuantizacion agresiva puede degradar la calidad.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0.447 millones de pesos logicos.
- Decodificacion especulativa: la cabeza MTP de 0.859 millones de pesos permite predecir varios tokens por paso.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Ejecucion en MLX: disenado para Apple Silicon mediante la libreria MLX.

## Casos de uso

- Prototipado en Apple Silicon: el checkpoint esta en formato MLX y permite ejecutar un modelo MoE de gran tamano en equipos Mac con memoria unificada, gracias a la reduccion a 26,5 GiB de almacenamiento.
- Investigacion en cuantizacion mixta: sirve como referencia para estudiar el impacto de sustituir gran parte del modelo por una tabla N-gram a 4 bits y medir la perdida de calidad frente al modelo original.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite probar tecnicas de prediccion multi-token en pipelines de generacion.
- Evaluacion de modelos con vision en local: el modulo de vision integrado posibilita pruebas de comprension de imagenes en entornos MLX sin depender de la nube.
- Analisis de eficiencia memoria/calidad: util para comparar el rendimiento de un checkpoint de 8,306 bits/peso frente al modelo BF16 original en tareas de generacion.
- Docencia y divulgacion: ejemplo practico de cuantizacion no uniforme y de como se desglosa el almacenamiento por componente (lenguaje, embeddings, vision, MTP).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 28,5 GB para cargar el checkpoint completo en disco; en memoria se requiere espacio adicional para activaciones y cache KV.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 32 GB o superior (M1/M2/M3 Max o Ultra); no esta pensado para GPUs NVIDIA por el formato MLX.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo por el formato; en Mac con 32 GB o mas, si.
- Opciones de despliegue: MLX (libreria nativa); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.7h-mtp | 27,4B (cuantizado) | no disponible | no disponible | safetensors MLX | Hugging Face |
| Qwen4-35B-A3B (original) | 35B MoE | no disponible | no disponible | no disponible | no disponible |
| Alternativas MLX cuantizadas | no disponible | no disponible | no disponible | MLX | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion mixta agresiva (8,306 bits/peso efectivos) puede degradar la calidad respecto al modelo original, especialmente en tareas de razonamiento y codigo.
- El 74,6% de los pesos corresponde a una tabla N-gram a 4 bits, lo que sugiere una representacion muy comprimida del conocimiento linguistico.
- No se declara licencia, por lo que el uso comercial queda sin garantias legales.
- No se declaran idiomas soportados; el comportamiento multilingue es incierto.
- Riesgo de alucinacion no evaluado al no haber benchmarks publicados.
- El checkpoint tiene 0 descargas y 0 likes, sin validacion por parte de la comunidad.
- Formato MLX limita el despliegue a hardware Apple Silicon.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/timesmith/Qwen4-35B-A3B-oQ2.7h-mtp
- Repositorio de la herramienta oQ (oMLX): https://github.com/jundot/omlx
