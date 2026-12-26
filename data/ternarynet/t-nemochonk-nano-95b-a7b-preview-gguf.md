# TernaryNet/T-NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

T-NemoChonk-Nano-95B-A7B-Preview-GGUF es una cuantizacion ternaria de un modelo MoE (Mixture of Experts) de 95.262.226.655 parametros totales publicado por TernaryNet, derivada del checkpoint base mistralai/NemoChonk-Nano-95B-A7B-Preview de Mistral. El objetivo es empaquetar los expertos enrutados en pesos ternarios (y de nueve niveles) dentro de un unico archivo GGUF de 24,65 GB, equivalente a 2,07 bits por peso, para su ejecucion en llama.cpp mediante un fork propio de TernaryNet.

La propuesta resulta relevante porque comprime el modelo original (63,3 GB con expertos enrutados a 4 bits) un 61 % sin perder practicamente rendimiento frente a la alternativa UD-IQ2_XXS de Unsloth (26,76 GB): en seis benchmarks de razonamiento, codigo, conocimiento y seguimiento de instrucciones, la media de aciertos es 89,5 % frente a 89,4 %, mientras que los pesos originales promedian 93,6 %. La ventana de contexto efectiva en las pruebas alcanza 131.072 tokens de salida.

La ficha se limita a los datos publicados en la model card y los metadatos del repositorio: no hay informacion sobre datos de entrenamiento, composicion del dataset ni detalles del proceso de cuantizacion mas alla del formato de empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de tipo transformer, segun el modelo base; al no detallarse en la model card, se indica "no disponible" el detalle de capas y atencion |
| Parametros totales | 95.262.226.655 (segun metadatos del Hub) |
| Parametros activos | indicado en el nombre del modelo como A7B (7B activos), no verificado en la model card |
| Longitud de contexto | no estrictamente definida; en evaluacion se usan respuestas de hasta 131.072 tokens de salida |
| Tipos de cuantizacion | ternaria (y nueve niveles para los expertos enrutados), empaquetada en formato exacto; 2,07 bits por peso |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF, en un unico archivo de 24,65 GB |

## Arquitectura y entrenamiento

El modelo parte de mistralai/NemoChonk-Nano-95B-A7B-Preview, un checkpoint MoE de Mistral. TernaryNet no reentrena los pesos: reempaqueta los expertos enrutados en dos formatos empaquetados exactos, ternario y de nueve niveles, que ejecuta un fork especifico de llama.cpp (releases `t-nemochonk-v1.0-ce0c72e` para evaluacion y `6c80e60c2` para pruebas de velocidad). El archivo final ocupa 24,65 GB, lo que equivale a 2,07 bits por peso y es un 7,9 % mas pequeno que UD-IQ2_XXS de Unsloth (26,76 GB). Los pesos originales de Mistral ocupan 63,3 GB con los expertos enrutados a 4 bits e incluyen ademas un codificador de vision y una capa draft que este GGUF aun no incorpora.

