# veele/parakeet-unified-en-0.6b-ane

## Resumen

Repositorio de conversión a CoreML del modelo de reconocimiento automático del habla `nvidia/parakeet-unified-en-0.6b`, publicado por el usuario veele. No se trata de un modelo nuevo, sino de un paquete de encoders precompilados en formato `.mlmodelc` optimizados para ejecutarse en la Apple Neural Engine (ANE) de los Mac con Apple Silicon. El paquete contiene dos buckets de encoder (`T60` y `T144`) que cubren audios de hasta 4,4 y 11,1 segundos respectivamente.

El propósito es acelerar la transcripción local en macOS: los datos del autor indican unos 6,4 ms para el bucket `T60` y unos 15,3 ms para `T144` en un Apple M4 Pro. Para clips superiores a 11,1 segundos se hace fallback a la GPU por Metal utilizando el modelo GGUF complementario de `handy-computer`.

Es relevante para desarrolladores que quieran integrar ASR (reconocimiento automático del habla) en inglés dentro de aplicaciones macOS con baja latencia, sin depender de servicios en la nube, usando el ecosistema `vox` y `transcribe.cpp`. El modelo hereda el tamaño de 0,6 mil millones de parámetros y la licencia NVIDIA Open Model License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder neural de ASR (derivado de `nvidia/parakeet-unified-en-0.6b`) compilado a CoreML para Apple Neural Engine |
| Parametros totales | 0,6 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana limitada por bucket: hasta 4,4 s en `T60` y hasta 11,1 s en `T144`; clips mayores usan fallback a Metal GPU) |
| Tipos de cuantizacion | Los buckets CoreML son modelos compilados sin cuantizacion explicita documentada; el fallback GGUF companion se distribuye en Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | `.mlmodelc` (CoreML compilado dentro de `parakeet-unified-en-0.6b.ane.tar.gz`); GGUF Q8_0 para fallback |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: empaqueta dos encoders CoreML (`.mlmodelc`) derivados de `nvidia/parakeet-unified-en-0.6b`, orientados a ejecutarse sobre la Apple Neural Engine en Apple Silicon. Los buckets `T60` y `T144` corresponden a ventanas de audio de hasta 4,4 y 11,1 segundos. Para audios más largos, el pipeline delega en la GPU vía Metal empleando el GGUF `parakeet-unified-en-0.6b-Q8_0.gguf` del repositorio `handy-computer/parakeet-unified-en-0.6b-gguf`.

No se proporcionan detalles de entrenamiento, composición del dataset, número de tokens ni técnicas de alineamiento (RLHF, DPO, etc.) en la información disponible. La integración está pensada para la herramienta `vox` y `vee1e/transcribe.cpp` (rama `vox-ane`).

## Capacidades

- Reconocimiento automático del habla en inglés con salida de texto.
- Ejecución local en Mac con Apple Silicon aprovechando la Apple Neural Engine.
- Procesamiento de clips cortos (hasta 11,1 s) directamente en ANE con latencias de milisegundos.
- Fallback automático a GPU Metal para clips más largos vía el GGUF companion.
- Integración con el pipeline `vox` y `transcribe.cpp`.
- Despliegue offline sin necesidad de servicios externos.
- No se documentan capacidades de traducción, diarización, timestamps por palabra, tool calling, agentes ni multilingüismo: el modelo está etiquetado solo para inglés.

## Casos de uso

