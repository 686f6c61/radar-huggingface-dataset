# Xylolabs/Phi-4-reasoning-MLX-8bit

## Resumen

Phi-4-reasoning-MLX-8bit es una cuantizacion en 8 bits del modelo de razonamiento Phi-4-reasoning de Microsoft, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX (mlx-lm). El modelo base es un transformer de la familia Phi-3/Phi-4 orientado a tareas de razonamiento complejo, y esta version cuantizada reduce el peso de los parametros a 8 bits con escalas y sesgos en BF16, manteniendo las normas (norms) en BF16 para preservar la precision numerica.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de gran tamano en equipos Apple con memoria unificada de 24 GB en adelante, algo imposible con la version BF16 de referencia. La cuantizacion 8-bit reporta una divergencia KL media de 0,000518 frente al modelo BF16 en WikiText-2 y un 98,29 % de acuerdo top-1, lo que la situa como una alternativa de alta fidelidad para entornos locales de desarrollo e investigacion.

El repositorio ocupa 15,6 GB y se distribuye bajo licencia MIT, lo que facilita su uso tanto en investigacion como en productos comerciales, siempre que se respeten las condiciones de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3/Phi-4, segun tag `phi3`) |
| Parametros totales | No disponible (el autor indica que el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K segun memoria unificada; 8K en configuraciones de 24 GB |
| Tipos de cuantizacion | 8-bit affine con grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX), tamano de repo 15,6 GB |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-reasoning, es un transformer decoder-only de la familia Phi-4 orientado a razonamiento, con un proceso de entrenamiento que combina datos de alta calidad y tecnicas de ajuste fino supervisado y preferencias (los detalles exactos de composicion del dataset y del pipeline de RLHF/DPO no estan disponibles en la informacion proporcionada).

La version publicada por Xylolabs aplica cuantizacion 8-bit affine con tamano de grupo 64 sobre los pesos del transformer, manteniendo las normas, escalas y sesgos en BF16. Esta configuracion busca minimizar la perdida de calidad respecto al modelo BF16 de referencia. Los datos de evaluacion publicados por el autor muestran una divergencia KL media de 0,000518 en WikiText-2 (con 98,29 % de acuerdo top-1) y 0,000409 en prosa reservada (98,58 % top-1), lo que indica una degradacion muy baja frente al modelo original. El autor tambien publica una variante 4-bit (OBS) con 8,57 GB y metricas inferiores (KL 0,0167 en WikiText-2, 93,70 % top-1), lo que permite elegir el compromiso entre tamano y fidelidad.

## Capacidades

- Generacion de texto y razonamiento multi-paso, orientado a problemas complejos de matematicas, logica y ciencias.
- Generacion y analisis de codigo, con soporte para tareas de programacion y depuracion.
- Razonamiento encadenado (chain-of-thought) inherente al modelo base Phi-4-reasoning.
- Soporte de conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Asistente de razonamiento local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro de 24 GB o superior permite disponer de un asistente de razonamiento sin conexion, con hasta 8K de contexto en 24 GB y 32K en 36 GB o mas.
- Generacion y revision de codigo en entornos de desarrollo: integrar el modelo en flujos de trabajo locales para explicar codigo, proponer refactorizaciones o generar pruebas unitarias, aprovechando su capacidad de razonamiento y su ejecucion en Apple Silicon sin depender de la nube.
- Prototipado de agentes de razonamiento: usar el modelo como nucleo de un agente local que descompone tareas en pasos y razona sobre resultados intermedios, con la ventaja de la privacidad de los datos al no salir del equipo.
- Investigacion academica en NLP: servir de referencia cuantizada para experimentos de evaluacion de razonamiento, comparando el comportamiento del modelo 8-bit frente al BF16 con las metricas KL y top-1 publicadas por el autor.
- Educacion y tutoria automatizada: explicar conceptos de matematicas o ciencias paso a paso, aprovechando el modo de razonamiento del modelo base, en entornos con requisitos de privacidad.
- Evaluacion de cuantizaciones: el repositorio incluye un BENCHMARKS.md con comparativas entre la version 8-bit y la 4-bit, util para investigar el impacto de la cuantizacion en modelos de razonamiento.
- Despliegue en estaciones de trabajo Apple: usar el modelo en un Mac Studio con 64-128 GB para tareas de generacion de texto de mayor contexto (32K) en entornos de produccion interna.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia (no se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, BF16 norms/scales/biases) | 15,58 GB | 0,000518 | 98,29 % | 0,000409 | 98,58 % |
| Xylolabs MLX 4-bit (OBS) | 8,57 GB | 0,01670865820737359 | 93,69607843137256 % | 0,009729436298331883 | 95,20588235294117 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,58 GB de pesos en 8-bit; con overhead de contexto y runtime, el autor recomienda 24 GB como minimo para 8K de contexto.
- GPU recomendadas: Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra) con memoria unificada de 24 GB o superior; no esta pensado para GPUs NVIDIA/AMD, ya que usa el backend MLX.
- Cabe en consumer GPU: si, en equipos Apple con 24 GB o mas de memoria unificada (MacBook Pro/Mac mini de 24 GB, 36 GB, 48 GB, 64 GB, 128 GB y 256 GB).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Phi-4-reasoning-MLX-8bit`); el autor enlaza una guia de ejecucion en Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-MLX-8bit | No disponible (cuantizado 8-bit) | Hasta 32K (segun memoria) | Safetensors MLX | MIT | KL 0,000518 en WikiText-2; 15,58 GB |
| Xylolabs/Phi-4-reasoning-MLX-4bit (OBS) | No disponible (cuantizado 4-bit) | No disponible | Safetensors MLX | MIT | KL 0,0167 en WikiText-2; 8,57 GB |
| microsoft/Phi-4-reasoning (BF16) | No disponible en la informacion | No disponible | Safetensors | MIT (modelo base) | Referencia de calidad; requiere mas memoria |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado por el autor; no se debe inferir el tamano del modelo ni los requisitos de VRAM a partir de ese dato.
- La cuantizacion 8-bit introduce una pequena degradacion respecto al BF16 (KL 0,000518 en WikiText-2), aceptable para la mayoria de usos pero relevante en tareas de precision extrema.
- El modelo esta limitado a Apple Silicon con MLX; no es directamente ejecutable en GPUs NVIDIA/AMD sin conversion adicional.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar un buen rendimiento multilingue.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas factuales; se recomienda validacion en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Aunque la licencia es MIT, el uso comercial debe respetar tambien las condiciones del modelo base microsoft/Phi-4-reasoning.
- El contexto maximo practico depende de la memoria unificada del equipo (8K en 24 GB, 32K en 36 GB o mas).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Variante 4-bit: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
