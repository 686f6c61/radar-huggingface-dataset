# Xylolabs/Llama-3.1-8B-MLX-8bit

## Resumen

Llama-3.1-8B-MLX-8bit es una cuantizacion en 8 bits del modelo base Llama 3.1 8B de Meta, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon mediante la libreria mlx-lm. No se trata de un modelo nuevo ni de un ajuste fino: es una conversion de los pesos originales (no instruction-tuned) a un esquema de cuantizacion afin de 8 bits con tamanos de grupo mixtos (32, 64 y 128) y escalas, sesgos y normalizaciones en float16, pensada para conservar la fidelidad del BF16 original con un consumo de memoria reducido.

El modelo hereda todas las caracteristicas del Llama 3.1 8B de Meta: arquitectura transformer decoder-only densa de 8.000 millones de parametros, ventana de contexto de 128.000 tokens y licencia Llama 3.1 Community. La propuesta de valor de esta publicacion concreta es la calidad de la cuantizacion: segun la model card, el 8-bit de Xylolabs alcanza una divergencia KL de 0,000610 en WikiText-2 y un 98,19 % de coincidencia top-1 frente al BF16 de referencia, con un tamano de repositorio de 8,54 GB.

Es relevante para desarrolladores que quieran ejecutar Llama 3.1 8B en Macs con memoria unificada sin renunciar practicamente a la precision del modelo original, o como base para ajustes finos locales. La version actual incorpora una mejora con OBS/GPTQ aplicada el 7 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.000 millones (aproximado, segun modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base) |
| Tipos de cuantizacion | 8-bit afin, grupos mixtos de 32, 64 y 128, escalas y sesgos en float16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base soporta 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors en formato MLX |
| Tamano del repositorio | 8,54 GB |
| Libreria | mlx-lm 0.32.2 |
| Modelo base | meta-llama/Llama-3.1-8B (no instruction-tuned) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B original: un transformer decoder-only denso con atencion por grupos (GQA) y activaciones SwiGLU, entrenado por Meta sobre aproximadamente 15 billones de tokens segun la documentacion publica del modelo base. Esta publicacion no entrena ni ajusta el modelo; unicamente convierte los pesos a MLX y los cuantiza. La innovacion tecnica reside en el esquema de cuantizacion: 8 bits con tamanos de grupo mixtos (32, 64 y 128) y escalas, sesgos y capas de normalizacion mantenidas en float16, lo que reduce el error de cuantizacion respecto a esquemas uniformes.

La model card indica que la version del 7 de diciembre de 2026 se actualizo aplicando OBS/GPTQ, una tecnica de cuantizacion consciente de la importancia de los pesos que minimiza la perdida de precision capa a capa. El resultado es un modelo de 8,54 GB con una divergencia KL media de 0,000569 frente al BF16 de referencia, por debajo del umbral de 0,000815 que se fijo el autor. No se documenta ningun proceso de RLHF, DPO ni ajuste por instrucciones: los pesos son los del modelo base.

## Capacidades

- Generacion de texto autoregresiva en el modelo base, sin ajuste por instrucciones (no es un modelo de chat por defecto).
- Razonamiento y conocimiento general propios de Llama 3.1 8B.
- Generacion de codigo y matematicas basicas, limitadas por el tamano del modelo.
- Capacidad multilingue heredada del modelo base (8 idiomas oficiales), aunque la model card no lo detalla.
- Soporte de tool calling y function calling: no disponible de forma nativa en el modelo base sin plantilla de chat; requiere envoltorio externo.
- Uso como base para ajuste fino local en Apple Silicon.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Prototipado local en Mac: ejecutar generacion de texto en un Mac con memoria unificada usando mlx-lm, aprovechando el formato MLX nativo y los 8,54 GB de pesos para iterar rapido sin GPU dedicada.
- Base para ajuste fino (LoRA/QLoRA) en Apple Silicon: partir de una cuantizacion de alta fidelidad y aplicar adaptadores para dominios especializados, con menor degradacion acumulada que partiendo de 4 bits.
- Generacion de texto por lotes en local: procesar documentos largos gracias a la ventana de 128.000 tokens del modelo base, con throughput aceptable en chips M-series de gama alta.
- Evaluacion comparativa de cuantizaciones: usar el CSV de precision incluido para medir el impacto de 4 vs 8 bits en tareas propias antes de decidir el despliegue.
- Investigacion sobre cuantizacion: servir como referencia de esquemas de grupos mixtos con OBS/GPTQ frente a cuantizaciones uniformes.
- Generacion de codigo asistida en entornos sin conexion: al ser un modelo local, permite autocompletado y generacion de fragmentos en maquinas aisladas, aceptando la menor calidad frente a modelos mayores.
- Educacion y experimentacion: entorno reproducible para estudiar el comportamiento de Llama 3.1 8B en hardware de consumo Apple.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad de cuantizacion frente al BF16 del mismo modelo, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit |
|---|---:|---:|
| Tamano | 8,54 GB | 4,64 GB |
| WikiText-2 KL | 0,000610 | 0,037686 |
| WikiText-2 top-1 | 98,19 % | 90,657 % |
| Held-out KL | 0,000529 | 0,025261 |
| Held-out top-1 | 98,39 % | 91,382 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 8,5-9 GB para los pesos en 8 bits mas overhead de contexto; con 128.000 tokens de contexto el consumo de KV cache crece de forma significativa.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) con memoria unificada; se recomienda al menos 16 GB para contextos moderados y 32 GB o mas para contextos largos.
- GPU NVIDIA: el formato MLX no es compatible directamente con CUDA; para A100/H100/RTX seria necesario usar la version GGUF del mismo autor o los pesos originales.
- Cabe en GPU de consumo: si, en Macs con 16 GB o mas de memoria unificada; en NVIDIA consumer solo mediante la variante GGUF.
- Despliegue: mlx-lm 0.32.2 (comando mlx_lm.generate); para otros entornos, usar Xylolabs/Llama-3.1-8B-GGUF con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Formato |
|---|---|---:|---|---:|---|---|
| Xylolabs Llama-3.1-8B-MLX-8bit | 8B | 128k | 8-bit MLX | 8,54 GB | Llama 3.1 | MLX safetensors |
| Xylolabs Llama-3.1-8B-MLX-4bit | 8B | 128k | 4-bit MLX | 4,64 GB | Llama 3.1 | MLX safetensors |
| Xylolabs Llama-3.1-8B-GGUF | 8B | 128k | GGUF (varias) | no disponible | Llama 3.1 | GGUF |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128k | ninguna | ~16 GB | Llama 3.1 | safetensors |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde de forma fiable a instrucciones conversacionales sin plantilla o ajuste adicional.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La cuantizacion introduce una degradacion minima pero medible (KL 0,000610 en WikiText-2); en tareas sensibles a la precision conviene validar frente al BF16.
- La licencia Llama 3.1 Community impone restricciones: uso comercial permitido con condiciones, obligacion de atribucion, politica de uso aceptable y clausula de escala (100 millones de usuarios mensuales) que requiere licencia adicional de Meta.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin conversion.
- El contexto de 128.000 tokens dispara el consumo de memoria por KV cache; en equipos de 16 GB puede ser inviable con contextos muy largos.
- No se documentan sesgos especificos de esta cuantizacion; aplican los del modelo base.
- Repositorio con solo 142 descargas y 0 likes: ecosistema pequeno, menor validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de mlx-lm: https://github.com/ml-explore/mlx-lm
