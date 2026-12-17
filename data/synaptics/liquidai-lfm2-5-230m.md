# Synaptics/LiquidAI-LFM2.5-230M

## Resumen

Synaptics/LiquidAI-LFM2.5-230M es una compilación del modelo de lenguaje LFM2.5-230M de Liquid AI, empaquetada por Synaptics para ejecutarse en la NPU Torq de los procesadores SL2610 de Synaptics (concretamente el SL2619). No es un modelo nuevo: es una redistribución con pesos compilados al formato VMFB del compilador Torq (basado en MLIR e IREE), pensada para despliegue en dispositivos edge con 2 GB de memoria. Incluye además una exportación ONNX de referencia para runtimes alternativos como onnxruntime.

El modelo subyacente es un transformer híbrido de 230 millones de parámetros que combina convoluciones cortas con atención de consultas agrupadas (GQA). Su tamaño reducido y su ventana de contexto de hasta 128 000 tokens lo hacen adecuado para tareas de selección de habilidades y descomposición de instrucciones en lenguaje natural en secuencias de llamadas a herramientas, que es el caso de uso que Synaptics destaca explícitamente.

La relevancia de esta ficha radica en que muestra un patrón creciente: modelos open source de Liquid AI portados a aceleradores específicos de silicio para IA en el borde. La licencia es la LFM Open License v1.0, con obligaciones de atribución y redistribución que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (`Lfm2ForCausalLM`): convolución corta híbrida + atención de consultas agrupadas (GQA) |
| Parametros totales | 230 M (según nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128 000 tokens |
| Tipos de cuantizacion | bf16 en NPU; exportación ONNX de referencia; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`license: other`) |
| Formato de pesos | VMFB (Torq NPU), ONNX, `token_embeddings.npy` (bf16), `config.json`, tokenizer JSON |
| Tamano oculto | 1024 |
| Capas | 14 |
| Cabezas de atencion | 16 (8 cabezas KV, GQA) |
| Tamano intermedio | 2560 |
| Vocabulario | 65 536 |
| Precision | bf16 en NPU |
| Plataforma objetivo | Synaptics SL2619, compilado con Torq |
| Tamano del repositorio | 4,1 GB |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-230M de Liquid AI, un transformer híbrido que alterna capas de convolución corta con capas de atención de consultas agrupadas (GQA). La configuración concreta es: tamaño oculto de 1024, 14 capas, 16 cabezas de atención con 8 cabezas KV, tamaño intermedio de 2560 y vocabulario de 65 536 tokens. La ventana de contexto alcanza hasta 128 000 tokens.

En esta compilación de Synaptics, el transformer se ejecuta en la NPU Torq en bf16 mientras que la tabla de embeddings de tokens se ejecuta en la CPU del host. El repositorio ofrece dos variantes equivalentes en pesos: un build monolítico (`model.vmfb`, 461 MB) que emite logits directamente, y un build dividido (`body.vmfb` de 327 MB + `lm_head.vmfb` de 134 MB) en el que el cuerpo del decodificador emite estados ocultos y la cabeza LM se aplica solo al muestrear; esto evita la proyección `[1024 → 65 536]` durante el prefill y reduce el time-to-first-token. Existe también `transformer_prefill.vmfb` (326 MB) con tamaño de lote 64 para prefill por lotes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en un modelo solo de texto (sin visión ni audio).
- Selección de habilidades y descomposición de instrucciones en lenguaje natural en secuencias de llamadas a herramientas, caso de uso destacado por el autor.
- Razonamiento multi-paso y soporte de agentes, según el uso previsto como capa de selección de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): no disponible.
- Tool calling / function calling: soportado implícitamente mediante la descomposición en llamadas a herramientas.
- Ejecución en NPU con precisión bf16 y embeddings en CPU.

## Casos de uso

- Selección de habilidades en asistentes embebidos: el modelo recibe una instrucción en lenguaje natural y la descompone en una secuencia de llamadas a herramientas; su tamaño de 230 M y su contexto de hasta 128 000 tokens permiten mantener el historial de la conversación y el catálogo de herramientas en el mismo prompt.
- Enrutamiento de intenciones en dispositivos IoT: en un SL2619 con 2 GB, el modelo clasifica la petición del usuario y decide qué servicio local invocar, con 7,5 inferencias por segundo a 1 GHz de reloj de NPU.
- Automatización de flujos en el borde sin conexión: al ejecutarse íntegramente en la NPU local, permite pipelines de agentes en dispositivos sin acceso a la nube, reduciendo la latencia de red y la exposición de datos.
- Preprocesado de comandos en robótica o electrodomésticos inteligentes: el modelo traduce órdenes ambiguas en llamadas estructuradas a APIs del dispositivo, aprovechando la ventana de contexto para incluir el estado actual del sistema.
- Prototipado con ONNX en otros runtimes: la exportación `onnx/model.onnx` (~952 MB) permite validar el comportamiento del modelo en onnxruntime antes de portarlo a la NPU Torq, útil en fases de desarrollo.
- Generación de texto de bajo coste en dispositivos con restricciones de memoria: con builds de 461 MB monolítico o 327 + 134 MB dividido, cabe en sistemas embebidos con 2 GB de RAM.
- Evaluación de TTFT en pipelines de prefill por lotes: la variante `transformer_prefill.vmfb` con lote 64 sirve para medir y optimizar el time-to-first-token en despliegues con prompts largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de inferencia en la plataforma SL2619:

