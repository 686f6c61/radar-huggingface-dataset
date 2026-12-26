# tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview

## Resumen

Moon-Beam 2 · 8B-A1B · Research MLX 4-bit mix es una cuantizacion experimental en formato MLX (4 bits) del adaptador de investigacion Moon-Beam 2, publicado por tablinum. Se trata de un modelo Mixture of Experts (MoE) de aproximadamente 8.000 millones de parametros totales y unos 1.000 millones activos, empaquetado en un unico archivo safetensors de 4,92 GB para ejecutarse en Macs con Apple Silicon mediante MLX y Metal. Su ventana de contexto es de 131.072 tokens.

El modelo resuelve un problema de investigacion concreto: evaluar si repetir el paso por las capas intermedias (un "loop" interno) mejora el rendimiento de Moon-Beam 1. El adaptador se entreno con 14 millones de tokens y supone el 0,29 % de los parametros del modelo base. Los resultados mostraron que el cambio es minimo, por lo que esta build ejecuta las capas una sola vez y se mantiene publicada unicamente para permitir reproducir el experimento.

Es relevante ahora porque ejemplifica el flujo de trabajo de cuantizacion de modelos MoE para hardware de consumo (4 bits en expertos enrutados, 8 bits en atencion, experto compartido, primera capa densa, embeddings y capa de salida) y porque documenta de forma transparente las limitaciones de una release "research preview" frente a la version final, que alcanza 3,1 millones de tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (tag `bailing_hybrid`, codigo personalizado) con expertos enrutados y experto compartido |
| Parametros totales | 8B (aprox. 8.000 millones) |
| Parametros activos | 1B (aprox. 1.000 millones) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 4-bit affine en expertos enrutados; 8-bit en atencion, experto compartido, primera capa densa, embeddings y capa de salida; group size 64 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, un archivo de 4,92 GB) |
| Tamano del repositorio | 4,9 GB |
| Libreria | mlx-lm (>= 0.32) |
| Modelo base | tablinum/Moon-Beam-2-8B-A1B-Research |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE hibrido identificado en los tags como `bailing_hybrid`, con capas densas iniciales, expertos enrutados dispersos y un experto compartido. Esta build es una cuantizacion MLX derivada del adaptador de investigacion Moon-Beam 2-8B-A1B-Research, que a su vez se anadio sobre Moon-Beam 1 con 14 millones de tokens de entrenamiento y solo el 0,29 % de los parametros del modelo. El objetivo del experimento era ejecutar las capas intermedias dos veces (loop interno); los resultados mostraron que la mejora era despreciable, de modo que esta build ejecuta el loop una sola vez.

El proceso de cuantizacion aplica 4-bit affine quantization a los expertos enrutados y mantiene 8 bits en atencion, experto compartido, primera capa densa, embeddings y capa de salida, con grupo de tamano 64. El chat template del modelo activa por defecto un modo de razonamiento (etiquetas think) que puede desactivarse mediante `--chat-template-args '{"enable_thinking":false}'` en mlx-lm o `"chat_template_kwargs": {"enable_thinking": false}` en peticiones al servidor. No se han documentado detalles sobre datos de RLHF, DPO ni composicion del dataset de preentrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo de razonamiento (thinking) activado por defecto, desactivable por peticion o por argumento de plantilla de chat.
- Razonamiento matematico basico y de varios pasos (el ejemplo oficial consulta "What is 17 * 23?").
- Ejecucion local en Apple Silicon via MLX y Metal, con servidor compatible con la API de OpenAI (`mlx_lm.server`).
- Soporte de contexto largo de 131.072 tokens, apto para documentos extensos y conversaciones prolongadas.
- No se ha documentado soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Reproduccion de investigacion sobre loops internos en MoE: permite repetir el experimento de doble paso por capas intermedias comparando sus metricas con Moon-Beam 1 y con el adaptador original, sin necesidad de GPU dedicada.
- Asistente de escritorio en Mac con Apple Silicon: con 4,92 GB de pesos y 1B parametros activos, es adecuado para ejecutar chat local en un portatil o Mac mini mediante `mlx_lm.server` expuesto en `http://127.0.0.1:8000/v1`.
- Procesamiento de documentos largos en ingles: la ventana de 131.072 tokens permite analizar informes, contratos tecnicos o transcripciones extensas en una sola pasada.
- Prototipado de agentes conversacionales con razonamiento visible: el modo thinking activado por defecto y el chat template incluido simplifican la integracion en pipelines de chat multi-turno.
- Evaluacion de cuantizacion 4-bit en MoE: sirve como referencia para medir la degradacion de calidad de una cuantizacion mixta 4/8 bits frente a los pesos completos del modelo base.
- Experimentacion en entornos de investigacion con licencia permisiva: la licencia MIT permite modificar, redistribuir y reentrenar la build sin restricciones contractuales.
- Benchmark interno de hardware Apple: permite comparar el rendimiento de MLX frente a GGUF y variables de cuantizacion en el mismo repositorio (aunque el autor indica que no hay cifras de velocidad publicadas).

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al adaptador de investigacion (no a esta build MLX 4-bit) y comparan Moon-Beam 1 con el adaptador en uno y dos pasos por las capas intermedias:

