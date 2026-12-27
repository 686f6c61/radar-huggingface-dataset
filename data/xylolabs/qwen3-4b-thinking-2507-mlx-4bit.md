# Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen3-4B-Thinking-2507 de Qwen, empaquetada en formato MLX para ejecutarse en Apple Silicon mediante mlx-lm. La publica Xylolabs como artefacto derivado («quantized» respecto al modelo base) y su proposito es ofrecer una version reducida de pesos (2.318 GB) que conserve la fidelidad numerica respecto a BF16 con la menor perdida posible en memoria unificada.

El modelo hereda el modo de razonamiento de la familia Qwen3-Thinking, pensado para tareas que requieren cadenas de pensamiento largas, como matematicas, codigo y problemas multi-paso. La relevancia de esta ficha es practica: permite ejecutar un modelo de razonamiento de 4B en portatiles y equipos con Apple Silicon y 16 GB de memoria unificada, con 32K de contexto, sin depender de GPU dedicadas.

Segun la model card, las pesas 4-bit de Xylolabs presentan una divergencia KL media de 0.0612 y una coincidencia Top-1 del 88.6% frente a BF16, frente a las 2.263 GB de otro publicador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modo de razonamiento (Qwen3-Thinking), segun el modelo base |
| Parametros totales | 4B (modelo base Qwen/Qwen3-4B-Thinking-2507) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32K (segun la model card, cabe con 32K en 16 GB de memoria unificada) |
| Tipos de cuantizacion | MLX 4-bit (fichero de 2.318 GB, menos de 4.5 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 2.3 GB, libreria mlx) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3-4B-Thinking-2507, de 4.000 millones de parametros, orientado a razonamiento con etiquetas think. Xylolabs publica peso cuantizado a 4 bits en formato MLX, con los tensores en safetensors y libreria mlx, para ejecucion en Apple Silicon con mlx-lm. No se dispone de detalles del algoritmo de cuantizacion (referencias a tensix-bfp-gptq aparecen en los assets del repositorio, pero la model card no documenta el metodo).

La model card documenta la evaluacion de fidelidad frente a BF16 sobre WikiText-2, chat y prosa reservada: divergencia KL media de 0.0612 y coincidencia Top-1 del 88.6%. Para comparar, sus variantes 3-bit, 6-bit y 8-bit alcanzan respectivamente 0.0979/87.1%, 0.0041/96.9% y 0.0020/98.3%. No se detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF, DPO u otras fases.

## Capacidades

- Generacion de texto y conversacion multi-turno con el formato de chat de Qwen3.
- Razonamiento en modo thinking: el modelo emite etiquetas think y resuelve problemas multi-paso antes de responder.
- Resolucion de problemas matematicos y de codigo, heredados de Qwen3-4B-Thinking-2507.
- Razonamiento de tipo agente y multi-step (capacidad del modelo base; no documentada especificamente en la ficha).
- Tool calling / function calling: no documentado en esta ficha.
- Capacidades multilingues: no detalladas; la model card no lista idiomas.
- Ejecucion nativa en macOS con Apple Silicon mediante mlx-lm (`mlx_lm.generate`).
- Cuantizacion a 4 bits compatible con 16 GB de memoria unificada con 32K de contexto.

## Casos de uso

