# Xylolabs/gemma-4-E2B-MLX-3bit

## Resumen
Xylolabs/gemma-4-E2B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo google/gemma-4-E2B, desarrollada por Xylolabs. El repositorio contiene pesos solo de texto listos para `mlx-lm`, pensados para ejecutar el modelo en hardware Apple Silicon con memoria unificada muy justa (8 GB), donde las variantes de 4, 6 u 8 bits no caben con holgura.

La cuantizacion emplea tecnicas OBS/GPTQ con cuantizacion afin de 3 bits (escalas en bfloat16, group size 64, y mayor numero de bits en embeddings, cabeza de salida y atencion). El resultado es un repositorio de 2,6 GB (2,542 GB de pesos) que, segun la model card, corresponde a una tasa inferior a 4,5 bits por peso. El modelo mantiene una tasa de acuerdo top-1 con la referencia BF16 de alrededor del 80-83% y una verificacion de respuestas correctas de 7/7, lo que lo hace viable para tareas de generacion de texto en entornos con restricciones severas de memoria.

El modelo es relevante ahora porque el original gemma-4-E2B es un modelo de la familia Gemma 4 de Google, y esta cuantizacion extiende su uso a portatiles Apple con 8 GB de RAM unificada mediante la libreria MLX, mantenida por ml-explore. La licencia Apache 2.0 permite uso comercial con los avisos correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (heredada de google/gemma-4-E2B); cuantizacion MLX afin de 3 bits |
| Parametros totales | no disponible (el recuento del repo no esta verificado; tamano de repo 2,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no especificada en la model card; heredada del modelo base) |
| Tipos de cuantizacion | 3 bits afin MLX con escalas bfloat16, group size 64, y mayor numero de bits en embeddings, cabeza de salida y atencion (inferior a 4,5 bits/peso) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX para `mlx-lm`), repositorio de 2,6 GB |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del checkpoint google/gemma-4-E2B, por lo que la arquitectura subyacente corresponde a la familia Gemma 4 de Google (no se detalla en la informacion disponible si es un transformer denso o con componentes MoE). La model card no describe datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que no se puede detallar.

La innovacion destacable de este repo es la metodologia de cuantizacion: OBS/GPTQ (quantization error compensada por observacion) aplicada a una representacion afin de 3 bits con escalas bfloat16, group size 64, y asignacion de mayor precision a embeddings, cabeza de salida y modulos de atencion. La evaluacion se realizo en `mlx-lm` contra la referencia exacta MLX BF16, con `bos=2` y chunks de 512 tokens (40 chunks de WikiText-2, 20 de Chat y 20 held-out), midiendo divergencia KL media y acuerdo top-1. Se requieren `mlx-lm==0.32.2` para ejecutar los pesos.

## Capacidades
- Generacion de texto en formato causal con pesos MLX optimizados para `mlx-lm`.
- Razonamiento, codigo y matematicas basicas segun las capacidades del modelo base; no se detallan capacidades especificas en la model card.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Comportamiento de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (los idiomas del repositorio no aparecen en los metadatos).
- Capacidad especial: ejecucion en Apple Silicon con memoria unificada reducida gracias a cuantizacion de 3 bits.
- Inferencia exclusivamente de texto: la model card indica "text-only MLX weights".

## Casos de uso
- Ejecucion local en MacBook Air o Mac mini con 8 GB de memoria unificada: la model card indica explicitamente esta variante de 3 bits (2,542 GB) para equipos donde 4, 6 u 8 bits no caben, con `mlx_lm.generate --model Xylolabs/gemma-4-E2B-MLX-3bit`.
- Prototipado de aplicaciones de texto en Apple Silicon: permite probar integraciones con `mlx-lm` o `mlx-lm`-based stacks en portatiles sin GPU dedicada antes de pasar a un modelo cuantizado mas grande.
- Generacion de texto en pipelines por lotes (prompting simple o respuestas cortas): util por el coste de memoria minimo (2,542 GB), aceptando una caida de precision moderada (acuerdo top-1 ~80-83% frente a BF16).
- Asistentes personales offline en macOS: al ejecutarse integramente en la GPU/CPU del chip Apple sin depender de APIs externas, encaja en escenarios de privacidad donde no se deben enviar textos a nubes.
- Evaluacion comparativa de cuantizaciones: usar la tabla publicada de KL y top-1 frente a las variantes MLX 4, 6 y 8 bits de Xylolabs para decidir trade-off memoria/precision en produccion.
- Docencia y experimentation: ideal en laboratorios con equipos modestos para demostrar tecnicas de cuantizacion OBS/GPTQ y medir divergencia KL respecto a la referencia BF16 usando BYTES/MD publicados por el autor.

