# Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

Esta ficha describe `Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8`, una cuantización del modelo `ibm-granite/granite-3.3-8b-instruct` de IBM, publicada por Xylolabs. No es un modelo nuevo entrenado desde cero, sino una conversión de los pesos originales a un formato de precisión reducida (block floating point de 8 bits, `bfloat8_b`) empaquetado en tiles Tensix, pensado para ejecutarse sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante la pila de software `tt-metal`/`ttnn` y el runtime `tensix-runner`.

El modelo base es un transformer decoder-only de 8.000 millones de parámetros, orientado a instrucciones y conversación (instruct), con licencia Apache 2.0. La contribución de Xylolabs es exclusivamente de despliegue: cuantiza las capas de atención y MLP a `bfloat8_b`, mantiene el resto en bf16 y almacena los pesos como bytes de tiles Tensix, de modo que se cargan directamente en la NPU sin conversión en tiempo de ejecución. El repo ocupa 9,3 GB.

La relevancia es práctica: permite ejecutar un modelo de 8B en hardware de Tenstorrent con una degradación de calidad medida muy baja (KL media de 0,00262 frente a BF16 sobre 15.840 posiciones de texto en inglés y coreano) y con un rendimiento de decodificación de 26,6 tok/s en un chip Blackhole. Es una pieza útil para quien quiera evaluar inferencia de LLM en NPUs de Tenstorrent en lugar de GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base granite-3.3-8b-instruct); pesos cuantizados en block floating point `bfloat8_b` empaquetados en tiles Tensix |
| Parametros totales | 8.000 millones (según el nombre del modelo base; el recuento no está verificado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantizacion | BFP8: atención y MLP en `bfloat8_b`, resto en bf16; almacenamiento en tiles Tensix (`tensix_pack.json`, `quant4.json`) |
| Idiomas soportados | No disponible de forma explícita; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Bytes de tiles Tensix empaquetados (`bfp8-packed/`), no safetensors estándar pese al tag; se pueden desempaquetar a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo no se ha entrenado; es una cuantización post-entrenamiento del checkpoint `ibm-granite/granite-3.3-8b-instruct`. La arquitectura subyacente es la del modelo base de IBM (transformer decoder-only con atención estándar), sobre la que Xylolabs aplica una cuantización de tipo block floating point a 8 bits en las capas de atención y MLP, dejando el resto de componentes en bf16. Los pesos se almacenan como bytes de tiles Tensix, un formato específico de la NPU que evita transformaciones en el momento de la carga.

La innovación técnica está en el empaquetado y en la validación de la pérdida de precisión: la divergencia KL media frente a BF16 es de 0,00262, calculada sobre 15.840 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, tanto en texto plano como con la plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. Además, la model card indica que en dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos y que las capas 0, 20 y 39 presentan un PCC de al menos 0,99997. No se documenta en esta información ningún proceso de RLHF, DPO ni datos de entrenamiento propios, ya que corresponden al modelo base.

## Capacidades

- Generación de texto e instrucciones en inglés (capacidad heredada del modelo base granite-3.3-8b-instruct).
- Razonamiento y respuesta conversacional con plantilla de chat (la evaluación KL incluye el formato de chat).
- Capacidades multilingües: la validación cubre inglés y coreano; el resto de idiomas no está documentado en esta ficha.
- Ejecución en NPU Tensix (Wormhole y Blackhole) mediante `tensix-runner`, con decodificación trazada.
- Desempaquetado a bf16 para su uso en Transformers con `tensix_bfp.packed`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; deben consultarse en la model card del modelo base.

## Casos de uso

- Evaluación de hardware Tenstorrent: desplegar un LLM de 8B en un chip Blackhole o Wormhole para medir latencia y throughput reales (prefill de 4.133 tok/s y decodificación de 26,6 tok/s en Blackhole) antes de comprometerse con una infraestructura NPU.
- Inferencia de bajo consumo: con 65,2 W de potencia de decodificación en Blackhole, es adecuado para entornos donde el consumo energético es un criterio prioritario frente a la GPU.
- Servicio de chat interno: usar la plantilla de chat del modelo base para asistentes conversacionales en inglés, aprovechando que la cuantización mantiene la calidad en formato de chat según la métrica KL.
- Prototipado en entornos sin GPU: equipos que ya disponen de tarjetas Tenstorrent pueden ejecutar generación de texto sin depender de CUDA.
- Validación de pipelines de cuantización: servir como referencia para comparar la pérdida de calidad de BFP8 frente a BF16 y Q4_K_M en un modelo instruct conocido.
- Desempaquetado y uso en Transformers: convertir `bfp8-packed/` a bf16 con `tensix_bfp.packed` para reproducir resultados en CPU/GPU y comparar con la ejecución en NPU.
- Investigación en formatos block floating point: estudiar el comportamiento de `bfloat8_b` en atención y MLP sobre un checkpoint estándar de 8B.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificación trazada sin MTP, relojes de fábrica, media de 3 ejecuciones):

