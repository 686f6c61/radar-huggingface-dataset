# Xylolabs/Qwen3.5-4B-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-GGUF es la version cuantizada en formato GGUF del modelo Qwen3.5-4B de Alibaba Qwen, preparada por Xylolabs para su ejecucion en llama.cpp sobre CUDA, Metal o CPU. El modelo base es un decoder de texto causal de 4B parametros (4.205.751.296 pesos segun metadatos del Hub) con arquitectura hibrida que combina Gated Delta Networks con un Mixture-of-Experts disperso, segun la model card del modelo original.

El repositorio ofrece 18 cuantizaciones distintas, desde Q8_0 (4.477 GB) hasta IQ1_S (1.363 GB), con matrices de importancia (imatrix) y calibracion GPTQ en algunas variantes. Incluye ademas ficheros `mmproj` separados para la torre de vision, lo que permite entrada multimodal en llama.cpp. La relevancia practica es alta: permite ejecutar un modelo de 4B con contexto de 32.768 tokens en hardware de consumo, con metricas de divergencia KL publicadas frente a BF16.

La licencia es Apache 2.0, heredada del modelo base. El modelo esta etiquetado en el Hub con los idiomas en y ko, aunque la model card del Qwen3.5 original menciona soporte para 201 idiomas y dialectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated Delta Networks + Mixture-of-Experts disperso (segun model card de Qwen3.5) |
| Parametros totales | 4.205.751.296 (metadatos Hub); 4B segun model card |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko (etiquetas Hub); model card de Qwen3.5 menciona 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros `mmproj` separados para vision |

## Arquitectura y entrenamiento

Segun la model card del modelo base Qwen3.5-4B, la arquitectura es un decoder causal con vision encoder entrenado con fusion temprana sobre tokens multimodales. La capa de lenguaje combina Gated Delta Networks con un Mixture-of-Experts disperso, disenado para inferencia de alto throughput y baja latencia. La dimension oculta es 2560 y el numero de parametros es 4B. El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con RL escalado en entornos multi-agente de hasta millones de agentes y distribuciones de tareas progresivamente complejas, segun la model card.

Xylolabs realizo la conversion a GGUF y la cuantizacion. Algunas variantes (Q4_K_M, IQ1_S a Q4_K_S) se reconstruyeron con tipos de tensor revisados y calibracion GPTQ, segun el changelog del repositorio. Se proporciona una matriz de importancia (`Qwen3.5-4B-Q4_K_M.imatrix.gguf`) para la cuantizacion Q4_K_M. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO especificos.

## Capacidades

- Generacion de texto causal en ingles y coreano (etiquetas Hub); la model card del base menciona cobertura de 201 idiomas.
- Razonamiento y modo thinking: la tabla de precision del repositorio evalua 33 preguntas directas y 7 preguntas de razonamiento (etiquetas think).
- Generacion de codigo: la evaluacion incluye texto de codigo held-out.
- Vision: la torre de vision se distribuye como ficheros `mmproj` separados (`mmproj-Qwen3.5-4B-Q8_0.gguf` o `BF16`), habilitando entrada de imagen en llama.cpp.
- Soporte de agentes y razonamiento multi-paso: la model card del base menciona RL sobre entornos multi-agente y benchmarks de agentes.
- Capacidades multilingues: en y ko etiquetados; el base declara 201 idiomas.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el Hub.

## Casos de uso

- Asistente conversacional local en hardware de consumo: con Q4_K_M (2.910 GB) o IQ4_XS (2.477 GB) cabe en GPUs de 8 GB o incluso en CPU, manteniendo 32.768 tokens de contexto para conversaciones multi-turno largas.
- Generacion de codigo en pipelines de desarrollo: el modelo base esta entrenado con datos de codigo y la evaluacion del repositorio incluye texto de codigo held-out; puede integrarse via `llama-server` con `--jinja` para plantillas de chat.
- Procesamiento de documentos con imagen: usando `--mmproj mmproj-Qwen3.5-4B-Q8_0.gguf` se habilita entrada visual para extraccion de informacion de capturas o PDFs renderizados.
- Despliegue en entornos con memoria limitada: las variantes IQ2_XXS (1.520 GB) e IQ1_M (1.430 GB) permiten ejecutar el modelo en dispositivos con 2-3 GB de RAM/VRAM, a costa de mayor divergencia KL (0.38 y 1.15 respectivamente).
- Atencion al cliente automatizada multilingue: el modelo base declara 201 idiomas y el repositorio etiqueta en y ko; util para mercados anglofono y coreano con contexto de 32K.
- Razonamiento con modo thinking: las 7 preguntas de razonamiento de la evaluacion (etiquetas think) indican soporte de cadena de pensamiento, adecuado para tareas de analisis que requieren pasos intermedios.
- Servidor local compatible con API OpenAI: `llama-server` con `--jinja` expone un endpoint chat completions, util para prototipos de agentes sin depender de la nube.

## Benchmarks y rendimiento

