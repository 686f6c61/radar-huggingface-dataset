# victalejocj/esp32-llm-es-int4

## Resumen

`esp32-llm-es-int4` es la variante cuantizada a 4 bits de `esp32-llm-es`, un modelo de lenguaje de 2,5 millones de parámetros desarrollado por victalejocj que genera cuentos infantiles sencillos en español. Su particularidad es que está diseñado para ejecutarse íntegramente en un microcontrolador ESP32 clásico (240 MHz, 520 KB de SRAM, sin PSRAM), un entorno con restricciones extremas de memoria y cómputo. El modelo se ha ajustado mediante *quantization-aware training* (QAT) para que los pesos de 4 bits funcionen directamente en el firmware, sin necesidad de descomprimir a fp32 en tiempo de ejecución.

La relevancia de este modelo es fundamentalmente técnica y educativa: demuestra que es viable ejecutar inferencia de un transformer tipo Llama con generación de texto en un microcontrolador de bajo coste, con una imagen en flash de 1,44 MB y una velocidad de 13,9 tokens/s en placa. La versión int4 mejora a la int8 en velocidad (13,9 frente a 9,0 tokens/s) y reduce el tamaño en flash de 2,58 MB a 1,44 MB, a cambio de un incremento de pérdida de solo +0,041 respecto al modelo original en fp32.

El modelo está orientado exclusivamente a la generación de cuentos al estilo TinyStories en español y no está pensado para tareas generales de razonamiento, código o seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only), dimensión 192, 6 capas, 8 cabezas de atención y 2 de KV (GQA), FFN SwiGLU de 448 |
| Parametros totales | 2,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | int4 simétrico en [-7, 7] con una escala fp16 por grupo de 32 pesos (0,5625 bytes por peso); activaciones int8 por grupos en el firmware |
| Idiomas soportados | Español (es) |
| Licencia | MIT |
| Formato de pesos | `model.bin` (formato legacy de llama2.c, fp32 ajustado a la rejilla int4); `ckpt.pt` (checkpoint PyTorch); tokenizer en `tok.bin`, `tok.model`, `tok.vocab` |
| Vocabulario | BPE de 2048 tokens (SentencePiece con byte fallback) |
| Libreria | llama2.c |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only tipo Llama con dimensión de modelo 192, 6 capas, 8 cabezas de atención y 2 cabezas KV (GQA), FFN SwiGLU de dimensión intermedia 448, contexto de 256 tokens y vocabulario BPE de 2048 tokens entrenado con SentencePiece y byte fallback. El modelo base `esp32-llm-es` se ajustó con QAT desde el checkpoint original, simulando en el forward el redondeo int4 exacto del firmware mediante *straight-through estimator*.

El ajuste se realizó sobre el dataset `igorshilov/tinystories_spanish` durante 0,12 épocas (aproximadamente 71 millones de tokens), con AdamW, learning rate 2e-4 con warmup de 200 pasos y decaimiento coseno hasta 2e-5, lote de 64 × 256 tokens y 4.322 pasos totales. El entrenamiento se completó en 21 minutos sobre una NVIDIA T4 en Hugging Face Jobs. La cuantización int4 usa pesos simétricos en [-7, 7] con una escala fp16 por grupo de 32 pesos de una fila (0,5625 bytes por peso); se cuantizan todas las matrices, incluidos los embeddings compartidos con la salida, mientras que las normas permanecen en fp32. En el ESP32, la activación se cuantiza a int8 por grupos y el producto punto de cada grupo se ejecuta en ensamblador sobre la unidad MAC16.

## Capacidades

- Generación de texto en español orientada a cuentos infantiles sencillos al estilo TinyStories.
- Generación autoregresiva con decodificación greedy; la salida en placa es idéntica bit a bit a la de la misma imagen ejecutada en un PC.
- Ejecución en microcontrolador ESP32 clásico (240 MHz, 520 KB de SRAM, sin PSRAM) con 13,9 tokens/s.
- Compatibilidad con el formato de llama2.c (`model.bin` y `tok.bin`), lo que permite ejecutarlo también en PC con `./run model.bin -z tok.bin -t 0 -i "Había una vez"`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al español; los cuentos fuente se tradujeron del inglés y conservan nombres propios en inglés (Lily, Tom, Max).

## Casos de uso

