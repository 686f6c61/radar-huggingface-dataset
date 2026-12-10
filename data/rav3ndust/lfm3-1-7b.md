# rav3ndust/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de 1.730 millones de parametros desarrollado por Liquid AI, publicado originalmente en el repositorio `LiquidAI/LFM3-1.7B` y redistribuido aqui por el usuario `rav3ndust` como un finetune del checkpoint base `LiquidAI/LFM3-1.7B-Base`. Se trata de un modelo de texto puro, post-entrenado para tareas de agente local, construido sobre la nueva arquitectura "tri-hybrid" de Liquid AI, que combina convoluciones cortas con puerta (gated), atencion de ventana deslizante y atencion global en una sola pila de 24 capas.

El modelo resuelve el problema de desplegar capacidades conversacionales y de agente en dispositivos de borde (telefonos, portatiles, mini-PC) con un presupuesto de memoria muy ajustado: a 4 bits ocupa aproximadamente 1 GB, lo que lo hace viable en hardware consumer sin GPU dedicada. Su ventana de contexto de 256.000 tokens (entrada mas salida) es notable para su tamano y lo posiciona para tareas de agente multi-paso con historiales largos.

Es relevante ahora porque la familia LFM3 apuesta por modelos especializables mediante fine-tuning rapido en una sola GPU, y porque su entrenamiento post-hoc esta orientado explicitamente a arneses de agente como Hermes Agent, Pi y OpenClaw. La licencia es `lfm1.0` (marcada como "other" en Hugging Face), lo que condiciona el uso comercial y debe revisarse antes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-hybrid: 24 capas (13 convoluciones cortas con puerta, 5 atencion de ventana deslizante, 6 atencion global) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (entrada + salida) |
| Tipos de cuantizacion | 4 bits (aproximadamente 1 GB de memoria segun la model card); otras cuantizaciones no disponibles |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |
| Vocabulario | 128.000 tokens |
| Tamano del repositorio | 3,5 GB |
| Modelo base | LiquidAI/LFM3-1.7B-Base |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 24 capas que intercala tres tipos de bloque: 13 capas de convolucion corta con puerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta mezcla busca reducir el coste computacional y de memoria del mecanismo de atencion clasico manteniendo la capacidad de modelar dependencias de largo alcance, lo que explica que un modelo de solo 1,73B pueda sostener una ventana de 256K tokens. El vocabulario de 128.000 tokens es amplio para su tamano y favorece la cobertura multilingue.

