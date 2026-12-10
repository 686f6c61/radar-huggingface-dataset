# suifei/MemGate-0.8B

## Resumen

MemGate-0.8B es un modelo especializado de 0,8 mil millones de parámetros desarrollado por el usuario suifei, obtenido mediante ajuste fino supervisado del modelo base Qwen/Qwen3.5-0.8B. No es un modelo de propósito general: actúa como controlador de memoria a largo plazo para agentes conversacionales. Dada una lista de memorias ya recuperadas y los turnos recientes de diálogo, el modelo emite operaciones JSON estrictas y compactas (ADD, UPDATE, DELETE o NOOP) que indican qué debe añadirse, modificarse, eliminarse o ignorarse en el almacén de memoria del agente.

El problema que resuelve es la contaminación de memoria en sistemas de agentes: los LLM generalistas tienden a generar JSON inválido, a inventar identificadores de destino o a almacenar información redundante o irrelevante. Según la model card, MemGate-0.8B eleva la tasa de JSON válido del 45,5 % al 100 % y la interceptación de operaciones NOOP del 35,4 % al 100 % sobre 200 muestras de validación reservadas, manteniendo una tasa de falsos negativos del 0,8 %.

Su relevancia práctica radica en el diseño para despliegue local: al ser un modelo pequeño, puede ejecutarse en CPU mediante llama.cpp como servidor MCP junto a un LLM principal sin consumir VRAM de GPU. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5; tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 (0,75 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (recomendado por el autor, ~850 MB de RAM); otros formatos no especificados |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,5 GB); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se somete a un ajuste fino orientado a una tarea única: la gestión de memoria de agentes. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO; únicamente se documenta la evaluación sobre 200 muestras de validación reservadas.

La innovación principal no es arquitectónica sino de formato de salida: el modelo está entrenado para producir exclusivamente JSON que cumple un esquema estricto con operaciones ADD, UPDATE, DELETE y NOOP, incluyendo identificadores `target_id` que deben referenciar memorias existentes. El autor indica que debe desactivarse el modo de razonamiento (parámetro `enable_thinking=False`) y usarse `temperature=0.0` para obtener la salida determinista esperada.

## Capacidades

- Extracción de operaciones de memoria en JSON estricto: genera objetos con operaciones ADD, UPDATE, DELETE y NOOP a partir de memorias recuperadas y turnos de diálogo recientes.
- Cumplimiento de esquema: según la model card, 100 % de JSON válido y 100 % de cumplimiento estricto del esquema en el conjunto de validación.
- Interceptación de ruido: detecta cuándo no procede ninguna operación (NOOP) y evita escribir memorias redundantes o irrelevantes.
- Referenciación de memorias existentes: genera `target_id` para UPDATE y DELETE sin inventar identificadores (tasa de alucinación de `target_id` del 0 % reportada).
- Integración como servidor MCP: pensado para ejecutarse junto a un LLM principal como servicio auxiliar de memoria.
- Multilingüe limitado: chino e inglés.
- No dispone de visión, audio ni tool calling general; su función es exclusivamente la gestión de memoria.

## Casos de uso

- Agentes conversacionales de larga duración: el modelo decide qué hechos del usuario merecen persistir en la memoria a largo plazo y cuáles actualizar o eliminar, manteniendo el almacén limpio entre sesiones.
- Servidor MCP local en estaciones de trabajo sin GPU: al ejecutarse en CPU con llama.cpp (Q8_0, ~850 MB de RAM), puede acompañar a un LLM principal servido en GPU sin competir por VRAM.
- Sistemas de atención al cliente con memoria de cliente: permite recordar preferencias e historial entre conversaciones y descartar información efímera mediante NOOP.
- Deduplicación y consolidación de memorias: ante memorias recuperadas redundantes, el modelo emite UPDATE en lugar de ADD, reduciendo el crecimiento descontrolado del almacén.
- Pipelines de agentes multi-turno: como paso previo a la escritura en una base de datos vectorial o relacional, valida y estructura las operaciones de memoria en JSON consumible por código.
- Investigación sobre gestión de memoria en agentes: modelo pequeño y de licencia permisiva para experimentar con políticas de memoria sin coste elevado de cómputo.
- Prototipado rápido de asistentes personales: integración en aplicaciones de escritorio o embebidas donde el presupuesto de recursos es reducido.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 200 muestras de validación reservadas:

| Metrica | Qwen3.5-0.8B (base) | MemGate-0.8B |
|---|---|---|
| Tasa de JSON valido | 45,5 % | 100,0 % |
| Cumplimiento estricto de esquema | 45,5 % | 100,0 % |
| Tasa de `target_id` alucinado | 0,5 % | 0,0 % |
| Interceptacion NOOP (anti-contaminacion) | 35,4 % | 100,0 % |
| Falsos negativos (tasa de omision) | 3,3 % | 0,8 % |
| F1 de `target_id` en UPDATE/DELETE | 31,0 % | 73,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP16 (0,75 B de parámetros); con cuantización Q8_0 en CPU, aproximadamente 850 MB de RAM según el autor.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM puede alojarlo; también funciona en CPU sin GPU.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp / llama-server (recomendado por el autor, Q8_0), vLLM, transformers.
- Latencia y throughput estimados: no disponibles. El tamaño reducido sugiere latencias bajas en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| MemGate-0.8B | 0,75 B | no disponible | Control de memoria de agentes (JSON estricto) | Apache 2.0 |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | LLM de proposito general | no disponible |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32 768 tokens (referencia de la familia) | LLM de proposito general | Apache 2.0 |

No se dispone de datos de benchmarks comparativos con alternativas especializadas en gestión de memoria; la comparación directa más fiable es con su propio modelo base, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Modelo de tarea única: no está diseñado para generación de texto general, razonamiento abierto ni tool calling; su uso fuera del control de memoria producirá resultados pobres.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Los benchmarks proceden exclusivamente del autor sobre 200 muestras de validación; no hay validación independiente ni evaluación en dominios distintos al de entrenamiento.
- Requiere configuración específica (`enable_thinking=False`, `temperature=0.0`); desviarse de ella puede degradar el cumplimiento del esquema.
- La F1 de `target_id` en UPDATE/DELETE es del 73,4 %, lo que implica errores en aproximadamente una de cada cuatro referencias a memorias existentes; conviene validar los identificadores en el código de integración.
- Riesgo de alucinación de contenido en los campos de memoria generados: el JSON puede ser válido y contener hechos incorrectos extraídos del diálogo.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna por parte del autor.
- Sin descargas ni validación de la comunidad en el momento de la consulta (0 descargas, 0 likes); madurez del modelo no contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suifei/MemGate-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp (servidor CPU recomendado): https://github.com/ggml-org/llama.cpp
- vLLM: https://github.com/vllm-project/vllm
- Especificación MCP (Model Context Protocol): https://modelcontextprotocol.io
