# Rumiii/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview GGUF es una cuantizacion no oficial del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Rumiii en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de aproximadamente 98.492.739.727 parametros totales, con 7B parametros activos por token segun indica el sufijo A7B del nombre, disenado para tareas de image-text-to-text y conversacion.

El repositorio ofrece cuatro variantes de cuantizacion en formato GGUF compatibles con llama.cpp, incluida una version MXFP4_MOE de 55,2 GB que conserva los expertos originales en MXFP4 y cuantiza el resto a Q8_0, junto con variantes Q3_K_M, Q2_K y BF16. La relevancia principal de esta ficha es que permite ejecutar un modelo MoE de casi 100B parametros en hardware mas modesto mediante cuantizacion, aunque el autor advierte explicitamente que las pruebas realizadas son solo smoke tests y no benchmarks de calidad.

El modelo se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license, con restricciones para empresas con ingresos anuales superiores a 1.000 millones de dolares y para negocios de Model-as-a-Service.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun tags del repositorio |
| Parametros totales | 98.492.739.727 |
| Parametros activos | 7B (segun sufijo A7B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_M, Q2_K, BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp) |

Detalles adicionales de los ficheros cuantizados:

| Cuantizacion | Tamano | Notas |
|---|---|---|
| MXFP4_MOE | 55,2 GB | Recomendada. Expertos originales MXFP4, Q8_0 en el resto |
| Q3_K_M | 49,2 GB | Recuantizada, con perdida |
| Q2_K | 37,8 GB | Recuantizada, con mucha perdida |
| BF16 | 59,9 GB | Expertos originales MXFP4, BF16 en el resto |

El repositorio incluye ficheros `mmproj-*` para entrada de imagen y `mtp-*` como modelo draft opcional para decodificacion especulativa. El tamano total del repo es de 219,3 GB.

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura Mixture of Experts, con 98.492.739.727 parametros totales y 7B parametros activos, lo que sugiere un diseno disperso en el que solo una fraccion de los expertos se activa por token. El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, desarrollado por Mistral, y esta ficha corresponde a una cuantizacion no oficial realizada con llama.cpp en el commit `c755a7284fb3ac631a8b8c551a269f5bfc195435` sobre la revision fuente `001e8a39c5a0559a4da5683056bcc5547f0a2a18`.

Las cuantizaciones con perdida (Q3_K_M y Q2_K) se generaron usando la importance matrix del repositorio unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas del modelo base mas alla de la propia arquitectura MoE y la existencia de un modelo MTP (multi-token prediction) para decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun los tags `conversational` y el pipeline `image-text-to-text`.
- Procesamiento de imagen como entrada, mediante los ficheros `mmproj-*` incluidos en el repositorio.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Decodificacion especulativa mediante el modelo draft `mtp-*` incluido.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Inferencia local de un modelo MoE de ~98B parametros: la variante MXFP4_MOE de 55,2 GB permite ejecutar el modelo en una GPU de 80 GB o en configuraciones multi-GPU consumer, algo inviable con los pesos completos en BF16.
- Despliegue con llama.cpp: el repositorio esta pensado para `llama-server` con la flag `--jinja` y contexto configurable (el ejemplo usa `-c 16384`), lo que facilita integraciones en entornos sin infraestructura de servidor dedicada.
- Aplicaciones de vision-lenguaje: al incluir los ficheros `mmproj-*`, el modelo puede recibir imagenes junto con texto, adecuado para tareas de descripcion de imagenes o preguntas sobre contenido visual.
- Aceleracion de inferencia con decodificacion especulativa: el fichero `mtp-*` actua como draft model para reducir la latencia en generacion autoregresiva.
- Evaluacion y experimentacion con modelos MoE cuantizados: util para investigadores que quieran comparar el efecto de distintas cuantizaciones (MXFP4_MOE, Q3_K_M, Q2_K, BF16) sobre el mismo modelo base.
- Entornos con restricciones de memoria: las variantes Q3_K_M (49,2 GB) y Q2_K (37,8 GB) permiten ajustar el modelo a GPUs de menor capacidad, aceptando perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las pruebas realizadas consisten en un prompt aritmetico corto en CPU por cada fichero, y que vision (una imagen de color solido) y MTP solo se comprobaron con MXFP4_MOE. Se trata de smoke tests, no de benchmarks de calidad, y el contexto largo no fue probado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 55,2 GB para MXFP4_MOE, 49,2 GB para Q3_K_M, 37,8 GB para Q2_K y 59,9 GB para BF16, segun los tamanos de fichero publicados.
- GPU recomendadas: no especificadas por el autor. Por tamano de pesos, MXFP4_MOE y BF16 requieren GPUs de 80 GB (A100 80GB, H100) o configuraciones multi-GPU; Q3_K_M y Q2_K podrian caber en configuraciones de 48 GB (A6000, L40S) o multi-GPU consumer.
- Cabe en consumer GPU: no de forma directa en una sola GPU consumer de 24 GB; requeriria reparto entre varias GPUs o uso de CPU offloading.
- Opciones de despliegue: llama.cpp (comando de ejemplo `llama-server -hf Rumiii/NemoChonk-Nano-95B-A7B-Preview-GGUF:MXFP4_MOE --jinja -c 16384`), con soporte de `mmproj-*` para vision y `mtp-*` para decodificacion especulativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (GGUF, este repo) | 98,5B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en HF (Rumiii) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 98,5B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Pesos originales en HF |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 98,5B totales / 7B activos | no disponible | misma licencia base | GGUF en HF (Unsloth) |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con estos u otros modelos.

## Limitaciones y advertencias

- Cuantizacion no oficial: el autor declara explicitamente que no esta afiliado a Mistral.
- Las variantes Q3_K_M y Q2_K son recuantizaciones con perdida; Q2_K se describe como "muy lossy".
- Las pruebas de calidad son smoke tests (un prompt aritmetico corto en CPU), no benchmarks; el contexto largo no fue probado.
- Los ficheros IQ3_XXS e IQ2_XXS fallaron y pueden estar ausentes del repositorio.
- Licencia: misma que el modelo base. Los negocios de Model-as-a-Service y las organizaciones con ingresos anuales superiores a 1.000 millones de dolares necesitan un acuerdo separado con Mistral.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- No se dispone de informacion sobre longitud de contexto soportada mas alla del ejemplo de 16384 tokens en el comando de lanzamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rumiii/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GGUF de Unsloth (importancia matrix): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Licencia: LICENSE.md en el repositorio del modelo base
