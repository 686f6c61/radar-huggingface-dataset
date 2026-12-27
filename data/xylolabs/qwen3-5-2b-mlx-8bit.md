# Xylolabs/Qwen3.5-2B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-2B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs en formato MLX (safetensors) para su uso con la libreria `mlx-lm` y con el runtime `oMLX` en hardware Apple silicon. Se trata de un modelo text-only orientado a generacion de texto y conversacion, con un tamano de repositorio de 2,1 GB y una ventana de contexto de 32K tokens segun la guia de seleccion de ficheros incluida en la model card.

El principal atractivo de esta variante es la fidelidad respecto al modelo BF16 de referencia: la tabla de precision reportada por el autor indica una divergencia KL de 0,000400 en WikiText-2 y un acuerdo top-1 del 98,76 %, muy por encima de las versiones de 4 y 3 bits del mismo autor. Ademas, desde el 20 de diciembre de 2026 se incluye un drafter MTP de 8 bits (`model-mtp.safetensors`, 73 MB) que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1`.

Su relevancia actual radica en que permite ejecutar un modelo de la familia Qwen3.5 en portatiles y equipos de escritorio Apple silicon sin salida a la nube, con una perdida de calidad casi despreciable frente a BF16 y con una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card (modelo base Qwen3.5-2B; cuantizacion MLX 8-bit) |
| Parametros totales | No disponible (el recuento de parametros en el hub esta sin verificar) |
| Parametros activos | No aplica / no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (variante MLX); el autor publica ademas versiones de 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP en `model-mtp.safetensors` (73 MB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Lo unico verificable es que se trata de una cuantizacion a 8 bits en formato MLX de Qwen/Qwen3.5-2B, generada por Xylolabs, y que el unico enlace tecnico proporcionado es el repositorio `XylolabsInc/tensix-bfp-gptq`, que sugiere el uso de la herramienta `tensix-bfp-gptq` del autor para el proceso de cuantizacion.

La innovacion tecnica destacable es la inclusion del fichero `model-mtp.safetensors`, que contiene 29 tensores `language_model.mtp.*` extraidos del commit `15852e8c16`. Este drafter de decodificacion especulativa (multi-token prediction) permite, en `oMLX >= 0.8.6rc1`, activar la opcion `mtp_enabled = true` para acelerar la generacion. Las imagenes incluidas en la model card (`accuracy-kl-dark.png` y `accuracy-top1-dark.png`) muestran que el autor optimiza explicitamente la relacion entre tamano de fichero y divergencia KL respecto a BF16.

## Capacidades

- Generacion de texto y conversacion en modo text-only (la variante no incluye vision ni audio).
- Ventana de contexto de hasta 32K tokens, segun la tabla de seleccion de hardware de la model card.
- Uso directo con `mlx-lm` (>=0.32.2) mediante `mlx_lm.generate` y con el runtime `oMLX`.
- Decodificacion especulativa con drafter MTP de 8 bits (solo en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`).
- Fidelidad muy alta respecto al modelo BF16: 98,76 % de acuerdo top-1 en WikiText-2 y 98,88 % en Chat.
- Compatible con agentes de codigo mediante el prompt de inicio rapido incluido en la model card.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- No se documenta soporte multilingue explicito; el unico ejemplo de uso esta en ingles.

## Casos de uso

