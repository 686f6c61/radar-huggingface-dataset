# Scrya/parakeet-tdt_ctc-110m-singlish-v1

## Resumen

Parakeet-tdt_ctc-110m-singlish-v1 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Scrya, un ajuste fino del checkpoint Parakeet-TDT-CTC-110M de NVIDIA. Está especializado en inglés de Singapur (singlish) en entornos de reunión y sala de oficina, y se distribuye bajo licencia CC-BY-4.0. Con 114 millones de parámetros, es aproximadamente cinco veces más pequeño que el modelo hermano de Scrya basado en la variante de 0,6B, a costa de un error adicional de en torno a una palabra por cada cien en los conjuntos de conversación del corpus NSC.

El modelo parte de la arquitectura híbrida de NVIDIA, que combina un encoder compartido con dos cabezas de salida: un transductor TDT (Token-and-Duration Transducer) y una cabeza CTC. NeMo emplea por defecto la cabeza TDT, que es la que produce todas las métricas publicadas. El ajuste fino se realizó sobre 1.562 horas de audio en inglés de Singapur procedentes de seis partes del IMDA National Speech Corpus (NSC), con datos orientados a conversación de sala de reuniones, ruido de oficina y hablantes de fondo añadidos.

Su relevancia actual reside en la combinación de tamaño reducido (459 MB en fp32), salida con puntuación y mayúsculas, y buen rendimiento en un dominio lingüístico específico y poco cubierto por los modelos ASR generalistas. La existencia de conversiones GGUF para NeMo-Speech.cpp facilita el despliegue en entornos sin GPU o con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder compartido con dos cabezas: transductor TDT y CTC (Parakeet-TDT-CTC) |
| Parametros totales | 114 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | fp32 (checkpoint NeMo); f16 y q8_0 (GGUF para NeMo-Speech.cpp) |
| Idiomas soportados | Inglés (inglés de Singapur / singlish) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo checkpoint (.nemo, fp32); GGUF (f16 y q8_0 en repositorios separados) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet-TDT-CTC de NVIDIA: un encoder convolucional y transformer compartido que alimenta dos cabezas de decodificación, un transductor TDT y una cabeza CTC. La cabeza TDT es la recomendada por el autor, ya que la CTC comete 0,7 errores más por cada 100 palabras en los conjuntos de conversación y 7 más en la Parte 2 del NSC. El ajuste fino se realizó sobre 1.562 horas de audio en inglés de Singapur extraídas de seis partes del IMDA National Speech Corpus (NSC). La selección de datos y los hiperparámetros se orientaron a habla de sala de reuniones: la mayor parte del material es conversacional y se aumentó el audio con ruido de oficina y hablantes de fondo. También se incluyó la Parte 2 del NSC, donde los hablantes leen frases repletas de nombres, comidas, lugares y marcas de Singapur.

Una innovación destacable es la modificación del valor `decoding.greedy.max_symbols`, fijado en 3 en lugar de los 10 del modelo base, para limitar cuántos tokens puede escribir el decodificador en un solo fotograma de audio y evitar repeticiones de las últimas palabras del clip, un problema frecuente en modelos ajustados. El autor verificó la integridad del checkpoint: los 707 tensores del modelo restaurado coinciden con los pesos ajustados y NeMo generó exactamente el mismo texto que el código de entrenamiento en 198 de 198 clips de prueba.

## Capacidades

- Reconocimiento automático del habla en inglés de Singapur, con especial énfasis en habla conversacional de sala de reuniones.
- Salida con puntuación y mayúsculas.
- Normalización numérica: escribe los números como palabras ("twenty five" en lugar de "25"); su vocabulario no contiene dígitos.
- Dos modos de decodificación: cabeza TDT (por defecto, más precisa) y cabeza CTC (más rápida, con más errores), seleccionable mediante `model.change_decoding_strategy(decoder_type="ctc")`.
- Manejo de ruido de oficina y hablantes de fondo, gracias al aumento de datos aplicado durante el ajuste.
- Cobertura de vocabulario local de Singapur: nombres, comidas, lugares y marcas presentes en la Parte 2 del NSC.
- No soporta tool calling, agentes, visión, audio de entrada más allá de la transcripción ni capacidades multilingües fuera del inglés.