- Dictado por voz en aplicaciones macOS: integración en editores o terminales que requieran transcripción rápida de frases cortas (hasta 11,1 s) con latencia de milisegundos aprovechando la ANE.
- Asistentes de escritorio locales: transcripción de comandos de voz en tiempo real dentro de apps nativas sin enviar audio a la nube, útil por privacidad.
- Subtitulado de clips cortos grabados en Mac: uso con `vox` para convertir grabaciones inferiores a 11 s en texto con bajo coste computacional.
- Herramientas de accesibilidad: conversión de voz a texto para usuarios con discapacidad motriz en entornos macOS, con funcionamiento offline.
- Pipelines de notas de reuniones en local: combinación del bucket `T144` con el fallback GGUF para transcribir intervenciones largas divididas en segmentos.
- Integración en apps de grabación de podcasts o screencasts en Mac: transcripción rápida de fragmentos para generar borradores de capítulos o búsquedas dentro del audio.
- Automatización de comandos por voz en scripts y flujos de trabajo del sistema operativo que requieran reconocimiento en inglés con baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta latencias orientativas de los encoders CoreML en un Apple M4 Pro: aproximadamente 6,4 ms para el bucket `T60` y 15,3 ms para `T144`.

## Requisitos de hardware

- Hardware objetivo: Mac con Apple Silicon (M1 o superior con Apple Neural Engine), con evidencia explícita de rendimiento en Apple M4 Pro.
- VRAM/unified memory: el repositorio ocupa 1,1 GB; los buckets CoreML se ejecutan en la ANE y en memoria unificada del sistema, sin consumo dedicado de VRAM discreta.
- Aceleración principal: Apple Neural Engine para audio hasta 11,1 s; GPU vía Metal para clips más largos con el GGUF companion.
- No cabe en GPUs NVIDIA o AMD: el formato `.mlmodelc` está orientado a Apple Silicon y macOS.
- Opciones de despliegue: `vox` con `transcribe.cpp` (rama `vox-ane`); el fallback GGUF puede ejecutarse con motores compatibles con GGUF en macOS.
- Latencia estimada: ~6,4 ms (`T60`, hasta 4,4 s) y ~15,3 ms (`T144`, hasta 11,1 s) en M4 Pro según el autor.
- Throughput para clips largos: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veele/parakeet-unified-en-0.6b-ane | 0,6 B (base) | Hasta 11,1 s en ANE, fallback para más largos | Ingles | NVIDIA Open Model License | Hugging Face (CoreML) |
| nvidia/parakeet-unified-en-0.6b | 0,6 B | No disponible | Ingles | NVIDIA Open Model License | Hugging Face |
| handy-computer/parakeet-unified-en-0.6b-gguf | 0,6 B | No disponible | Ingles | No disponible | Hugging Face (GGUF Q8_0) |

Los modelos comparados no tienen benchmarks publicados en la información disponible que permitan una comparación cuantitativa de calidad; la diferencia principal es el formato y la plataforma objetivo (CoreML/ANE frente a PyTorch o GGUF genérico).

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado para otros idiomas.
- El encoder ANE cubre ventanas limitadas (4,4 s y 11,1 s); clips más largos dependen del fallback a GPU con el GGUF companion, lo que puede aumentar latencia y requiere descargar un segundo artefacto.
- La licencia NVIDIA Open Model License impone condiciones específicas de uso; conviene revisar el enlace oficial antes de uso comercial o redistribución.
- Es un proyecto derivado publicado por un usuario individual, con 0 descargas y 0 likes en el momento de la ficha; no hay garantía de mantenimiento ni auditoría de seguridad.
- No se documentan sesgos, tasas de error (WER) ni evaluación de alucinaciones en la información disponible.
- El repositorio tiene un tamaño de 1,1 GB; el despliegue requiere macOS y Apple Silicon, no siendo portable a Linux o Windows sin recompilación.
- Al ser una compilación para ANE, no se dispone de cuantizaciones alternativas (INT4, INT8) ni variantes de menor huella de memoria más allá del GGUF Q8_0 companion.

## Enlaces

- Hugging Face: https://huggingface.co/veele/parakeet-unified-en-0.6b-ane
- Modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- GGUF companion: https://huggingface.co/handy-computer/parakeet-unified-en-0.6b-gguf
- Herramienta `vox`: https://github.com/vee1e/vox
- Repositorio `transcribe.cpp` (rama `vox-ane`): https://github.com/vee1e/transcribe.cpp/tree/vox-ane
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
