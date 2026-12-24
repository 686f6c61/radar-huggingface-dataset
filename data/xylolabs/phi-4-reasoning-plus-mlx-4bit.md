# Xylolabs/Phi-4-reasoning-plus-MLX-4bit

## Resumen

Phi-4-reasoning-plus-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/Phi-4-reasoning-plus, distribuida por Xylolabs y empaquetada para su ejecucion con MLX, el framework de Apple para inferencia y entrenamiento en chips de la serie M. El objetivo es permitir que un modelo de razonamiento con contexto largo se ejecute de forma local en equipos Apple Silicon con memoria unificada limitada, reduciendo los pesos a 8,57 GB.

La cuantizacion emplea una mezcla de precisiones (4, 6 y 8 bits) con agregacion de grupo g=64 y parametros afinadores (escalas, sesgos y normas) en BF16, evaluada mediante divergencia KL y acuerdo top-1 frente a la referencia en BF16. El modelo base es un transformer de la familia Phi-3 (cuya arquitectura interna el README clasifica bajo la etiqueta "phi3") orientado a generacion de texto y conversacion.

Es relevante para desarrolladores que quieran desplegar un modelo de razonamiento en portatiles o equipos de sobremesa Apple sin depender de GPU dedicadas, a costa de una degradacion medible pero acotada de precision (KL de 0,0197 en WikiText-2 y 93,26 % de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Phi-3 (etiqueta "phi3"), cuantizado con MLX afin de grupo g=64 y mezcla 4/6/8 bits |
| Parametros totales | No disponible (el recuento en la ficha de Hugging Face esta sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | No procede (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 32K tokens en equipos con 24 GB o mas de memoria unificada; 8K en equipos de 16 GB |
| Tipos de cuantizacion | 4-bit OBS con precision mixta 4/6/8 bits, group size 64, escalas/sesgos/normas en BF16 (version 8-bit disponible por separado) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura original ni el proceso de entrenamiento del modelo base: se limita a declarar que se trata de una cuantizacion de microsoft/Phi-4-reasoning-plus (revision `69baf852`), un modelo de razonamiento con los etiquetas "phi3", "conversational" y "text-generation" en su ficha. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones como decodificacion especulativa.

La innovacion tecnica principal del propio artefacto es el esquema de cuantizacion: aplica obsolescencia-aware (OBS) con una asignacion mixta de 4, 6 y 8 bits por capas o canales, agregacion de grupo de 64 elementos y parametros auxiliares en BF16 para preservar la precision numerica del original. El resultado pesa 8,57 GB frente a los 15,58 GB de la variante 8-bit de la misma serie.

## Capacidades

- Generacion de texto y conversacion multirrol (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento: derivado de Phi-4-reasoning-plus, disena el modelo base para tareas de pensamiento paso a paso; el README no detalla si mantener las etiquetas think del original.
- Codigo y matematicas: capacidades presumibles del modelo base, no verificadas en el README del repositorio cuantizado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidad especial: ejecucion nativa en Apple Silicon mediante MLX (`mlx_lm.generate`), con contexto ampliado a 32K cuando la memoria lo permite.

## Casos de uso

- Inferencia local en portatiles Apple Silicon sin GPU dedicada: un MacBook Pro con 24 GB de memoria unificada puede cargar el modelo en 4 bits y mantener hasta 32K tokens de contexto, lo que permite procesar documentos largos sin conexion a la nube.
- Prototipado de aplicaciones de razonamiento en Mac mini: el equipo de 16 GB ejecuta el modelo con contexto de 8K, suficientes para pruebas de dialogos y demostraciones tecnicas en entornos de desarrollo.
- Resumen y analisis de documentos confidenciales: al ejecutarse en local, los datos no salen del dispositivo, lo que resulta adecuado para informes internos que no pueden enviarse a una API externa.
- Generacion de codigo asistida en el portatil del desarrollador: el modelo puede incorporarse a editores como plugin local que usa `mlx_lm.generate` como backend, con latencia predecible al no depender de red.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de las variantes 4-bit y 8-bit con metricas KL y acuerdo top-1 permite fijar un compromiso medible entre 8,57 GB y 15,58 GB de huella de memoria.
- Laboratorio docente e investigacion sobre cuantizacion: el par de repositorios ofrece un caso real de cuantizacion basada en OBS con precision mixta, repetible con los comandos del README para estudiar el impacto de la perdida numerica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye una evaluacion de fidelidad frente a la referencia en BF16:

| Variante | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,57 GB | 0,019656 | 93,26 % | 0,011268 | 95,00 % |
| Xylolabs MLX 8-bit | 15,58 GB | 0,000669 | 98,35 % | 0,000452 | 98,73 % |

Las metricas son divergencia KL media y acuerdo top-1 de token frente a la referencia BF16; no miden calidad en tareas especificas como razonamiento o generacion de codigo.

## Requisitos de hardware

- Memoria unificada en Apple Silicon: 16 GB permite ejecutar el modelo con contexto de 8K; 24, 36, 48, 64, 128 y 256 GB permiten ampliar el contexto hasta 32K.
- Huella de pesos: 8,57 GB para la variante 4-bit; la variante 8-bit ocupa 15,58 GB.
- GPU recomendadas: Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra). No hay soporte documentado para GPU NVIDIA o AMD.
- Opciones de despliegue: MLX, con el comando `mlx_lm.generate` de la libreria ml-explore/mlx-lm; tambien disponible la guia de ejecucion de Xylolabs Model Zoo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Contexto | Licencia | Library |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-MLX-4bit | 4-bit OBS mixta | 8,57 GB | 8K en 16 GB; 32K en 24 GB+ | MIT | mlx |
| Xylolabs/Phi-4-reasoning-plus-MLX-8bit | 8-bit | 15,58 GB | no disponible | MIT (asumida, no confirmada) | mlx |
| microsoft/Phi-4-reasoning-plus | BF16 | no disponible | no disponible | no disponible | transformers |

No se dispone de comparativas de rendimiento en tareas frente a estos u otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El compromiso de precision es medible: frente a la referencia BF16, la variante 4-bit presenta una KL de 0,0197 y un acuerdo top-1 del 93,26 % en WikiText-2, mientras que la 8-bit alcanza 0,00067 y 98,35 %.
- No hay documentacion sobre sesgos, riesgos de alucinacion ni comportamiento en idiomas distintos del ingles; los idiomas soportados figuran como no disponibles.
- El uso de contexto de 32K exige 24 GB o mas de memoria unificada; en equipos de 16 GB queda limitado a 8K.
- El modelo solo se distribuye en formato MLX; no es ejecutable directamente en llama.cpp, vLLM, Ollama o TGI segun la informacion disponible.
- La ficha declara licencia MIT, heredada del modelo base; conviene verificar los terminos del modelo original de Microsoft antes de un uso comercial.
- No se describen capacidades de vision, audio ni tool calling, y no se aclara si el modelo conserva las etiquetas think del base original en el prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
