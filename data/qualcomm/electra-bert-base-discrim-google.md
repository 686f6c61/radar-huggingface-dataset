# qualcomm/Electra-Bert-Base-Discrim-Google

## Resumen

Electra-Bert-Base-Discrim-Google es un paquete de pesos pre-exportados del discriminador ELECTRA-Base original de Google, publicado por Qualcomm dentro de su catálogo Qualcomm AI Hub Models. No se trata de un modelo nuevo: es el checkpoint `google/electra-base-discriminator` (109 M de parámetros) recompilado y optimizado para ejecutarse en la NPU de chipsets Snapdragon y Dragonwing mediante QAIRT, ONNX Runtime, QNN_DLC y TFLite.

El modelo resuelve la tarea de representación de texto y detección de tokens sustituidos (replaced token detection), una alternativa al enmascaramiento clásico de BERT que entrena al discriminador a identificar qué tokens de una secuencia han sido generados artificialmente. Es relevante ahora porque permite desplegar un backbone transformer de 109 M de parámetros en dispositivos móviles y de borde con latencias de 5 a 25 ms por inferencia sobre NPU, sin depender de la nube.

La ficha se centra en el artefacto tal como lo distribuye Qualcomm: pesos en formato PyTorch/ONNX/QNN_DLC/TFLite, ventana de entrada fija de 1x384 tokens y licencia Apache 2.0. Aunque la model card lo etiqueta como `text-generation`, su uso real es como backbone de clasificación y extracción de características, no como modelo generativo autorregresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ELECTRA discriminator, base) |
| Parametros totales | 109 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (resolucion de entrada 1x384) |
| Tipos de cuantizacion | float (los assets publicados son float; no se listan variantes int8/int16) |
| Idiomas soportados | no disponible (entrenamiento original en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

El modelo es el discriminador de ELECTRA-Base: un transformer encoder de 12 capas, dimensión oculta 768 y 12 cabezas de atención, con 109 M de parámetros. ELECTRA (Efficiently Learning an Encoder that Classifies Token Replacements Accurately, arXiv:2003.10555) sustituye la tarea de masked language modeling por replaced token detection: un generador pequeño propone tokens plausibles en posiciones enmascaradas y el discriminador aprende a clasificar cada token como original o sustituido. Esta señal de entrenamiento densa (supervisión en todas las posiciones, no solo en las enmascaradas) permite igualar a BERT con menos cómputo.

Qualcomm no ha reentrenado el modelo: parte del checkpoint `google/electra-base-discriminator` y lo compila con Qualcomm AI Hub Workbench para distintos runtimes (ONNX, QNN_DLC, TFLite) y chipsets. No se documentan en la información disponible detalles adicionales sobre el dataset de preentrenamiento, el uso de RLHF/DPO ni innovaciones de decodificación, ya que el artefacto es de despliegue y no de investigación.

## Capacidades

- Extracción de representaciones contextuales de texto (embeddings por token y por secuencia) para tareas downstream.
- Detección de tokens anómalos o artificialmente modificados (replaced token detection), útil para identificar texto manipulado.
- Clasificación de secuencias mediante fine-tuning de la cabeza correspondiente.
- Backbone para NLP en dispositivos de borde: el paquete está optimizado para NPU de Qualcomm.
- Ejecución en ONNX Runtime, QNN_DLC y TFLite con precisión float.
- No soporta generación de texto autorregresiva pese a la etiqueta `text-generation` del pipeline.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Clasificación de texto en el dispositivo: fine-tuning de una cabeza de clasificación sobre el backbone para moderación de contenido o enrutado de intenciones en apps móviles, con latencias de 5-25 ms en NPU Snapdragon.
- Detección de texto manipulado o generado artificialmente: el discriminador está entrenado precisamente para señalar tokens sustituidos, lo que permite construir un detector de ediciones en contenidos de usuario.
- Extracción de características para búsqueda semántica en el borde: generar embeddings de 768 dimensiones localmente para indexar notas o mensajes sin enviar datos a la nube.
- Etiquetado de entidades en pipelines offline: fine-tuning para NER sobre textos cortos (hasta 384 tokens) en dispositivos Dragonwing o Snapdragon para aplicaciones industriales o de campo.
- Filtrado previo en asistentes de voz o chat: usar el modelo como primera etapa de clasificación (spam, intención, toxicidad) antes de invocar un LLM mayor, reduciendo coste y latencia.
- Validación de integridad de datos en el borde: comparar representaciones de un texto recibido frente a una referencia para detectar alteraciones en canales de mensajería.
- Prototipado de modelos NLP con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, cumple escenarios donde el texto no puede salir del terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (GLUE, MMLU, etc.) en la información disponible. La model card solo reporta métricas de rendimiento de inferencia por chipset con runtime ONNX en precisión float:

| Chipset | Runtime | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | 5,252 | 0 - 267 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | 5,961 | 0 - 269 | NPU |
| Snapdragon X2 Elite | ONNX | 6,698 | 1 - 1 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | 7,053 | 0 - 223 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | 8,044 | 0 - 267 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | 12,136 | 0 - 369 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | 17,168 | 0 - 226 | NPU |
| Snapdragon X Elite | ONNX | 17,958 | 213 - 213 | NPU |
| Dragonwing IQ-9075 | ONNX | 21,402 | 0 - 4 | NPU |
| Dragonwing IQ-8275 | ONNX | 22,476 | 0 - 4 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | 24,724 | 0 - 361 | NPU |
| QCS8450 | ONNX | 24,724 | 0 - 361 | NPU |

Los resultados con QNN_DLC son prácticamente idénticos (por ejemplo, 5,963 ms en Snapdragon 8 Elite Gen 5 For Galaxy y 18,17 ms en Snapdragon X Elite).

## Requisitos de hardware

- Tamaño del checkpoint en float: 417 MB (109 M de parámetros).
- Tamaño del repositorio completo con todos los assets exportados: 2,6 GB.
- Memoria pico en inferencia sobre NPU: entre 1 MB y 369 MB según el chipset y el runtime.
- Diseñado para NPU de Qualcomm: Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750 y QCS8450/QCS8550.
- No está pensado para GPU de servidor; no se documentan requisitos de VRAM para A100, H100 ni RTX 4090.
- Opciones de despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51, QNN_DLC (QAIRT 2.51) y TFLite (QAIRT 2.51). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 5,25-24,72 ms por inferencia en los chipsets listados, con entrada 1x384.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Electra-Bert-Base-Discrim-Google (Qualcomm) | 109 M | 384 tokens | Apache 2.0 | Hugging Face + Qualcomm AI Hub |
| google/electra-base-discriminator | 109 M | 512 tokens (configuración original) | Apache 2.0 | Hugging Face |
| BERT-Base (google-bert/bert-base-uncased) | 110 M | 512 tokens | Apache 2.0 | Hugging Face |
| DistilBERT base | 66 M | 512 tokens | Apache 2.0 | Hugging Face |

La diferencia clave frente al checkpoint original de Google es el empaquetado para NPU y la ventana fija de 384 tokens; el modelo base de Hugging Face permite hasta 512 tokens y se ejecuta en CPU/GPU estándar. No se dispone de comparativas de calidad en la información proporcionada.

## Limitaciones y advertencias

- La etiqueta `text-generation` del pipeline es engañosa: el modelo es un encoder discriminador, no un generador de texto.
- La longitud de contexto está fijada en 384 tokens en los assets exportados, inferior a los 512 tokens de la configuración original de ELECTRA-Base.
- No se documentan los idiomas soportados; el preentrenamiento original de ELECTRA es en inglés, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí el riesgo de clasificaciones erróneas en dominios alejados del corpus de preentrenamiento.
- Los sesgos del checkpoint original de Google se heredan sin mitigación documentada.
- La licencia Apache 2.0 permite uso comercial, pero Qualcomm no ofrece garantías sobre los assets compilados ni sobre su idoneidad para producción.
- Los binarios QNN_DLC y TFLite dependen de versiones concretas de QAIRT (2.51) y ONNX Runtime (1.30.0); versiones distintas pueden requerir reexportación.
- La información de la model card está truncada en el apartado de rendimiento (la tabla de QNN_DLC no aparece completa).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/Electra-Bert-Base-Discrim-Google
- Página en Qualcomm AI Hub: https://aihub.qualcomm.com/models/electra_bert_base_discrim_google
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/electra_bert_base_discrim_google
- Implementación original de ELECTRA: https://github.com/google-research/electra/
- Paper ELECTRA (arXiv:2003.10555): https://arxiv.org/abs/2003.10555
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Checkpoint original en Hugging Face: https://huggingface.co/google/electra-base-discriminator