| Plataforma | Modelo / Etapa | Entorno | Reloj NPU | Tiempo de inferencia | Inferencias/s |
|---|---|---|---|---|---|
| SL2619 2GB | LFM2.5-230M | Torq v2.0.0 | 1 GHz | TBD | 7,1 |
| SL2619 2GB | LFM2.5-230M | Torq v2.2.0 | 1 GHz | TBD | 7,5 |

## Requisitos de hardware

- VRAM/RAM estimada: el build monolítico ocupa 461 MB y el dividido 327 + 134 MB; con embeddings, tokenizer y configuración, el despliegue cabe holgadamente en los 2 GB del SL2619.
- GPU recomendadas: no aplica; el objetivo es la NPU Torq del Synaptics SL2619. Para ejecución en GPU no hay datos publicados.
- Cabe en GPU de consumo: no disponible; no se documenta ejecución en GPU.
- Opciones de despliegue: Torq Runtime (v2.0.0, v2.2.0, v2.2.1) incluido en Astra SDK `scarthgap_6.12_v2.4.0`; exportación ONNX para onnxruntime u otros runtimes.
- Latencia y throughput: 7,1 inferencias/s con Torq v2.0.0 y 7,5 inferencias/s con Torq v2.2.0 en SL2619 a 1 GHz; el tiempo de inferencia figura como TBD en la model card.
- Compiladores probados: Torq Compiler v2.0.0, v2.2.0 y v2.2.1.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo pertenece a la categoría de transformers pequeños (230 M) para edge, donde alternativas habituales son modelos de tamaño similar de otras familias; sin embargo, no hay resultados medidos que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Synaptics/LiquidAI-LFM2.5-230M | 230 M | 128 k | LFM Open License v1.0 | Hugging Face, compilado para NPU Torq |
| LiquidAI/LFM2.5-230M | 230 M | 128 k | LFM Open License v1.0 | Hugging Face (modelo base) |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 230 M, la fiabilidad en tareas abiertas es limitada y conviene restringir su uso a tareas estructuradas como la selección de herramientas.
- Limitaciones de contexto o idioma: la ventana de 128 000 tokens está documentada, pero no se especifican los idiomas soportados ni su calidad por idioma.
- Restricciones de licencia: LFM Open License v1.0 con obligaciones de atribución y redistribución (sección 4(c)); es necesario revisar el texto completo de `LICENSE` y `NOTICE` antes de uso comercial.
- Dependencia de hardware: los builds VMFB solo funcionan en la NPU Torq del SL2619; fuera de esa plataforma hay que recurrir a la exportación ONNX, cuyo rendimiento no está documentado.
- El tiempo de inferencia figura como TBD en las métricas del autor; solo se publican inferencias por segundo.
- Los embeddings se ejecutan en CPU, lo que introduce una dependencia del host y puede afectar al rendimiento global.
- El repositorio ocupa 4,1 GB por incluir múltiples builds y la exportación ONNX; no todos los ficheros son necesarios en un despliegue concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Synaptics/LiquidAI-LFM2.5-230M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Licencia: https://huggingface.co/Synaptics/LiquidAI-LFM2.5-230M/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/Synaptics/LiquidAI-LFM2.5-230M/blob/main/NOTICE
- Ejemplos Torq para LFM2.5-230M: https://github.com/synaptics-torq/torq-examples/tree/main/LiquidAI/LiquidAI-LFM2.5-230M
- README de ejemplos: https://github.com/synaptics-torq/torq-examples/blob/main/LiquidAI/LiquidAI-LFM2.5-230M/README.md
- Documentación del compilador Torq: https://synaptics-torq.github.io/torq-compiler/v/latest/
- Synaptics AI Developer Zone: https://developer.synaptics.com
- Synaptics Astra SDK: https://synaptics-astra.github.io/doc/v/latest/
- Portal de soporte Astra: https://synacsm.atlassian.net/servicedesk/customer/portal/543
- Línea de producto SL2610 y kit Machina: https://www.synaptics.com/products/embedded-processors/sl2610-product-line#devKit
- Serie Astra Machina: https://www.synaptics.com/products/embedded-processors/astra-machina-foundation-series
