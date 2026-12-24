# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo instruct mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs. El objetivo es ofrecer una version del modelo base lista para ejecutarse en Apple Silicon mediante la libreria mlx-lm, reduciendo el peso de los pesos de aproximadamente 14,5 GB en BF16 a 5,957 GB (6,57 bits por peso) con una perdida de fidelidad medida muy contenida frente al original.

La cuantizacion se ha realizado con el metodo OBS/GPTQ sobre las proyecciones de atencion y del MLP, manteniendo los embeddings y la cabeza LM en 8 bits y las RMSNorms en BF16. Segun la model card, la fidelidad frente al modelo BF16 de referencia en WikiText-2 es de KL 0,001894 y 97,90 % de acuerdo top-1.

Es relevante ahora porque permite desplegar localmente un modelo de 7B con ventana de contexto de 32 000 tokens en equipos Apple con memoria unificada limitada (portatiles con 16 a 24 GB), sin necesidad de GPU dedicada, y con una degradacion sustancialmente menor que la de una cuantizacion a 4 bits (KL 0,001894 frente a 0,021049).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B v0.3) cuantizado en formato MLX affine |
| Parametros totales | Aproximadamente 7,25 mil millones (modelo base Mistral-7B-v0.3); recuento exacto no disponible en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 000 tokens (segun el modelo base Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | 6-bit MLX affine (grupo de 64) en atencion y MLP; 8-bit affine en embeddings y LM head; BF16 en RMSNorms |
| Idiomas soportados | No disponible en la model card; el modelo base esta orientado principalmente a ingles y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 2 shards: model-00001-of-00002.safetensors y model-00002-of-00002.safetensors; 5,957 GB (6,57 bpw) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.3, una version instruct fine-tuned de Mistral-7B-v0.3, un transformer decoder-only denso de 7 mil millones de parametros con atencion por ventanas deslizantes y sliding window attention. Respecto a v0.2, v0.3 amplia el vocabulario a 32 768 tokens, incorpora el tokenizer v3 y anade soporte de function calling.

Esta publicacion es exclusivamente una cuantizacion: no se reentrena el modelo ni se modifican los datos de entrenamiento. El proceso aplica OBS/GPTQ con precision de 6 bits y tamano de grupo 64 a todas las proyecciones q/k/v/o_proj y gate/up/down_proj, mientras que las proyecciones de embedding y la LM head se mantienen en 8 bits y las RMSNorms en BF16. El commit del modelo base esta fijado (c170c708c41d). No se proporcionan en la model card datos sobre el dataset de entrenamiento original, numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles y frances (idiomas del modelo base; no se detalla la lista en la model card).
- Razonamiento, comprension lectora, matematicas basicas y generacion de codigo heredados de Mistral-7B-Instruct-v0.3.
- Soporte de function calling y tool calling, anadido en la version v0.3 del modelo base.
- Conversacion multi-turno mediante formato instruct.
- Ventana de contexto de 32 000 tokens, adecuada para documentos extensos.
- Ejecucion local en Apple Silicon via mlx-lm, con inferencia por CLI o API de Python.
- No se declaran capacidades multimodales (vision, audio) ni modo de pensamiento explicito.

## Casos de uso

- Asistente local en macOS: el modelo puede ejecutarse con `mlx_lm.generate` en un Mac con 16 GB de memoria unificada gracias a los 5,957 GB de pesos en 6 bits, cubriendo preguntas y respuestas, redaccion y resumen sin conexion a la nube.
- Asistente de programacion en el portatil: con 32 000 tokens de contexto y soporte de function calling, puede integrarse en herramientas de edicion para explicar fragmentos de codigo, generar tests o proponer refactorizaciones sobre repositorios pequenos.
- Procesamiento de documentos largos: la ventana de 32 000 tokens permite resumir contratos, informes o articulos completos en un solo paso, manteniendo la coherencia con un modelo de 7B.
- Generacion de codigo en pipelines locales: puede integrarse como paso de validacion o generacion en scripts de CI/CD ejecutados en runners macOS, con function calling para invocar herramientas externas.
- Prototipado de agentes multi-paso: el function calling del modelo base permite construir prototipos de agentes que encadenan llamadas a herramientas, apropiado para entornos de desarrollo y pruebas en local.
- Atencion al cliente automatizada en entornos con privacidad estricta: al ejecutarse localmente en Apple Silicon, los datos no salen del dispositivo, lo que encaja con escenarios con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de 6 bits frente a 8 y 4 bits sobre la misma base (KL 0,001894 frente a 0,000540 y 0,021049) antes de decidir la cuantizacion de produccion.

## Benchmarks y rendimiento

La model card compara la cuantizacion frente al modelo base BF16 usando KL divergence y acuerdo top-1 en WikiText-2 (80 chunks de 512) y texto held-out (40 chunks de 512). No se publican resultados de benchmarks clasicos como MMLU, HumanEval o GSM8K.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,701 | 0,000540 | 98,60 | 0,000732 | 98,65 | 6/7 |
| Xylolabs MLX 6-bit | 5,957 | 0,001894 | 97,90 | 0,002579 | 97,77 | 6/7 |
| Xylolabs MLX 4-bit | 4,203 | 0,021049 | 93,50 | 0,025143 | 93,57 | 6/7 |
| Xylolabs MLX 3-bit | 3,390 | 0,102687 | 86,45 | 0,133357 | 84,07 | 6/7 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 5,957 GB solo de pesos; con overhead de activaciones y KV cache se recomienda al menos 8 GB libres, y 16 GB de memoria unificada en Apple Silicon para contexto largo.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con memoria unificada de 16 GB o superior; no se ejecuta en GPU NVIDIA porque usa el backend MLX.
- Cabe en GPU consumer: si, en cualquier Mac con 16 GB o mas de memoria unificada y en iPads recientes con Apple Silicon segun las limitaciones de memoria del sistema.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API de Python); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que esperan otros formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio ocupa 6,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento relativo | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 6-bit | 7B | 32 000 | MLX safetensors 6-bit | Apache 2.0 | KL 0,001894 (WikiText-2) | Hugging Face, 813 descargas |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 8-bit | 7B | 32 000 | MLX safetensors 8-bit | Apache 2.0 | KL 0,000540 | Hugging Face |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | 7B | 32 000 | MLX safetensors 4-bit | Apache 2.0 | KL 0,021049 | Hugging Face |
| Mistral-7B-Instruct-v0.3 (BF16 original) | 7B | 32 000 | Safetensors BF16 | Apache 2.0 | Referencia | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con cuantizaciones de otros autores (rivales comunitarios aparecen mencionados en BENCHMARKS.md del repositorio, pero los datos no estan incluidos).

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: el acuerdo top-1 cae del 98,60 % (8-bit) al 97,90 % (6-bit) y la KL aumenta de 0,000540 a 0,001894, por lo que no es identica al modelo original.
- Riesgo de alucinacion inherente al modelo base de 7B, especialmente en tareas de conocimiento factual y matematicas complejas.
- Idiomas: solo se declara el comportamiento del modelo base (ingles y frances principalmente); puede rendir peor en castellano y en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero se debe conservar la atribucion y la licencia.
- Dependencia de plataforma: el formato MLX solo funciona en Apple Silicon; no se puede desplegar en GPU NVIDIA ni en CPUs x86 sin reconvertir.
- La inferencia a 6 bits puede presentar pequenas diferencias en tareas sensibles a precision (codigo, calculo numerico) frente al modelo BF16.
- El recuento de parametros del repositorio esta marcado como no verificado en la informacion proporcionada; no debe usarse para inferir el tamano real de pesos ni el consumo de memoria.
- La fecha de creacion y actualizacion es muy reciente (diciembre de 2026) y el modelo tiene pocas descargas (813), por lo que el ecosistema y el soporte de la comunidad son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Xylolabs Mistral-7B-Instruct-v0.3 MLX 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Xylolabs Mistral-7B-Instruct-v0.3 MLX 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (activos): https://github.com/XylolabsInc/tensix-bfp-gptq
