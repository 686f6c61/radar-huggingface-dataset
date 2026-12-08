# rjwittams/cohere-transcribe-2-nano-onnx-q4

## Resumen

Cohere Transcribe 2.0 Nano ONNX Q4 es una conversión a ONNX con cuantización de 4 bits del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano (450 millones de parámetros) desarrollado por Cohere Labs. La conversión la firma el desarrollador independiente rjwittams y está pensada para ejecutar el modelo íntegramente en el navegador mediante WebGPU (con WebAssembly como alternativa) usando ONNX Runtime Web, de modo que el audio del usuario nunca abandona su dispositivo.

El problema que resuelve es el de la transcripción de voz con privacidad por diseño y sin coste de servidor: al comprimir los pesos a 4 bits y exportarlos a ONNX, el modelo cabe en una descarga de unos 286 MB para la ruta WebGPU y puede ejecutarse en hardware de consumo. Según la model card, en un MacBook con chip M4 y Chrome un clip de 25 segundos se transcribe en unos 0,31 segundos incluyendo extracción de características y marcas de tiempo por palabra, lo que equivale a unas 83 veces el tiempo real.

No se trata de un ajuste fino sino de una conversión de pesos bajo licencia Apache 2.0. Incluye grafos separados para el codificador, el decodificador (un paso de decodificación voraz), la cabeza de alineamiento para timestamps y un formato específico para el decodificador WebGPU escrito a mano de la aplicación Earshot. Es relevante ahora porque demuestra que la transcripción de alta calidad puede desplegarse en el cliente sin infraestructura de inferencia dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (arquitectura base de Cohere Transcribe 2.0 Nano), exportado a grafos ONNX con operadores contrib de ONNX Runtime |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits: MatMulNBits asimétrico con bloque 32 en el codificador y bloque 64 en el decodificador; activaciones fp32 y variante fp16 para WebGPU con shader-f16 |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion del autor cubre 14 idiomas, pero no se enumeran) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, encoder-fp16.onnx, decoder.onnx, align.onnx) más decoder.bin/decoder.json para el decodificador WebGPU propio y manifest.json con tamaños y sha256 |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla de tipo encoder-decoder con 450 millones de parámetros. En esta conversión, el codificador transforma características log-mel en las claves y valores de atención cruzada que consume el decodificador; el decodificador se exporta como un único paso de decodificación voraz construido con operadores contrib de ONNX Runtime (GroupQueryAttention, MultiHeadAttention, MatMulNBits). Una tercera cabeza, align.onnx, agrupa las salidas CTC y de límites de palabra para producir marcas de tiempo a nivel de palabra.

No se dispone de información sobre el dataset de entrenamiento del modelo original (número de tokens, composición, uso de RLHF o DPO) en la información proporcionada. La innovación técnica de esta ficha es la cadena de conversión: exportación a ONNX, construcción del decodificador, cuantización a 4 bits, fusión de RMSNorm, exportación específica para WebGPU y externalización de tensores, todo reproducible mediante los scripts del repositorio Earshot (export_onnx.py, build_decoder.py, quantize.py, fuse_rmsnorm.py, export_webgpu.py, externalize.py, manifest.py). El tokenizador, los filtros mel y la construcción del prompt viven en la aplicación, no en los grafos.

## Capacidades

