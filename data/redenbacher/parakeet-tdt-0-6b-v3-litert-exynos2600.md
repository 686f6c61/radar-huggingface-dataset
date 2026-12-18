# redenbacher/parakeet-tdt-0.6b-v3-litert-exynos2600

## Resumen

`redenbacher/parakeet-tdt-0.6b-v3-litert-exynos2600` es una conversión del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, compilada de forma anticipada (ahead-of-time) para la NPU del SoC Samsung Exynos 2600 (`E9965`). El modelo original emplea una arquitectura Token-and-Duration Transducer (TDT) con alrededor de 600 millones de parámetros y está pensado para transcripción de voz en dispositivos. Esta variante no modifica los pesos ni las firmas del modelo: convierte los tres bloques funcionales (`encode`, `decode`, `decode_1`) en bloques ejecutables en la NPU mediante LiteRT.

La relevancia de esta ficha es acotada pero técnica: demuestra el flujo de compilación de LiteRT 2.4.1 con el plugin de Samsung (Exynos AI LiteCore 1.3.0) para ejecutar ASR en la NPU de un móvil sin depender de la CPU o la GPU. El autor advierte explícitamente de que la compilación no ha sido probada en un dispositivo Exynos 2600 real y de que el compilador de Samsung emitió dos avisos de desajuste de formas (`1280 vs 640` y `5120 vs 2560`), lo que obliga a validar la salida frente al fichero TFLite original antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT), ASR; compilada a bloques NPU LiteRT |
| Parametros totales | 0,6 B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el fichero de origen se denomina `parakeet_tdt_0.6b_v3_5s_f32_stateful.tflite` (ventana de 5 s por chunk, según el nombre) |
| Tipos de cuantizacion | f32 (según el nombre del fichero de origen); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | TFLite (LiteRT), compilado para NPU Exynos 2600 (E9965) |
| Firmas de entrada/salida | `encode`, `decode`, `decode_1` (sin cambios respecto al modelo de litert-community) |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 (vía litert-community/parakeet-tdt-0.6b-v3, revisión `d4eae169c98e8e74706426bf2f81c5402fdf2ae6`) |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transducer TDT de NVIDIA: un codificador acústico, un predictor/decodificador y una red conjunta que predice tanto el token como su duración, lo que permite emitir varios tokens por paso de decodificación y reduce la latencia frente a un CTC o un transducer clásico. El tamaño declarado es de 0,6 B de parámetros.

Esta variante concreta no reentrena ni afina los pesos: parte del fichero `parakeet_tdt_0.6b_v3_5s_f32_stateful.tflite` publicado por litert-community y lo compila con LiteRT 2.4.1 usando el plugin de Samsung y Exynos AI LiteCore 1.3.0, con los parámetros `--soc_manufacturer=Samsung --soc_model=E9965 --samsung_soc_model=E9965`. El autor documenta un parche necesario en el plugin: indexaba los tensores por índice y los índices colisionaban tras el inlining de operaciones compuestas (el compilador de Samsung fallaba con "Tensor's producer must be unique"); el parche pasa a indexar por tensor. La ejecución se realiza con `CompiledModel` de LiteRT sobre la NPU, a través de la librería de despacho de Samsung, que a su vez usa el runtime del dispositivo (`libenn_public_api_cpp.so`). No se documentan datos de entrenamiento, número de tokens ni fases de RLHF/DPO en la información disponible.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante la arquitectura TDT.
- Ejecución íntegra en la NPU del Exynos 2600, con cada firma (`encode`, `decode`, `decode_1`) mapeada a un único bloque NPU.
- Procesamiento por ventanas de audio de 5 s (según el nombre del fichero `..._5s_...`), lo que implica un esquema de streaming por chunks.
- Compatibilidad de firmas con el modelo LiteRT de litert-community, lo que permite sustituir el fichero sin cambiar el código de integración.
- No se documentan capacidades de traducción, diarización, puntuación, tool calling ni agentes; el pipeline declarado es únicamente `automatic-speech-recognition`.

## Casos de uso

