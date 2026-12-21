# Xylolabs/Nemotron-3-Nano-4B-MLX-8bit

## Resumen

Nemotron-3-Nano-4B-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, publicado por Xylolabs. El modelo original lo desarrolla NVIDIA y emplea la arquitectura `nemotron_h` (tag de arquitectura en Hugging Face), orientada a generacion de texto y uso conversacional. Esta variante ha sido convertida y cuantizada especificamente para ejecutarse con el framework MLX de Apple en hardware Apple Silicon.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 4B de parametros en equipos con memoria unificada de Apple (Mac con chip M-series) con un peso de 4,22 GB, manteniendo una fidelidad muy alta respecto al modelo BF16 de referencia: la divergencia KL media en WikiText-2 es de 0,000684 y la coincidencia top-1 es del 98,51 %. Frente a las variantes de 4 y 6 bits del mismo autor, la version de 8 bits ofrece el mejor equilibrio de calidad, a costa de un mayor tamano en disco.

El modelo esta pensado para desarrolladores que quieren inferencia local en macOS sin depender de GPUs NVIDIA, con una licencia NVIDIA Nemotron Open Model License que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer, segun el tag de arquitectura de Hugging Face) |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (pesos); codigo `configuration_nemotron_h.py` y `modeling_nemotron_h.py` bajo Apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantizacion OBS/GPTQ |
| Tamano del repositorio | 4,2 GB (peso cuantizado: 4,22 GB) |
| Libreria | mlx (mlx-lm) |
| Pipeline | text-generation |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (revision `dfaf35de`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `nemotron_h`, segun el tag de arquitectura declarado en el repositorio. No se dispone de informacion detallada en la model card sobre el tipo exacto de transformer, el numero de capas, la dimension de atencion ni si incorpora mecanismos híbridos (SSM, atencion lineal o decodificacion especulativa). Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion: Xylolabs ha convertido los pesos BF16 del modelo base a MLX y los ha cuantizado a 8 bits mediante OBS/GPTQ. La model card reporta metricas de fidelidad frente a la referencia BF16: divergencia KL de 0,000684 en WikiText-2, 0,000598 en el conjunto de chat y 0,000621 en held-out, con coincidencia top-1 del 98,51 %, 99,02 % y 98,77 % respectivamente, y una verificacion de respuestas de 7/7. Estos datos indican una degradacion minima respecto al modelo original, muy inferior a la de las variantes de 4 bits (KL 0,019778) y 6 bits (KL 0,001836).

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de la familia Nemotron, aunque no se detallan en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se ejecuta con `mlx_lm.generate --model Xylolabs/Nemotron-3-Nano-4B-MLX-8bit --prompt "Hello"`, lo que permite generar texto en equipos macOS sin GPU NVIDIA, con un peso de 4,22 GB que cabe en la memoria unificada de un Mac de gama media.
- Asistentes conversacionales en escritorio: el pipeline `text-generation` y el tag `conversational` lo hacen adecuado para integrar un chatbot local en aplicaciones de escritorio que no pueden enviar datos a la nube.
- Prototipado rapido de aplicaciones de IA generativa: gracias a la integracion con `mlx-lm`, un desarrollador puede cargar el modelo en un script de Python en pocas lineas y validar prompts, plantillas de chat y flujos de generacion antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: el autor publica las variantes de 4, 6 y 8 bits con metricas KL y top-1 frente a BF16, lo que permite elegir el nivel de cuantizacion segun el presupuesto de memoria y la tolerancia a perdida de calidad en tareas de generacion.
- Generacion de texto en entornos con restricciones de conectividad: al ser un modelo local de 4B, puede desplegarse en portatiles Apple para tareas de redaccion, resumen o respuesta a preguntas sin conexion a internet.
- Base para fine-tuning o adaptacion posterior: al estar disponible el modelo base BF16 y las herramientas de conversion MLX, un equipo puede partir de esta version cuantizada para experimentar con LoRA o adaptadores en hardware Apple.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Publica metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % | 7/7 |
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % | 7/7 |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el peso cuantizado ocupa 4,22 GB; con overhead de ejecucion de MLX se recomienda al menos 6-8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (chips M-series con memoria unificada); no se mencionan GPUs NVIDIA para esta variante MLX.
- Compatibilidad con GPU de consumo: si, en Mac con chip M1/M2/M3/M4 con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), segun la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nemotron-3-Nano-4B-MLX-8bit | 4B (no verificado) | no disponible | MLX 8-bit (4,22 GB) | NVIDIA Nemotron Open Model License | Hugging Face (151 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | BF16 | NVIDIA Nemotron Open Model License | Hugging Face (modelo base) |
| Xylolabs/Nemotron-3-Nano-4B-MLX-6bit | 4B | no disponible | MLX 6-bit (3,23 GB) | NVIDIA Nemotron Open Model License | Hugging Face |
| Xylolabs/Nemotron-3-Nano-4B-MLX-4bit | 4B | no disponible | MLX 4-bit (2,24 GB) | NVIDIA Nemotron Open Model License | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una degradacion minima pero no nula respecto al BF16: KL de 0,000684 en WikiText-2 y top-1 del 98,51 %.
- El modelo esta empaquetado exclusivamente para MLX, por lo que no es directamente ejecutable en GPUs NVIDIA ni en entornos Linux con CUDA sin una conversion adicional.
- La licencia NVIDIA Nemotron Open Model License es una licencia "other" con condiciones especificas; es necesario revisar el texto completo antes de usar el modelo en productos comerciales.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, longitud de contexto efectiva ni comportamiento en tareas de razonamiento o codigo.
- El recuento de parametros de 4B proviene del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM necesaria a partir de el.
- El repositorio tiene 151 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
