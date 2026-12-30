# Xylolabs/Qwen3.5-0.8B-MLX-4bit

## Resumen
Xylolabs/Qwen3.5-0.8B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs. El modelo resultante pesa aproximadamente 0,65 GB y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria mlx-lm y el servidor oMLX. Mantiene la torre de vision en BF16 sin cuantizar, de modo que conserva la capacidad image-text-to-text del modelo original, aunque el problema tecnico que resuelve esta variante es concretamente la reduccion de memoria y tiempo de carga en equipos con memoria unificada.

El modelo base es un Qwen3.5 de 0,8 B de parametros orientado a conversacion y entrada de imagen y texto. La cuantizacion aplicada es OBS/GPTQ a 4 bits, con mediciones de fidelidad frente a la referencia BF16 (KL de 0,063234 en WikiText-2 y top-1 de 86,74 % en convenciones propias del autor... el dato exacto es 84,86 %). Es relevante hoy porque permite ejecutar un modelo multimodal conversacional pequeno de forma local en Macs con 8 GB de memoria unificada, sin depender de APIs externas.

Con 344 descargas y 0 likes, la ficha aun no tiene adopcion significativa, lo que conviene tener en cuenta a la hora de evaluar su mantenimiento y soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen/Qwen3.5-0.8B; torre de vision conservada en BF16 |
| Parametros totales | 0,8 B (nombre del modelo base); el recuento de parametros no esta verificado segun el aviso de Hugging Face |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit OBS/GPTQ en formato MLX; torre de vision en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); repo de 0,7 GB; incluye drafter MTP de 8 bits (model-mtp.safetensors, 24 MB) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion, no un entrenamiento nuevo. El autor ha tomado los pesos de Qwen/Qwen3.5-0.8B (revision 2fc06364) y los ha cuantizado a 4 bits mediante el metodo OBS/GPTQ en el formato nativo de MLX, preservando la torre de vision en BF16. El pipeline declarado es image-text-to-text y el modelo es de tipo conversacional, por lo que la arquitectura del modelo base incluye componentes de lenguaje y vision, aunque la model card no detalla la arquitectura interna (atencion, hiperparametros ni cabezas de vision).

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base utilizo RLHF o DPO. La unica innovacion tecnica documentada es la cuantizacion OBS/GPTQ con torre de vision en BF16 y el soporte de decodificacion especulativa MTP (multi-token prediction) mediante un drafter de 8 bits disponible en oMLX 0.8.6rc1 o superior, activable con mtp_enabled = true.

## Capacidades
- Generacion de texto y conversacion multi-turno heredada del modelo base Qwen3.5-0.8B.
- Entrada multimodal image-text-to-text: acepta imagenes junto a texto, con torre de vision en BF16.
- Capacidad de razonamiento y matematicas del modelo base: no documentada en la model card; probable pero sin especificar.
- Generacion de codigo: no documentada en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y multi-step reasoning: no documentado.
- Capacidades multilingues: no disponibles (idiomas no publicados).
- Decodificacion especulativa MTP en oMLX (>= 0.8.6rc1) para acelerar la generacion.
- Formato nativo MLX, lo que permite ejecucion en Apple Silicon via mlx-lm y oMLX.

## Casos de uso
- Ejecucion local multimodal en Mac: el modelo pesa 0,65 GB y corre en mlx-lm, por lo que se usa para consultas sobre imagenes directamente en un portatil Apple Silicon sin conexion a la nube, manteniendo la privacidad de los datos.
- Asistencia a desarrolladores con oMLX y agentes: la model card incluye un prompt de arranque para agentes de codigo, de modo que se puede integrar como servidor local (omlx serve --model-dir) al que los agentes consultan.
- Prototipado rapido de pipelines image-text-to-text: por su coste reducido de memoria, permite iterar sobre prompts y formatos de entrada multimodal antes de pasar a un modelo mayor.
- Clasificacion o resumen de imagenes en batch: con 0,8 B de parametros y 0,7 GB en disco, puede procesar conjuntos pequenos de texto e imagenes en un portatil sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el autor publica KL y top-1 frente a BF16 para 4, 6 y 8 bits, lo que permite elegir la variante adecuada a cada memoria disponible (por ejemplo 6-bit de 0,84 GB o 8-bit de 1,02 GB).
- Generacion asistida con decodificacion especulativa: en oMLX con MTP activado se usa como caso base para medir mejoras de throughput por token en Mac.
- Aplicaciones conversacionales embebidas: chats de bajo consumo con soporte de imagen para asistentes personales, aunque con las limitaciones de un modelo de 0,8 B.