- Demostración educativa de inferencia de un transformer en un microcontrolador: el modelo permite ilustrar en un aula o taller cómo un LLM de 2,5M de parámetros cabe en 520 KB de SRAM y genera texto a 13,9 tokens/s sobre un ESP32, con la imagen completa en 1,44 MB de flash.
- Juguete o dispositivo infantil de cuentos: integrado en un ESP32 con pantalla o altavoz, el modelo puede generar microcuentos a partir de un prompt fijo como "Había una vez", funcionando sin conexión a internet y con un consumo mínimo.
- Validación de pipelines de cuantización QAT: sirve como caso de estudio reproducible para evaluar cómo el *straight-through estimator* con escalas por grupo de 32 pesos recupera más de la mitad de la pérdida introducida por la cuantización a 4 bits (+0,041 frente a +0,088 sin ajuste).
- Benchmark de firmware y ensamblador para microcontroladores: el proyecto `esp32-llm` usa este modelo para medir el rendimiento del producto punto int4×int8 sobre la unidad MAC16 del ESP32 y comparar con implementaciones en C.
- Pruebas de paridad bit a bit entre placa y PC: al producir la misma salida la imagen en ESP32 y en PC, el modelo es útil para verificar la corrección de portes de firmware y de la emulación del redondeo int4.
- Prototipado de aplicaciones de texto en dispositivos de bajo coste: desarrolladores que quieran explorar generación de texto en hardware embebido sin PSRAM pueden usar este modelo como punto de partida y sustituirlo por uno mayor cuando migren a placas con más memoria.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Modelo / pesos | Pérdida (cross-entropy) | Diferencia frente a fp32 |
|---|---|---|
| fp32 (original) | 1,4057 | — |
| int8 por fila (versión int8 en placa) | 1,4062 | +0,0005 |
| int4 sin ajustar | 1,4935 | +0,088 |
| int4 con QAT (este modelo) | 1,4466 | +0,041 |

Evaluación sobre 500 cuentos de validación del dataset `igorshilov/tinystories_spanish` (123.392 tokens). El ajuste QAT recupera algo más de la mitad de la pérdida introducida al pasar a 4 bits. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento en hardware:

| Métrica | int8 | int4 (este modelo) |
|---|---|---|
| Velocidad en ESP32 | 9,0 tokens/s | 13,9 tokens/s |
| Tamano de imagen en flash | 2,58 MB | 1,44 MB |

## Requisitos de hardware

- VRAM para inferencia en GPU: no aplica en el caso de uso principal (microcontrolador). En PC, el modelo en fp32 ocupa del orden de decenas de MB, por lo que cabe en cualquier GPU consumer, CPU o incluso en memoria de un móvil.
- GPU recomendadas: no se requieren GPU para inferencia; el entrenamiento QAT se realizó en una NVIDIA T4.
- Cabe en GPU consumer: sí, con enorme margen (2,5M de parámetros).
- Hardware objetivo: ESP32 clásico (240 MHz, 520 KB de SRAM, sin PSRAM), con 1,44 MB de imagen en flash.
- Opciones de despliegue: firmware `esp32-llm` (`DTYPE=q4 tools/flash_model.sh model.bin tok.bin`) y `llama2.c` en PC (`./run model.bin -z tok.bin -t 0 -i "Había una vez"`), aunque en llama2.c corre en fp32 y no reproduce exactamente la salida int4.
- Latencia y throughput: 13,9 tokens/s en ESP32 con pesos int4; 9,0 tokens/s con la versión int8. No se dispone de cifras de throughput en PC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento |
|---|---|---|---|---|---|
| esp32-llm-es-int4 (este) | 2,5M | 256 | MIT | ESP32 clásico | 13,9 tokens/s en placa; pérdida 1,4466 |
| esp32-llm-es (int8) | 2,5M | 256 | MIT | ESP32 clásico | 9,0 tokens/s en placa; pérdida 1,4062 |
| esp32-llm-es (fp32) | 2,5M | 256 | MIT | PC / llama2.c | Pérdida 1,4057; imagen 2,58 MB en int8 |
| TinyStories (original, inglés) | ~1M–33M según variante | no disponible | no disponible | GPU / CPU | No disponible en la información proporcionada |

La comparativa se limita a las variantes del mismo proyecto, ya que no se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo escribe cuentos infantiles sencillos al estilo TinyStories; no sigue instrucciones ni conoce hechos del mundo.
- Los cuentos fuente se tradujeron del inglés y conservan nombres propios en inglés (Lily, Tom, Max).
- Con 2,5M de parámetros repite frases y pierde coherencia en textos largos.
- La versión int4 es algo peor en calidad que la int8 (+0,041 de pérdida de cross-entropy).
- Contexto muy limitado (256 tokens), lo que restringe la longitud y consistencia de las generaciones.
- Riesgo de alucinación y de incoherencias gramaticales en prompts fuera del dominio de cuentos infantiles.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para producción en tareas generales.
- El resultado de benchmarks declarado por el autor está marcado como no verificado (`verified: false`).
- No se han publicado evaluaciones de sesgos ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/victalejocj/esp32-llm-es-int4
- Modelo base: https://huggingface.co/victalejocj/esp32-llm-es
- Repositorio del firmware y herramientas: https://github.com/victalejo/esp32-llm
- Script de entrenamiento: https://github.com/victalejo/esp32-llm/blob/main/tools/train/llm_es.py
- Dataset: https://huggingface.co/datasets/igorshilov/tinystories_spanish
- llama2.c: https://github.com/karpathy/llama2.c
