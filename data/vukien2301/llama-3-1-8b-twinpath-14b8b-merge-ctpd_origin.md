# vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-ctpd_origin

## Resumen

`Llama-3.1-8B-twinpath-14b8b-merge-ctpd_origin` es un checkpoint intermedio de un experimento de destilacion de conocimiento entre tokenizadores distintos (cross-tokenizer knowledge distillation) denominado TwinPath, publicado por el usuario vukien2301 en Hugging Face. El proceso parte de un modelo profesor de mayor tamano, `Qwen/Qwen2.5-14B-Instruct` (revision `cf98f3b3bbb4`), y lo destila sobre un estudiante de 8.030 millones de parametros, `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` (revision `0deaf1b0b334`), dentro del run `14b8b-merge` con semilla de entrenamiento 0.

El objetivo tecnico es transferir la capacidad instructiva y de preferencias de un modelo de 14B con tokenizador Qwen a un Llama-3.1-8B con tokenizador Llama, un escenario historicamente problematico porque las alineaciones token a token no coinciden y obligan a estrategias de correspondencia aproximada. El autor lo situa en la interseccion de destilacion cross-tokenizer y optimizacion de preferencias, usando prompts de `HuggingFaceH4/ultrafeedback_binarized`.

Es relevante ahora porque los checkpoints intermedios de este tipo (el sufijo `ctpd_origin` indica el punto correspondiente al learning rate seleccionado sobre los prompts de desarrollo) documentan como varian las perdidas durante el entrenamiento y permiten reproducir o auditar el procedimiento. El repositorio no declara idiomas soportados ni licencia propia, y no incluye resultados de evaluacion, por lo que debe tratarse como material de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer autoregresivo (Llama 3.1, derivado de xsample/Llama-3.1-MIG-Tulu-3-8B-SFT) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1, no declarada en el repo) |
| Tipos de cuantizacion | no publicados en el repo; los pesos se distribuyen en bfloat16 (convertibles a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en el repo; el autor remite a la licencia de xsample/Llama-3.1-MIG-Tulu-3-8B-SFT y a la licencia de Meta Llama |
| Formato de pesos | safetensors (bfloat16) con tokenizer incluido |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1 de 8B en configuracion densa, obtenido por ajuste fino del estudiante `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT`. El entrenamiento sigue el esquema TwinPath de destilacion cross-tokenizer: el profesor `Qwen/Qwen2.5-14B-Instruct` genera senales supervisadas que se transfieren al estudiante pese a que ambos usan vocabularios y tokenizadores diferentes. El checkpoint publicado corresponde al origen (`ctpd_origin`) del run `14b8b-merge`, es decir, al learning rate elegido sobre un conjunto de prompts de desarrollo, con semilla 0.

La parte de optimizacion de preferencias se apoya en prompts de `HuggingFaceH4/ultrafeedback_binarized`, un corpus de comparaciones de respuestas generadas por modelos, lo que tb permite aplicar metodos de preferencia (DPO y variantes) sobre pares aceptados/rechazados. El repositorio adjunta un fichero `training.json` con los hiperparametros completos y la curva de perdida de cada actualizacion, que es la unica fuente de trazabilidad del entrenamiento disponible. No se documentan en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset ni innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del estudiante Tulu-3 y de la senal del profesor Qwen2.5-14B-Instruct.
- Modelado de preferencias: el entrenamiento con datos de UltraFeedback Binarized orienta las respuestas hacia las opciones marcadas como preferidas.
- Razonamiento multi-turno y seguimiento de instrucciones, condicionado por el modelo base; no hay evaluacion publicada que lo cuantifique.
- Capacidades de codigo y matematicas: no disponibles como datos verificables en la informacion proporcionada; se asume lo que aporte el estudiante SFT.
- Tool calling / function calling: no declarado en la model card.
- Soporte de agentes y razonamiento multi-paso: no declarado.
- Capacidades multilingues: no declaradas (idiomas "no disponibles").
- Capacidades especiales (vision, audio, modo de pensamiento): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Investigacion sobre destilacion cross-tokenizer: usar el checkpoint para estudiar como se transfieren preferencias entre tokenizadores distintos, comparando la curva de perdida de `training.json` con otros checkpoints del mismo run.
- Reproducibilidad de experimentos de preferencia: el repositorio fija profesor, estudiante, revisiones (`cf98f3b3bbb4` y `0deaf1b0b334`), semilla 0 y dataset, lo que permite replicar el procedimiento en laboratorio.
- Punto de partida para ajuste fino adicional: al ser un checkpoint `ctpd_origin`, sirve como inicializacion para continuar el entrenamiento con otros learning rates o mas pasos sin partir del estudiante original.
- Evaluacion comparativa de profesores: permite medir cuanto del comportamiento de Qwen2.5-14B-Instruct se retiene en un estudiante de 8B con tokenizador Llama mediante pruebas propias de instrucciones y preferencias.
- Experimentos de alineacion con DPO: el uso de UltraFeedback Binarized facilita reutilizar el modelo en pipelines de optimizacion de preferencias con pares de respuestas.
- Docencia y formacion tecnica: ejemplo reproducible de un pipeline completo de destilacion y optimizacion de preferencias con transformers, util en cursos de IA aplicada.
- Pruebas de inferencia con vLLM o TGI: al ser un Llama 3.1 estandar en safetensors, puede cargarse en los motores habituales para medir latencia y throughput en banco de pruebas propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: en bfloat16 los 8.030 millones de parametros ocupan aproximadamente 16 GB de pesos, por lo que se necesita una GPU de 24 GB o mas para cargarlo completo sin cuantizar.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos, cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y A10G (24 GB) con margen para cache KV.
- Cuantizacion a 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 4,5-5 GB, cabe en GPUs consumer de 8 GB como RTX 3070 u RTX 4060, con contexto reducido.
- Para entrenamiento o ajuste fino completo el checkpoint en bfloat16 requiere configuracion multi-GPU (A100/H100 de 40-80 GB o varias RTX 4090 con ZeRO); no hay datos de optimizacion oficial en la informacion proporcionada.
- Motores de despliegue compatibles por formato y tag: transformers, text-generation-inference y endpoints compatibles (tags del repo). vLLM, llama.cpp y Ollama no estan declarados, aunque el formato safetensors Llama 3.1 permite convertirlo a GGUF mediante herramientas externas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-ctpd_origin | 8,03B | no disponible | sin benchmarks | no disponible (remite a licencia del base) | Hugging Face, 0 descargas |
| xsample/Llama-3.1-MIG-Tulu-3-8B-SFT (modelo base) | ~8B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (profesor) | ~14B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de contexto de ninguno de los tres modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Llama 3.1 y de datos de UltraFeedback, hereda los sesgos habituales de ambos, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado; el modelo es un checkpoint intermedio de un run de investigacion sin pruebas de calidad.
- Limitaciones de contexto o idioma: los idiomas no estan declarados y no se especifica longitudes de contexto validadas para este checkpoint.
- Restricciones de licencia: el repositorio no declara licencia propia; el uso queda sujeto a la licencia del base `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y a la licencia de Meta Llama, lo que conviene revisar antes de cualquier uso comercial.
- Es un checkpoint `ctpd_origin`, no necesariamente el mejor del run; el autor lo describe como el learning rate elegido en los prompts de desarrollo, y no se aportan metricas de evaluacion.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion comunitaria del modelo.
- No se declaran herramientas de tool calling ni agentes; algunos pipelines de TGI pueden requerir plantilla de chat explicita no incluida en la informacion proporcionada.
- Los pesos dereferenciados en bfloat16 ocupan ~16 GB, por lo que el uso en entornos de produccion con GPU limitada exige cuantizacion adicional no verificada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-ctpd_origin
- Modelo base (estudiante): xsample/Llama-3.1-MIG-Tulu-3-8B-SFT (referenciado en la model card)
- Modelo profesor: Qwen/Qwen2.5-14B-Instruct, revision `cf98f3b3bbb4` (referenciado en la model card)
- Dataset: HuggingFaceH4/ultrafeedback_binarized (referenciado en la model card)
- Fichero de entrenamiento: `training.json` dentro del repositorio del modelo (no se ha podido verificar su URL directa en la informacion proporcionada)
