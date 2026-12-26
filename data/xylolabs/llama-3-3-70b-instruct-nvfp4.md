# Xylolabs/Llama-3.3-70B-Instruct-NVFP4

## Resumen

Llama-3.3-70B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (pesos de 4 bits con activaciones de 16 bits, esquema W4A16) del modelo meta-llama/Llama-3.3-70B-Instruct, publicada por Xylolabs con la libreria compressed-tensors para su uso en Transformers. El modelo base es un transformer denso de 70.000 millones de parametros de Meta, orientado a generacion de texto conversacional, y esta version reduce el repositorio a 42,709 GB.

El interes de esta build reside en su fidelidad respecto al modelo BF16 original: el autor reporta una divergencia KL media de 0,0419 y un 93,5 % de acuerdo Top-1 frente a BF16, valores mejores que las alternativas NVFP4 de RedHatAI (KL medio 0,0842) y NVIDIA (KL medio 0,0848) al mismo tamano de fichero. Es, por tanto, una opcion relevante para desplegar Llama 3.3 70B con menor huella de memoria manteniendo una degradacion controlada.

No obstante, la propia model card advierte de que esta build puede perder bastante precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona, y recomienda usar el modelo original de Meta hasta que se publique una version corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3) |
| Parametros totales | no disponible (el recuento de parametros de la ficha de Hugging Face no esta verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, W4A16 (pesos de 4 bits, activaciones de 16 bits), formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (42,709 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Llama 3.3 70B Instruct de Meta: un transformer denso de gran escala con atencion por grupos (GQA). Esta publicacion no entrena el modelo desde cero, sino que aplica una cuantizacion de pesos a 4 bits en formato NVFP4 sobre los pesos del modelo instruct, manteniendo las activaciones en 16 bits (W4A16). Los pesos se empaquetan con la libreria compressed-tensors, compatible con Transformers, y el resultado ocupa 42,709 GB en disco.

La model card no detalla el proceso de calibracion, el dataset utilizado para cuantizar ni los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, fases de RLHF o DPO). La unica evaluacion tecnica publicada son las metricas de divergencia frente a BF16 sobre WikiText-2, chat multilingue y texto y codigo reservados, que se recogen en la seccion de benchmarks. El autor menciona que algunas capas se guardaron con escalas separadas que vLLM fusiona al cargar, lo que provoca perdida de precision en ese runtime.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Llama 3.3 70B Instruct.
- Razonamiento y respuesta a instrucciones de multiples turnos.
- Generacion de codigo y tareas de programacion, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Uso en agentes y razonamiento multi-paso, segun las capacidades del modelo base.
- Capacidades multilingues, segun las capacidades del modelo base (la ficha no enumera idiomas concretos).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Capacidades especiales adicionales (modo thinking, vision, audio): no disponibles en esta publicacion.

## Casos de uso

- Evaluacion comparativa de cuantizaciones NVFP4: sirve para reproducir las metricas de KL y acuerdo Top-1 frente a BF16 y comparar con las builds de RedHatAI y NVIDIA, ya que el autor publica los scripts y resultados en BENCHMARKS.md.
- Investigacion con requisitos de memoria reducida en Transformers: al cargarse con compressed-tensors y reducir el repositorio a 42,709 GB, permite experimentar con Llama 3.3 70B en entornos donde el BF16 completo no cabe.
- Generacion de codigo asistida en pipelines de desarrollo: el modelo base esta ajustado para instrucciones y soporta tool calling, por lo que puede integrarse en flujos de autocompletado o revision, teniendo en cuenta la advertencia sobre vLLM.
- Chat conversacional multilingue de evaluacion: las metricas de chat KL del autor permiten estimar la fidelidad en conversacion multilingue antes de desplegar la build en un asistente interno.
- Prototipado de agentes y llamadas a herramientas: el modelo base acepta function calling y razonamiento multi-paso; esta build permite probar esos flujos con menor consumo de memoria de pesos.
- Benchmarking de servidores de inferencia: util como carga de trabajo para medir latencia y throughput de kernels NVFP4 en Transformers o TGI, no tanto en vLLM por el problema de escalas fusionadas.
- Fine-tuning o adaptacion ligera sobre una base cuantizada: puede servir como punto de partida para experimentos de destilacion o adaptadores, siempre que la licencia Llama 3.3 lo permita.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a BF16 (divergencia KL y acuerdo Top-1) sobre WikiText-2, chat multilingue y texto y codigo reservados. Todos los modelos comparados ocupan 42,709 GB.

| Build W4A16 | Tamano (GB) | KL WikiText-2 | KL chat | KL reservado | KL medio | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (compressed-tensors) | 42,709 | 0,0789 | 0,0186 | 0,0281 | 0,0419 | 93,5 % |
| RedHatAI NVFP4 (compressed-tensors) | 42,709 | 0,1249 | 0,0577 | 0,0699 | 0,0842 | 90,2 % |
| NVIDIA FP4 (ModelOpt) | 42,709 | 0,1248 | 0,0588 | 0,0708 | 0,0848 | 90,1 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el repositorio de pesos ocupa 42,709 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible; el formato NVFP4 esta orientado a GPUs con soporte nativo de FP4, aunque la ficha no enumera modelos concretos.
- Cabe en GPU consumer: no disponible; con 42,709 GB de pesos no cabe en GPUs de 24 GB (RTX 4090) ni de 48 GB sin tecnicas adicionales de descarga de capas.
- Opciones de despliegue: Transformers con compressed-tensors (soporte principal), text-generation-inference y endpoints compatibles segun los tags. vLLM presenta problemas de precision conocidos en esta build.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | KL medio vs BF16 | Top-1 medio | Licencia |
|---|---|---|---|---|---|---|
| Xylolabs Llama-3.3-70B-Instruct-NVFP4 | 70B (no verificado) | no disponible | NVFP4 W4A16, 42,709 GB | 0,0419 | 93,5 % | Llama 3.3 Community |
| RedHatAI Llama-3.3-70B-Instruct-NVFP4 | 70B | no disponible | NVFP4 W4A16, 42,709 GB | 0,0842 | 90,2 % | Llama 3.3 Community |
| NVIDIA Llama-3.3-70B-Instruct-FP4 | 70B | no disponible | FP4 (ModelOpt), 42,709 GB | 0,0848 | 90,1 % | Llama 3.3 Community |
| meta-llama/Llama-3.3-70B-Instruct | 70B | no disponible | BF16 (referencia) | 0 (referencia) | 100 % (referencia) | Llama 3.3 Community |

## Limitaciones y advertencias

- La model card advierte explicitamente de que esta build puede perder bastante precision en vLLM, porque algunas capas se guardaron con escalas separadas que vLLM fusiona; recomienda usar meta-llama/Llama-3.3-70B-Instruct hasta que se publique una version corregida.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los propios del modelo base Llama 3.3 70B Instruct.
- Idiomas soportados y limitaciones de contexto: la ficha no los detalla, por lo que no pueden verificarse.
- Restricciones de licencia: Llama 3.3 Community License y Acceptable Use Policy; el uso comercial esta sujeto a los terminos de dicha licencia, que deben revisarse antes de produccion.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no debe inferirse el tamano del modelo a partir de el.
- El modelo tiene un uso reducido en Hugging Face (347 descargas, 0 likes) y fue creado el 14 de diciembre de 2026, por lo que la validacion comunitaria es escasa.
- Al ser una cuantizacion a 4 bits, existe degradacion medible frente a BF16 (KL medio 0,0419 y 93,5 % de acuerdo Top-1), aceptable para muchas tareas pero no equivalente al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- RedHatAI NVFP4: https://huggingface.co/RedHatAI/Llama-3.3-70B-Instruct-NVFP4
- NVIDIA FP4: https://huggingface.co/nvidia/Llama-3.3-70B-Instruct-FP4
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4/blob/main/BENCHMARKS.md
