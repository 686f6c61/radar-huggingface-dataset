# Xylolabs/gemma-4-26B-A4B-it-MLX-4bit

## Resumen

Gemma 4 26B A4B IT en formato MLX 4-bit es una cuantizacion del modelo instructivo multimodal de Google, convertida por Xylolabs para su uso con `mlx-lm` en hardware Apple Silicon. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 25.233 millones de parametros totales (etiquetado comercialmente como 26B) y aproximadamente 4B de parametros activos por token, lo que permite una inferencia notablemente mas ligera que un modelo denso del mismo tamano. Esta version elimina la torre de vision del modelo original y conserva unicamente los pesos de texto.

El interes de esta ficha reside en la cuantizacion: Xylolabs publica metricas de fidelidad frente al BF16 de referencia (divergencia KL y acuerdo top-1) y las compara con otras distribuciones 4-bit y 8-bit del ecosistema MLX. Con 14,47 GB en disco y un KL de 0,076783 con 90,14% de acuerdo top-1, se posiciona como la opcion 4-bit de mayor fidelidad entre las comparadas en la model card, lo que la hace atractiva para equipos que trabajan en Mac con memoria unificada y necesitan ejecutar un MoE de 26B de forma local.

La licencia Apache 2.0 y el hecho de que el modelo base sea instructivo (variante IT) lo orientan a despliegues conversacionales y de generacion de texto en produccion, aunque con la advertencia de que la cuantizacion a 4 bits introduce degradacion medible y de que la ventana de contexto practica documentada por el autor es de 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, variante instructiva; pesos convertidos a formato MLX |
| Parametros totales | 25.233.053.440 (25,23B) |
| Parametros activos | Aproximadamente 4B por token (denominacion A4B del modelo base) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (esta distribucion); el autor publica tambien referencia a 8-bit y BF16 del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`mlx-lm`), sin torre de vision |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer con mezcla de expertos: de los 25,23B de parametros totales, solo unos 4B se activan por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. La variante IT implica un ajuste instructivo y conversacional sobre el modelo preentrenado, orientado a seguir instrucciones y mantener dialogos multi-turno. La model card de esta distribucion no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos corresponden a la documentacion del modelo base y no se reproducen aqui.

La innovacion tecnica de esta publicacion es la cuantizacion. Xylolabs convierte los pesos a MLX y los cuantiza a 4 bits, midiendo la fidelidad frente a un GGUF BF16 de llama.cpp sobre texto con plantilla de chat. El proceso se documento con una revision el 2026-12-02 que sustituyo los pesos 4-bit originales, mejorando el KL de 0,153050 a 0,076783 y el acuerdo top-1 de 86,67% a 90,14%. La torre de vision del modelo original se ha eliminado deliberadamente, de modo que esta distribucion es solo de texto. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instructivo, heredadas del modelo base IT.
- Razonamiento y resolucion de tareas de lenguaje natural, con el refuerzo de capacidad que aporta la arquitectura MoE de 26B totales.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Sin soporte de vision en esta distribucion: la torre de vision fue eliminada durante la conversion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara lista de idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con 14,47 GB de pesos y 32K de contexto, el modelo cabe en equipos Apple Silicon de 128 GB de memoria unificada y permite mantener conversaciones largas sin salir del dispositivo, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generacion de texto en pipelines de documentacion: el modelo puede redactar borradores, resumir y reescribir contenido tecnico en local, con la ventaja de que la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.
- Prototipado de aplicaciones de chat sobre `mlx-lm`: la integracion directa con la libreria (`mlx_lm.generate`) facilita iterar sobre prompts y plantillas de chat en fases de desarrollo sin depender de infraestructura GPU.
- Procesamiento por lotes de textos largos: la ventana de 32K tokens permite clasificar, extraer informacion o resumir documentos extensos en una sola pasada, aprovechando la eficiencia del MoE con solo ~4B de parametros activos.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas convierten esta distribucion en una referencia util para equipos que investigan el impacto de la cuantizacion 4-bit frente a 8-bit y BF16 en modelos MoE.
- Desarrollo de herramientas y asistentes de codigo en local: si el modelo base conserva sus capacidades de programacion, esta variante puede integrarse en editores o scripts de automatizacion que se ejecuten en hardware Apple, aunque la ausencia de datos de tool calling en la model card obliga a validar ese flujo antes de usarlo en produccion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de la cuantizacion frente al BF16 de referencia, medidas sobre texto con plantilla de chat:

