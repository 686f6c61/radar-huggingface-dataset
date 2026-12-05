# Shiftedx/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-MLX-MIXED-VISION-MTPLX

## Resumen

Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-MLX-MIXED-VISION-MTPLX es una conversion a formato MLX del modelo AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16, publicada por el usuario Shiftedx. Se trata de una variante cuantizada en precision mixta (4 y 8 bits afines) disenada especificamente para ejecutarse en Apple Silicon mediante la libreria MLX y el runtime MTPLX, que anade decodificacion especulativa basada en prediccion multi-token (MTP). El modelo conserva capacidades multimodales (image-text-to-text), tool calling y razonamiento, y se distribuye como una version "uncensored" del linaje Qwen3.8.

El modelo cuenta con 27.356.728.560 parametros totales (aproximadamente 27,36 mil millones) y un repositorio de 23,8 GB. La receta de cuantizacion mantiene en BF16 los 96 tensores de proyeccion de entrada recurrentes, los 333 tensores de vision y los 15 tensores MTP nativos, mientras que el resto del backbone del modelo de lenguaje se reparte entre 168 modulos de 4 bits y 234 modulos de 8 bits. Esta mezcla busca preservar la calidad en las partes mas sensibles (recurrencia, vision y draft MTP) reduciendo el peso total para caber en memoria unificada de equipos Apple.