Metricas de divergencia KL frente a BF16 medidas en NVIDIA H200 con llama.cpp `e4b620af` (`-ngl 99`), segun la model card del repositorio:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Respuestas correctas |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4.477 GB | 0.0017 | 0.0011 | 0.0010 | 29/33 + 6/7 |
| Q6_K | 3.461 GB | 0.0047 | 0.0032 | 0.0034 | 29/33 + 6/7 |
| Q5_K_M | 3.072 GB | 0.0077 | 0.0084 | 0.0071 | 29/33 + 6/7 |
| Q4_K_M | 2.910 GB | 0.0094 | 0.0090 | 0.0108 | 29/33 + 6/7 |
| IQ4_NL | 2.580 GB | 0.0219 | 0.0215 | 0.0235 | 30/33 + 6/7 |
| Q4_K_S | 2.567 GB | 0.0204 | 0.0207 | 0.0218 | 31/33 + 6/7 |
| IQ4_XS | 2.477 GB | 0.0230 | 0.0227 | 0.0237 | 30/33 + 5/7 |
| Q3_K_M | 2.293 GB | 0.0511 | 0.0673 | 0.0568 | 30/33 + 6/7 |
| IQ3_M | 2.169 GB | 0.0872 | 0.0948 | 0.0960 | 28/33 + 6/7 |
| IQ3_S | 2.146 GB | 0.0910 | 0.0962 | 0.0991 | 27/33 + 6/7 |
| IQ3_XXS | 1.949 GB | 0.1132 | 0.1449 | 0.1210 | 29/33 + 3/7 |
| Q2_K | 1.909 GB | 0.1472 | 0.1585 | 0.1628 | 28/33 + 5/7 |
| IQ2_M | 1.760 GB | 0.1786 | 0.1966 | 0.1968 | 29/33 + 7/7 |
| IQ2_S | 1.659 GB | 0.2798 | 0.3209 | 0.3159 | 28/33 + 2/7 |
| IQ2_XS | 1.637 GB | 0.2857 | 0.3970 | 0.3279 | 26/33 + 5/7 |
| IQ2_XXS | 1.520 GB | 0.3807 | 0.4882 | 0.4649 | 19/33 + 1/7 |
| IQ1_M | 1.430 GB | 1.1515 | 1.3484 | 1.6195 | 6/33 + 0/7 |
| IQ1_S | 1.363 GB | 1.7493 | 1.9556 | 2.4277 | 1/33 + 0/7 |

BF16 obtiene 29/33 + 7/7 en el recuento de respuestas. Las cuantizaciones por debajo de 4.5 bpw estan marcadas en el repositorio como destinadas a entornos con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre ~1.4 GB (IQ1_S) y ~4.5 GB (Q8_0) para los pesos; anadir overhead de KV cache para 32.768 tokens de contexto.
- GPU recomendadas: el repositorio reporta mediciones en NVIDIA H200; funciona en CUDA, Metal y CPU segun la model card.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB (RTX 3060, RTX 4060, RTX 4070) con cuantizaciones Q4_K_M o inferiores; modelos con 4 GB pueden usar IQ3 o inferiores.
- Opciones de despliegue: llama.cpp `cd959ba` o posterior; `llama-server -m Qwen3.5-4B-Q4_K_M.gguf --jinja -ngl 99 -c 32768`; vision con `--mmproj mmproj-Qwen3.5-4B-Q8_0.gguf`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---:|---|---|---|---|
| Qwen3.5-4B (base) | 4B | no disponible | apache-2.0 | Transformers (safetensors) | Referencia BF16 |
| Xylolabs/Qwen3.5-4B-GGUF | 4B | 32.768 | apache-2.0 | GGUF | KL 0.0094 en Q4_K_M |
| Qwen3-VL (mencionado en model card) | no disponible | no disponible | no disponible | no disponible | Superado por Qwen3.5 segun model card |
| Qwen3 (generacion anterior) | no disponible | no disponible | no disponible | no disponible | Paridad cross-generacional segun model card |

La model card del base indica que Qwen3.5 supera a Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual, y alcanza paridad con Qwen3. No se dispone de datos numericos de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4.5 bpw (Q3_K_M, IQ3_*, Q2_K, IQ2_*, IQ1_*) muestran divergencia KL elevada; IQ1_S e IQ1_M degradan gravemente la calidad (1/33 y 6/33 respuestas correctas).
- El modelo puede alucinar; no se documentan tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La etiqueta de idiomas del Hub solo incluye en y ko, aunque el base declara 201 idiomas; el rendimiento real en otros idiomas no esta verificado en este repositorio.
- Requiere llama.cpp `cd959ba` o posterior para compatibilidad con los tensores y la plantilla jinja.
- La vision requiere descargar ficheros `mmproj` adicionales; sin ellos el modelo es solo de texto.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion del modelo base Qwen3.5-4B.
- El repositorio ocupa 42.4 GB por incluir 18 cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-gguf/
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/blob/main/BENCHMARKS.md
