# scholzmx/cohere-transcribe-2.0-nano-gguf

## Resumen

`scholzmx/cohere-transcribe-2.0-nano-gguf` es una conversión a formato GGUF del modelo de reconocimiento automático de voz (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, desarrollado por Cohere Labs y redistribuido por el usuario scholzmx. El modelo original está orientado a la transcripción de audio a texto y cuenta con 456.018.823 parámetros en total, lo que lo sitúa en la categoría de modelos ASR ligeros aptos para despliegue en dispositivos con recursos limitados.

La relevancia de esta conversión radica en que empaqueta los pesos en un único archivo GGUF cuantizado (`cohere2-nano-q4pw-q8.gguf`) compatible con el motor `starling-engine` en Rust puro y con el motor nativo C++ `cohere2`. Esto permite ejecutar el modelo fuera del ecosistema Python/PyTorch habitual, facilitando su integración en aplicaciones de escritorio, móviles y pipelines embebidos.

La información pública disponible sobre el modelo base es escasa: la model card de esta conversión no detalla la arquitectura interna, los datos de entrenamiento ni los idiomas soportados, por lo que varios campos de esta ficha se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR; el nombre del motor de inferencia es `cohere2`) |
| Parámetros totales | 456.018.823 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF mixta: `Q4_0` (encoder y convoluciones pointwise), `Q8_0` (proyecciones, decoder y cabezas de alineamiento), `F32` (normas 1D) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`cohere2-nano-q4pw-q8.gguf`) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base ni los detalles de su entrenamiento. El identificador del motor de inferencia (`cohere2`) y la receta de cuantización empleada —que distingue entre encoder, convoluciones pointwise, proyecciones, decoder, cabezas de alineamiento y normas 1D— sugieren una arquitectura de tipo encoder-decoder con mecanismos de atención y componentes convolucionales, habitual en modelos ASR modernos, pero no se dispone de confirmación explícita en la información proporcionada.

Tampoco se especifican el número de tokens de audio o texto usados en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La conversión se realizó directamente desde la revisión `6ae4cfe3a74eb329fc34d991e52fc027d0210ff7` del repositorio `CohereLabs/cohere-transcribe-2.0-nano`.

## Capacidades

- Reconocimiento automático de voz (ASR): transcripción de audio a texto, según las etiquetas `speech-recognition` y `asr`.
- Ejecución mediante motores alternativos: compatible con `starling-engine` (Rust puro) y con el motor nativo C++ `cohere2`.
- Despliegue en dispositivos con recursos limitados: la cuantización mixta Q4_0/Q8_0 y el tamaño del repositorio (0,4 GB) apuntan a uso en móvil y escritorio.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües específicas ni modos especiales (thinking, visión, audio adicional).

## Casos de uso

- Transcripción en aplicaciones de escritorio: el archivo GGUF único y el motor C++ `cohere2` permiten integrar la transcripción en herramientas nativas de escritorio sin depender de Python ni de PyTorch, reduciendo el tamaño del binario distribuido.
- Aplicaciones móviles de dictado: con 456 millones de parámetros y cuantización Q4_0/Q8_0, el modelo cabe en dispositivos móviles de gama media-alta y puede ejecutarse mediante `starling-engine` en Rust puro, evitando dependencias pesadas.
- Subtitulado y transcripción de grabaciones en pipelines embebidos: el formato GGUF facilita cargar el modelo en servicios ligeros o dispositivos edge que transcriben audio de reuniones o notas de voz sin conexión a la nube.
- Prototipado rápido de funcionalidades ASR: al ser una conversión directa del modelo base con licencia Apache-2.0, permite evaluar la calidad de transcripción de Cohere Labs en entornos locales antes de decidir un despliegue a mayor escala.
- Integración en herramientas de accesibilidad: transcripción en tiempo real de voz a texto para personas con discapacidad auditiva en aplicaciones de escritorio, aprovechando la compatibilidad con motores nativos.
- Procesamiento por lotes de audio en servidores modestos: el tamaño reducido del modelo (0,4 GB en disco) permite transcribir grandes volúmenes de audio en CPU o GPU de gama baja sin requerir infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB en disco con la cuantización Q4_0/Q8_0, por lo que la huella en memoria debería ser del orden de unos cientos de megabytes, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del modelo sugiere que podría ejecutarse en GPU de consumo, pero no hay confirmación.
- Opciones de despliegue: `starling-engine` (Rust puro) y motor nativo C++ `cohere2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa con alternativas concretas (parámetros, contexto, rendimiento, licencia y disponibilidad de otros modelos ASR). No disponible.

## Limitaciones y advertencias

- La model card de esta conversión no documenta sesgos conocidos, riesgo de alucinación ni limitaciones de idioma o de contexto.
- No se especifican los idiomas soportados por el modelo, lo que impide garantizar su uso en castellano u otros idiomas sin validación previa.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar también la licencia y las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano`.
- Al tratarse de una conversión de terceros (usuario scholzmx), no existe garantía oficial de Cohere Labs sobre la fidelidad de la cuantización ni sobre el soporte de los motores `starling-engine` y `cohere2`.
- El repositorio tiene 0 likes y 411 descargas en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No hay información sobre el comportamiento del modelo con audio ruidoso, múltiples hablantes, ni sobre la precisión de la transcripción en distintos dominios.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/scholzmx/cohere-transcribe-2.0-nano-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
