# Xylolabs/Arete-27B-MLX-8bit

## Resumen

Arete-27B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo NousResearch/Arete-27B, publicada por Xylolabs. El objetivo es ofrecer una version del modelo base de 27 000 millones de parametros que pueda ejecutarse en hardware Apple (MacBook Pro, Mac mini, Mac Studio) con memoria unificada de 48 GB o superior, manteniendo una fidelidad numerica muy alta respecto a la referencia en BF16.

La cuantizacion emplea un esquema affine de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. Segun la model card, esto produce una divergencia KL media de 0,001099 en WikiText-2 y un acuerdo top-1 del 98,30 % frente a la referencia BF16, con un tamano de 28,58 GB. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional.

Su relevancia radica en que permite ejecutar localmente un modelo de 27B en equipos Apple con 48 GB de memoria unificada, sin depender de GPUs NVIDIA ni de servicios en la nube, a cambio de una perdida de precision minima (menos del 2 % de desacuerdo top-1 en los conjuntos evaluados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 segun tags; detalles no confirmados en la model card) |
| Parametros totales | 27B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine, grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base NousResearch/Arete-27B ni su proceso de entrenamiento. Los tags de Hugging Face indican la familia `qwen3_5`, lo que sugiere que el modelo base deriva de la arquitectura Qwen3.5, pero no se aportan detalles sobre numero de capas, dimensiones, atencion o si emplea mezcla de expertos.

En cuanto a la cuantizacion, Xylolabs aplica un esquema affine de 8 bits con tamano de grupo 64, manteniendo las normas, escalas y sesgos en BF16 para preservar la precision. La model card reporta evaluaciones de divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada (held-out), con resultados de 0,001099 y 98,30 % en WikiText-2, y 0,001382 y 98,72 % en held-out. No se especifican datos sobre RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades inferidas del modelo base, no verificadas en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante `mlx_lm`.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un MacBook Pro o Mac Studio con 48 GB o mas de memoria unificada, ofreciendo un asistente privado sin conexion a la nube.
- Generacion de texto en aplicaciones de escritorio para macOS: integrar el modelo en apps nativas que aprovechen MLX como backend de inferencia en el dispositivo.
- Prototipado de pipelines de generacion de texto: usar el modelo como sustituto cuantizado del BF16 para desarrollar y depurar aplicaciones antes de desplegar en infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: emplear esta version 8-bit junto a la 4-bit (Xylolabs/Arete-27B-MLX-4bit) para medir el impacto de la cuantizacion en tareas concretas.
- Procesamiento de documentos de hasta 32K tokens: resumen y extraccion de informacion en entornos locales con contexto extendido.
- Investigacion en eficiencia de inferencia: usar los datos de divergencia KL y acuerdo top-1 publicados para estudiar tecnicas de cuantizacion en Apple Silicon.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,001099 | 98,30 % | 0,001382 | 98,72 % |
| Xylolabs MLX 4-bit (OBS) | 15,49 GB | 0,019636 | 93,39 % | 0,034444 | 93,48 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,58 GB de pesos en 8 bits; se recomienda un minimo de 48 GB de memoria unificada segun la model card.
- Hardware recomendado (segun la model card): MacBook Pro o Mac mini con 48 GB; MacBook Pro o Mac Studio con 64 GB; Mac Studio con 128 GB; Mac Studio Ultra con 256 GB.
- Contexto soportado en esas configuraciones: 32K tokens.
- Cabe en GPU consumer NVIDIA: no disponible (el formato MLX esta orientado a Apple Silicon).
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server` (libreria ml-explore/mlx-lm). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Arete-27B-MLX-8bit | 27B (no verificado) | 32K | MLX 8-bit | Apache 2.0 | 28,58 GB; KL 0,001099 en WikiText-2 |
| Xylolabs/Arete-27B-MLX-4bit | 27B (no verificado) | no disponible | MLX 4-bit | Apache 2.0 | 15,49 GB; KL 0,019636 en WikiText-2 |
| NousResearch/Arete-27B | 27B (no verificado) | no disponible | BF16 | no disponible | Modelo base de referencia |

No se dispone de datos suficientes para comparar con modelos de otras familias (por ejemplo, Qwen o Llama en 27B-32B) en cuanto a rendimiento en tareas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es inherente a los modelos generativos de texto.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue concreto.
- La cuantizacion 8-bit introduce una pequena perdida de fidelidad (KL 0,001099 en WikiText-2, acuerdo top-1 del 98,30 %), aceptable para la mayoria de usos pero no identica al BF16.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPUs NVIDIA sin reconversion.
- El recuento de parametros de 27B proviene del nombre del modelo y no ha sido verificado.
- La arquitectura y el proceso de entrenamiento del modelo base no estan documentados en la model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base NousResearch/Arete-27B, cuya licencia no se indica en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Version 4-bit: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/arete-27b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
