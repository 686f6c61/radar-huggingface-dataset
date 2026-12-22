# waldie/Amuse-Glummer-30B-v1-NVFP4-Basalt

## Resumen

Amuse-Glummer-30B-v1-NVFP4-Basalt es un checkpoint cuantizado en NVFP4 del modelo TheDrummer/Amuse-Glummer-30B-v1, publicado por el usuario waldie. Se trata de una adaptacion de un finetune de 30.000 millones de parametros orientado a un formato hibrido denominado "Basalt", que conserva el decodificador de texto cuantizado con NVIDIA ModelOpt y reutiliza del checkpoint Muse-Glimmer-1.5-30B-NVFP4 el token embedding, la `lm_head`, la torre de vision, el adaptador y la proyeccion.

El modelo base pertenece a la familia Amuse-Glimmer de TheDrummer, un proyecto de finetunes de chat y rol con arquitectura multimodal (texto y vision). La relevancia de esta publicacion es practica: ofrece una version de 30B en formato NVFP4 (punto flotante de 4 bits nativo de las GPU NVIDIA Blackwell) con un repositorio de 19,3 GB, pensada para despliegue en hardware con soporte de FP4. No obstante, la informacion publicada es muy escasa: la model card no documenta contexto, idiomas, datos de entrenamiento ni benchmarks.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar las condiciones del modelo base y del checkpoint Muse-Glimmer del que se heredan componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + torre de vision + adaptador), segun los componentes citados en la model card |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (decodificador de texto cuantizado con NVIDIA ModelOpt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint NVFP4 para el runtime Basalt (tamano de repo 19,3 GB) |

## Arquitectura y entrenamiento

La model card describe un "Hybrid Muse Glimmer NVFP4 checkpoint for Basalt". El decodificador de texto (`model.language_model`) se cuantiza desde el finetune TheDrummer/Amuse-Glummer-30B-v1 mediante NVIDIA ModelOpt, mientras que el token embedding, la `lm_head`, la torre de vision, el adaptador y la proyeccion se toman del checkpoint Muse-Glimmer-1.5-30B-NVFP4. Esto implica una arquitectura multimodal con torre de vision y un adaptador que conecta las representaciones visuales con el decodificador de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas del modelo base. Tampoco se detalla la arquitectura interna del decodificador (atencion estandar, atencion lineal, etc.). El termino "Hybrid" en la model card sugiere una combinacion de componentes de distintos checkpoints, no necesariamente una arquitectura hibrida SSM/transformer, pero esto no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto en un modelo de 30B de la familia Amuse-Glimmer de TheDrummer, orientada a conversacion y rol.
- Procesamiento multimodal de imagenes: el checkpoint incluye torre de vision, adaptador y proyeccion heredados de Muse-Glimmer-1.5-30B-NVFP4.
- Cuantizacion NVFP4 para inferencia de bajo peso en GPU con soporte de FP4 (arquitectura NVIDIA Blackwell).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de chat conversacional en GPU Blackwell: el checkpoint NVFP4 reduce el peso del decodificador a 4 bits, permitiendo servir un modelo de 30B en menos VRAM que una version FP16 y con mayor throughput en hardware con soporte nativo de FP4.
- Asistentes con entrada de imagen: al incluir torre de vision y adaptador, el modelo puede recibir imagenes junto con texto para tareas de descripcion, respuesta a preguntas visuales o analisis de capturas.
- Personajes y roleplay en produccion: el modelo base Amuse-Glimmer esta orientado a conversacion de rol; el checkpoint cuantizado permite servir estas cargas con menor huella de memoria.
- Evaluacion de finetunes: util para investigadores que quieran comparar el comportamiento del finetune TheDrummer/Amuse-Glummer-30B-v1 en precision NVFP4 frente a otras cuantizaciones (GGUF, AWQ, etc.).
- Prototipado en entornos con runtime Basalt: el checkpoint esta empaquetado especificamente para el runtime Basalt, por lo que sirve como referencia de integracion de modelos NVFP4 en ese ecosistema.
- Inferencia local en estaciones de trabajo con GPU Blackwell: el tamano de 19,3 GB permite cargar el modelo en GPUs de gama profesional con 24-48 GB de VRAM, algo inviable en FP16 para un modelo de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,3 GB, por lo que se necesita al menos ~20-24 GB de VRAM para cargar los pesos NVFP4, mas memoria para el KV cache y activaciones.
- GPU recomendadas: NVIDIA Blackwell (serie B200, RTX 50xx) por el soporte nativo de NVFP4; en arquitecturas anteriores (Hopper, Ada) la ejecucion de NVFP4 requiere emulacion o no esta soportada por el runtime.
- Cabe en consumer GPU: previsiblemente en RTX 5090 (32 GB) y GPUs profesionales Blackwell con 24 GB o mas; no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: runtime Basalt (indicado en la model card); no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| waldie/Amuse-Glummer-30B-v1-NVFP4-Basalt | 30B | no disponible | NVFP4 | Apache 2.0 | Hugging Face (0 descargas) |
| TheDrummer/Amuse-Glummer-30B-v1 (base) | 30B | no disponible | pesos originales | no disponible en esta ficha | Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- La model card es extremadamente breve: no documenta contexto, idiomas, datos de entrenamiento ni evaluaciones, lo que dificulta validar el comportamiento en produccion.
- El checkpoint combina componentes de dos modelos distintos (decodificador de Amuse-Glummer-30B-v1 y resto de Muse-Glimmer-1.5-30B-NVFP4); esta mezcla puede introducir desalineaciones entre el decodificador y la torre de vision que no estan documentadas.
- La cuantizacion NVFP4 puede degradar la calidad respecto al modelo en precision completa; no se han publicado metricas de la perdida de rendimiento.
- Requiere hardware con soporte NVFP4 (NVIDIA Blackwell) y el runtime Basalt; no hay evidencia de compatibilidad con otros motores de inferencia.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 en este repositorio, pero deben verificarse las licencias del modelo base TheDrummer/Amuse-Glummer-30B-v1 y de Muse-Glimmer-1.5-30B-NVFP4 antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/waldie/Amuse-Glummer-30B-v1-NVFP4-Basalt
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Checkpoint de componentes: Muse-Glimmer-1.5-30B-NVFP4 (referenciado en la model card; URL no disponible en la informacion proporcionada)
