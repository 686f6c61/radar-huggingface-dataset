# Xylolabs/Phi-4-reasoning-MLX-8bit

## Resumen

Phi-4-reasoning-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base es un modelo de razonamiento de Microsoft orientado a text-generation y conversacion, disenado para tareas que requieren cadenas de razonamiento multi-paso (como las referidas en la model card con etiquetas think) en contexto largo.

La cuantizacion emplea una aproximacion de 8 bits con escalas afines de grupo g=64 y normas, escalas y sesgos en BF16, lo que reduce considerablemente el impacto de la cuantizacion: segun los datos del autor, la divergencia KL media frente a la referencia BF16 es de 0,000518 en WikiText-2 y de 0,000409 en prosa retenida, con una concordancia top-1 del 98,29% y 98,58%, respectivamente. El repositorio ocupa 15,6 GB y se distribuye bajo licencia MIT con pesos en safetensors y libreria mlx.

Su relevancia actual radica en que permite ejecutar localmente en Macs de 24 GB en adelante un modelo de razonamiento de la familia Phi-4 con perdida de precision practicamente despreciable, a traves de mlx-lm, sin depender de GPUs dedicadas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (tipo phi3 segun los tags); detalles de arquitectura del modelo base no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 32K segun la tabla de hardware del autor (8K con 24 GB de memoria unificada); contexto del modelo base no disponible |
| Tipos de cuantizacion | 8 bits con escalas afines de grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato nativo de MLX) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento del modelo microsoft/Phi-4-reasoning (revision `1de18ec9`), realizada por Xylolabs para el runtime MLX de Apple Silicon. El modelo base pertenece a la familia Phi-3/Phi-4 de Microsoft, segun el tag `phi3` del repositorio, y esta especializado en tareas de razonamiento: la model card del autor hace referencia a las etiquetas think del modelo base, indicativas de un modo de razonamiento explicito.

La innovacion de esta publicacion es la propia cuantizacion: una esquema de 8 bits con agrupacion g=64 (escalas afines por bloques de 64 pesos) y normas, escalas y sesgos mantenidos en BF16. El autor reporta metricas de fidelidad frente a la referencia BF16 tanto en WikiText-2 como en prosa retenida, y ofrece una version hermana de 4 bits basada en OBS (8,57 GB). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base uso RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion en formato multi-turno (pipeline text-generation).
- Razonamiento multi-paso y modo de razonamiento explicito, segun las referencias a las etiquetas think de la model card.
- Tareas compatibles con el modelo base Phi-4-reasoning: razonamiento matematico y logico, resolucion de problemas complejos, generacion y analisis de codigo (comportamiento heredado del base model; no verificado en la ficha).
- Ejecucion local en Apple Silicon mediante mlx-lm, con interfaz CLI (`mlx_lm.generate`) y uso programatico.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes: la model card incluye un flujo "Quickstart with agents" (dar un prompt a un agente de codigo para ejecutar el modelo en mlx-lm), pero no se documentan capacidades nativas de tool calling ni razonamiento agéntico multi-step.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Razonamiento local en portatiles Mac: un desarrollador con un MacBook Pro de 36 GB puede cargar el modelo en mlx-lm y resolver problemas de matematicas, logica o planificacion sin conexion a la nube, gracias a la cuantizacion de 8 bits con perdida de precision minima (98,29% de concordancia top-1 en WikiText-2).
- Asistentes de codigo offline: integrado en un flujo de trabajo local sobre Apple Silicon, el modelo puede analizar y proponer codigo en una ventana de hasta 32K tokens (en equipos de 36 GB o mas), utl para entornos con requisitos de privacidad donde no se puede usar un servicio en la nube.
- Prototipado de aplicaciones de razonamiento: investigadores que desarrollan pipelines de chain-of-thought pueden iterar rapidamente en local con mlx-lm, usando la version 8-bit como sustituto casi fiel del BF16 (divergencia KL de 0,000409 en prosa retenida) sin incurrir en costes de GPU.
- Servicios de generacion de texto en dispositivos Apple: distribuir el modelo dentro de una aplicacion macOS/iOS que use MLX permite ofrecer conversacion y razonamiento on-device, aprovechando la memoria unificada de 24-256 GB de los equipos Apple.
- Evaluacion comparativa de cuantizaciones: el par 8-bit (15,58 GB) y 4-bit OBS (8,57 GB) publicado por Xylolabs permite medir el compromiso entre huella de memoria y calidad en un mismo hardware, util para decidir que variante desplegar.
- Generacion de documentacion tecnica y resumenes de documentos largos: el contexto de hasta 32K tokens, segun la tabla de hardware, permite procesar informes extensos completos en una sola pasada en equipos de 36 GB o mas.
- Base para agentes locales de codigo: la model card sugiere invocar la ejecucion del modelo desde un agente de codigo mediante un prompt, lo que encaja en flujos de automatizacion de entornos de desarrollo sobre Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa retenida KL | Prosa retenida top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64, BF16 normas/escalas/sesgos) | 15,58 GB | 0,000518 | 98,29% | 0,000409 | 98,58% |
| Xylolabs MLX 4-bit (OBS) | 8,57 GB | 0,01670865820737359 | 93,69607843137256% | 0,009729436298331883 | 95,20588235294117% |

