# Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF

## Resumen

Qwen-AgentWorld-35B-A3B es un modelo de lenguaje causal de tipo "world model" nativo, desarrollado por Qwen (Alibaba) y publicado en Hugging Face. Su objetivo es simular entornos de agentes: dado un historial de interaccion y una accion, predice la respuesta que devolveria una herramienta, terminal, sitio web o aplicacion. Es el primer modelo de lenguaje que cubre siete dominios de interaccion de agentes (MCP, busqueda, terminal, SWE, Android, Web y OS) en un unico modelo.

El modelo base tiene 35.000 millones de parametros totales con 3.000 millones activos por token (arquitectura MoE), y deriva de Qwen3.5-35B-A3B-Base. Esta ficha corresponde a la cuantizacion GGUF publicada por Xylolabs (repositorio con 135,4 GB de peso total), pensada para ejecucion local con llama.cpp en formato solo texto, igual que el original.

Su relevancia actual radica en que el modelado de entorno es el objetivo de entrenamiento desde la fase de preentrenamiento continuado (CPT), no una adaptacion posterior sobre un LLM generico. Esto permite generalizacion zero-shot a entornos fuera de dominio y un calentamiento RL que transfiere a tareas agenticas multi-turno con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model (Language World Model), Mixture of Experts (MoE) |
| Parametros totales | 35B (34.660.610.688 segun metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 256K segun cuantizacion (64K con IQ3_XXS, 32K con Q4_K_M, 128K con Q5_K_M, 256K con Q8_0) |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (con imatrix) |
| Idiomas soportados | No disponibles en los metadatos; la evaluacion de cuantizacion incluye texto en ingles, coreano y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Qwen/Qwen-AgentWorld-35B-A3B) |

## Arquitectura y entrenamiento

El modelo es un Language World Model nativo con arquitectura MoE de 35B parametros totales y 3B activos por token, derivado de Qwen3.5-35B-A3B-Base. La dimension oculta indicada en la model card es 204 (dato truncado en la informacion disponible). El entrenamiento sigue una pipeline de tres etapas: CPT (Continual Pre-Training) que inyecta conocimiento de entornos, SFT (Supervised Fine-Tuning) que activa el razonamiento de prediccion del siguiente estado, y RL con GSPO (Grouped Sequence Policy Optimization) para afinar la fidelidad de simulacion.

La innovacion tecnica principal es que el modelado de entorno es el objetivo de entrenamiento desde la estapa CPT, no un post-entrenamiento anadido. El modelo razona mediante cadena de pensamiento larga (etiquetas think) antes de responder, pudiendo generar varios miles de tokens de razonamiento. Esto lo convierte en un simulador generalizable, escalable y controlable, con generalizacion zero-shot a entornos fuera de dominio (por ejemplo, OpenClaw) y construccion de mundos ficticios. El calentamiento RL sobre trayectorias de un solo turno y no agenticas transfiere a tareas multi-turno con tool calling en siete benchmarks, incluidos tres completamente fuera de dominio.

## Capacidades

- Simulacion de entornos de agentes en siete dominios unificados: MCP (tool calling), busqueda, terminal, SWE (ingenieria de software), Android, Web y OS.
- Prediccion del siguiente estado de entorno dado un historial y una accion.
- Razonamiento con cadena de pensamiento larga (etiquetas think), con varios miles de tokens antes de responder.
- Soporte de tool calling y function calling via dominio MCP.
- Interaccion con entornos textuales y de interfaz grafica (GUI), segun los dominios cubiertos.
- Capacidad de perturbacion controlada y construccion de mundos ficticios.
- Generacion de texto multimodal en el sentido de texto y codigo; el repositorio es solo texto, como el original.
- Capacidades multilingues: no disponibles de forma detallada; la evaluacion incluye coreano y codigo.

## Casos de uso

- Simulacion de entornos para entrenamiento de agentes: el modelo predice la respuesta de una herramienta o terminal, permitiendo generar trayectorias sinteticas de bajo coste para entrenar o evaluar agentes sin depender de entornos reales.
- Desarrollo y depuracion de agentes de codigo: al simular respuestas de terminal y de repositorio SWE, permite probar bucles de razonamiento multi-turno antes de conectar el agente a un entorno real de CI/CD.
- Pruebas de herramientas MCP sin backend: dado el historial y las llamadas a funciones, predice las respuestas para validar la logica de orquestacion de tool calling.
- Simulacion de navegacion web y Android: permite generar observaciones de paginas y pantallas para evaluar politicas de agentes de interfaz grafica en entornos controlados.
- Generacion de datos sinteticos para fine-tuning: la construccion de mundos ficticios y perturbaciones controladas permite crear datasets de trayectorias fuera de dominio sin coste de ejecucion real.
- Evaluacion de robustez de agentes: introduciendo perturbaciones controladas en las acciones, se puede medir la estabilidad del agente ante respuestas de entorno inconsistentes.
- Formacion y experimentacion en investigacion de world models: con contexto de hasta 256K y razonamiento largo, sirve para estudiar transferencia de razonamiento de un turno a tareas multi-turno.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible. Los unicos datos de rendimiento publicados son las metricas de fidelidad de cuantizacion frente al modelo BF16 sobre WikiText-2, chat en formato del propio modelo y texto en coreano y codigo reservados (llama.cpp sobre NVIDIA H200, todas las capas en GPU):

