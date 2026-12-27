# Xylolabs/Spark-X2.6-4B-MLX-4bit

## Resumen

Spark-X2.6-4B-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon MLX del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs. La cuantizacion emplea una mezcla mixta de precisiones (4/6/8 bits con escala afin afin g=64 y normas, escalas y sesgos en BF16), con un peso total de 2,40 GB en disco, lo que permite ejecutar un modelo de 4.000 millones de parametros en equipos Apple con 16 GB de memoria unificada o mas.

El modelo resuelve el problema de desplegar LLM locales conversacionales en hardware de consumo Apple sin renunciar en exceso a la fidelidad respecto a la referencia BF16: segun la model card, mantiene un 84,17 % de acuerdo top-1 en WikiText-2 y un 87,44 % en prosa reservada frente al modelo original. Es relevante ahora porque la cuantizacion ha sido validada el 26 de diciembre de 2026 y se ofrece como alternativa al modelo base para desarrolladores que trabajan en MacBook Air, Mac mini, MacBook Pro o Mac Studio.

La ficha tecnica del modelo base indica un tamano nominal de 4B parametros y una ventana de contexto de 32K segun la tabla de hardware incluida en la model card, aunque no se dispone de informacion detallada sobre arquitectura, datos de entrenamiento ni idiomas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no detallada en la informacion disponible) |
| Parametros totales | 4B (segun la denominacion del modelo base; no verificados) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixto OBS (4/6/8-bit con escala afin g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del modelo base XHToken/Spark-X2.6-4B (commit `3460bfa8`). La cuantizacion se ha realizado mediante un esquema mixto de precision (4, 6 y 8 bits) con agrupaciones de 64 (g=64), escalas y sesgos mantenidos en BF16 para preservar la fidelidad numerica. La model card cita un metodo tipificado como MLX 4-bit OBS, aunque no detalla el algoritmo de optimizacion de pesos empleado.

No se dispone de informacion sobre la arquitectura interna del modelo base (si es transformer de atencion completa, MoE o hibrido), ni sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation` y tag `conversational`).
- Uso integrado con `mlx-lm` para ejecucion local en Apple Silicon.
- Compatible con el flujo slowstart de la model card mediante `mlx_lm.generate`.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio, tool calling ni function calling.
- No se documenta modo thinking ni etiquetas think.
- No se especifican capacidades multilingues mas alla de las no disponibles en la ficha.

## Casos de uso

- Asistente conversacional local en MacBook Air o Mac mini con 16 GB: el modelo cabe en memoria unificada y ofrece una ventana de 32K, adecuado para dialogos de larga duracion sin salir del equipo.
- Prototipado de aplicaciones MLX: al estar empaquetado directamente en safetensors para `mlx-lm`, permite integrar generacion de texto en scripts Python sin infraestructura GPU externa.
- Evaluacion comparativa de tecnicas de cuantizacion: la model card publica metricas KL y top-1 frente a la referencia BF16, lo que lo convierte en una referencia practica para medir perdida de fidelidad de esquemas mixtos 4/6/8 bits.
- Inferencia privada en equipos de desarrollo: al ejecutarse en hardware Apple sin conexion a la nube, es adecuado para procesar texto sensible que no debe salir del dispositivo.
- Generacion de texto en entornos sin GPU NVIDIA: Mac Studio o MacBook Pro con 24-64 GB pueden servir como servidor ligero MLX para aplicaciones internas.
- Benchmarking de precisión mixta: util para investigadores que comparan la variante 4-bit frente a la 8-bit del mismo autor, que publica metricas detalladas de KL media y acuerdo top-1.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 (KL media y acuerdo top-1), no benchmarks estandar tipo MMLU, HumanEval o GSM8K.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 2,40 GB | 0,125648 | 84,17 % | 0,061266 | 87,44 % |
| Xylolabs MLX 8-bit | 4,37 GB | 0,00891898 | 96,30 % | 0,00275385 | 97,61 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,40 GB de pesos en disco; la model card indica compatibilidad desde 16 GB de memoria unificada en MacBook Air o Mac mini.
- GPU recomendadas: hardware Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio). No aplica para GPU NVIDIA porque el formato es MLX.
- Cabe en consumer hardware Apple: si, desde 16 GB en toda la linea MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- Contexto maximo recomendado: 32K segun la tabla de hardware de la model card.
- Opciones de despliegue: `mlx-lm` (libreria oficial MLX para LLM). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX-specific.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Formato | Licencia | Fidelidad respecto a BF16 | Disponibilidad |
|---|---|---:|---:|---|---|---|---|
| Xylolabs/Spark-X2.6-4B-MLX-4bit | 4B (no verificados) | 2,40 GB | 32K | MLX safetensors | Apache 2.0 | 84,17 % top-1 WikiText-2 | Hugging Face (350 descargas) |
| Xylolabs/Spark-X2.6-4B-MLX-8bit | 4B (no verificados) | 4,37 GB | 32K (presumible) | MLX safetensors | Apache 2.0 | 96,30 % top-1 WikiText-2 | Hugging Face |
| XHToken/Spark-X2.6-4B | 4B (no verificados) | no disponible | 32K (presumible) | safetensors | no disponible | referencia BF16 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables dentro de la misma familia o de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de fidelidad: KL media de 0,1256 en WikiText-2 frente a 0,0089 del 8-bit, y acuerdo top-1 del 84,17 % frente al 96,30 % del 8-bit.
- El acuerdo top-1 del 84,17 % implica que aproximadamente 1 de cada 6 tokens generados difiere del modelo BF16 de referencia en WikiText-2, lo que puede degradar tareas sensibles a la exactitud.
- El modelo esta empaquetado exclusivamente para MLX (Apple Silicon); no hay pesos GGUF ni safetensors en formato Hugging Face estandar compatibles con vLLM, llama.cpp u Ollama.
- No se documentan idiomas soportados oficialmente; no hay garantia de calidad multilingue.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- La procedencia de los pesos base (XHToken/Spark-X2.6-4B) no se detalla en la informacion disponible; no se conocen datos de entrenamiento, sesgos ni evaluaciones independientes.
- La licencia es Apache 2.0, por lo que el uso comercial esta permitido siempre que se cumplan las condiciones de atribucion de esa licencia y de la del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del autor: ./BENCHMARKS.md (relativo al repositorio de Hugging Face)
