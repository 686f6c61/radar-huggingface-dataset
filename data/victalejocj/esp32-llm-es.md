# victalejocj/esp32-llm-es

## Resumen

esp32-llm-es es un modelo de lenguaje de 2,5 millones de parámetros entrenado por victalejocj para generar cuentos infantiles cortos en español y ejecutarse íntegramente en un ESP32 clásico (240 MHz, 520 KB de SRAM, sin PSRAM). Forma parte del proyecto esp32-llm y es compatible con el formato legacy de llama2.c, lo que permite su despliegue tanto en PC como en microcontroladores.

El modelo emplea una arquitectura transformer tipo Llama con 6 capas, dimensión 192, atención con GQA (8 cabezas de consulta y 2 de clave/valor) y FFN SwiGLU de dimensión 448. Su contexto es de 256 tokens y el vocabulario de 2048 tokens (BPE de SentencePiece con byte fallback). Se entrenó durante una época sobre 590 millones de tokens del dataset TinyStories traducido al español.

Su relevancia radica en demostrar que la inferencia de un LLM completo es viable en hardware de microcontrolador con presupuesto de memoria muy restringido: en la placa alcanza 9,0 tokens/s con pesos int8 leídos desde la flash, con salida idéntica byte a byte a la de la misma imagen int8 ejecutada en un PC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (compatible con llama2.c legacy) |
| Parametros totales | 2,50M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | fp32 (model.bin) e int8 por fila (imagen de firmware) |
| Idiomas soportados | Español (es) |
| Licencia | MIT |
| Formato de pesos | model.bin (llama2.c legacy, fp32), ckpt.pt (PyTorch), imagen int8 para ESP32 |
| Dimension | 192 |
| Capas | 6 |
| Cabezas de atencion / KV | 8 / 2 (GQA) |
| Dimension FFN (SwiGLU) | 448 |
| Vocabulario | 2048 (BPE de SentencePiece, byte fallback) |
| Embeddings | Compartidos con la salida |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only tipo Llama: 6 capas, dimensión de modelo 192, 8 cabezas de atención con 2 cabezas KV (GQA), FFN SwiGLU de dimensión 448 y embeddings compartidos entre entrada y salida. El vocabulario de 2048 tokens se construyó con SentencePiece BPE con byte fallback, lo que permite codificar cualquier byte de entrada. El formato de pesos sigue el esquema legacy de llama2.c.

El entrenamiento utilizó el dataset igorshilov/tinystories_spanish, con 2,12 millones de cuentos (TinyStories traducido al español) y 590 millones de tokens durante 1 época. Se usó AdamW con learning rate 1e-3, warmup de 1000 pasos y decaimiento coseno hasta 1e-4, betas (0,9, 0,95), weight decay 0,1 y clipping 1,0. El lote fue de 64 × 256 tokens durante 36.020 pasos en precisión mixta fp16, ejecutado en una NVIDIA T4 en Hugging Face Jobs durante 2,8 horas. El resultado fue una cross-entropy de validación de 1,527. El script de entrenamiento está publicado en el repositorio del proyecto.

## Capacidades

- Generación de texto en español: produce cuentos infantiles cortos al estilo de TinyStories.
- No sigue instrucciones ni mantiene conversaciones multi-turno.
- No dispone de razonamiento matemático, generación de código ni capacidades de visión o audio.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al español (los nombres propios del corpus conservan su forma en inglés).
- Ejecución determinista con decodificación greedy, con paridad byte a byte entre ESP32 y PC para la misma imagen int8.

## Casos de uso

- Generación de cuentos infantiles en dispositivos empotrados: el modelo puede generar historias breves de forma autónoma en un ESP32 sin conexión a red, con 256 tokens de contexto y 9,0 tokens/s, adecuado para juguetes interactivos o dispositivos educativos offline.
- Demostración educativa de inferencia de LLM en microcontroladores: sirve para enseñar el funcionamiento de un transformer completo (tokenización, atención, FFN, cuantización int8) en un entorno con 520 KB de SRAM.
- Prototipado de aplicaciones de texto en edge: permite validar pipelines de generación de texto en hardware de bajo consumo antes de migrar a modelos mayores.
- Generación de texto con requisitos estrictos de privacidad y offline: al ejecutarse localmente en la placa sin llamadas a servicios externos, el modelo es apto para escenarios sin conectividad.
- Investigación sobre cuantización y formatos de pesos: el par de archivos model.bin (fp32) y la imagen int8 permiten comparar fidelidad de cuantización con paridad exacta de salida.
- Fines de benchmarking de despliegue en microcontroladores: la métrica de 9,0 tokens/s en ESP32 clásico y la cross-entropy de validación de 1,527 permiten comparar configuraciones de firmware y cuantización.
- Generación de texto en aplicaciones de bajo presupuesto de memoria: con 2,5M de parámetros y pesos int8 en flash, puede integrarse en dispositivos con menos de 1 MB de RAM para tareas de texto muy acotadas.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| esp32-llm-es | text-generation | TinyStories en español (validación), igorshilov/tinystories_spanish | Cross-entropy de validación | 1,527 |

Datos declarados por el autor del modelo (no verificados). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato explícito; el modelo tiene 2,5M de parámetros, por lo que en fp32 ocupa del orden de decenas de megabytes y en int8 del orden de pocos megabytes, pero no se indica una cifra oficial en la información proporcionada.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA T4.
- Cabe en consumer GPU: sí, por el tamaño reducido del modelo, aunque no se indican modelos concretos.
- Opciones de despliegue: llama2.c en PC (./run model.bin -z tok.bin -t 0 -i "Había una vez"), firmware esp32-llm en ESP32 con tools/flash_model.sh para cuantizar a int8 por fila y grabar la imagen (2,58 MB) en la partición model.
- Latencia y throughput: 9,0 tokens/s en ESP32 clásico a 240 MHz con pesos int8 en flash; salida idéntica byte a byte a la imagen int8 en PC.
- Otros frameworks (vLLM, Ollama, TGI): no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esp32-llm-es | 2,50M | 256 tokens | Cross-entropy de validación 1,527 en TinyStories en español | MIT | Hugging Face (victalejocj/esp32-llm-es) |
| Modelos TinyStories originales (Karpathy et al.) | Del orden de 1M–33M (no disponible como dato en la información) | No disponible | No disponible | No disponible | No disponible |
| Alternativas comparables en español | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas oficiales con modelos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Solo escribe cuentos infantiles sencillos al estilo de TinyStories; no sigue instrucciones ni conoce hechos del mundo.
- Los cuentos fuente se tradujeron del inglés y conservan nombres en inglés (Lily, Tom, Max).
- Con 2,5M de parámetros repite frases y pierde coherencia en textos largos.
- Contexto muy limitado: 256 tokens.
- Vocabulario reducido de 2048 tokens.
- Riesgo de alucinación alto en cualquier tarea fuera del dominio de cuentos infantiles.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para tareas de producción generalistas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez del proyecto limitada.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para evaluar su rendimiento fuera de TinyStories.

## Enlaces

- Hugging Face: https://huggingface.co/victalejocj/esp32-llm-es
- Repositorio del proyecto: https://github.com/victalejo/esp32-llm
- Script de entrenamiento: https://github.com/victalejo/esp32-llm/blob/main/tools/train/llm_es.py
- Dataset: https://huggingface.co/datasets/igorshilov/tinystories_spanish
- llama2.c (Karpathy): https://github.com/karpathy/llama2.c