## Benchmarks y rendimiento
El autor publica mediciones de fidelidad de la cuantizacion frente a la referencia BF16 en WikiText-2, Chat y un conjunto held-out. No se publican resultados estandar tipo MMLU, HumanEval o GSM8K.

| Version | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta version) | 0,65 GB | 0,063234 | 84,86 % | 0,082466 | 84,34 % | 0,076741 | 84,17 % |
| MLX 6-bit | 0,84 GB | 0,004391 | 96,00 % | 0,005776 | 95,62 % | 0,005256 | 95,62 % |
| MLX 8-bit | 1,02 GB | 0,001132 | 97,99 % | 0,001239 | 98,09 % | 0,001217 | 97,89 % |

## Requisitos de hardware
- VRAM equivalente: aproximadamente 0,65 GB de pesos en 4 bits; con la torre de vision en BF16 y el estado de KV, el pico de memoria dependera del contexto, no disponible en la documentacion.
- Cabe en GPU consumer Apple Silicon: Macs con memoria unificada de 8 GB en adelante, al ser el entorno nativo de MLX.
- GPU NVIDIA/AMD: no es el objetivo de este formato; para CUDA habria que usar variantes GGUF o safetensors no-MLX del modelo base.
- Opciones de despliegue: mlx-lm (mlx_lm.generate) y oMLX (omlx serve, >= 0.8.6rc1 para MTP). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles; el unico dato de aceleracion es la decodificacion especulativa MTP que puede activarse en oMLX, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (esta ficha) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 0,8 B, cuant. 4-bit (0,65 GB) | No disponible | Besto KL WikiText-2 0,063234; top-1 84,86 % | apache-2.0 | MLX / Apple Silicon |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | 0,8 B, cuant. 6-bit (0,84 GB) | No disponible | Besto KL 0,004391; top-1 96,00 % | apache-2.0 | MLX / Apple Silicon |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 0,8 B, cuant. 8-bit (1,02 GB) | No disponible | Besto KL 0,001132; top-1 97,99 % | apache-2.0 | MLX / Apple Silicon |
| Qwen/Qwen3.5-0.8B (BF16) | 0,8 B | No disponible | No disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- La cuantizacion a 4 bits degrada de forma notable la fidelidad: el top-1 frente a BF16 cae a 84,86 % (WikiText-2), al 84,34 % (Chat) y al 84,17 % (held-out), frente a 96-98 % en 6 y 8 bits. Para tareas sensibles a errores conviene usar 6 u 8 bits.
- Sesgos conocidos: no documentados en la model card; al ser una cuantizacion del modelo base, hereda los sesgos del original, no analizados por el autor.
- Riesgo de alucinacion: no evaluado en la documentacion; en un modelo de 0,8 B es previsible, aunque no hay cifras publicadas.
- Idiomas y contexto: no disponibles, lo que impide confirmar cobertura multilingue o ventana larga.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo base Qwen/Qwen3.5-0.8B por si anade terminos adicionales.
- Advertencia de Hugging Face: el recuento de parametros no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir de el.
- El modelo solo es directamente ejecutable en entornos MLX (Apple Silicon); no se documentan exportaciones a otros runtimes.
- Adopcion baja (344 descargas, 0 likes, creado en diciembre de 2026): soporte yActualizacion limitados.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/main
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit/blob/main/LICENSE
