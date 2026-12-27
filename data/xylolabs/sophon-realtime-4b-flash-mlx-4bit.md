# Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo adventists-ai/Sophon-Realtime-4B-Flash, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El trabajo de Xylolabs es de cuantizacion (base_model_relation: quantized), no de entrenamiento del modelo original.

El paquete pesa 2,3 GB en el repositorio y emplea una cuantizacion mixta "OBS" de 4, 6 y 8 bits con escalas y sesgos en BF16 y grupo afin g=64. Segun la model card, con esa mezcla se obtiene una divergencia KL media de 0,0503 y un 88,89 % de coincidencia top-1 frente a la referencia BF16 en WikiText-2, lo que permite ejecutar un modelo de 4B en Mac con 16 GB de memoria unificada y ventana de contexto de 32K.

Su relevancia es practica: ofrece una ruta concreta de despliegue local en portatiles y mini-PC de Apple para un modelo conversacional de la familia Qwen3, manteniendo un equilibrio razonable entre tamano en disco (2,32 GB) y fidelidad frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3 segun los tags del repo; detalles de capas no disponibles) |
| Parametros totales | 4B segun la denominacion del modelo; recuento exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K |
| Tipos de cuantizacion | 4-bit MLX con mezcla 4/6/8 bits affine, group size 64, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 2,3 GB |

## Arquitectura y entrenamiento

Se trata de una cuantizacion amable para Apple Silicon, generada con la libreria MLX de Apple a partir de adventists-ai/Sophon-Realtime-4B-Flash (revision 052cb793) y pensada para ejecutarse con mlx-lm. La model card no detalla la arquitectura interna del modelo original ni los datos de entrenamiento (tokens, composicion del dataset, si hubo RLHF o DPO), por lo que esa informacion no esta disponible.

La innovacion tecnica destacable es el esquema de cuantizacion de Xylolabs: en lugar de usar 4 bits uniformes en todas las capas, aplica una asignacion mixta (4, 6 y 8 bits) optimizada con un metodo que la card denomina OBS, manteniendo normas, escalas y sesgos en BF16. El repo incluye una variante de 8 bits con 4,27 GB y una tabla de fidelidad comparativa (KL media y coincidencia top-1) frente a la referencia BF16, que sirve para evaluar el compromiso entre tamano y precision.

## Capacidades

- Generacion de texto conversacional en formato chat, segun el tag conversational.
- Generacion de codigo y razonamiento de proposito general, heredados del modelo base Qwen3.
- Ventana de contexto de 32K tokens, adecuada para conversaciones largas y documentos medianos.
- Ejecucion local en Apple Silicon sin conexion a la nube.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion.
- Capacidades de agentes o multi-step reasoning: no detalladas en la card.
- Soporte multilingue: no disponible (no se enumeran idiomas).

## Casos de uso

- Asistente conversacional local en macOS: se ejecuta directamente con mlx-lm (`mlx_lm.generate`) o desde la aplicacion integrada, manteniendo 32K de contexto para dialogos largos sin salir del portatil.
- Desarrollo y prototipado de prompts en portatil: permite iterar sobre prompts y evaluar respuestas sin coste de API y sin conexion.
- Procesado de documentos personales o confidenciales: al correr en local en Mac, los datos no salen del dispositivo, lo que encaja en entornos con requisitos de privacidad.
- Generacion de codigo asistida en entornos pequenos: con 2,32 GB de disco y 16 GB de memoria unificada, es viable como autocompletado o chat de codigo en un MacBook Air o Mac mini.
- Chatbot en aplicaciones de escritorio o herramientas CLI empaquetadas con mlx-lm, aprovechando la licencia Apache 2.0 para redistribucion.
- Comparacion de fidelidad de cuantizaciones: la tabla de KL y top-1 del repo permite usar la variante de 4 bits como referencia para estudiar el impacto de cuantizar modelos de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS (4/6/8 bits mixto, affine g=64, BF16) | 2,32 GB | 0,050297 | 88,89 % | 0,055977 | 89,49 % |
| MLX 8-bit | 4,27 GB | 0,001425 | 97,81 % | 0,001437 | 98,25 % |

La variante de 4 bits introduce una divergencia KL aproximadamente 35 veces mayor que la de 8 bits, con una perdida de unos 9 puntos porcentuales de coincidencia top-1.

## Requisitos de hardware

- VRAM equivalente: unos 2,3 GB de pesos, mas los buffers de inferencia y la cache KV para 32K de contexto; la card indica que cabe en Mac con 16 GB de memoria unificada.
- Equipos sugeridos: MacBook Air / Mac mini con 16 GB, MacBook Pro / Mac mini con 24, 36, 48 y 64 GB, Mac Studio con 64, 128 y 256 GB.
- GPU NVIDIA/AMD: no disponible; esta cuantizacion es especifica de MLX y no de llama.cpp o vLLM.
- Opciones de despliegue: mlx-lm (libreria principal), y la ruta descrita en el Model Zoo de Xylolabs; no hay pesos GGUF para Ollama en este repo (existe una variante 8-bit de Xylolabs).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / peso | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit | 4B (nominal) | 32K | MLX, 2,32 GB | apache-2.0 | KL 0,0503 / top-1 88,89 % en WikiText-2 |
| Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit | 4B (nominal) | 32K | MLX, 4,27 GB | apache-2.0 | KL 0,00143 / top-1 97,81 % en WikiText-2 |
| adventists-ai/Sophon-Realtime-4B-Flash | 4B (nominal) | 32K | BF16 (no disponible en detalle) | no disponible | Modelo base de referencia |
| Alternativas de 4B en GGUF / Ollama | no disponible | no disponible | no disponible | no disponible | No hay comparativa en la informacion |

## Limitaciones y advertencias

- La cuantizacion de 4 bits reduce la fidelidad: 88,89 % de top-1 frente a BF16 en WikiText-2, con una perdida notable en tareas sensibles a precision (matematicas, codigo, razonamiento largo).
- No se han publicado benchmarks de capacidades (MMLU, HumanEval, GSM8K), por lo que no hay evidencia publica de su rendimiento en tareas reales.
- La model card no detalla sesgos, composicion de datos de entrenamiento ni riesgos de alucinacion del modelo base; debe asumirse el riesgo tipico de un modelo de 4B.
- No se enumeran idiomas soportados; es probable que el rendimiento fuera del ingles o castellano sea inferior.
- Restricciones de licencia: Apache 2.0 en el repo de Xylolabs, pero la licencia del modelo base adventists-ai/Sophon-Realtime-4B-Flash no aparece en la informacion disponible; conviene verificarla antes de uso comercial.
- Ejecucion exclusivamente en Apple Silicon (MLX); no es portable a NVIDIA/AMD sin un proceso de conversion distinto.
- Requiere 32K de contexto con 16 GB de memoria unificada como minimo practico; por debajo de 16 GB no esta soportado segun la tabla de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Model Zoo (guia de ejecucion): https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repo: no disponible como enlace directo (referenciado en la model card)