| Benchmark | Moon-Beam 1 | Adaptador, 1 paso | Adaptador, 2 pasos |
|---|---:|---:|---:|
| ARC-Challenge | 90,7 % | 90,7 % | 91,3 % |
| MMLU | 66,6 % | 67,8 % | 66,6 % |
| GSM8K | 89,0 % | 87,0 % | 87,0 % |

El propio autor aclara que estas cifras se midieron sobre el adaptador y no sobre este archivo MLX. Para esta build en concreto no hay resultados de benchmarks publicados.

## Requisitos de hardware

- Requiere Mac con Apple Silicon (MLX + Metal); no se ha verificado su ejecucion en GPU NVIDIA ni AMD.
- Tamano de pesos: 4,92 GB en un unico archivo safetensors, lo que permite cargarlo en Macs con 8 GB de memoria unificada en escenarios basicos y con mas holgura desde 16 GB.
- Dependencias: `pip install -U "mlx-lm>=0.32"`.
- Despliegue: `mlx_lm.generate` para inferencia puntual y `mlx_lm.server` para servir una API compatible con OpenAI en el puerto 8000.
- Parametros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 20 --max-tokens 32768`. Sin ellos, mlx-lm usa decoding greedy, que puede caer en bucles de repeticion, y corta a 100 tokens en `generate` o 512 en `server`.
- Latencia y throughput: no disponibles; el autor indica explicitamente que no ha medido velocidad en Apple Silicon ni la fidelidad frente a los pesos completos.
- No hay versiones vLLM, TGI ni Ollama de esta build concreta; para otros formatos existen builds GGUF, NPU y NVFP4 del mismo adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Moon-Beam 2-8B-A1B-MLX-Research-Preview (este) | 8B totales / 1B activos | 131.072 | MIT | MLX 4-bit, 4,92 GB |
| tablinum/Moon-Beam-2-8B-A1B-MLX | 8B totales / 1B activos | 3,1M | MIT (segun repositorio) | MLX 4-bit |
| tablinum/Moon-Beam-2-8B-A1B-Research | 8B totales / 1B activos | 131K | MIT | Adaptador, GGUF, NPU, NVFP4, MLX 8-bit |
| tablinum/Moon-Beam-2-8B-A1B-GGUF | 8B totales / 1B activos | 3,1M | MIT | GGUF |
| Moon-Beam 1 | no disponible en la informacion | no disponible | no disponible | disponible en el mismo autor |

No se dispone de datos comparativos de rendimiento publicados para esta build frente a los modelos alternativos de la tabla.

## Limitaciones y advertencias

- Es una build de investigacion ("research preview"): el autor no ha medido su calidad ni su velocidad, ni cuanto se aleja de los pesos completos.
- No supera a Moon-Beam 1 en los benchmarks evaluados; por eso las siguientes etapas entrenaron todos los parametros con el loop activado.
- Ventana de contexto limitada a 131K tokens, frente a los 3,1M de la release final.
- Solo soporta ingles.
- Riesgo de alucinacion no cuantificado; el autor advierte sobre bucles de repeticion si se usa decoding greedy.
- Requiere ajustar parametros de muestreo y limite de tokens para obtener respuestas utiles.
- Pensada para Apple Silicon; no hay rutas de despliegue documentadas para GPU NVIDIA u otros aceleradores.
- Licencia MIT: sin restricciones de uso comercial documentadas, pero el autor no ofrece garantias sobre calidad, sesgos ni seguridad del modelo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- Modelo base (adaptador de investigacion): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Build MLX 4-bit final: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX
- Build MLX 8-bit del adaptador: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- Adaptador en GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Adaptador en NPU: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Adaptador en NVFP4: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- Build GGUF final: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Checkpoint 1 en GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Pesos completos: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Documentacion de mlx-lm: https://github.com/ml-explore/mlx-lm