La relevancia actual del modelo radica en su enfoque de optimizacion para hardware de consumo Apple: segun la model card, alcanza 60,97 tok/s en decodificacion con profundidad MTP 3 sobre un M4 Max de 64 GiB, lo que supone 3,19x respecto a la decodificacion autorregresiva (19,10 tok/s). Es una publicacion de acceso temprano (early-access) con licencia Apache-2.0 heredada, orientada a desarrolladores que quieran probar inferencia multimodal y especulativa en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes recurrentes (proyecciones de entrada recurrentes), vision encoder y cabezas MTP nativas; formato MLX |
| Parametros totales | 27.356.728.560 (aprox. 27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens verificados con retrieval exacto y KV sin cuantizar; un intento de 260.096 tokens excedio la memoria disponible |
| Tipos de cuantizacion | Precision mixta: 168 modulos afines de 4 bits, 234 modulos afines de 8 bits; 96 proyecciones de entrada recurrentes, 333 tensores de vision y 15 tensores MTP en BF16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 (heredada del linaje fuente; sujeto a los requisitos de atribucion del modelo fuente) |
| Formato de pesos | safetensors en formato MLX (13 archivos de pesos); libreria mlx |

## Arquitectura y entrenamiento

La model card no detalla el proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles. Lo que si se describe es la arquitectura de despliegue: un transformer con proyecciones de entrada recurrentes (96 tensores mantenidos en BF16), un encoder de vision (333 tensores en BF16) y 15 tensores nativos de prediccion multi-token (MTP) que habilitan la decodificacion especulativa. El modelo base es la release BF16 de AEON-7, a su vez derivada del linaje Qwen3.8.

La innovacion tecnica principal es la combinacion de cuantizacion de precision mixta con decodificacion especulativa MTP. El runtime MTPLX utiliza un modelo draft (en la prueba separada, AEON DFlash2 con backbone cuantizado a 4 bits y cap de draft 7) para proponer tokens que el modelo objetivo verifica. La model card reporta tasas de aceptacion del draft del 96,97% (D1), 98,46/96,15% (D2) y 96,67/93,33/84,44% (D3). Ademas, se actualiza la configuracion del tokenizer respecto a la release anterior Attention8.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento configurable (`--reasoning on`, `--reasoning-effort medium`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a los 333 tensores de vision conservados en BF16.
- Tool calling / function calling nativo (`--tool-prompt-mode native`), con verificaciones de esquema de herramientas superadas 6/6 en la release anterior.
- Generacion de codigo, con 6/6 comprobaciones repetidas de codigo superadas en la release Attention8.
- Razonamiento multi-paso y soporte de agentes mediante tool calling y modo de razonamiento.
- Capacidades multilingues (en, zh y multilingue).
- Decodificacion especulativa multi-token (MTP) con profundidades D1, D2 y D3.
- Modo "uncensored": el autor indica que se eliminan restricciones de contenido, lo que afecta al comportamiento del modelo.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo supera comprobaciones de codigo y alcanza 52,5 tok/s en prompts de codigo con el draft DFlash2, lo que lo hace viable para autocompletado y generacion de funciones en un portatil o estacion Apple Silicon sin GPU dedicada.
- Generacion y validacion de JSON estructurado: la prueba separada reporta 50,5 tok/s en prompts JSON y verificaciones de esquema superadas, adecuado para pipelines que necesiten salidas estructuradas verificables.
- Agentes con tool calling: el soporte nativo de tool prompts y las verificaciones 6/6 de esquema permiten integrarlo en flujos de agente que invoquen APIs o funciones externas de forma iterativa.
- Procesamiento de documentos con imagenes: al conservar el encoder de vision en BF16, puede realizar tareas image-text-to-text como descripcion de capturas, extraccion de informacion de graficos o respuesta a preguntas sobre imagenes.
- Recuperacion sobre contexto largo: con 131.072 tokens verificados para retrieval exacto, es adecuado para resumir o consultar documentacion extensa, codigo de repositorios o expedientes largos en una sola pasada.
- Prototipado de investigacion en decodificacion especulativa: el paquete incluye receta de precision, manifiesto de pesos y contrato de runtime, lo que facilita reproducir barridos de profundidad MTP y medir tasas de aceptacion en hardware Apple.
- Inferencia privada en local: al ejecutarse en Apple Silicon con MLX, permite desplegar un modelo de 27B multimodal sin enviar datos a servicios externos, util para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card proporciona mediciones de velocidad de decodificacion, no de calidad en benchmarks academicos (MMLU, HumanEval, GSM8K no se reportan).

Rendimiento en M4 Max (64 GiB), MTPLX 2.11.2, perfil turbo, barrido de profundidad nativo:

| Modo | Decodificacion (tok/s) | vs AR | Aceptacion del draft |
|---|---:|---:|---|
| AR | 19,10 | 1,00x | — |
| D1 | 43,05 | 2,25x | 96,97% |
| D2 | 50,87 | 2,66x | 98,46 / 96,15% |
| D3 (publicado) | 60,97 | 3,19x | 96,67 / 93,33 / 84,44% |

Prueba separada con draft AEON DFlash2 (backbone 4 bits, cap 7), mediana de dos ejecuciones por prompt:

| Modo | Codigo | JSON | Tool call | Prosa |
|---|---:|---:|---:|---:|
| Solo objetivo | 18,1 | 17,5 | 15,8 | 17,6 |
| AEON DFlash2 | 52,5 | 50,5 | 51,5 | 24,4 |

Calidad reportada en la release Attention8 (mismos 13 archivos de pesos): 8/10 casos dificiles, 6/6 comprobaciones de codigo repetidas, 6/6 comprobaciones de esquema de herramientas y retrieval exacto hasta 131.072 tokens con KV sin cuantizar. No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 23,8 GB; la model card reporta 22,20 GiB para la conversion MLX. Se recomienda al menos 32 GiB de memoria unificada para margen de contexto, y 64 GiB para contexto largo (la prueba de 260.096 tokens excedio la memoria de un M4 Max de 64 GiB).
- GPU recomendadas: Apple Silicon con memoria unificada (M4 Max de 64 GiB es la referencia medida). No se documenta soporte en GPUs NVIDIA (A100, H100, RTX 4090); el formato MLX esta orientado a Apple.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no esta pensado para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: runtime MTPLX (`mtplx pull`, `mtplx inspect`, `mtplx start cli`) sobre MLX y MLX-LM. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 60,97 tok/s en decodificacion D3 frente a 19,10 tok/s autorregresivo en M4 Max (64 GiB), con perfil turbo y profundidad 3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Shiftedx MLX mixed) | 27,36 mil millones | 131.072 tokens verificados | MLX, Apple Silicon | Apache-2.0 | 307 descargas, 1 like |
| AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 | 27 mil millones (no confirmado en detalle) | no disponible | BF16, safetensors | Apache-2.0 (heredada) | Modelo base |
| Shiftedx/qwen3.8-27b-aeon-ultimate-uncensored-attention8-bf16recurrence-vision-mtplx | mismos 13 archivos de pesos | 131.072 tokens verificados | MLX | Apache-2.0 | Release anterior |
| AEON-7/AEON-DFlash2-Qwen3.8-27B | no disponible | no disponible | draft para decodificacion especulativa | no disponible | Modelo draft |

No se dispone de datos de benchmarks academicos para comparar calidad con alternativas de la misma categoria; la comparacion se limita a parametros, contexto, formato y disponibilidad.

## Limitaciones y advertencias

- El modelo base es de acceso temprano (early-access) y, segun la model card, puede entrar en bucles en generaciones largas.
- La variante "uncensored" elimina restricciones de contenido, lo que implica riesgo de generar material inapropiado, ofensivo o danoso; no es adecuada para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se reportan evaluaciones de veracidad.
- El contexto verificado es de 131.072 tokens; intentos de 260.096 tokens excedieron la memoria disponible en el hardware de prueba.
- La licencia Apache-2.0 se hereda del linaje fuente, pero el autor exige seguir los requisitos de licencia y atribucion del modelo fuente al redistribuir o desplegar el derivado.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- El rendimiento medido corresponde a un unico hardware (M4 Max, 64 GiB) y a una version concreta del runtime (MTPLX 2.11.2); no se garantiza en otros equipos.
- No se han publicado benchmarks academicos de calidad, por lo que la evaluacion comparativa con otros modelos queda limitada a metricas de velocidad.
- La model card advierte de que la prueba de velocidad con DFlash2 midio solo generacion de texto y la prosa se cronometro unicamente, sin verificacion de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-MLX-MIXED-VISION-MTPLX
- Modelo base BF16: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16
- Release anterior Attention8: https://huggingface.co/Shiftedx/qwen3.8-27b-aeon-ultimate-uncensored-attention8-bf16recurrence-vision-mtplx
- Draft AEON DFlash2: https://huggingface.co/AEON-7/AEON-DFlash2-Qwen3.8-27B
- Receta de precision: BUILD_RECIPE.json (en el repositorio del modelo)
- Contrato de runtime: mtplx_runtime.json (en el repositorio del modelo)
- Manifiesto de pesos: RELEASE_MANIFEST.json (en el repositorio del modelo)
- Qwen: https://huggingface.co/Qwen
- AEON-7: https://huggingface.co/AEON-7
- MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
- MTPLX: https://github.com/youssofal/MTPLX
