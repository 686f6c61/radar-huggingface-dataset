# SonoJot/sonojot-mobile-en-v1

## Resumen

SonoJot Mobile EN v1 es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por SonoJot, que parte del modelo base `ibm-granite/granite-speech-5.0-470m-turboctc` de IBM y lo afina para su despliegue en dispositivos con recursos limitados. Se distribuye en formato ONNX para ejecutarse con ONNX Runtime, con un encoder reducido a 8 capas de 131,03 MB que prioriza el consumo de memoria frente a variantes de mayor profundidad.

El modelo está pensado para portátiles, dispositivos móviles y CPUs de baja RAM, donde mantiene un pico de memoria de 637,53 MiB y velocidades de transcripción de hasta 101,74x en tiempo real sobre un Ryzen 9 9900X con 4 hilos. Incluye además un módulo empaquetado de posprocesado de texto denominado SmartFormat v6.4, orientado a la normalización segura de transcripciones sin mutaciones en números, negaciones o texto protegido.

Su relevancia actual radica en la combinación de licencia Apache 2.0, huella de memoria reducida y velocidad de inferencia en CPU, lo que facilita la integración de ASR local en aplicaciones de escritorio y móviles sin depender de servicios en la nube. El repositorio ocupa 0,2 GB y contiene 17 archivos, incluido un modelo de lenguaje de 5-gramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de 8 capas con cabeza CTC (derivado de granite-speech-5.0-470m-turboctc) |
| Parametros totales | 470M en el modelo base; no se detalla el recuento exacto tras el afinado y la reduccion a 8 capas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ all-80 (encoder `Granite-8L-Nano-P9-en-gptq-all80.onnx`); se mencionan candidatos Q2/Q4 de 16 capas descartados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ONNX Runtime); repo de 0,2 GB con 17 archivos, incluido LM de 5-gramas y SmartFormat v6.4 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `ibm-granite/granite-speech-5.0-470m-turboctc` de IBM, un encoder de habla de 470M de parámetros con cabeza CTC. SonoJot reduce el encoder a 8 capas (131,03 MB) y lo cuantiza con GPTQ en el fichero `Granite-8L-Nano-P9-en-gptq-all80.onnx`, eligiendo esta configuración sobre candidatos de 16 capas en Q2/Q4 porque mantiene el pico de memoria en 637,5 MiB frente a 992,1 MiB.

El pipeline combina el encoder ONNX con un modelo de lenguaje de 5-gramas y un módulo de posprocesado SmartFormat v6.4 (`format_head/`), que aplica normalización de formato con salvaguardas para no alterar números, negaciones ni texto protegido. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en inglés mediante decodificación CTC.
- Transcripción de audio con velocidad superior a tiempo real en CPU (hasta 101,74x en 4 hilos, 43,22x en 1 hilo).
- Posprocesado de formato integrado mediante SmartFormat v6.4, con 0 mutaciones en texto protegido, números y negaciones.
- Señalización de "Doubtful Words" mediante `review_v1.bin` (AP = 0,5137, cal_ratio = 0,782, precisión 0,5514 con corte 0,28).
- Ejecución local en ONNX Runtime (versión verificada 1.32.0) sin dependencia de GPU.
- Soporte de integración en la aplicación SonoJot 0.28.19 o superior (ruta `Route::BundledSmartFormatV6`).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Transcripción local en portátiles: el modelo procesa audio en CPU con un pico de 637,53 MiB, adecuado para aplicaciones de notas de voz o dictado que no pueden depender de la nube.
- Subtitulado y actas de reuniones en inglés: la velocidad de 101,74x en 4 hilos permite transcribir grabaciones de 60 s en menos de un segundo, con SmartFormat aplicando formato seguro sobre el texto.
- Aplicaciones móviles y dispositivos embebidos: el encoder de 131,03 MB y el formato ONNX encajan en dispositivos con RAM limitada donde no cabe un modelo de 16 capas.
- Revisión de transcripciones con incertidumbre: la señal Doubtful Words (`review_v1.bin`) permite marcar fragmentos de baja confianza para revisión humana en flujos de control de calidad.
- Dictado en herramientas de escritorio: integración mediante ONNX Runtime en aplicaciones de productividad que requieran privacidad de datos y funcionamiento sin conexión.
- Pipelines de accesibilidad: generación de subtítulos en tiempo real para contenido en inglés en equipos sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad CPU (4 hilos, 10 s) | 101,74x |
| Velocidad CPU (4 hilos, 60 s) | 107,55x |
| Velocidad CPU (1 hilo, 10 s) | 43,22x |
| Velocidad CPU (1 hilo, 60 s) | 42,14x |
| Pico de memoria (VmHWM, 4 hilos) | 637,53 MiB |
| Pico de memoria (VmHWM, 1 hilo) | 635,14 MiB |
| SmartFormat v6.4 (mutaciones protegidas/numericas/negacion) | 0 / 0 / 0 |
| Mejora WER con SmartFormat (reuniones privadas) | -0,031 pp |
| Doubtful Words (review_v1.bin) | AP = 0,5137, cal_ratio = 0,782, precision 0,28-cut = 0,5514 |

Entorno de medida: ORT 1.32.0, CPU `B_all_noarena`, Ryzen 9 9900X. No se han publicado resultados de benchmarks estándar (WER sobre LibriSpeech, Common Voice u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU con ONNX Runtime.
- Memoria RAM: pico de 637,53 MiB con 4 hilos y 635,14 MiB con 1 hilo.
- GPU recomendadas: no se especifican; el despliegue verificado es en CPU (Ryzen 9 9900X).
- Cabe en cualquier equipo con al menos ~700 MiB de RAM disponible para el proceso de inferencia.
- Opciones de despliegue: ONNX Runtime 1.32.0 (verificado) y la aplicación SonoJot 0.28.19 o superior; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 101,74x/107,55x en 4 hilos y 43,22x/42,14x en 1 hilo sobre Ryzen 9 9900X.
- Tamaño de descarga: 157,94 MB en 17 archivos (136,72 MB de ASR + LM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Mobile EN v1 | 470M en base; encoder 8 capas de 131,03 MB | No disponible | 101,74x en 4 hilos, pico 637,53 MiB | Apache 2.0 | Hugging Face (ONNX) |
| ibm-granite/granite-speech-5.0-470m-turboctc | 470M | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Candidatos 16 capas Q2/Q4 de SonoJot | No disponible | No disponible | Pico 992,1 MiB (descartados) | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay cobertura multilingüe documentada.
- No se han publicado métricas estándar de WER sobre corpus públicos, lo que dificulta comparar su precisión con alternativas.
- El modelo depende de la versión 0.28.19 o superior de SonoJot para la ruta `Route::BundledSmartFormatV6`; versiones anteriores pueden no cargar el módulo de formato.
- Los datos de rendimiento se han medido en un Ryzen 9 9900X; en CPUs más modestas las velocidades serán inferiores.
- El módulo SmartFormat v6.4 tiene salvaguardas verificadas (0 mutaciones), pero su efecto en WER es pequeño (-0,031 pp en reuniones privadas).
- La señal Doubtful Words tiene precisión moderada (0,5514 con corte 0,28), por lo que no debe usarse como filtro automático sin revisión.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Se recomienda verificar todos los archivos contra `SHA256SUMS` antes de la inferencia.
- No se especifican restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-mobile-en-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