- Ejecucion local en portatiles Apple silicon: el modelo pesa 2,1 GB y cabe holgadamente en maquinas con memoria unificada de 16 GB o superior, permitiendo asistencia de texto sin conexion a internet.
- Asistente conversacional privado en macOS: con 32K tokens de contexto se pueden mantener conversaciones multi-turno en aplicaciones locales donde la privacidad de los datos sea un requisito.
- Prototipado rapido en `mlx-lm`: los desarrolladores que trabajen en el ecosistema Apple pueden instalar `mlx-lm==0.32.2` y ejecutar una generacion de prueba con una unica linea de comando.
- Servidor de inferencia local con `oMLX`: el runtime permite servir el modelo junto con el drafter MTP activado, reduciendo la latencia de generacion mediante decodificacion especulativa.
- Generacion asistida de texto en pipelines de desarrollo: el modelo puede integrarse en scripts y herramientas de escritorio para resumen o redaccion asistida por lineas de comando.
- Comparacion de cuantizaciones y evaluacion de calidad: la model card publica tablas de KL, top-1 y tamano para las variantes de 3, 4, 6 y 8 bits, lo que permite decidir la cuantizacion optima por equipo.
- Experimentacion con agentes de codigo: la model card ofrece un prompt de inicio rapido para que un agente programador ejecute el modelo directamente en `mlx-lm`.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de cuantizacion respecto a BF16 (divergencia KL media y acuerdo top-1 en WikiText-2, chat y conjunto held-out), no benchmarks estandar de capacidades como MMLU, HumanEval o GSM8K.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,07 GB | 0,000400 | 98,76 % | 0,000457 | 98,88 % | 0,000563 | 98,22 % |
| Xylolabs MLX 6-bit | 1,602 GB | 0,003406 | 95,65 % | 0,003778 | 96,65 % | 0,004244 | 95,57 % |
| Xylolabs MLX 4-bit | 1,151 GB | 0,044418 | 87,912 % | 0,044917 | 88,216 % | 0,056776 | 86,118 % |
| Xylolabs MLX 3-bit | 0,897 GB | 0,202989 | 75,69 % | 0,234034 | 75,14 % | 0,286883 | 69,39 % |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el modelo ocupa 2,1 GB en disco y, en ejecucion, requiere aproximadamente 2-4 GB adicionales para el KV cache y overhead; la model card recomienda oficialmente Apple silicon con 128 GB de memoria unificada, aunque el modelo cabe en maquinas con mucha menos.
- GPU recomendadas: Apple silicon con memoria unificada. La model card no menciona GPUs CUDA compatibles porque `mlx-lm` y `oMLX` son especificos de Apple silicon.
- ¿Cabe en GPU consumer? Si, en cualquier Mac con Apple silicon y 8 GB o mas de memoria unificada, dado el tamano de 2,1 GB.
- Opciones de despliegue: `mlx-lm >= 0.32.2` (comando `mlx_lm.generate`) y `oMLX >= 0.8.6rc1` (comando `omlx serve --model-dir`, con `mtp_enabled = true` para la decodificacion especulativa). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; no se publican numeros de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato/Entorno | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-8bit | No disponible (base 2B) | 32K | 8 bits | Apache 2.0 | MLX safetensors | Hugging Face (840 descargas, 1 like) |
| Xylolabs/Qwen3.5-2B-MLX-6bit | No disponible (base 2B) | 32K (segun tabla del autor) | 6 bits | Apache 2.0 | MLX safetensors | Hugging Face |
| Xylolabs/Qwen3.5-2B-MLX-4bit | No disponible (base 2B) | No disponible | 4 bits | Apache 2.0 | MLX safetensors | Hugging Face |
| Xylolabs/Qwen3.5-2B-MLX-3bit | No disponible (base 2B) | No disponible | 3 bits | Apache 2.0 | MLX safetensors | Hugging Face |
| Qwen/Qwen3.5-2B | ~2B (segun nombre) | No disponible | BF16 (referencia) | Apache 2.0 | safetensors (transformers) | Hugging Face |

Frente a la version 8-bit, la 6-bit reduce el tamano a 1,6 GB con una perdida top-1 de unos 3 puntos; la 4-bit baja a 1,15 GB pero cae hasta ~88 % de acuerdo top-1; la 3-bit se degrada notablemente hasta ~70-75 %. Para la mayoria de aplicaciones en Apple silicon con 8 GB o mas de memoria unificada, la variante 8-bit es la eleccion con mejor equilibrio calidad/tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al ser text-only y entrenado presumiblemente en corpus multilingues, cabe esperar los sesgos tipicos del modelo base Qwen3.5-2B, pero no se documentan.
- Riesgo de alucinacion: no se ha evaluado en la informacion proporcionada; un modelo de 2B suele presentar mayor tasa de alucinacion que modelos de mayor escala.
- Limitaciones de contexto: la model card indica 32K tokens en la tabla de hardware, pero no se detalla el comportamiento en el limite ni si la ventana completa esta soportada sin perder calidad.
- Limitaciones de idioma: no se indica que idiomas soporta; los ejemplos estan en ingles.
- Solo Apple silicon: dependiente de MLX y `mlx-lm`/`oMLX`, lo que impide su uso en GPUs NVIDIA, AMD o en CPUs x86 sin adaptar los pesos a otro formato.
- El recuento de parametros en el hub no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de ese dato.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar los avisos de licencia y de autoria; revisar `LICENSE` y `NOTICE` del repositorio.
- Dependencia de versiones concretas: `mlx-lm==0.32.2` y `oMLX >= 0.8.6rc1` para el drafter MTP; versiones anteriores pueden no cargar el modelo o las funciones de decodificacion especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Guia de model zoo del autor: https://modelzoo.xylolabs.com/m/qwen3.5-2b-mlx-8bit/
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Tabla de precision completa: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit/blob/main/accuracy-by-size.csv
- Benchmark detallado: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit/blob/main/BENCHMARKS.md
- Grafica KL por tamano: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafica top-1: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit/resolve/main/accuracy-top1-dark.png
