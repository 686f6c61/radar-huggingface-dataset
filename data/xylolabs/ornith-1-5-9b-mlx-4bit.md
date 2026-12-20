# Xylolabs/Ornith-1.5-9B-MLX-4bit

## Resumen

Ornith-1.5-9B-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. El modelo original es un transformer de aproximadamente 9.000 millones de parametros (segun el nombre del checkpoint base), orientado a generacion de texto y conversacion, y esta disponible bajo licencia MIT.

Esta version cuantizada reduce el peso del repositorio a 5,2 GB, lo que permite ejecutar el modelo en equipos Apple Silicon con 16 GB de memoria unificada y una ventana de contexto de 32K tokens, segun la propia model card. La cuantizacion se ha realizado con calibracion Hessian OBS a 4 bits (por debajo de 4,5 bits por peso) y se evalua frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 en WikiText-2, chat y prosa reservada.

Su relevancia practica radica en que ofrece una alternativa de despliegue local en macOS con requisitos de memoria reducidos, manteniendo un 90,18 % de acuerdo top-1 con la referencia BF16 en WikiText-2, a costa de una divergencia KL moderada (0,046265).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun tags del repositorio) |
| Parametros totales | ~9.000 millones (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX, calibracion Hessian OBS, por debajo de 4,5 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura del modelo base mas alla de los tags del repositorio, que apuntan a la familia `qwen3_5`. Se trata, por tanto, de un transformer de aproximadamente 9B de parametros, aunque no se aportan detalles sobre numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora tecnicas como atencion lineal o decodificacion especulativa.

Tampoco se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se detalla es el proceso de cuantizacion: se ha aplicado una cuantizacion MLX a 4 bits con calibracion Hessian OBS, y se ha evaluado la fidelidad frente a la referencia BF16 en tres conjuntos (WikiText-2, chat y prosa reservada) mediante divergencia KL y acuerdo top-1. El autor publica ademas variantes de 3, 6 y 8 bits para comparar el compromiso entre tamano y precision.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la model card; no disponible.
- Matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ventana de contexto de 32K tokens, segun la tabla de hardware de la model card.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo puede ejecutarse con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB de memoria unificada con contexto de 32K, lo que permite mantener conversaciones largas sin salir del equipo.
- Prototipado rapido de aplicaciones de texto en Apple Silicon: al ocupar 5,2 GB en disco y caber en 16 GB de RAM, es adecuado para desarrolladores que quieran iterar sobre prompts y flujos conversacionales en local sin GPU dedicada.
- Procesamiento de documentos largos en local: la ventana de 32K tokens permite resumir o extraer informacion de articulos, informes o contratos de varias decenas de paginas en un portatil Apple.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y acuerdo top-1 frente a BF16, lo que lo convierte en un caso de uso para estudiar el impacto de la cuantizacion 4-bit en tareas de generacion.
- Generacion de texto en entornos con restricciones de memoria: la variante de 4 bits esta pensada explicitamente para configuraciones con poca memoria, segun la propia model card.
- Integracion en pipelines de generacion de texto con MLX-LM: la libreria `mlx-lm` permite invocar el modelo desde linea de comandos o desde Python, lo que facilita su inclusion en scripts de generacion por lotes.
- Base para fine-tuning o destilacion ligera en local: al estar bajo licencia MIT y en formato safetensors compatible con MLX, puede servir como punto de partida para ajustes en Apple Silicon (no documentado por el autor).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,141 | 0,046265 | 90,18 % | 0,032751 | 92,47 % | 0,046145 | 90,61 % | 6/7 |
| Xylolabs MLX 8-bit | 9,515 | 0,002737 | 97,41 % | 0,001107 | 98,42 % | 0,001484 | 98,12 % | no disponible |
| Xylolabs MLX 6-bit | 7,276 | 0,005471 | 96,83 % | 0,003193 | 97,86 % | 0,004809 | 97,25 % | 6/7 |
| Xylolabs MLX 3-bit | 3,836 | 0,171576 | 81,87 % | 0,137884 | 85,07 % | 0,176864 | 82,12 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 5,2 GB; la model card indica que la variante 4-bit cabe en equipos Apple Silicon con 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio, Mac Studio Ultra) con memoria unificada de 16 GB o superior.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 16 GB o mas; no se documenta soporte para GPU NVIDIA en esta cuantizacion concreta (formato MLX).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Ornith-1.5-9B-MLX-4bit --prompt "Hello"`), segun la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponible.
- Contexto maximo en la tabla de hardware: 32K tokens en todos los equipos listados (16 GB a 256 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-MLX-4bit | ~9B | 32K | MLX 4-bit | MIT | Top-1 90,18 % en WikiText-2 frente a BF16 |
| Xylolabs/Ornith-1.5-9B-MLX-8bit | ~9B | no disponible | MLX 8-bit | MIT | Top-1 97,41 % en WikiText-2 frente a BF16 |
| Xylolabs/Ornith-1.5-9B-MLX-6bit | ~9B | no disponible | MLX 6-bit | MIT | Top-1 96,83 % en WikiText-2 frente a BF16 |
| Xylolabs/Ornith-1.5-9B-MLX-3bit | ~9B | no disponible | MLX 3-bit | MIT | Top-1 81,87 % en WikiText-2 frente a BF16 |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una divergencia KL de 0,046265 en WikiText-2 y un acuerdo top-1 del 90,18 % frente a BF16; no es equivalente al modelo original en precision completa.
- El "answer check" de la variante 4-bit es 6/7, es decir, no supera todas las comprobaciones de respuesta de la evaluacion del autor.
- La cuantizacion 3-bit empeora notablemente (top-1 81,87 %), por lo que no se recomienda para tareas sensibles a la precision.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos en la informacion disponible.
- No se listan idiomas soportados; se desconoce el rendimiento en castellano u otros idiomas.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base ornith-ai/Ornith-1.5-9B.
- El recuento de parametros no esta verificado y el tamano de 9B se infiere del nombre del modelo; no se debe usar para estimar VRAM directamente.
- Esta cuantizacion esta orientada a Apple Silicon (MLX); no se documenta su uso en GPU NVIDIA ni en otros runtimes.
- La model card no detalla arquitectura interna, datos de entrenamiento ni capacidades de tool calling, agentes o vision; deben verificarse antes de usarla en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
