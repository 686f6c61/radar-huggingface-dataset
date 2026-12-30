# Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit

## Resumen

Sophon-Realtime-32B-Flash-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs. Se distribuye como un repositorio de 34,8 GB en safetensors y esta pensada para ejecutarse con la libreria mlx-lm en equipos con memoria unificada de Apple (MacBook Pro, Mac Studio y Mac Studio Ultra). El modelo base es de la familia Qwen3, segun las etiquetas del repositorio, con 32B de parametros segun su nombre, orientado a generacion de texto conversacional.

El problema que resuelve es la ejecucion local de un modelo de ~32B en hardware Apple sin recurrir a GPU discretas: mediante cuantizacion afina de 8 bits con grupos de 64 y normas, escalas y sesgos en BF16, mantiene una divergencia KL media de 0,00135 frente a la referencia BF16 en WikiText-2 y una coincidencia top-1 del 98,54 %, muy superior a la variante de 4 bits del mismo autor (KL 0,01923, top-1 94,64 %). Es relevante ahora porque permite usar un modelo de 32B con ventana efectiva de 32K en Macs de 64 GB o mas, con una degradacion numerica minima respecto al original.

Xylolabs publica un par de cuantizaciones (8 bits y 4 bits) y documenta su proceso en el repositorio tensix-bfp-gptq. La ficha se centra en la variante 8 bits, la de mayor fidelidad y mayor huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (transformer, segun etiquetas del repo; detalles internos no disponibles) |
| Parametros totales | 32B segun nomenclatura; recuento no verificado en la informacion disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afina con grupo g=64, normas/escalas/sesgos en BF16 (variante hermana de 4 bits disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (34,8 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base es adventists-ai/Sophon-Realtime-32B-Flash-BF16 (revision 9a08b689), etiquetado como qwen3 en el repositorio, lo que apunta a una arquitectura transformer de la familia Qwen3. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o refuerzo por reglas en el modelo original; esa informacion no aparece en la model card proporcionada.

La innovacion destacable de esta publicacion es la cuantizacion: 8 bits afina con grupos de 64 y parametros auxiliares (normas, escalas y sesgos) mantenidos en BF16. Segun la model card, frente a la referencia BF16 en WikiText-2 se obtiene una divergencia KL media de 0,00135 y una coincidencia top-1 del 98,54 %; en prosa reservada (held-out), KL de 0,00093 y top-1 del 98,88 %. La variante de 4 bits del mismo autor (18,98 GB) sube a KL 0,01923 / top-1 94,64 % en WikiText-2 y KL 0,01314 / top-1 95,30 % en held-out. Xylolabs enlaza en su model card al repositorio tensix-bfp-gptq como origen de su pipeline (etiquetado como GPTQ en el nombre del repo), aunque la model card no detalla el metodo mas alla de la cuantizacion afina.

## Capacidades

- Generacion de texto conversacional en formato MLX para Apple Silicon (pipeline text-generation, modelo etiquetado como conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3 (no se documentan capacidades especificas en la model card).
- Ventana de contexto de 32K tokens, segun la tabla de hardware de la model card.
- Integracion con el ecosistema mlx-lm (comandos `mlx_lm.generate`, `mlx_lm.convert` y similares).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada; debe verificarse en la model card del modelo base.

## Casos de uso

- Inferencia local en MacBook Pro o Mac Studio con 64 GB de memoria unificada: la model card indica que el modelo cabe con contexto de 32K en equipos de 64 GB, lo que lo hace util para desarrolladores que quieren un modelo de 32B sin GPU dedicada.
- Prototipado de asistentes conversacionales offline: al ser Apache 2.0 y ejecutarse en MLX, se puede montar un chatbot local con una unica dependencia (mlx-lm) y sin coste de API.
- Evaluacion de calidad de cuantizaciones: sus metricas de KL y top-1 frente al BF16 permiten comparar cuantizaciones alternativas (4 bits, 8 bits) en tareas de generacion de texto.
- Generacion de codigo en workstation Apple: hereda la capacidad de codigo de Qwen3 y se despliega con `mlx_lm.generate`; adecuado para prototipos y asistentes de codigo locales sin conexion.
- Despliegue en investigacion comparativa: al existir una variante 4 bits y la referencia BF16, sirve para estudiar el impacto de la precision en la salida de un modelo de 32B sobre el mismo hardware.
- Uso en entornos con requisitos de privacidad: la ejecucion local en MLX evita enviar datos a servicios externos, con la ventaja de una licencia permisiva (Apache 2.0) para uso comercial.
- Procesamiento de documentos largos hasta 32K tokens: la ventana de contexto permite resumir o analizar textos extensos en una sola pasada en equipos de 128 GB o 256 GB (Mac Studio / Mac Studio Ultra segun la model card).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (este modelo) | 34,81 GB | 0,00135 | 98,54 % | 0,00093 | 98,88 % |
| Xylolabs MLX 4-bit (OBS) | 18,98 GB | 0,01923 | 94,64 % | 0,01314 | 95,30 % |

## Requisitos de hardware

- Memoria unificada: la model card indica compatibilidad con equipos de 64 GB (MacBook Pro / Mac Studio), 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra), con contexto de 32K en los tres casos.
- VRAM estimada: no aplica directamente en Apple Silicon; el repositorio ocupa 34,8 GB en disco y la cuantizacion es de 8 bits, por lo que se requiere al menos 64 GB de memoria unificada segun la model card.
- GPU compatibles: chips Apple Silicon (Apple M-series). No se documenta soporte en GPU NVIDIA/AMD en la informacion disponible.
- Cabe en consumer GPU dedicada: no se documenta; el formato MLX esta orientado a hardware Apple.
- Opciones de despliegue: mlx-lm (instalacion via `pip install -U mlx-lm` y ejecucion con `mlx_lm.generate --model Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit --prompt "Hello"`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit | 32B (no verificado) | 32K | 8 bits MLX | Apache 2.0 | Hugging Face, mlx-lm |
| Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit | 32B (no verificado) | 32K segun model card hermana | 4 bits MLX (OBS) | Apache 2.0 | Hugging Face, mlx-lm |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | 32B (no verificado) | No disponible | BF16 | No disponible en esta ficha | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, otros Qwen3 de 32B cuantizados en MLX) no se puede realizar con los datos proporcionados; no disponible.

## Limitaciones y advertencias

- El recuento de parametros (32B) procede del nombre y de las etiquetas del repositorio, no de una verificacion del autor en la informacion disponible.
- La cuantizacion introduce una degradacion medible (KL 0,00135 y top-1 98,54 % en WikiText-2 frente al BF16); aunque pequena, puede afectar a tareas sensibles a precision numerica o generacion de codigo.
- No hay informacion sobre idiomas soportados; la model card no documenta cobertura multilingue. No se debe asumir buen rendimiento en castellano o en idiomas distintos de los del entrenamiento del modelo base.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada; al ser un modelo de 32B, el riesgo de alucinacion es relevante en produccion.
- Licencia Apache 2.0, permisiva para uso comercial, pero se debe verificar la licencia y las condiciones del modelo base adventists-ai/Sophon-Realtime-32B-Flash-BF16 antes de redistribuir o desplegar.
- Compatibilidad restringida a Apple Silicon y a la libreria mlx-lm; no hay artefactos GGUF ni soporte documentado para servidores GPU estandar (vLLM, TGI), lo que limita su uso en produccion fuera de Macs.
- El contexto documentado de 32K debe confirmarse en la configuracion del modelo base; la model card solo lo refleja en la tabla de hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Variante 4 bits: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: archivo `BENCHMARKS.md` dentro del repositorio en Hugging Face
