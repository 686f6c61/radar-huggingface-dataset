# Xylolabs/Llama-3.3-70B-Instruct-NVFP4

## Resumen
Llama-3.3-70B-Instruct-NVFP4 es una version cuantizada del modelo meta-llama/Llama-3.3-70B-Instruct, publicada por Xylolabs. Se trata de una cuantizacion en formato NVFP4 (W4A16, compressed-tensors) que reduce el peso original en BF16 de 141,11 GB a 42,71 GB repartidos en 9 shards de safetensors, con lo que el modelo cabe en configuraciones de GPU mucho mas modestas que la version original.

La cuantizacion afecta a las 560 matrices lineales de atencion y MLP, convertidas a 4 bits con formato E2M1 y micro-escalas E4M3 (group_size=16). Los embeddings de tokens, la cabeza lm_head y todas las capas RMSNorm se mantienen en BF16 exacto del modelo original. El objetivo es ofrecer una alternativa de despliegue con menos memoria y sin degradacion apreciable de calidad, medida mediante divergencia KL frente al modelo BF16 de referencia.

Es relevante porque permite servir un modelo de 70B parametros en GPUs NVIDIA Blackwell, Hopper o Ada con vLLM, manteniendo una fidelidad alta al original: la media de KL es 0,0419 y la coincidencia Top-1 es del 93,50% frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3), cuantizado W4A16 NVFP4 |
| Parametros totales | 70B (modelo base); no disponible el recuento exacto tras cuantizar |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (4 bits E2M1 con micro-escalas E4M3, group_size=16), formato compressed-tensors |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Llama 3.3 Community License y Acceptable Use Policy |
| Formato de pesos | safetensors (9 shards, 42,71 GB) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del transformer decoder-only Llama-3.3-70B-Instruct de Meta. Las 560 matrices lineales correspondientes a atencion y MLP se han convertido a NVFP4 con activacion en 16 bits (W4A16), usando el formato compressed-tensors de vLLM y micro-escalas E4M3 con group_size=16. Los embeddings de tokens, lm_head y todas las capas RMSNorm permanecen en BF16 sin cuantizar, lo que preserva la precision en las partes mas sensibles del modelo.

No se dispone de informacion sobre el proceso de cuantizacion (calibracion, dataset utilizado, algoritmo) mas alla de lo indicado en la model card. Tampoco se detallan datos de entrenamiento del modelo base, ya que esta ficha se centra en la version cuantizada. La evaluacion publicada mide divergencia KL y coincidencia Top-1 frente al BF16 original sobre un H200 SXM, lo que indica que el foco del autor es la fidelidad numerica de la cuantizacion.

## Capacidades
- Generacion de texto conversacional e instructiva, heredada del modelo base Llama-3.3-70B-Instruct.
- Razonamiento, codigo y matematicas como capacidades propias de un modelo instructivo de 70B, aunque no se detallan resultados especificos en la informacion disponible.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; depende de las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles; el modelo es exclusivamente de texto.
- Inferencia optimizada en GPU NVIDIA Blackwell, Hopper y Ada mediante vLLM con cuantizacion compressed-tensors.

## Casos de uso
- Despliegue en produccion con vLLM: el modelo se sirve con `vllm serve Xylolabs/Llama-3.3-70B-Instruct-NVFP4 --quantization compressed-tensors`, lo que permite atender peticiones de generacion de texto con un modelo de 70B en menos memoria que la version BF16.
- Atencion al cliente automatizada: al heredar el comportamiento instructivo de Llama-3.3-70B-Instruct, puede gestionar conversaciones multi-turno; la longitud de contexto concreta no esta disponible en la informacion proporcionada.
- Generacion de codigo asistida: el modelo base esta orientado a instrucciones y codigo, y la cuantizacion W4A16 mantiene una coincidencia Top-1 del 93,50% frente a BF16, adecuada para asistentes de programacion.
- Investigacion sobre cuantizacion: util como referencia para estudiar el impacto de NVFP4 W4A16 en un modelo de 70B, con metricas de KL y Top-1 publicadas frente al BF16.
- Evaluacion comparativa de precisiones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, utiles para comparar tamanos de cuantizacion en tareas de fidelidad.
- Prototipado en entornos con GPUs Hopper o Ada: al reducir el peso a 42,71 GB, permite probar un 70B en estaciones de trabajo con menos VRAM que la version original.
- Servicio de generacion de texto con endpoints compatibles: la etiqueta endpoints_compatible indica que puede integrarse en infraestructuras de inferencia basadas en TGI o vLLM.

## Benchmarks y rendimiento
Los datos publicados en la model card comparan la version NVFP4 con el modelo BF16 original en una NVIDIA H200 SXM:

| Precision | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Mean Top-1 | Greedy Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| W4A16 NVFP4 | 42,71 GB | 0,0789 | 0,0186 | 0,0281 | 0,0419 | 93,50% | 33/33 (BF16: 32/33) |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores miden fidelidad respecto al BF16, no rendimiento absoluto en tareas.

## Requisitos de hardware
- VRAM estimada para inferencia: el peso cuantizado ocupa 42,71 GB, por lo que se necesita al menos esa cantidad de VRAM mas el margen para KV cache y activaciones.
- GPU recomendadas: NVIDIA Blackwell, Hopper (H100, H200) y Ada, segun indica la model card para vLLM con W4A16 NVFP4.
- Cabe en GPU consumer: no disponible de forma explicita; por el tamano de pesos (42,71 GB) no cabe en GPUs consumer de 24 GB en una sola unidad.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`; el formato compressed-tensors y la etiqueta text-generation-inference sugieren compatibilidad con TGI, aunque no se detalla.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-70B-Instruct-NVFP4 (este) | 70B (42,71 GB en NVFP4) | no disponible | Mean KL 0,0419, Top-1 93,50% frente a BF16 | Llama 3.3 Community License | Hugging Face, 113 descargas |
| meta-llama/Llama-3.3-70B-Instruct (BF16) | 70B (141,11 GB) | no disponible | Referencia BF16 | Llama 3.3 Community License | Hugging Face |
| Otras cuantizaciones de Llama-3.3-70B (p. ej. GPTQ, AWQ, GGUF) | 70B | no disponible | no disponible | Llama 3.3 Community License | Hugging Face |

La comparativa se limita al modelo base BF16 y a cuantizaciones genericas del mismo modelo; no se dispone de datos de benchmarks de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion W4A16 introduce divergencia numerica respecto al BF16: Mean KL de 0,0419 y Top-1 del 93,50%, por lo que no es identico al original.
- La model card no detalla sesgos conocidos; al heredar el modelo base, es razonable esperar los sesgos propios de Llama-3.3-70B-Instruct, aunque no se documentan aqui.
- Riesgo de alucinacion: no disponible de forma especifica en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Llama 3.3 Community License y Acceptable Use Policy; el uso comercial esta sujeto a los terminos de dicha licencia, que deben revisarse antes de produccion.
- Requiere GPUs NVIDIA Blackwell, Hopper o Ada para el formato NVFP4; no es portable a otros aceleradores sin conversion.
- El modelo es solo de texto; no soporta vision ni audio.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos o VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4/blob/main/USE_POLICY.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