En las pruebas de velocidad, todas las operaciones de calculo se ejecutaron en GPU salvo la busqueda de embeddings de tokens, con atencion flash en modo auto y cache KV en F16. La model card no detalla el numero de tokens de entrenamiento, la composicion del corpus, ni el uso de RLHF o DPO en el modelo base. Los prompts se renderizaron con la plantilla de chat y el tokenizer del modelo original de Mistral, pensamiento activado al nivel alto por defecto, temperatura 1.0, top-p 1.0, top-k 0 y min-p 0.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo de pensamiento activado por defecto (etiquetas think en la plantilla de chat).
- Resolucion de problemas matematicos competitivos (AIME 2025, HMMT febrero 2026).
- Razonamiento cientifico de nivel avanzado (GPQA Diamond).
- Generacion y resolucion de codigo competitivo (LiveCodeBench v6).
- Seguimiento estricto de instrucciones (IFEval a nivel de prompt).
- Conocimiento general y profesional (MMLU-Pro).
- Respuestas largas de hasta 131.072 tokens de salida, con continuacion exacta desde 65.536 tokens.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp mediante el fork de TernaryNet.
- Vision: no incluida en este archivo, aunque el modelo original de Mistral si incorpora un codificador de vision.
- Tool calling, function calling, modo agente y capacidades multilingues: no documentados en la model card.

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas estilo competicion (AIME, HMMT) con 92-95 % de aciertos en la evaluacion, lo que permite usarlo como verificador o generador de soluciones paso a paso con cadenas de pensamiento largas hasta 131.072 tokens.
- Generacion de codigo en competicion y revision: puntúa 86,0 en LiveCodeBench v6, adecuado para generar soluciones a problemas de programacion y producir explicaciones asociadas, desplegable en llama-server como servicio local.
- Evaluacion de conocimiento cientifico: con 86,2 en GPQA Diamond, sirve para tareas de respuesta a preguntas de nivel doctorado en fisica, quimica y biologia con verificacion humana final.
- Agentes conversacionales de contexto largo: los 131.072 tokens de salida permiten mantenerinteracciones extensas con pensamiento activado, aunque la model card no documenta soporte de tool calling, que habria que validar antes de produccion.
- Cumplimiento de instrucciones en pipelines de datos: con 92,8 % estricto en IFEval, el modelo es util para generar y filtrar respuestas sujetas a restricciones de formato, por ejemplo en pipelines de anotacion o sintesis de datos.
- Procesamiento de conocimiento general en entornos de contexto largo: un 84,1 en MMLU-Pro sobre 1.203 preguntas permite usarlo como modelo de base para preguntas abiertas en dominios profesionales con una unica GPU RTX PRO 6000.
- Despliegue en un solo servidor: con 147 tokens/s en decodificacion de una peticion sobre una RTX PRO 6000 Blackwell Server Edition, es viable para atender peticiones de baja concurrencia sin infraestructura H100.

## Benchmarks y rendimiento

Resultados de seis benchmarks con las mismas preguntas, prompts y semillas para los tres archivos comparados (% de aciertos; desviaciones estandar agrupadas por pregunta entre parentesis):

| Benchmark | Muestras | T-NemoChonk-Nano | UD-IQ2_XXS | vs UD-IQ2_XXS | Original | vs original |
|---|---|---|---|---|---|---|
| AIME 2025 | 16 | 95.2 | 96.0 | -0.8 (2.2) | 100.0 | -6.7 (4.6) |
| HMMT febrero 2026 | 16 | 92.6 | 93.0 | -0.4 (1.6) | 100.0 | -9.1 (5.1) |
| GPQA Diamond | 4 | 86.2 | 83.7 | +2.5 (1.3) | 90.9 | -5.6 (2.2) |
| LiveCodeBench v6 | 4 | 86.0 | 87.9 | -1.9 (1.3) | 90.9 | -4.0 (2.0) |
| IFEval (prompt-level strict) | 1 | 92.8 | 92.8 | 0.0 (1.0) | 93.0 | -0.2 (1.1) |
| MMLU-Pro (subconjunto de 1.203) | 1 | 84.1 | 83.1 | +1.0 (0.9) | 87.1 | -3.0 (0.8) |
| Media de los 6 | | 89.5 | 89.4 | +0.1 (0.6) | 93.6 | -4.7 (1.3) |

A limite de 65.536 tokens de salida, la media es 87,8 para este archivo, 88,3 para UD-IQ2_XXS y 92,2 para el original, con diferencias emparejadas de -0,5 (0,6) frente a UD-IQ2_XXS y -5,5 (1,5) frente al original. Las respuestas inacabadas en el limite de 131.072 tokens son 0,4 % en AIME, 2,7 % en HMMT, 0,6 % en GPQA, 1,4 % en LiveCodeBench y 0 % en IFEval y MMLU-Pro.

