# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F2s_mc_o2-lr5e-6-letter-full_SFT

## Resumen

Este repositorio contiene un ajuste fino (SFT) del modelo multimodal Qwen2.5-VL-3B-Instruct, publicado por el usuario rsoohyun213. Se trata de un checkpoint derivado del modelo base de Qwen (3.000 millones de parametros, tarea image-text-to-text) entrenado mediante TRL 1.3.0 sobre un conjunto de datos de razonamiento espacial, segun se deduce del nombre del experimento en Weights & Biases. El modelo mantiene la arquitectura y el pipeline del Qwen2.5-VL-3B-Instruct original, pero incorpora pesos reentrenados para la tarea especifica del autor.

El interes practico de este repositorio es limitado: cuenta con 0 descargas y 0 likes, no incluye licencia explicita ni lista de idiomas, y el nombre del checkpoint revela un experimento academico de ajuste fino (v7, learning rate 5e-6, configuracion "letter/full_SFT") en lugar de un modelo de proposito general. Aun asi, sirve como ejemplo reproducible de SFT multimodal con TRL y puede ser util para quienes investiguen ajuste fino de modelos vision-lenguaje de 3B.

Dado que se deriva de Qwen2.5-VL-3B-Instruct, hereda las capacidades multimodales del modelo base (comprension de imagen y texto, razonamiento, OCR y grounding visual), aunque el ajuste puede haber alterado su comportamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-lenguaje), segun el campo `qwen2_5_vl` |
| Parametros totales | 3B (heredados del modelo base Qwen2.5-VL-3B-Instruct; recuento no verificado en este repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la documentacion del repo (el base Qwen2.5-VL-3B-Instruct soporta hasta 128K tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin especificar) |
| Formato de pesos | safetensors |
| Tarea (pipeline) | image-text-to-text |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |
| Tamano del repo | 30,0 GB |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Framework de entrenamiento | TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5, Tokenizers 0.22.2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal de 3.000 millones de parametros que combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text. El repositorio no documenta cambios estructurales respecto al modelo base, por lo que se asume que conserva su arquitectura, incluidos los mecanismos de atencion y el procesado de imagenes del Qwen2.5-VL.

El entrenamiento se realizo mediante Supervised Fine-Tuning (SFT) con TRL 1.3.0. El identificador del checkpoint (`v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F2s_mc_o2_cfalse_g1_lr5e-6_letter@full_SFT`) y el enlace al proyecto de Weights & Biases `spatial_reasoning@SFT-full` indican que el ajuste se oriento a razonamiento espacial, con una tasa de aprendizaje de 5e-6 y una configuracion experimental que incluye "only_blocks" y "letter". No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que se uso SFT.

## Capacidades

- Generacion de texto condicionada a imagen y a texto (pipeline image-text-to-text).
- Comprension de imagenes heredada del Qwen2.5-VL-3B-Instruct: descripcion visual, OCR y razonamiento sobre contenido visual.
- Formato conversacional (chat) con roles de usuario y asistente, segun la model card original.
- Compatible con text-generation-inference y endpoints de Hugging Face.
- Capacidad de razonamiento espacial reforzada por el ajuste fino, segun el nombre del proyecto de entrenamiento.
- Soporte de tool calling / function calling: no documentado en este repositorio (el base Qwen2.5-VL lo soporta, pero el ajuste no lo garantiza).
- Capacidades multilingues: no documentadas en este repositorio.

## Casos de uso

- **Evaluacion de tecnicas de SFT multimodal**: replicar el pipeline de TRL 1.3.0 con el checkpoint como referencia para comparar configuraciones de ajuste fino sobre Qwen2.5-VL-3B.
- **Investigacion en razonamiento espacial**: el proyecto asociado se denomina `spatial_reasoning`, por lo que el modelo puede emplearse en tareas de interpretacion de relaciones espaciales en imagenes periciales o capturas de pantalla.
- **Prototipado de asistentes visuales en laboratorio**: usar el checkpoint en entornos de investigacion (GPU unica consumer o A10/A100) para validar flujos de image-text-to-text antes de pasar a un modelo base sin ajustar.
- **OCR y extraccion de texto de documentos**: el modelo base Qwen2.5-VL-3B-Instruct destaca en lectura de texto en imagenes; util para pipelines de digitalizacion en los que se quiera evaluar el efecto del ajuste.
- **Generacion de descripciones visuales**: integracion en un pipeline de `transformers.pipeline("text-generation")` para describir imagenes en tareas de accesibilidad o catalogacion.
- **Banco de pruebas para inferencia con TGI**: al ser compatible con text-generation-inference y endpoints, sirve para medir latencia y throughput en despliegues de huggingface text-generation-inference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni de los benchmarks multimodales de Qwen2.5-VL (MMMU, DocVQA, etc.), y los resultados del modelo base no son transferibles sin verificacion.

## Requisitos de hardware

- No se dispone de requisitos de VRAM documentados en el repositorio; el recuento de parametros no esta verificado.
- Segun el autor no inferir tamano de pesos ni VRAM a partir del tamano del repo (30,0 GB), que incluye checkpoints intermedios y optimizador del entrenamiento.
- Para un modelo multimodal de ~3B en fp16 se suele necesitar en torno a 7-10 GB de VRAM solo para pesos; con cuantizacion de 8 bits o 4 bits se reduce sustancialmente. Esta cifra es una estimacion generica y no esta verificada para este checkpoint.
- GPUs recomendadas: no disponibles en el repositorio; en general, el base Qwen2.5-VL-3B-Instruct se ejecuta en A10, A100, H100, RTX 4090, RTX 3090 y similares.
- Despliegue: compatible con transformers, text-generation-inference y endpoints de Hugging Face (etiquetas `endpoints_compatible`). No se documenta soporte de GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rsoohyun213/Qwen2.5-VL-3B-Instruct-...full_SFT | 3B (herederos del base, no verificado) | no disponible en este repo (hasta 128K en el base) | no disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | 3B | hasta 128K tokens | Apache-2.0 (segun Qwen; verificar en el repo original) | Hub de Qwen, ampliamente usado |
| Otros ajustes SFT de Qwen2.5-VL-3B | 3B | no disponible | variable | repositorios comunitarios en el Hub |

La comparativa se reduce al modelo base, ya que el repositorio no proporciona datos de rendimiento ni licencia que permitan una comparacion cuantitativa. No hay informacion sobre modelos alternativos comparables en la documentacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no hay una licencia explicita en el repositorio, lo que impide confirmar las condiciones de uso comercial. Heredar la licencia del modelo base no esta garantizado por la documentacion.
- Idiomas no especificados: no se documenta que idiomas soporta ni si el ajuste afecto al multilingueismo del modelo base.
- Riesgo de alucinacion: es un modelo de 3B; en tareas visuales complejas puede inventar detalles de la imagen, y el ajuste especifico puede haber degradado capacidades generales del base.
- Sesgos: no hay informacion sobre los datos de SFT ni sobre sesgos conocidos; el dataset de entrenamiento no esta descrito.
- Al ser un experimento academico con 0 descargas y 0 likes, no hay validacion comunitaria que respalde su calidad en produccion.
- Funcionalidades como tool calling, function calling y modo thinking no estan documentadas en este repositorio; no deben asumirse.
- El nombre del checkpoint indica multiples experimentos intermedios (v7, `c_false`, `g1`); el autor no explica que configuracion exacta corresponde a este release.
- El enlace de la model card al proyecto de Weights & Biases apunta a una URL de CoreWeave (`forge.coreweave.com`); puede no ser accesible publicamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F2s_mc_o2-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Proyecto de entrenamiento en Weights & Biases (referenciado en la model card): https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/rame177t