El checkpoint distribuido es un modelo de texto post-entrenado (no el base), orientado a uso conversacional y a arneses de agente. La model card menciona entrenamiento post-hoc para Hermes Agent, Pi y OpenClaw, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa. Cualquier dato sobre el proceso de alineacion debe considerarse no disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en 16 idiomas declarados.
- Razonamiento de agente multi-paso, con entrenamiento post-hoc orientado a arneses de agente.
- Ventana de contexto de 256K tokens, adecuada para historiales largos y documentos extensos.
- Capacidad multilingue amplia: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Especializacion mediante fine-tuning rapido en una sola GPU (segun la model card).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de vision o audio: no disponibles (el checkpoint es text-only).
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Agentes locales en dispositivos de borde: al ocupar aproximadamente 1 GB a 4 bits, puede ejecutarse en telefonos y portatiles para tareas de agente como gestion de correo, recordatorios o automatizacion de escritorio, sin depender de la nube.
- Asistentes conversacionales embebidos: su ventana de 256K tokens permite mantener conversaciones largas con memoria de contexto sin truncar el historial, util en aplicaciones de atencion al cliente en dispositivos sin GPU.
- Procesamiento de documentos extensos en local: resumen y extraccion de informacion de contratos, informes o transcripciones que superan la ventana tipica de modelos pequenos, manteniendo los datos en el dispositivo.
- Fine-tuning de dominio en una sola GPU: la model card indica que el modelo esta pensado para adaptarse a dominios, formatos y herramientas concretas mediante ajuste rapido, lo que encaja en equipos con una unica GPU consumer.
- Automatizacion de flujos con arneses de agente: integracion en frameworks como Hermes Agent, Pi u OpenClaw para tareas de multi-step reasoning con llamadas a herramientas, aprovechando el entrenamiento post-hoc orientado a estos entornos.
- Aplicaciones multilingues de bajo coste: traduccion y generacion en 16 idiomas en entornos con restricciones de memoria, por ejemplo en terminales de punto de venta o dispositivos IoT con capacidad de computo limitada.
- Prototipado rapido de pipelines de agentes: su tamano reducido y compatibilidad con transformers permiten iterar en local antes de escalar a modelos mayores, reduciendo coste de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas, y el repositorio no aporta datos de evaluacion mas alla de la etiqueta `eval-results` en los tags, sin cifras asociadas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB a 4 bits segun la model card; en precision completa (fp16/bf16) el peso ronda los 3,5 GB, por lo que se recomienda al menos 4-6 GB de VRAM o memoria unificada para inferencia comoda.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) para cuantizaciones de 4-8 bits; A100 o H100 no son necesarias para inferencia, aunque pueden usarse para fine-tuning.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada reciente e incluso en telefonos y portatiles segun la model card.
- Opciones de despliegue: transformers (con `custom_code`), y previsiblemente vLLM, llama.cpp y Ollama si existe soporte para la arquitectura tri-hybrid; la informacion disponible no confirma compatibilidad con TGI ni con formatos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B (este) | 1,73B | 256K | lfm1.0 | Arquitectura tri-hybrid, orientado a edge y agentes |
| Qwen2.5-1.5B | 1,5B | 32K | Apache 2.0 | Transformer denso, amplia adopcion, contexto menor |
| Llama 3.2-1B | 1,2B | 128K | Llama 3.2 Community | Transformer denso, buen soporte de ecosistema |
| Gemma 2-2B | 2,6B | 8K | Gemma Terms | Transformer denso, contexto corto |

La comparativa se basa en caracteristicas publicas de la categoria; no se dispone de datos de rendimiento comparativo del LFM3-1.7B en la informacion proporcionada, por lo que no es posible afirmar superioridad en benchmarks. El principal diferenciador del LFM3-1.7B es su ventana de 256K tokens frente a los 8K-128K de los alternativas, a costa de una licencia mas restrictiva que Apache 2.0.

## Limitaciones y advertencias

- Licencia `lfm1.0`: es una licencia propia de Liquid AI, no una licencia open source estandar; el uso comercial puede estar sujeto a condiciones que deben revisarse en el archivo LICENSE del repositorio antes de desplegar en produccion.
- Riesgo de alucinacion: como todo modelo de 1,73B, la precision factual es limitada y puede inventar datos en tareas de conocimiento especializado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el modelo hereda los sesgos de sus datos de entrenamiento, no especificados.
- Limitaciones de contexto: aunque declara 256K tokens, el rendimiento efectivo en ventanas muy largas no esta validado con benchmarks publicos.
- Cobertura idiomatica desigual: los 16 idiomas declarados no implican calidad uniforme; el espanol y otros idiomas distintos del ingles suelen tener menor representacion en el entrenamiento.
- Modelo text-only: no procesa imagenes ni audio; para esas modalidades existen otras variantes de la familia LFM3.
- Repositorio redistribuido por un tercero (`rav3ndust`) con 0 descargas y 0 likes: conviene verificar la integridad de los pesos frente al repositorio oficial de Liquid AI antes de usarlo.
- Requiere `custom_code` en transformers: la carga no es estandar y puede fallar con versiones antiguas de la libreria o con herramientas que no soporten codigo personalizado.
- Soporte de tool calling no confirmado: aunque el modelo se post-entrena para agentes, la informacion disponible no detalla el formato de function calling ni su fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rav3ndust/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Blog de lanzamiento de LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Consola/API de Liquid AI: https://console.liquid.ai/dashboard
- Coleccion de la familia LFM3: https://huggingface.co/collections/LiquidAI/lfm3
- Paper de referencia (arxiv:2612.00514): https://arxiv.org/abs/2612.00514