- Transcripción local en móvil con Exynos 2600: integrar el `.tflite` en una aplicación Android que use LiteRT `CompiledModel` con el dispatch de Samsung para transcribir dictado o notas de voz sin enviar audio a la nube, aprovechando que el cómputo recae en la NPU.
- Subtitulado y actas de reuniones en dispositivo: alimentar audio en chunks de 5 s y encadenar las salidas de `encode`/`decode` para generar transcripciones en tiempo casi real en un teléfono de gama alta con ese SoC.
- Asistentes de voz offline: usar la transcripción como entrada de un asistente local en escenarios sin conectividad, donde la latencia de red es inaceptable y el consumo energético de la NPU es menor que el de la CPU.
- Evaluación de compiladores NPU: este repositorio sirve como banco de pruebas para validar el plugin de Samsung de LiteRT y detectar regresiones de forma (como los avisos `1280 vs 640` y `5120 vs 2560`) antes de desplegar otros modelos.
- Prototipado de pipelines de ASR en borde: comparar la salida del fichero compilado para NPU frente al TFLite original en un conjunto de audios de referencia para medir la degradación introducida por la compilación.
- Integración en aplicaciones de accesibilidad: transcripción de voz a texto para personas con discapacidad auditiva en dispositivos móviles, funcionando sin conexión y con datos que no salen del terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta WER, latencia ni throughput para esta compilación, y tampoco incluye métricas del modelo base.

## Requisitos de hardware

- Hardware objetivo: NPU del Samsung Exynos 2600 (E9965). No está pensado para ejecutarse en GPU de escritorio ni en CPU genérica.
- VRAM/RAM: no disponible. El repositorio ocupa 1,3 GB y el fichero de origen es f32, por lo que el peso en memoria es del orden de los 0,6 B de parámetros en precisión completa, más los buffers intermedios del transducer.
- GPU recomendadas: no aplica; el modelo está compilado para la NPU del Exynos 2600 y depende de `libenn_public_api_cpp.so` del dispositivo.
- Opciones de despliegue: LiteRT (`CompiledModel`) con la librería de despacho de Samsung en el dispositivo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR en TFLite.
- Latencia y throughput: no disponibles. El autor indica que la compilación no se ha ejecutado en un Exynos 2600 real, por lo que no hay medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redenbacher/parakeet-tdt-0.6b-v3-litert-exynos2600 | 0,6 B | 5 s por chunk (según nombre de fichero) | TFLite para NPU Exynos 2600 | CC BY 4.0 | Hugging Face, sin probar en dispositivo |
| redenbacher/parakeet-tdt-0.6b-v3-litert-exynos2500 | 0,6 B | no disponible | TFLite para NPU Exynos 2500 | CC BY 4.0 | Hugging Face |
| litert-community/parakeet-tdt-0.6b-v3 | 0,6 B | 5 s por chunk (según nombre de fichero) | TFLite (referencia, sin compilación NPU específica) | CC BY 4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | Pesos originales de NVIDIA | CC BY 4.0 | Hugging Face |

Las tres variantes comparten pesos y licencia; la diferencia está en el destino de compilación (NPU Exynos 2600, NPU Exynos 2500 o TFLite genérico). No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- Compilación no verificada en hardware: el autor indica explícitamente que no se ha ejecutado en un teléfono con Exynos 2600 y recomienda comparar su salida con el fichero TFLite original antes de confiar en ella.
- Avisos de forma del compilador: Samsung registró `calculated out shape and real out shape are diff 1280 vs output 640` y `5120 vs output 2560`, lo que sugiere posibles discrepancias en tensores intermedios que deben validarse.
- Dependencia de un parche en el plugin de LiteRT: la compilación requirió modificar el plugin de Samsung para indexar tensores por tensor en lugar de por índice; sin ese parche el flujo no es reproducible.
- Dependencia del runtime del dispositivo: la ejecución requiere `libenn_public_api_cpp.so` y la librería de despacho de Samsung, por lo que no es portable a otros SoC.
- Ventana de audio limitada: el nombre del fichero indica chunks de 5 s; audios más largos requieren segmentación y ensamblado de transcripciones.
- Idiomas soportados no disponibles: la model card no enumera idiomas, por lo que no se puede asumir cobertura multilingüe.
- Licencia CC BY 4.0: permite uso comercial con atribución a NVIDIA y a los conversores (litert-community y redenbacher); es obligatorio mantener la atribución.
- Riesgo de alucinación en ASR: como cualquier transducer, puede producir transcripciones plausibles pero incorrectas en audio con ruido, solapamiento de hablantes o vocabulario técnico; no se documentan mecanismos de confianza por token.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni informes de fallos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redenbacher/parakeet-tdt-0.6b-v3-litert-exynos2600
- Modelo base (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión LiteRT de referencia: https://huggingface.co/litert-community/parakeet-tdt-0.6b-v3
- Compilación para Exynos 2500: https://huggingface.co/redenbacher/parakeet-tdt-0.6b-v3-litert-exynos2500
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