| Cuantizacion | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|
| Xylolabs Q8_0 | 36,85 GB | 0,0020 | 98,40% |
| Xylolabs Q5_K_M | 26,46 GB | 0,0046 | 97,53% |
| Xylolabs Q4_K_M | 22,12 GB | 0,0088 | 96,37% |
| Xylolabs IQ4_XS | 19,54 GB | 0,0126 | 95,69% |
| Xylolabs Q3_K_M | 16,84 GB | 0,0278 | 93,64% |
| Xylolabs IQ3_XXS | 13,21 GB | 0,0684 | 90,20% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- La model card propone una asignacion por memoria para cada cuantizacion (el archivo con menor KL que cabe junto a su KV cache y 1 GB de buffers):
  - 16 GB de memoria: IQ3_XXS (13,2 GB), contexto 64K.
  - 24 GB de memoria: Q4_K_M (22,1 GB), contexto 32K.
  - 32 GB de memoria: Q5_K_M (26,5 GB), contexto 128K.
  - 48 GB o mas: Q8_0 (36,8 GB), contexto 256K.
- Cabe en GPU de consumo con al menos 16 GB para IQ3_XXS (por ejemplo, RTX 4080/4090 o A6000 de 24 GB con Q4_K_M). No hay datos especificos de VRAM para A100, H100 o RTX 4090 en la informacion disponible, aunque los datos de evaluacion mencionan NVIDIA H200 con todas las capas en GPU.
- Opciones de despliegue: llama.cpp con llama-server (compatible con b13263 y posteriores), segun la model card. El modelo base soporta Hugging Face Transformers, vLLM y SGLang.
- Compatibilidad con endpoints del Hub indicada en los tags (endpoints_compatible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado modelos comparables directos en la informacion proporcionada (no hay otro language world model con cobertura de siete dominios de agentes en los datos disponibles). Se puede comparar con el modelo base y las alternativas de cuantizacion:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-AgentWorld-35B-A3B (BF16, base) | 35B totales / 3B activos | Hasta 256K (segun configuracion) | Apache-2.0 | Hugging Face, ModelScope, Transformers, vLLM, SGLang |
| Xylolabs Q4_K_M (esta ficha) | 35B totales / 3B activos | 32K | Apache-2.0 | GGUF en Hugging Face, llama.cpp |
| Xylolabs Q8_0 | 35B totales / 3B activos | 256K | Apache-2.0 | GGUF en Hugging Face, llama.cpp |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: como world model, predice un siguiente estado plausible, no garantizado; las respuestas simuladas pueden divergir del entorno real. No hay metricas de alucinacion publicadas.
- Limitaciones de contexto: el contexto efectivo depende de la cuantizacion elegida (32K con Q4_K_M, 64K con IQ3_XXS, 128K con Q5_K_M, 256K con Q8_0). El modelo puede razonar varios miles de tokens, por lo que hay que reservar margen en el contexto.
- Las cuantizaciones Q3_K_M e IQ3_XXS estan por debajo de 4,5 bpw y pierden fidelidad (KL 0,0278 y 0,0684; Top-1 93,64% y 90,20%), recomendadas solo para entornos con memoria limitada.
- El repositorio GGUF es solo texto, igual que el original; no incluye capacidad de vision.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el archivo NOTICE del repositorio antes de producir.
- Requiere un prompt de sistema especifico para cada uno de los siete tipos de entorno, disponible en el repositorio GitHub de Qwen-AgentWorld; no usar el prompt de sistema adecuado puede degradar la simulacion.
- Los ajustes de muestreo recomendados son los de Qwen: temperatura 0,6, top-p 0,95, top-k 20.
- En los metadatos del Hub no constan los idiomas soportados de forma explicita.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B
- Informe tecnico: https://arxiv.org/abs/2606.24597
- Blog de Qwen: https://qwen.ai/blog?id=qwen-agentworld
- Demostracion interactiva: https://qwen.ai/blog?id=qwen-agentworld#interactive-demo-interactive-demo
- Coleccion en Hugging Face: https://huggingface.co/collections/Qwen/qwen-agentworld
- ModelScope: https://modelscope.cn/collections/Qwen/Qwen-AgentWorld
- GitHub de Qwen-AgentWorld (prompts de sistema por dominio): https://github.com/QwenLM/Qwen-AgentWorld
- Prompts por dominio: https://github.com/QwenLM/Qwen-AgentWorld/tree/master/prompts
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/qwen-agentworld-35b-a3b-gguf/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