Rendimiento (llama-batched-bench, prompt de 512 tokens y 256 generados, 2 x RTX PRO 6000 Blackwell Server Edition, capas repartidas entre ambas tarjetas): 147 tokens/s en decodificacion con una peticion para este archivo, frente a 175 tokens/s de UD-IQ2_XXS. El original de Mistral no tiene cifra de velocidad publicada. La model card no incluye resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa 24,65 GB; con cache KV en F16 para hasta 131.072 tokens habria que sumar el espacio correspondiente, no cuantificado en la model card. En la evaluacion, este archivo y UD-IQ2_XXS se ejecutaron cada uno en 1 x NVIDIA RTX PRO 6000 Blackwell Server Edition; el original corrio en 1 x H100 con vLLM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (usada en evaluacion y en las pruebas de velocidad), NVIDIA H100 para el modelo original via vLLM.
- GPU de consumo: no confirmado; el peso del archivo (24,65 GB) queda por encima de los 24 GB de una RTX 4090, por lo que no siempre cabria en una tarjeta consumer de esa clase. No hay pruebas publicadas en consumer GPUs.
- Opciones de despliegue: llama-server (llama.cpp, mediante el fork TernaryNet/llama.cpp; release `t-nemochonk-v1.0-ce0c72e`) para este archivo y para UD-IQ2_XXS; vLLM con el build de Mistral para el modelo original. No se mencionan Ollama ni TGI.
- Latencia y throughput: 147 tokens/s por peticion en decodificacion con 1 peticion (2 x RTX PRO 6000 Blackwell); frente a 175 tokens/s de UD-IQ2_XXS. No se publican cifras con 4, 16 y 32 peticiones concurrentes, aunque se describe el experimento.

## Comparativa con modelos similares

| Modelo | Tamano / formato | Bits por peso | Contexto de salida probado | Media en 6 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| T-NemoChonk-Nano-95B (TernaryNet) | GGUF, 24,65 GB | 2,07 | 131.072 tokens | 89.5 | mistral-5-ecosystem-open-weight-license | Hugging Face, llama-server (fork TernaryNet) |
| UD-IQ2_XXS (Unsloth) | GGUF, 26,76 GB | no disponible | 131.072 tokens | 89.4 | licencia del modelo base | llama-server (mismo build de TernaryNet, tambien compatible upstream) |
| NemoChonk-Nano-95B-A7B-Preview (original de Mistral) | pesos completos 63,3 GB, expertos enrutados a 4 bits | no disponible | 131.072 tokens | 93.6 | mistral-5-ecosystem-open-weight-license | vLLM (build de Mistral `16916ca8`), H100 |

## Limitaciones y advertencias

- Degradacion por cuantizacion: las diferencias emparejadas frente al original son -4,7 (1,3) puntos de media, y las brechas en GPQA y MMLU-Pro superan dos errores estandar.
- Riesgo de respuestas incompletas: con limite de 65.536 tokens y modo de pensamiento, el 7,8 % de las respuestas de HMMT y el 6,1 % de LiveCodeBench quedaron sin terminar (se cuentan como incorrectas).
- Licencia: mistral-5-ecosystem-open-weight-license (campo `license: other`); hay que revisar el archivo LICENSE.md para confirmar las condiciones de uso comercial en produccion.
- Vision ausente: este GGUF no incluye el codificador de vision ni la capa draft del modelo original, asi que no soporta tareas de imagen ni decodificacion especulativa con ese draft.
- Soporte limitado de runtime: el empaquetado ternario exige el fork TernaryNet/llama.cpp; llama.cpp upstream solo lee los archivos de Unsloth, no los ternarios.
- Idiomas no documentados: la model card no especifica el conjunto de idiomas soportados.
- Sesgos conocidos: no documentados en la informacion disponible.
- Datos incompletos: no hay informacion sobre datos de entrenamiento, alineacion (RLHF/DPO) ni evaluacion de tool calling o agentes; conviene validar estas capacidades antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TernaryNet/T-NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
- Fork de llama.cpp: TernaryNet/llama.cpp, releases `t-nemochonk-v1.0-ce0c72e` y `6c80e60c2`
- Modelo comparado: Unsloth UD-IQ2_XXS (mencionado en la model card, sin enlace directo)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
