# pavbar/cohere-transcribe-2.0-nano-coreml-int4

## Resumen

Cohere Transcribe 2.0 Nano para Core ML (INT4) es una conversión comunitaria del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario pavbar. El paquete empaqueta el codificador de audio y el decodificador de texto en formato Core ML con cuantización INT4 con signo en bloques de 32, lo que reduce el peso total de los dos paquetes a 308 MiB. El objetivo es ejecutar transcripción de voz local en Macs con Apple Silicon sin depender de servicios en la nube.

El modelo está pensado para clips cortos en inglés: el codificador admite hasta 800 tramas de características por clip y el decodificador hasta 48 tokens incluido el prompt, lo que en la práctica limita la entrada a fragmentos de menos de 8 segundos. La exportación omite las cabeceras de marcas de tiempo por palabra y de alineamiento forzado, y usa decodificación voraz procesando cada clip de forma independiente.

La relevancia de esta ficha es doble: por un lado documenta una opción de despliegue on-device para ASR en el ecosistema Apple, y por otro sirve de ejemplo de cuantización INT4 aplicada a un modelo de audio. La licencia Apache 2.0 del modelo base se mantiene en esta distribución, con un fichero NOTICE que detalla los cambios de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ASR Cohere Transcribe 2.0 Nano; codificador de audio y decodificador de texto exportados a Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 800 tramas de características de audio por clip; 48 tokens de decodificador incluido el prompt |
| Tipos de cuantizacion | INT4 con signo en bloques de 32 (pesos seleccionados); existe conversión FP16 del mismo autor |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquetes .mlpackage/.mlmodelc); tamano total 308 MiB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano más allá de su naturaleza de sistema de reconocimiento automático del habla con un codificador de audio y un decodificador de texto. Esta conversión concreta no aporta datos sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

Lo que sí está documentado es el proceso de conversión: se parte de la conversión FP16 a Core ML del mismo autor (referenciada por revisión de commit) y se aplica cuantización INT4 con signo en bloques de 32 sobre pesos seleccionados. La interfaz de entrada y salida se mantiene idéntica a la de la versión FP16, y la exportación usa decodificación voraz. Se han eliminado las cabeceras de marcas de tiempo por palabra y de alineamiento forzado, por lo que la salida es texto plano. La revisión del modelo base utilizada es `5c711e6`.

## Capacidades

- Transcripción de voz a texto en inglés para clips cortos (menos de 8 segundos según la model card).
- Procesamiento local en Apple Silicon mediante Core ML, usando el ajuste de CPU y GPU de Core ML.
- Entrada de audio mono en WAV a 16 kHz.
- Salida de texto plano, sin marcas de tiempo por palabra ni alineamiento forzado (cabeceras omitidas en la exportación).
- Decodificación voraz y procesamiento independiente de cada clip.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo thinking.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Dictado local en macOS: integrar el paquete Core ML en una aplicación de escritorio para transcribir notas de voz cortas sin enviar audio a servidores externos, aprovechando que el modelo corre en Apple Silicon con CPU y GPU.
- Subtitulado de clips breves en herramientas de edición: dividir el audio en fragmentos de menos de 8 segundos y transcribir cada uno de forma independiente, ya que el codificador admite hasta 800 tramas por clip.
- Prototipado de asistentes de voz en el ecosistema Apple: usar la conversión INT4 para validar pipelines de ASR en un Mac antes de escalar a una versión FP16 o a un despliegue en servidor.
- Automatización de transcripción de reuniones cortas: concatenar las transcripciones de segmentos sucesivos, teniendo en cuenta que no hay marcas de tiempo ni alineamiento forzado.
- Evaluación comparativa de cuantización: medir la pérdida de calidad de INT4 frente a la conversión FP16 del mismo autor usando el mismo conjunto de clips en inglés.
- Aplicaciones de accesibilidad offline: transcripción de comandos de voz cortos en un Mac sin conexión, con un peso total de 308 MiB que facilita su empaquetado dentro de la aplicación.
- Investigación en ASR on-device: usar el paquete como referencia para estudiar el impacto de la cuantización por bloques de 32 en modelos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU dedicada; el modelo está pensado para Apple Silicon y Core ML gestiona memoria unificada. El peso total de los paquetes es de 308 MiB, por lo que la huella de pesos es reducida.
- Hardware recomendado: Mac con Apple Silicon y macOS 15 o posterior, según la model card.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta conversión, que es específica de Core ML.
- Consumer GPU: no aplica; el destino es Apple Silicon, no GPUs de escritorio convencionales.
- Despliegue: Core ML con el ajuste de CPU y GPU; el ejemplo usa Python 3.12 y un entorno virtual con `requirements.txt`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| pavbar/cohere-transcribe-2.0-nano-coreml-int4 | no disponible | 800 tramas de audio; 48 tokens de decodificador | inglés | Apache 2.0 | Core ML, Apple Silicon |
| pavbar/cohere-transcribe-2.0-nano-coreml (FP16) | no disponible | misma interfaz que la versión INT4 | inglés | Apache 2.0 | Core ML, Apple Silicon |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | inglés | Apache 2.0 | pesos originales del modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no se documenta soporte de otros idiomas.
- Diseñado para clips cortos: el codificador acepta hasta 800 tramas y el decodificador hasta 48 tokens, lo que en la práctica limita la entrada a menos de 8 segundos; hay que dividir el audio más largo.
- La exportación omite las cabeceras de marcas de tiempo por palabra y de alineamiento forzado, por lo que no se pueden obtener timestamps a partir de este paquete.
- Decodificación voraz y procesamiento independiente por clip: no hay decodificación con haz ni contexto entre segmentos.
- Es una conversión comunitaria, no oficial de Cohere; la calidad puede diferir de la del modelo base y de la conversión FP16.
- La cuantización INT4 puede introducir degradación en la transcripción frente a FP16; no se publican métricas que cuantifiquen esa pérdida.
- Requiere macOS 15 o posterior y Apple Silicon; no es portable a otros entornos sin reconversión.
- Riesgo de alucinación y errores en audio con ruido, acentos o vocabulario técnico: no se documentan análisis de sesgos ni evaluaciones de robustez.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el fichero NOTICE con los cambios de la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pavbar/cohere-transcribe-2.0-nano-coreml-int4
- Conversión FP16 del mismo autor: https://huggingface.co/pavbar/cohere-transcribe-2.0-nano-coreml/tree/81342b31653689d224753a6d23251a8ca1761491
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión del modelo base utilizada: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