- Transcripción de voz a texto (automatic-speech-recognition) con decodificación voraz.
- Generación de marcas de tiempo a nivel de palabra mediante las cabezas CTC y de límites de palabra.
- Ejecución en navegador con WebGPU y respaldo WebAssembly a través de ONNX Runtime Web.
- Procesamiento local: el audio no sale del dispositivo.
- Variante con activaciones fp16 para GPUs WebGPU con soporte de shader-f16.
- Soporte multilingüe: la evaluación del autor cubre 14 idiomas, aunque la lista concreta no está disponible.
- No se documentan en la información proporcionada capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en el navegador: una aplicación web puede capturar el audio de una videollamada y transcribirlo localmente con marcas de tiempo por palabra, sin enviar datos a servidores externos y cumpliendo requisitos estrictos de privacidad.
- Subtitulado de vídeo en el cliente: el modelo genera timestamps por palabra que permiten construir subtítulos sincronizados directamente en una herramienta de edición web, aprovechando el rendimiento de aproximadamente 83 veces el tiempo real en hardware Apple M4.
- Dictado en aplicaciones de productividad: integración en editores o formularios web para convertir voz en texto sin backend, con una descarga inicial de unos 286 MB en la ruta WebGPU.
- Herramientas de accesibilidad: transcripción en vivo de conversaciones para personas con discapacidad auditiva en dispositivos de consumo, sin depender de conectividad ni de servicios en la nube.
- Procesamiento por lotes de archivos de audio en local: un script de escritorio con ONNX Runtime nativo puede transcribir colecciones de grabaciones usando los mismos grafos cuantizados, reduciendo requisitos de VRAM frente al modelo en fp32.
- Aplicaciones de investigación de campo: grabación y transcripción en entornos con conectividad limitada, donde el procesamiento local elimina la latencia de red y la exposición de datos sensibles.
- Prototipado rápido de pipelines ASR: los scripts de exportación y cuantización del repositorio Earshot permiten reproducir y adaptar la conversión para otros tamaños o configuraciones de cuantización.

## Benchmarks y rendimiento

| Metrica | 4 bits (esta conversion) | fp32 (referencia) |
|---|---|---|
| Diferencia de salida respecto a fp32 (28 clips FLEURS, 14 idiomas, verbatim, voraz) | 1,5 % de palabras o caracteres | referencia |
| Puntuación frente a referencias humanas (FLEURS) | 17,60 % | 17,76 % |
| Tamano de descarga WebGPU | ~286 MB | no disponible |
| Tiempo de transcripcion (clip de 25 s, M4 MacBook, Chrome) | ~0,31 s (~83x tiempo real) | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con pesos de 4 bits y un repositorio de 0,6 GB, la huella de memoria es moderada y apta para GPUs de consumo, aunque no se documenta una cifra exacta.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador; la variante encoder-fp16 requiere shader-f16. En escritorio, se puede usar ONNX Runtime nativo con GPUs convencionales.
- Cabe en GPU de consumo: sí, según el diseño (ejecución en navegador en un MacBook con M4); no se detallan modelos concretos de NVIDIA o AMD.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WebAssembly), ONNX Runtime nativo, y la aplicación Earshot. Los grafos usan operadores contrib, por lo que no funcionan en runtimes ONNX genéricos.
- Latencia y throughput: ~0,31 s para un clip de 25 s en M4 MacBook con Chrome, incluyendo características y timestamps (~83x tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX Q4 (esta ficha) | 450 M | no disponible | Apache 2.0 | ONNX 4 bits, WebGPU/WebAssembly | Conversion para navegador, timestamps por palabra |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 450 M | no disponible | Apache 2.0 | no disponible | Modelo original en fp32; referencia de calidad |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es una conversión de pesos, no un ajuste fino: hereda los sesgos y limitaciones del modelo base Cohere Transcribe 2.0 Nano, que no se detallan en la información disponible.
- Riesgo de alucinación y errores de transcripción inherentes a los sistemas ASR, especialmente en audio con ruido, acentos o dominios especializados; la puntuación de 17,60 % frente a referencias humanas en FLEURS indica un margen de error medible.
- La cuantización a 4 bits introduce una divergencia del 1,5 % de palabras o caracteres respecto a fp32, aceptable para muchos usos pero no despreciable en transcripción legal o médica.
- Los grafos dependen de operadores contrib de ONNX Runtime, lo que limita la portabilidad a otros runtimes ONNX.
- La lista completa de idiomas soportados no está disponible; la evaluación cubre 14 idiomas pero no se enumeran.
- No se documentan limitaciones de longitud de contexto ni de duración máxima de audio.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y citar adecuadamente a Cohere Labs y al autor de la conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rjwittams/cohere-transcribe-2-nano-onnx-q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Demo Earshot en Hugging Face Spaces: https://huggingface.co/spaces/rjwittams/earshot
- Repositorio Earshot (scripts de exportación y cuantización): https://github.com/rjwittams/earshot
