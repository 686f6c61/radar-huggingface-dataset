# vennyvirtuoso/qwen2.5-0.5b-tool-calling-hermes

## Resumen

qwen2.5-0.5b-tool-calling-hermes es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario vennyvirtuoso en Hugging Face. Su objetivo es especializar un modelo de tan solo 0,5 mil millones de parametros en la generacion de llamadas a funciones y herramientas (function calling / tool calling) con salida JSON estructurada, orientado a agentes autonomos que se ejecutan en entornos con recursos limitados (edge, dispositivos locales, microservicios).

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5 y se entrena sobre el dataset NousResearch/hermes-function-calling-v1, que aporta ejemplos de invocacion de herramientas en formato Hermes. El resultado es un adaptador PEFT/LoRA que se acopla al checkpoint base, de modo que el peso descargado es minimo y el despliegue requiere cargar primero el modelo fundacional.

Su relevancia radica en la combinacion de tamano reducido (apto para CPU y GPUs de consumo), licencia Apache 2.0 permisiva para uso comercial y una mejora reportada por el autor de la perplejidad en test del 73,9 % respecto al modelo base sin ajustar. No obstante, el repositorio no incluye resultados en benchmarks estandar de tool calling (como BFCL o ToolBench), por lo que la evaluacion publica es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino mediante LoRA/PEFT |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador LoRA anade un numero reducido de parametros no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el autor menciona precision mixta bfloat16/fp16; no se publican pesos GGUF ni cuantizados) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El ajuste se realiza con precision mixta (bfloat16/fp16) sobre el dataset NousResearch/hermes-function-calling-v1, especializado en ejemplos de invocacion de funciones en el formato Hermes (etiquetas de llamada a herramienta con payload JSON). No se documentan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales.

La innovacion principal es la especializacion de un modelo muy pequeno en la generacion de JSON de llamadas a funciones, con evaluacion declarada sobre particiones de test disjuntas por grupo (group-disjoint) para medir generalizacion fuera de distribucion ante esquemas de herramientas no vistos. El autor reporta test_loss de 0,7136 y perplejidad de 2,0413 frente a 2,0568 y 7,8200 del modelo base, lo que supone una reduccion de perplejidad del 73,9 %. No se detallan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de llamadas a funciones y herramientas en formato JSON estructurado, con etiquetas de llamada a herramienta.
- Extraccion de parametros a partir de esquemas de herramientas definidos por el usuario (nombre, descripcion y parametros JSON Schema).
- Soporte de function calling / tool calling con salida parseable para pipelines de agentes.
- Capacidad de operar con esquemas de herramientas no vistos durante el entrenamiento (generalizacion out-of-distribution declarada por el autor).
- Generacion de texto conversacional y respuesta a instrucciones, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Integracion con transformers, peft, accelerate y sentence-transformers; compatible con decodificacion guiada por gramatica JSON en vLLM.
- Capacidades multilingues: no disponibles (no declaradas).
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Agentes locales en dispositivos de borde: el modelo puede ejecutarse en CPU o GPUs de consumo para decidir que herramienta invocar y con que parametros, sin depender de APIs de modelos frontera.
- Automatizacion de domotica y robotica: interpretacion de ordenes en lenguaje natural y traduccion a llamadas JSON a funciones de control de dispositivos, gracias a su tamano reducido y baja latencia.
- Enrutamiento de APIs en microservicios: clasificacion de la intencion del usuario y seleccion del endpoint o funcion adecuada con argumentos estructurados.
- Extraccion de parametros en pipelines de datos: conversion de texto libre en objetos JSON conformes a un esquema, util para formularios, CRM o ingesta de datos.
- Prototipado rapido de agentes multi-paso: al ser ligero, permite iterar sobre disenos de agentes y esquemas de herramientas en local antes de escalar a modelos mayores.
- Despliegue en entornos con restricciones de privacidad: al poder ejecutarse on-premise o en local, evita enviar datos sensibles a servicios externos durante la invocacion de herramientas.
- Evaluacion y docencia: modelo asequible para experimentar con tecnicas de function calling, LoRA y decodificacion guiada por gramatica en entornos academicos.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de perdida y perplejidad sobre la particion de test, sin comparacion con otros modelos de tool calling:

| Metrica | Modelo ajustado | Modelo base |
|---|---|---|
| test_loss | 0,7136 | 2,0568 |
| test_perplexity | 2,0413 | 7,8200 |
| Reduccion de perplejidad | -73,9 % | — |

No se han publicado resultados en benchmarks estandar de function calling (BFCL, ToolBench, API-Bank, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en bfloat16/fp16 para el modelo base de 0,5B, mas el overhead del adaptador LoRA (minimo). Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); tambien viable en CPU para cargas de baja concurrencia.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, e incluso en dispositivos integrados o Raspberry Pi con suficiente RAM para inferencia en CPU.
- Opciones de despliegue: transformers + peft (referencia del autor), vLLM con decodificacion guiada por gramatica JSON, Ollama para pipelines locales ligeros, TGI para despliegue de agentes multi-herramienta.
- Latencia y throughput: no disponibles de forma numerica; el autor describe la arquitectura como disenada para alta concurrencia en batch y microservicios de baja latencia, pero no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-tool-calling-hermes | 0,5B (LoRA sobre Qwen2.5-0.5B-Instruct) | no disponible | Function calling especializado | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |
| Hermes-2-Pro / modelos Hermes de NousResearch | 7B-8B y superiores | no disponible en esta ficha | Function calling generalista | Licencia del modelo base | Hugging Face |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible, ya que el autor solo publica metricas frente a su propio modelo base. Frente a modelos Hermes de mayor tamano, esta version prioriza el coste y la latencia sobre la precision en esquemas complejos.

## Limitaciones y advertencias

- El modelo base de 0,5B tiene capacidad limitada de razonamiento; puede fallar en esquemas de herramientas complejos o con muchos parametros anidados.
- Riesgo de alucinacion en nombres de funciones o argumentos, especialmente ante esquemas no vistos o prompts ambiguos; se recomienda validacion estricta del JSON de salida.
- La evaluacion publicada se limita a perdida y perplejidad; no hay evidencia en benchmarks estandar de function calling, por lo que la robustez en produccion no esta cuantificada de forma independiente.
- No se declaran idiomas soportados; el comportamiento multilingue no esta garantizado.
- El adaptador requiere cargar el modelo base Qwen2.5-0.5B-Instruct, lo que anade un paso de despliegue y dependencia externa.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del dataset de entrenamiento (NousResearch/hermes-function-calling-v1) para usos comerciales especificos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que puede requerir conversion manual para algunos entornos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/qwen2.5-0.5b-tool-calling-hermes
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- vLLM: https://github.com/vllm-project/vllm
- Ollama: https://github.com/ollama/ollama
- TGI: https://github.com/huggingface/text-generation-inference