## Requisitos de hardware

- Memoria unificada necesaria segun el autor: 24 GB (contexto de 8K), 36 GB, 48 GB, 64 GB, 128 GB y 256 GB (contexto de 32K en todos los casos de 36 GB en adelante).
- El repositorio ocupa 15,6 GB; el peso cuantizado indicado en la tabla de precision es de 15,58 GB.
- Hardware objetivo: Apple Silicon (MacBook Pro, Mac mini, Mac Studio), donde MLX aprovecha la memoria unificada. No se proporcionan requisitos para GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate --model Xylolabs/Phi-4-reasoning-MLX-8bit --prompt "Hello"`) y la guia de ejecucion del Model Zoo de Xylolabs. vLLM, llama.cpp, Ollama y TGI no son compatibles de forma nativa con este formato MLX segun la informacion disponible.
- Versiones alternativas: 4-bit OBS (8,57 GB) para equipos Apple con menos memoria unificada, como el mismo perfil de 24 GB con mayor margen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Formato / runtime | Licencia | Calidad de cuantizacion reportada |
|---|---:|---:|---|---|---|
| Xylolabs/Phi-4-reasoning-MLX-8bit | 15,58 GB | 32K (8K en 24 GB) | MLX / mlx-lm | MIT | KL 0,000518 (WikiText-2), top-1 98,29% |
| Xylolabs/Phi-4-reasoning-MLX-4bit | 8,57 GB | no disponible | MLX / mlx-lm | MIT (heredada del base) | KL 0,0167 (WikiText-2), top-1 93,70% |
| microsoft/Phi-4-reasoning (BF16, base) | no disponible | no disponible | safetensors / transformers | no disponible | referencia BF16 |
| Otras cuantizaciones del mismo base (por ejemplo, GGUF para llama.cpp) | no disponible | no disponible | GGUF / llama.cpp | no disponible | no disponible en la informacion proporcionada |

La principal alternativa dentro de la misma familia es la version 4-bit OBS del propio autor, que reduce el peso de 15,58 GB a 8,57 GB a cambio de una concordancia top-1 sensiblemente menor (93,70% frente a 98,29% en WikiText-2). Frente al modelo base BF16, la ganancia es de aproximadamente un 50% menos de memoria manteniendo una fidelidad cercana al original.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion no nula: aunque las metricas de fidelidad son muy buenas (KL de 0,000518 en WikiText-2), no se garantiza equivalencia con el modelo BF16 en tareas de razonamiento largo ni en codigo.
- No hay benchmarks de tarea (MMLU, HumanEval, GSM8K) publicados para esta variante, por lo que el rendimiento real en tareas de razonamiento no esta verificado.
- La informacion sobre idiomas soportados no esta disponible; no se puede afirmar su comportamiento en castellano u otras lenguas no inglesas.
- El modelo esta vinculado a un runtime especifico (mlx-lm sobre Apple Silicon); no es portable a vLLM, llama.cpp u Ollama sin conversion.
- La licencia MIT del repositorio de cuantizacion no exime de las condiciones del modelo base microsoft/Phi-4-reasoning; no se documentan restricciones adicionales en la informacion proporcionada, pero conviene revisar la licencia del base antes de uso comercial.
- Riesgo de alucinacion inherente a los modelos generativos y a los modelos con modo de razonamiento explicito; no se han publicado evaluaciones de robustez o seguridad para esta cuantizacion.
- La cuantizacion 8-bit ocupa 15,58 GB, por lo que no cabe en Macs con menos de 24 GB de memoria unificada, y con 24 GB el contexto queda limitado a 8K.
- No se documentan capacidades de tool calling, function calling ni agentes nativos.
- La model card indica que el recuento de parametros no esta verificado; no se deben inferir el tamano del modelo ni el consumo de VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Variante 4-bit: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/phi-4-reasoning-mlx-8bit/
- Runtime mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (assets e informacion relacionada): https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos de precision detallados: BENCHMARKS.md dentro del repositorio