| Cuantizacion | Tamano | KL | Top-1 |
|---|---:|---:|---:|
| MLX 4-bit (esta distribucion) | 14,47 GB | 0,076783 | 90,14% |
| MLX 8-bit | 26,81 GB | 0,005099 | 97,60% |
| lmstudio-community 8-bit | 26,81 GB | 0,009752 | 96,55% |
| mlx-community 8-bit | 26,81 GB | 0,009919 | 96,48% |
| lmstudio-community 4-bit | 14,47 GB | 0,155729 | 86,64% |
| mlx-community 4-bit | 14,20 GB | 0,217976 | 84,12% |
| BF16 (referencia) | 50,51 GB | — | — |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 14,47 GB de pesos en 4-bit; con overhead de inferencia y cache KV para 32K de contexto, se recomienda al menos 32 GB de memoria unificada, y la model card apunta a equipos de 128 GB, 256 GB y 512 GB.
- GPU recomendadas: exclusivamente Apple Silicon con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no aplica en el sentido habitual; cabe en Mac con memoria unificada suficiente (la tabla del autor lista configuraciones de 128 GB en adelante).
- Opciones de despliegue: `mlx-lm` version 0.32.2 (probada por el autor). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KL / Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| Xylolabs gemma-4-26B-A4B-it MLX 4-bit | 25,23B (MoE, ~4B activos) | 32K | 4-bit MLX | 0,076783 / 90,14% | Apache 2.0 | Hugging Face, 166 descargas |
| lmstudio-community 4-bit (mismo base) | 25,23B (MoE) | No disponible | 4-bit | 0,155729 / 86,64% | Apache 2.0 | Hugging Face |
| mlx-community 4-bit (mismo base) | 25,23B (MoE) | No disponible | 4-bit | 0,217976 / 84,12% | Apache 2.0 | Hugging Face |
| MLX 8-bit (mismo base) | 25,23B (MoE) | No disponible | 8-bit MLX | 0,005099 / 97,60% | Apache 2.0 | Hugging Face |

Las tres alternativas comparadas son cuantizaciones del mismo modelo base, por lo que la comparativa se centra en fidelidad y tamano. No se dispone de datos para comparar con modelos de otros autores de tamano o categoria similar.

## Limitaciones y advertencias

- Degradacion por cuantizacion: el KL de 0,076783 y el 90,14% de acuerdo top-1 implican que aproximadamente 1 de cada 10 tokens generados difiere del modelo BF16; para tareas sensibles a la precision conviene evaluar la variante 8-bit.
- Sin vision: la torre de vision fue eliminada, por lo que no puede procesar imagenes aunque el modelo base sea multimodal.
- Idiomas no declarados: la model card no especifica la lista de idiomas soportados; el rendimiento en castellano no esta verificado.
- Contexto efectivo limitado a 32K segun la tabla del autor, aunque el modelo base pudiera soportar mas.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas en esta distribucion.
- Sesgos: no se documentan evaluaciones de sesgo para esta cuantizacion.
- Dependencia de hardware: los pesos MLX solo son utilizables en Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU generica.
- Version de libreria fijada: el autor prueba con `mlx-lm==0.32.2`; versiones distintas pueden requerir ajustes.
- Uso comercial: la licencia Apache 2.0 del repositorio lo permite, pero conviene revisar los terminos del modelo base de Google por si imponen condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de la herramienta de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit/resolve/main/accuracy-top1-dark.png
- Grafico de KL en texto sin plantilla: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit/resolve/main/accuracy-rawtext-kl-dark.png