| Metrica | Valor |
|---|---|
| Prefill pp512 (tok/s) | 4.133 |
| Primer token con prompt de 512 tokens (ms) | 123,9 |
| Decodificación tg128 (tok/s) | 26,6 |
| Decodificación a profundidad 4096 (tok/s) | 26,3 |
| Potencia de decodificación (W) | 65,2 |

Calidad de la cuantización:

| Metrica | Valor |
|---|---|
| Tamano empaquetado (GB) | 9,277 |
| KL media frente a BF16 | 0,00262 |
| Posiciones evaluadas para KL | 15.840 (WikiText-2 test y Wikipedia en coreano, plano y con plantilla de chat) |
| PCC por capa (0, 20, 39) | ≥ 0,99997 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole (por ejemplo, un chip de una placa p300c / TT-QuietBox 2).
- Software: `tensix-runner` versión `e4361257` o posterior, sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- Almacenamiento: 9,3 GB para la carpeta `bfp8-packed/`.
- VRAM: no aplica en el sentido convencional; los pesos se cargan en la memoria de la NPU. No se dispone de cifra de memoria de dispositivo requerida en la información proporcionada.
- GPU de consumo: no es un formato para GPU; para ejecutarlo en GPU habría que desempaquetar a bf16 (aproximadamente 16 GB en bf16, estimación orientativa no confirmada en la información).
- Opciones de despliegue: `tensix-runner` (nativo) o desempaquetado a bf16 para Transformers; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (123,9 ms hasta el primer token con prompt de 512 tokens; 26,6 tok/s de decodificación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Calidad medida |
|---|---|---|---|---|---|
| Xylolabs granite-3.3-8b BFP8 (esta ficha) | 8B | No disponible | Tiles Tensix, NPU Tenstorrent | Apache 2.0 | KL 0,00262 frente a BF16 |
| ibm-granite/granite-3.3-8b-instruct | 8B | No disponible | safetensors, GPU/CPU | Apache 2.0 | Referencia BF16 |
| Referencia Q4_K_M citada en la model card | 8B (mismo base) | No disponible | Cuantización de 4 bits | Apache 2.0 (heredada) | Límite de KL: 1,5 veces la de esta cuantización |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con alternativas; la comparación disponible se limita a la pérdida de calidad frente a BF16 y al umbral Q4_K_M documentado por el autor.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base granite-3.3-8b-instruct, que no se detallan en esta información.
- Riesgo de alucinación propio de un LLM de 8B; la cuantización BFP8 añade una pérdida de precisión medida (KL 0,00262) que puede acumularse en generaciones largas.
- Dependencia fuerte de hardware y software: requiere NPUs Tenstorrent y una versión concreta de `tensix-runner`; no es portable a GPU sin desempaquetar.
- El formato de pesos no es safetensors estándar pese al tag del repo; las herramientas convencionales de Transformers no lo cargan directamente.
- Idiomas: la validación solo cubre inglés y coreano; el comportamiento en castellano no está verificado.
- Contexto máximo no documentado en esta ficha; debe consultarse en la model card del modelo base antes de usarlo en tareas de contexto largo.
- Uso comercial permitido por Apache 2.0, pero conviene revisar el `NOTICE` y la licencia del modelo base para obligaciones de atribución.
- El recuento de descargas (107) y la ausencia de likes indican una adopción muy limitada; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
