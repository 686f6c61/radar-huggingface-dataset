# XformAI-india/sarvam-1-xrt

## Resumen

sarvam-1-xrt es una conversión del modelo base sarvamai/sarvam-1 al formato `.xrt`, el formato de inferencia on-device de XformAI. El repositorio, publicado por XformAI-india, empaqueta los pesos originales en ficheros únicos que incluyen tokenizador y plantilla de chat, con distintas profundidades de cuantización (de 16 a 3 bits por peso) para ejecución en dispositivos móviles. No se ha reentrenado nada: los pesos son los publicados por Sarvam AI.

El modelo resuelve el problema de llevar un LLM de generación de texto multilingüe (10 idiomas de la India e inglés) a hardware sin GPU dedicada, mediante cuantización agresiva y un runtime específico. La ficha es relevante ahora porque demuestra una ruta práctica de despliegue on-device con ficheros de 1,3 a 5 GB y velocidades de 11 a 16 tokens/s en un MediaTek Dimensity 1200.

El tamaño exacto de parámetros y la longitud de contexto del modelo base no están disponibles en la información proporcionada; el repositorio ocupa 14,6 GB e incluye seis ficheros `.xrt`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base sarvamai/sarvam-1); detalles no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 16, 8, 6, 5, 4 y 3 bits por peso (el de 3 bits con calibración) |
| Idiomas soportados | 10 idiomas de la India e inglés |
| Licencia | sarvam-ai-research-license |
| Formato de pesos | `.xrt` (fichero único con tokenizador y plantilla de chat) |

Tamaños y velocidad de los ficheros publicados:

| Fichero | Bits por peso | Tamaño | Velocidad en teléfono |
|---|---|---|---|
| `sarvam-1-q16.xrt` | 16 | 5052 MB | no medida |
| `sarvam-1-q8.xrt` | 8 | 2531 MB | 11,4 tokens/s |
| `sarvam-1-q6.xrt` | 6 | 2212 MB | 11,6 tokens/s |
| `sarvam-1-q5.xrt` | 5 | 1896 MB | 11,6 tokens/s |
| `sarvam-1-q4.xrt` | 4 | 1581 MB | 15,3 tokens/s |
| `sarvam-1-q3.xrt` | 3 | 1300 MB | 16,3 tokens/s |

Las velocidades se midieron desde línea de comandos en un MediaTek Dimensity 1200, con cuatro hilos, en el procesador.

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base sarvamai/sarvam-1, un modelo de texto a texto (text in, text out) de generación de texto para 10 idiomas de la India e inglés. La model card no detalla la arquitectura interna del base (tipo de atención, número de capas, datos de entrenamiento, uso de RLHF o DPO), por lo que esos datos no están disponibles.

La conversión es puramente de formato y precisión: los pesos se toman del checkpoint publicado sin reentrenamiento y solo cambia el número de bits por peso. Según la model card, el pack de 16 bits elige el mismo token que `transformers` sobre los pesos publicados en 68 de 68 posiciones (diferencia máxima en la primera puntuación de 0,0001), y el tokenizador y la plantilla de chat producen los mismos tokens en 40 de 40 textos de prueba. El fichero de 3 bits se redondeó con calibración.

## Capacidades

- Generación de texto en 10 idiomas de la India e inglés.
- Modelo de completado (completion model), no de chat conversacional nativo; la plantilla de chat se incluye en el pack.
- Inferencia on-device en CPU sin GPU dedicada.
- Cuantización configurable según presupuesto de memoria y velocidad (de 16 a 3 bits).
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, visión, audio o modo de razonamiento extendido.

## Casos de uso

- Traducción y generación de texto en dispositivos móviles sin conexión: el pack de 4 bits (1581 MB) permite ejecutar el modelo en un teléfono de gama media con 15,3 tokens/s, útil para aplicaciones que necesitan procesamiento de texto en indio-inglés sin red.
- Dictado y reescritura de texto en apps de productividad offline: el modelo de completado puede sugerir continuaciones y correcciones en local, evitando enviar datos del usuario a la nube.
- Asistentes de texto embebidos en dispositivos IoT o terminales de campo: el pack de 3 bits (1300 MB) reduce el requisito de memoria a un rango factible para hardware con 2-4 GB de RAM.
- Procesamiento de formularios y documentos en kioscos o terminales de atención: el modelo puede generar resúmenes y respuestas en idiomas locales en escenarios con conectividad intermitente.
- Prototipado de aplicaciones multilingües: los desarrolladores pueden probar el modelo en un teléfono con el runtime XRT antes de decidir un despliegue en servidor, comparando ficheros de distinta precisión.
- Investigación sobre cuantización extrema: el repositorio ofrece una referencia con seis niveles de bits y datos de velocidad en hardware concreto, útil para estudiar el compromiso entre tamaño, calidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son las velocidades de generación en MediaTek Dimensity 1200 (procesador, cuatro hilos): 11,4 tokens/s con 8 bits, 11,6 con 6 y 5 bits, 15,3 con 4 bits y 16,3 con 3 bits. El fichero de 16 bits no se midió en el teléfono. No se proporcionan métricas de calidad (perplejidad, MMLU, etc.) por nivel de cuantización.

## Requisitos de hardware

- Memoria: de 1300 MB (3 bits) a 5052 MB (16 bits) de pesos; hay que sumar la memoria del runtime, del contexto y del tokenizador.
- GPU recomendadas: no aplica; el runtime XRT está orientado a CPU on-device. Las pruebas se hicieron en un SoC MediaTek Dimensity 1200.
- Cabe en dispositivo móvil: sí, los packs de 3 a 8 bits (1300-2531 MB) son aptos para teléfonos de gama media; el de 16 bits (5052 MB) requiere más memoria.
- Opciones de despliegue: runtime XRT de XformAI (formato `.xrt`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,4-16,3 tokens/s en Dimensity 1200 según cuantización; no hay datos de latencia por token ni de otros dispositivos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables con los que contrastar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Licencia: se aplica la licencia del checkpoint original (sarvam-ai-research-license, enlazada en sarvamai/sarvam-1). Es una licencia de investigación; hay que revisar sus términos antes de cualquier uso comercial.
- El modelo, como el original, escribe la marca de fin `</s>` como texto antes de detenerse; las aplicaciones deben filtrarla.
- Es un modelo de completado, no un asistente de chat; requiere adaptar la plantilla de chat y el formato de entrada.
- El fichero de 16 bits no se midió en el teléfono y su tamaño (5052 MB) puede exceder la memoria de muchos dispositivos móviles.
- La cuantización a 3 bits usa calibración y no hay métricas publicadas de degradación de calidad por nivel de bits.
- El repositorio figura como privado en la model card.
- No hay datos sobre sesgos, tasa de alucinación, longitud máxima de contexto ni cobertura real de cada idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- El runtime XRT es propietario de XformAI; la portabilidad a otros motores de inferencia no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/sarvam-1-xrt
- Modelo base: https://huggingface.co/sarvamai/sarvam-1
- Licencia: https://huggingface.co/sarvamai/sarvam-1/blob/main/LICENSE.md
