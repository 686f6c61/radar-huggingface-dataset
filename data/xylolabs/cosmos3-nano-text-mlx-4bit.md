# Xylolabs/Cosmos3-Nano-Text-MLX-4bit

## Resumen

Cosmos3-Nano-Text-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo nvidia/Cosmos3-Nano, realizada por Xylolabs para su ejecucion en Apple Silicon (Mac con chips M1/M2/M3/M4 y superiores). El modelo base pertenece a la familia Qwen3 segun las etiquetas del repositorio, y el resultado es un checkpoint de generacion de texto conversacional empaquetado en safetensors y consumible con la libreria mlx-lm.

El modelo resuelve un problema muy concreto: ejecutar un modelo de la categoria "Nano" de Cosmos3 en Macs con memoria unificada de 16 GB o mas, donde el checkpoint original en BF16 no cabe comodamente. La cuantizacion mezcla precisiones (4/6/8 bits con escala afin g=64 y normas/escalas/binarios en BF16) y reduce el peso del repositorio a 4,72 GB, manteniendo una ventana de contexto de 32K en todas las configuraciones de hardware listadas por el autor.

Es relevante ahora porque Xylolabs publica tanto esta version de 4 bits como una de 8 bits (8,7 GB) para el mismo modelo, facilitando la eleccion segun el presupuesto de memoria, y porque el ecosistema MLX permite inferencia local en Mac sin GPU dedicada. El recuento total de parametros no esta verificado por el repositorio; el tamano de parametros activos y la arquitectura interna no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3 (segun etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | No disponible (recuento sin verificar en el repositorio) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits, mezcla 4-bit/6-bit/8-bit con cuantizacion afina y grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (formato MLX), libreria mlx-lm |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion directa del modelo base nvidia/Cosmos3-Nano, identificado en las etiquetas como variante de la familia Qwen3. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO del modelo original, ya que la model card del repositorio solo documenta la cuantizacion.

La innovacion tecnica del checkpoint es el metodo de cuantizacion aplicado por Xylolabs: una cuantizacion mixta (4, 6 y 8 bits) con cuantizacion afina, grupos de tamano 64 y parametros de normalizacion y escala en BF16. El autor reporta la calidad de la cuantizacion frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 en WikiText-2 y prosa retenida, lo que permite medir objetivamente la perdida introducida por la cuantizacion.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat compatible con Qwen3.
- Razonamiento y generacion de codigo: al derivar de Qwen3, se espera soporte para tareas de instruccion, aunque no se documenta explicitamente en la informacion disponible.
- Ventana de contexto de 32K tokens adecuada para conversaciones largas y documentos extensos.
- Inferencia optimizada para Apple Silicon mediante MLX (matrix framework de Apple).
- Compatible con el flujo de `mlx_lm.generate` y `mlx-lm` para uso en linea de comandos o en scripts.
- Soporte de tool calling, modo think y capacidades multimodales: no disponibles en la informacion proporcionada para esta version Text.

## Casos de uso

- Asistente conversacional local en MacBook Air con 16 GB de memoria unificada: el modelo ocupa 4,72 GB y soporta 32K de contexto, lo que permite mantener historiales extensos sin conexion a la nube.
- Prototipado de aplicaciones de IA en macOS: desarrolladores que trabajan en portatiles Apple pueden usar mlx-lm para iterar sobre prompts y agentes sin depender de GPUs dedicadas.
- Generacion de texto y redaccion asistida offline: el checkpoint puede generar borradores, resumenes y parafrasis dentro de aplicaciones de escritorio en equipo local.
- Procesamiento de documentos largos en Mac Studio (64-256 GB): la ventana de 32K permite resumir y extraer informacion de contratos, articulos o transcripciones.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16, facilitando experimentos academicos sobre degradacion por cuantizacion en tareas downstream.
- Integracion en pipelines de CI/CD y entornos de desarrollo: la ejecucion via CLI `mlx_lm.generate` permite incorporar el modelo en pruebas automatizadas de generacion de texto en runners macOS.
- Chat sobre apuntes o base de conocimiento personal: la licencia openmdw-1.1 y la ejecucion local facilitan su uso con datos sensibles sin salir del dispositivo.

## Benchmarks y rendimiento

Metricas de cuantizacion reportadas por el autor frente a la referencia BF16 (WikiText-2 y prosa retenida):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 4,72 GB | 0,02328 | 92,75 % | 0,01960 | 93,70 % |
| Xylolabs MLX 8-bit | 8,7 GB | 0,00139 | 98,08 % | 0,00120 | 98,31 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4,7 GB en disco para el checkpoint; segun la tabla del autor, cabe en Macs con 16 GB de memoria unificada y contexto de 32K.
- Hardware recomendado (tabla del autor): MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todas configuraciones con contexto de 32K.
- GPU dedicadas NVIDIA (A100, H100, RTX 4090): el checkpoint es MLX y esta pensado para Apple Silicon, por lo que no aplica directamente a GPUs CUDA.
- Opciones de despliegue: mlx-lm (`pip install -U mlx-lm` y `mlx_lm.generate`), compatible con Apple Silicon; vLLM, llama.cpp, Ollama o TGI no aparecen documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-MLX-4bit | No disponible | 32K | 4,72 GB | openmdw-1.1 | Hugging Face (345 descargas) |
| Xylolabs/Cosmos3-Nano-Text-MLX-8bit | No disponible | No disponible | 8,7 GB | openmdw-1.1 | Hugging Face (version hermana) |
| nvidia/Cosmos3-Nano | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base) |

El modelo base nvidia/Cosmos3-Nano y la version 8 bits del mismo autor son los unicos comparables identificables en la informacion disponible; no se documentan alternativas de terceros.

## Limitaciones y advertencias

- El recuento de parametros del repositorio es "no verificado"; el tamano de pesos y la arquitectura exacta no deben inferirse de ese campo.
- La cuantizacion a 4 bits introduce una degradacion medible: acuerdo top-1 del 92,75 % en WikiText-2 frente a BF16, con divergencia KL de 0,02328; no es equivalente al modelo original en tareas sensibles a precision.
- El checkpoint es especifico para MLX/X Apple Silicon; no es directamente compatible con frameworks CUDA (vLLM, TGI, llama.cpp) sin conversion.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base; se recomienda evaluar antes de uso en produccion.
- La licencia openmdw-1.1 debe revisarse y cumplirse; no se detallan aqui sus restricciones concretas de uso comercial.
- Riesgo de alucinacion: no documentado por el autor; aplica el caveat habitual de los modelos de texto generativo, agravado por la cuantizacion.
- La model card no detalla el metodo de entrenamiento ni los datos del modelo base, por lo que la trazabilidad del entrenamiento es limitada.
- No hay datos de latencia ni throughput publicados por el autor.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Version 8 bits: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-text-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit/blob/main/BENCHMARKS.md