## Benchmarks y rendimiento
La model card publica metricas de divergencia KL (media y por chunk) y acuerdo top-1 frente a la referencia exacta MLX BF16, obtenidas en `mlx-lm` con chunks de 512 tokens y `bos=2`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante MLX | Tamano | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Verificacion de respuesta |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,918 GB | 0,002538 | 0,002460 / 97,44% | 0,002426 / 98,08% | 0,002728 / 97,18% | 6/7 |
| Xylolabs MLX 6-bit | 3,886 GB | 0,004587 | 0,004603 / 96,39% | 0,004071 / 97,02% | 0,005087 / 95,94% | 7/7 |
| Xylolabs MLX 4-bit | 3,160 GB | 0,027182 | 0,026901 / 92,80% | 0,026750 / 93,04% | 0,027896 / 92,06% | 6/7 |
| Xylolabs MLX 3-bit (este) | 2,542 GB | 0,176556 | 0,189982 / 80,97% | 0,166531 / 82,80% | 0,173156 / 79,23% | 7/7 |

Los datos muestran una caida abrupta de precision entre 4 bits y 3 bits: la KL media pasa de 0,027 a 0,177 (aproximadamente 6,5x) y el acuerdo top-1 baja de ~92-93% a ~79-83%, aunque la verificacion de respuesta simple mejora a 7/7.

## Requisitos de hardware
- VRAM/unified memory estimada: pesos de 2,542 GB; la model card sugiere el perfil de 8 GB de memoria unificada en Apple Silicon como minimo recomendado, con margen reducido.
- Hardware recomendado: MacBook Air y Mac mini con 8 GB de memoria unificada (perfil objetivo de esta variante); para 16 GB o mas el autor recomienda la variante MLX 8-bit (4,918 GB).
- GPU dedicadas (NVIDIA/AMD): la cuantizacion es MLX, orientada a Apple Silicon; no se proporciona informacion sobre ejecucion en CUDA o ROCm.
- Opciones de despliegue: `mlx-lm==0.32.2` (comando `mlx_lm.generate`), ejecucion local en macOS. No se indica soporte de vLLM, llama.cpp, Ollama o TGI, porque el formato MLX no es compatible directamente con esos backends.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
Dentro del propio ecosistema de cuantizaciones del modelo base, el autor publica tres variantes adicionales para comparar tamaño y fidelidad:

| Modelo | Formato / cuantizacion | Tamano de pesos | Acuerdo top-1 (media de chunk) | Licencia |
|---|---|---:|---:|---|
| Xylolabs MLX 8-bit | MLX 8-bit | 4,918 GB | ~97-98% | Apache 2.0 |
| Xylolabs MLX 6-bit | MLX 6-bit | 3,886 GB | ~96-97% | Apache 2.0 |
| Xylolabs MLX 4-bit | MLX 4-bit | 3,160 GB | ~92-93% | Apache 2.0 |
| Xylolabs MLX 3-bit (este) | MLX 3-bit | 2,542 GB | ~79-83% | Apache 2.0 |

Comparativas frente a otros formatos (GGUF, AWQ, GPTQ en CUDA) o frente a otros modelos de tamaño similar: no disponible en la informacion proporcionada; la model card referencia `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio como fuente de "rivals", pero esos datos no se incluyen en la informacion de esta ficha.

## Limitaciones y advertencias
- Perdida de precision notable frente a la referencia BF16: acuerdo top-1 de ~79-83% y KL media de 0,177, aproximadamente 6,5 veces peor que la variante de 4 bits; no apta para tareas que exijan alta fidelidad respecto al modelo original.
- Cuantizacion de 3 bits pueden amplificar errores en razonamiento y codigo, donde la precision por token importa mas que en generacion libre.
- Compatibilidad limitada: el formato MLX esta disenado para Apple Silicon; no se garantiza ejecucion en GPUs NVIDIA/AMD ni en backends como vLLM o llama.cpp.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento multilingue sin evaluacion propia.
- Longitud de contexto no especificada: debe verificarse en la documentacion del modelo base (google/gemma-4-E2B) antes de usarlo en tareas de contexto largo.
- Riesgo de alucinacion inherente al modelo base no cuantificado en la model card; la cuantizacion agresiva puede agravarlo.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el archivo NOTICE con los cambios aplicados.
- El recuento de parametros no esta verificado por Hugging Face; no inferir tamano de pesos ni VRAM a partir de ese dato. El tamano real de pesos es 2,542 GB segun la model card.
- Requiere una version concreta de `mlx-lm` (0.32.2); versiones distintas pueden no cargar los pesos correctamente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-3bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repo de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados y CSV: contenido en el repositorio (BENCHMARKS.md y accuracy-by-size.csv), no accesible directamente en la informacion proporcionada.