## Casos de uso

- Transcripción de reuniones en Singapur: el modelo está entrenado específicamente con conversación de sala de reuniones y ruido de oficina, por lo que es adecuado para actas automáticas de reuniones con hablantes de singlish.
- Subtitulado de contenido local: genera texto puntuado y con mayúsculas directamente, lo que reduce el postprocesado para subtítulos de vídeo o audio en inglés de Singapur.
- Asistentes de voz para atención al cliente: al ser un modelo de 114M parámetros, puede ejecutarse en local o en servidores modestos para transcribir consultas de clientes en tiempo casi real.
- Procesamiento por lotes de archivos de audio: el tamaño reducido (459 MB en fp32) permite desplegar múltiples instancias en una sola máquina para transcribir grandes volúmenes de grabaciones.
- Despliegue en el borde o en CPU: las conversiones GGUF f16 y q8_0 para NeMo-Speech.cpp permiten ejecutar el modelo en entornos sin GPU, útil para dispositivos locales de transcripción.
- Investigación en ASR de variedades del inglés: sirve como punto de partida para estudiar el ajuste de modelos Parakeet a dialectos y acentos específicos con presupuestos de cómputo pequeños.
- Anotación de corpus de habla de Singapur: su vocabulario adaptado a nombres, comidas y lugares locales lo hace útil para preanotar grabaciones del NSC y acelerar la creación de datasets.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre el IMDA National Speech Corpus:

| Conjunto de prueba | Metrica | Valor |
|---|---|---|
| NSC Part 2 (test) | WER normalizado | 9,65 |
| NSC Part 2 (test) | WER con formato (mayúsculas y puntuación) | 11,09 |
| NSC Part 3 SDM (test) | WER normalizado | 11,19 |
| NSC Part 3 Same Room (test) | WER normalizado | 10,53 |
| NSC Part 4 (test) | WER normalizado | 14,79 |
| NSC Part 5 (test) | WER normalizado | 6,70 |
| NSC Part 6.3 (test) | WER normalizado | 6,26 |

El autor indica que este modelo comete aproximadamente un error más por cada 100 palabras que Scrya/parakeet-tdt-0.6b-singlish-v2 en los conjuntos de conversación del NSC. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint fp32 ocupa 459 MB, por lo que en la práctica cualquier GPU con 2 GB o más puede alojarlo.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 114M parámetros.
- Opciones de despliegue: NVIDIA NeMo (nemo_toolkit 2.7.3 verificado por el autor) para el checkpoint .nemo; NeMo-Speech.cpp para los GGUF f16 y q8_0.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | WER en conversacion NSC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scrya/parakeet-tdt_ctc-110m-singlish-v1 | 114M | Singlish, salas de reunion | ~1 error mas por 100 palabras que el 0.6B | CC-BY-4.0 | Hugging Face (NeMo y GGUF) |
| Scrya/parakeet-tdt-0.6b-singlish-v2 | ~600M | Singlish | Referencia del autor, menor WER | No disponible en la informacion | Hugging Face |
| nvidia/parakeet-tdt_ctc-110m | 110M | Ingles general (modelo base) | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Especializado en inglés de Singapur: su rendimiento fuera de esa variedad del inglés no está documentado y probablemente sea inferior al de modelos generalistas.
- No soporta otros idiomas; la model card declara únicamente `en`.
- El vocabulario no contiene dígitos: los números se escriben como palabras, lo que puede requerir postprocesado si se necesitan cifras.
- La cabeza CTC presenta más errores que la TDT (0,7 más por 100 palabras en conversación y 7 más en la Parte 2); se recomienda usar la TDT.
- Riesgo de repeticiones de las últimas palabras si se eleva `decoding.greedy.max_symbols` por encima de 3.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validación por la comunidad es todavía inexistente.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos exactos y las condiciones del modelo base de NVIDIA.
- Al ser un modelo ASR, no genera texto libre ni razona; no debe emplearse para tareas de lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Modelo hermano de mayor tamano: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v2
- GGUF f16: https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1-nemo-speech-cpp-f16
- GGUF q8_0: https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1-nemo-speech-cpp-q8_0
- Repositorio NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