- Prototipado local en portatiles Mac: ejecutar un modelo de razonamiento de 4B en un MacBook con 16 GB de memoria unificada sin GPU dedicada, usando `mlx_lm.generate` con cuantizacion 4-bit.
- Asistente de codigo en el portatil del desarrollador: resolver dudas y generar fragmentos de codigo con razonamiento previo, gracias al modo thinking del modelo base.
- Tutoria y resolucion de problemas matematicos: el modelo puede mostrar cadenas de razonamiento intermedias para explicar el paso a paso, util en herramientas educativas offline.
- Agentes de automatizacion local: integrar como componente de un agente en macOS para tareas de clasificacion y planificacion con contexto de 32K, reduciendo el envio de datos a la nube.
- Pruebas de evaluacion comparativa de cuantizacion: usar la ficha como referencia para medir la perdida de fidelidad (KL media 0.0612, Top-1 88.6%) frente a BF16 en tareas propias.
- Desarrollo de aplicaciones embebidas para Apple Silicon: empaquetar el modelo en una app de escritorio con el runtime mlx, sin cuotas de VRAM ni servidores GPU.
- Chat conversacional en un solo equipo para uso personal: como asistente de escritura y resumen offline con ventana de 32.000 tokens.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks tipo MMLU, HumanEval o GSM8K. Si publica metricas de fidelidad de cuantizacion frente a BF16 sobre WikiText-2, chat y prosa reservada:

| Fichero | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs 3-bit | 2.061 | 0.0979 | 87.1% |
| Xylolabs 4-bit | 2.318 | 0.0612 | 88.6% |
| Xylolabs 6-bit | 3.269 | 0.0041 | 96.9% |
| Xylolabs 8-bit | 4.274 | 0.0020 | 98.3% |

Ademas, afirma que las pesas 4-bit tienen aproximadamente un 51% menos de KL media que el fichero de 2.263 GB de otro publicador. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: las pesas de 2.318 GB caben con 32K de contexto en 16 GB de memoria unificada (segun la model card).
- Plataforma: Apple Silicon con mlx-lm; el formato MLX no esta pensado para CUDA ni para llama.cpp.
- GPU recomendadas: no disponibles; el modelo apunta a equipos Mac con memoria unificada (M1/M2/M3/M4 y variantes Pro/Max, segun la capacidad de memoria indicada).
- Caben en GPU de consumo? El fichero original (no MLX) podria convertirse a otro formato y caber en GPUs con 8 GB o mas, pero no es el proposito de esta ficha y no se documenta.
- Opciones de despliegue: mlx-lm (aplicacion `mlx_lm.generate`); vLLM, llama.cpp, Ollama y TGI no son compatibles directamente con el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad frente a BF16 | Licencia | Formato / ejecucion |
|---|---|---|---|---|---|
| Xylolabs 4-bit (esta ficha) | 4B | 32K | KL media 0.0612; Top-1 88.6% | Apache 2.0 | MLX safetensors, Apple Silicon |
| Xylolabs 3-bit | 4B | 32K (no verificado) | KL media 0.0979; Top-1 87.1% | Apache 2.0 | MLX safetensors |
| Xylolabs 6-bit | 4B | no disponible | KL media 0.0041; Top-1 96.9% | Apache 2.0 | MLX safetensors |
| Xylolabs 8-bit | 4B | no disponible | KL media 0.0020; Top-1 98.3% | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | no disponible en la informacion | Referencia BF16 | Apache 2.0 | Safetensors original |

La model card menciona un fichero 4-bit de 2.263 GB de otro publicador con mayor KL media (aproximadamente 51% más), pero no identifica al publicador ni da sus cifras concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: al ser una cuantizacion 4-bit, hay perdida de fidelidad frente a BF16 (KL media 0.0612, Top-1 88.6%), lo que puede aumentar errores en tareas sensibles a probabilidades exactas; en razonamiento largo (thinking) esto puede propagarse.
- Limitaciones de contexto o idioma: el contexto documentado es de 32K; los idiomas soportados no estan disponibles en la ficha.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con las obligaciones de atribucion de la licencia.
- Portabilidad: el formato MLX solo funciona en Apple Silicon; no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI sin reconversion.
- Advertencia sobre parametros: el recuento de 4B procede del modelo base declarado, pero el recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de VRAM a partir de el.
- El fichero de pesos (2.318 GB) supera al de un publicador alternativo (2.263 GB), aunque con menor KL media; el compromiso tamano/fidelidad es explicito y depende del caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-4bit/
- Repositorio de assets y benchmarks del autor: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
- mlx-lm: https://github.com/ml-explore/mlx-lm
