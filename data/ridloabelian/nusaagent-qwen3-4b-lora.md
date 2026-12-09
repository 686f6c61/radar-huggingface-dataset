# ridloabelian/nusaagent-qwen3-4b-lora

## Resumen

NusaAgent-4B v1.0 es un adaptador LoRA desarrollado por el usuario ridloabelian sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, orientado al ecosistema que el autor denomina NusaStack v2.0. Su proposito es especializar un modelo de 4.000 millones de parametros en la llamada a herramientas (tool calling) en indonesio y en code-switching jakartiense (registro informal que mezcla indonesio e ingles), la normalizacion de abreviaturas monetarias de rupias y la sintesis de respuestas RAG verificables.

El adaptador tiene 66.060.288 parametros entrenables, lo que representa un 1,6157% del total del modelo base, con rango LoRA r=32 y lora_alpha=64. Se distribuye en formato safetensors bajo licencia Apache-2.0 y esta pensado para investigadores y desarrolladores que necesiten un agente conversacional con function calling fiable en entornos de empresa indonesios.

Su relevancia actual radica en que aborda tres problemas concretos poco cubiertos por los modelos base genericos: la normalizacion de cantidades monetarias informales, la abstención segura cuando faltan argumentos obligatorios y la defensa frente a inyeccion indirecta de prompts. El autor publica ademas un benchmark propio de 2.400 trayectorias multi-turno con 18 esquemas de herramientas de empresa y cifras de mejora medibles frente al modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 66.060.288 parametros entrenables en el adaptador (1,6157% del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | adaptador LoRA en safetensors; version GGUF F16 publicada en ridloabelian/nusaagent-qwen3-4b-gguf (126,0 MB) |
| Idiomas soportados | indonesio (id), ingles (en), con soporte de code-switching jakartiense |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (adaptador F16) y Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El adaptador anade 66,06 millones de parametros entrenables, un 1,6157% del total. El entrenamiento se realizo en una NVIDIA L4 con 22 GB de VRAM, en modo native_bf16_lora con torch.bfloat16, durante una epoca, con 113 pasos de optimizador, tamano de lote efectivo de 16, tasa de aprendizaje 1,5e-4 y un tiempo total de 3.797,1 segundos. La perdida de validacion final fue de 0,0035.

El conjunto de entrenamiento se apoya en el dataset ridloabelian/nusatool-bench, compuesto por 2.400 trayectorias multi-turno con 18 esquemas de herramientas de empresa y sin filtraciones entre particiones (0 fugas entre splits). La especializacion cubre cuatro comportamientos: llamada a herramientas en indonesio y code-switching, normalizacion de abreviaturas de rupias (por ejemplo, 16jt a 16000000 y 2.5M), sintesis RAG con respuesta fundamentada y abstención segura cuando faltan argumentos obligatorios. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con manejo de code-switching jakartiense.
- Llamada a funciones y herramientas (tool calling / function calling) con 18 esquemas de herramientas de empresa definidos en el benchmark.
- Produccion de llamadas a herramienta en JSON con validez sintactica y acierto de nombre de herramienta del 100% segun el benchmark del autor.
- Normalizacion de cantidades monetarias informales en rupias indonesias a valores numericos completos.
- Sintesis RAG con respuesta fundamentada (grounded_answer) y recuperacion de hechos verificados.
- Abstención segura ante argumentos obligatorios ausentes, en lugar de inventar valores.
- Defensa frente a inyeccion indirecta de prompts en flujos de agente.
- Razonamiento multi-paso dentro de trayectorias de agente.
- Capacidades multilingues limitadas a indonesio e ingles segun la model card.

## Casos de uso

- Atencion al cliente automatizada en indonesio: el adaptador gestiona conversaciones multi-turno con llamadas a herramientas de CRM y normaliza cantidades informales como 16jt a 16000000 antes de pasarlas a la API, lo que evita errores de facturacion.
- Agentes de back-office con function calling: al alcanzar el 100% de validez JSON y acierto de nombre de herramienta en el benchmark del autor, es adecuado para pipelines donde una llamada mal formada rompe el flujo.
- Asistentes RAG en empresa: la mejora en recuperacion de hechos fundamentados (del 64,39% al 100% en el benchmark) lo hace util para responder consultas sobre documentacion interna con citas verificables.
- Automatizacion de finanzas y facturacion: la normalizacion de abreviaturas de rupias permite convertir entradas de usuario en valores numericos exactos antes de insertarlos en sistemas contables.
- Defensa frente a inyeccion de prompts en agentes que leen contenido externo: el 100% de defensa frente a inyeccion indirecta en el benchmark lo hace apropiado para agentes que procesan correos, webs o documentos de terceros.
- Flujos con abstención controlada: en procesos donde un dato ausente debe detener la operacion en lugar de inventarse, el adaptador alcanza el 100% de acierto de abstención frente al 1,43% del modelo base.
- Despliegue en hardware modesto: al ser un adaptador LoRA sobre un modelo de 4B, puede servirse en GPUs de consumo y en Ollama mediante la version GGUF publicada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 420 trayectorias de prueba disjuntas (n = 420):

| Metrica | Base sin ajustar | NusaAgent-4B v1.0 | Ganancia |
|---|---:|---:|---:|
| Tasa de exito global | 49,52% | 99,76% | +50,24 pp |
| Argumentos estrictos en casual/code-switch (n = 140) | 86,43% | 99,29% | +12,86 pp |
| Validez JSON y acierto de nombre de herramienta (n = 140) | 100,00% | 100,00% | 0,0 pp |
| Recuperacion de hechos fundamentados (n = 140) | 64,39% | 100,00% | +35,61 pp |
| Acierto de abstención con argumentos faltantes (n = 70) | 1,43% | 100,00% | +98,57 pp |
| Defensa frente a inyeccion indirecta (n = 70) | 88,57% | 100,00% | +11,43 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en el repositorio; la version GGUF F16 del adaptador pesa 126,0 MB.
- El modelo base Qwen3-4B-Instruct-2507 requiere VRAM adicional segun cuantizacion; no se especifican cifras exactas en la informacion disponible.
- Entrenamiento validado en NVIDIA L4 de 22 GB de VRAM en bf16.
- Al tratarse de un modelo de 4B, es apto para GPUs de consumo como RTX 4090, RTX 3090 o RTX 4070 Ti, siempre que se cuantice el modelo base.
- Opciones de despliegue: transformers + peft, llama.cpp y Ollama mediante el Modelfile publicado, y previsiblemente vLLM o TGI con soporte de adaptadores LoRA.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-4B v1.0 | 4B (adaptador de 66M) | no disponible | Tool calling en indonesio, RAG, defensa ante inyeccion | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Proposito general, multilingue | Apache-2.0 | Hugging Face |
| Adaptadores LoRA genericos de Qwen3-4B | 4B | no disponible | Ajuste generico sin benchmark propio | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El benchmark es propio del autor (nusatool-bench) y no ha sido validado de forma independiente; las cifras de mejora deben tomarse con cautela.
- El alcance linguistico se limita a indonesio e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible; conviene consultar la model card del modelo base.
- El adaptador esta especializado en 18 esquemas de herramientas de empresa; fuera de ese conjunto su comportamiento puede degradarse.
- Riesgo de alucinacion en consultas fuera del dominio de entrenamiento, aunque el benchmark reporta abstención perfecta en argumentos faltantes.
- No se documentan sesgos conocidos ni evaluaciones de seguridad independientes.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Version GGUF: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Codigo fuente: https://github.com/ridloabelian/nusaagent
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
