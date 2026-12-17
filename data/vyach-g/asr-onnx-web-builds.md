# vyach-g/asr-onnx-web-builds

## Resumen

`vyach-g/asr-onnx-web-builds` es un repositorio de builds ONNX cuantizados de tres modelos de reconocimiento automático del habla (ASR) y diarización de hablantes, empaquetados específicamente para su ejecución en navegador mediante `onnxruntime-web`. El autor, vyach-g, no entrena modelos propios: exporta y cuantiza pesos de terceros para que puedan correr en CPU (WASM) o GPU (WebGPU) dentro de una pestaña del navegador, sin backend servidor.

Los modelos base son `moondream/parakeet-ultra` (derivado de `nvidia/parakeet-tdt-0.6b-v3`), `nvidia/nemotron-3.5-asr-streaming-0.6b` y `nvidia/Nemotron-3-Diarization`. Todos rondan los 0,6 mil millones de parámetros en su versión base y se ofrecen en cuantización int8 (dinámica por canal para WASM, MatMulNBits de 8 bits para WebGPU). El repositorio ocupa 2,8 GB y contiene cinco carpetas, una por modelo y runtime.

Su relevancia es práctica: permite integrar transcripción y diarización en aplicaciones web sin enviar audio a un servidor, con licencias permisivas (CC BY 4.0 y OpenMDW-1.1) y sin dependencias de Python en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de reconocimiento de voz (familia Parakeet TDT y Nemotron ASR) exportadas a ONNX; arquitectura interna exacta no disponible |
| Parametros totales | ~0,6 B por modelo base (0.6b en los identificadores de Parakeet Ultra y Nemotron 3.5); Nemotron-3-Diarization no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; Nemotron 3.5 streaming procesa en chunks de 1,12 s (`att_context [56, 13]`) |
| Tipos de cuantizacion | int8 dinámica por canal (WASM), MatMulNBits 8 bits (WebGPU); convoluciones depthwise/subsampling en float en la build WASM de Parakeet; modelo de embeddings en fp32 en diarización |
| Idiomas soportados | No disponibles en la ficha; el autor menciona pruebas en alemán |
| Licencia | CC BY 4.0 (carpetas Parakeet) y OpenMDW-1.1 (carpetas Nemotron); etiqueta agregada `cc-by-4.0-and-openmdw-1.1` |
| Formato de pesos | ONNX (int8 / MatMulNBits) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: realiza exportación a ONNX y cuantización de modelos preentrenados de NVIDIA y moondream. Parakeet Ultra deriva de `nvidia/parakeet-tdt-0.6b-v3` mediante post-entrenamiento de moondream; Nemotron 3.5 ASR streaming es un modelo de NVIDIA con contexto de atención configurado a `[56, 13]` para chunks de 1,12 s; Nemotron-3-Diarization es el módulo de diarización de NVIDIA, con un modelo de embeddings separado que se mantiene en fp32.

Las optimizaciones aplicadas son de despliegue, no de arquitectura: conversión de convoluciones 1x1 a MatMul para habilitar la cuantización, cuantización dinámica int8 por canal en el path WASM, uso de MatMulNBits de 8 bits en el path WebGPU y separación de builds por runtime. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO), ya que corresponden a los modelos originales y no se documentan en esta ficha.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) con los modelos Parakeet Ultra y Nemotron 3.5.
- Streaming ASR en Nemotron 3.5 con chunks de 1,12 s, apto para transcripción en tiempo real.
- Diarización de hablantes (identificación de quién habla en cada segmento) con Nemotron-3-Diarization.
- Ejecución íntegra en navegador: CPU vía WASM y GPU vía WebGPU con `onnxruntime-web`.
- Procesamiento local sin envío de audio a servidores externos.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción en vivo en aplicaciones web: integración de la build WASM de Nemotron 3.5 para subtitulado en tiempo real en videollamadas o webinars, procesando chunks de 1,12 s en el cliente sin backend.
- Notas de reuniones con separación de hablantes: combinar Nemotron 3.5 (transcripción) con Nemotron-3-Diarization (etiquetado de hablantes) para generar actas con atribución de intervenciones, todo en local.
- Privacidad en entornos sanitarios o legales: al no salir el audio del navegador, encaja en flujos donde el envío a la nube está restringido por normativa.
- Accesibilidad web: subtítulos automáticos en reproductores o formularios de voz para usuarios con discapacidad auditiva o motora, con coste cero de infraestructura.
- Dictado en herramientas ofimáticas web: transcripción de voz a texto en editores o CRM basados en navegador usando la build WebGPU para menor latencia.
- Análisis de grabaciones cortas offline: procesamiento batch de audios pregrabados en una PWA, aprovechando la build WASM para equipos sin GPU.
- Prototipado e investigación: evaluación rápida de pipelines ASR/diarización en el navegador sin montar infraestructura Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica únicamente que la precisión es cercana a la de los modelos originales en sus pruebas en alemán, pero no idéntica, sin cifras de WER ni comparativas.

## Requisitos de hardware

- VRAM/RAM estimada: al tratarse de modelos de ~0,6 B en int8, el peso ronda los 600-700 MB por modelo; la build WASM corre en RAM del sistema, la build WebGPU en memoria de la GPU del navegador.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome/Edge recientes); no se documentan pruebas específicas en A100, H100 ni RTX 4090.
- Compatibilidad consumer: sí, cabe en GPUs integradas y dedicadas modestas gracias a la cuantización int8; la build WASM funciona en CPU sin GPU.
- Despliegue: `onnxruntime-web` (WASM y WebGPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; depende del dispositivo y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vyach-g/asr-onnx-web-builds | ~0,6 B (base) | chunks de 1,12 s (Nemotron) | onnxruntime-web (WASM/WebGPU) | CC BY 4.0 / OpenMDW-1.1 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | no disponible | Python/PyTorch | no disponible en esta ficha | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b | ~0,6 B | streaming | Python/PyTorch | OpenMDW-1.1 | Hugging Face |
| nvidia/Nemotron-3-Diarization | no disponible | no disponible | Python/PyTorch | OpenMDW-1.1 | Hugging Face |

La diferencia clave frente a los originales es el runtime: estos builds están optimizados para navegador, mientras que los modelos de NVIDIA se ejecutan en Python. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Precisión ligeramente inferior a los modelos originales según el propio autor (pruebas en alemán, sin cifras).
- Idiomas soportados no documentados en la ficha; la cobertura multilingüe depende de los modelos base.
- Licencias duales: CC BY 4.0 para Parakeet (requiere atribución) y OpenMDW-1.1 para Nemotron (aplican los términos del modelo original); revisar condiciones para uso comercial.
- Sin garantía explícita ("No warranty").
- Dependencia de soporte WebGPU del navegador para el path GPU; el path WASM es más lento.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado.
- No apto para tareas fuera de ASR y diarización (no es un LLM).
- Riesgo de errores de transcripción en audio ruidoso o con acentos no representados en los datos de entrenamiento originales, no cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vyach-g/asr-onnx-web-builds
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo base Parakeet TDT 0.6b v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo base Nemotron 3.5 ASR streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo base Nemotron-3-Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
