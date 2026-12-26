# zenlm/zen-tts-1.7b

## Resumen

Zen TTS 1.7B (slug de repositorio `zenlm/zen-tts-1.7b`) es un modelo de sintesis de voz (text-to-speech) multilingue de pesos abiertos desarrollado por Zen LM, una iniciativa conjunta de Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (`501(c)(3)`). El modelo resuelve la conversion de texto a audio con soporte de clonacion de voz y sintesis a 12 Hz, y se distribuye bajo licencia Apache-2.0 con pesos en formato safetensors para la libreria `transformers`.

Con 1.928.677.440 parametros totales (aproximadamente 1,7B en la nomenclatura del autor) y un tamano de repositorio de 4,5 GB, se posiciona como la variante intermedia de la suite de audio de Zen LM, que incluye tambien Zen TTS 0.6B, Zen Custom Voice y Zen Voice Design. Su relevancia actual radica en ofrecer un modelo TTS de pesos abiertos con licencia permisiva, compatible con el ecosistema `transformers` y con etiquetas de compatibilidad con endpoints, en un momento en el que las alternativas cerradas dominan la sintesis de voz de calidad.

El pipeline declarado es `text-to-speech` y los idiomas soportados oficialmente son ingles (`en`) y chino (`zh`), lo que limita su uso directo en castellano sin adaptacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_tts` (familia transformer orientada a sintesis de voz, segun tag de arquitectura) |
| Parametros totales | 1.928.677.440 |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`), chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura con el tag `qwen3_tts`, lo que indica una arquitectura de tipo transformer adaptada a la sintesis de voz basada en la familia Qwen3. El modelo opera con una tasa de sintesis de 12 Hz, segun la etiqueta `12hz` de la model card y del repositorio. No se detallan en la informacion disponible el numero de capas, la dimension oculta, el mecanismo de atencion ni el componente vocoder o codec de audio empleado.

Tampoco se publican datos sobre el corpus de entrenamiento (numero de tokens, horas de audio, composicion del dataset, idiomas de entrenamiento mas alla del ingles y el chino) ni sobre el proceso de alineamiento (RLHF, DPO u otros). Se desconoce si hubo entrenamiento con datos de hablantes reales para la clonacion de voz o si esta se realiza mediante zero-shot con audio de referencia. Toda esta informacion figura como no disponible en los materiales proporcionados.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en ingles y chino.
- Clonacion de voz, segun la etiqueta `voice-cloning` de la model card.
- Generacion de audio a 12 Hz, tasa declarada en las etiquetas del modelo.
- Integracion nativa con `transformers` y compatibilidad con endpoints (`endpoints_compatible`).
- Compatibilidad con el ecosistema Zen LM de modelos de audio (Zen TTS 0.6B, Zen Custom Voice, Zen Voice Design).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio de entrada: no disponible.
- Modo de razonamiento (*thinking*): no disponible.

## Casos de uso

- Narracion de contenido en ingles o chino: el modelo puede convertir articulos, guiones o documentacion en audio, con la ventaja de ser un modelo de pesos abiertos bajo Apache-2.0 desplegable en infraestructura propia.
- Clonacion de voz para doblaje y locucion: la etiqueta `voice-cloning` sugiere la capacidad de reproducir el timbre de un hablante de referencia, lo que resulta util para doblaje de video o generacion de audiolibros con una voz consistente.
- Asistentes de voz embebidos: con 1,7B de parametros y pesos en safetensors, el modelo puede integrarse en pipelines de `transformers` para dar salida hablada a un asistente conversacional en ingles o chino.
- Generacion de audio para contenido formativo: articulos de documentacion tecnica o tutoriales pueden convertirse en audio para consumo en movilidad, usando el modelo como componente de un blog o plataforma educativa.
- Accesibilidad y lectura de pantalla: sintesis de voces alternativas para usuarios que necesiten leer contenido en chino o ingles, con la posibilidad de personalizar la voz mediante clonacion.
- Pruebas de calidad de producto y prototipado de UX de voz: al ser un modelo pequeno (1,7B) y abierto, resulta adecuado para probar interfaces de voz en fase de diseno sin depender de APIs externas.
- Investigacion en sintesis de voz: como modelo con licencia Apache-2.0 y pesos abiertos, sirve como base para fine-tuning o evaluacion comparativa en investigacion academica sobre TTS.
- Generacion de locuciones de marca con voz designada: complementandose con Zen Voice Design y Zen Custom Voice de la misma suite, puede formar parte de un flujo de produccion de audio con voz consistente en toda una plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 1.928.677.440 parametros en precision completa (fp16/bf16), el peso ronda los 3,8-4 GB, por lo que en la practica se requiere una GPU con al menos 6-8 GB de VRAM para margen de activaciones y cache de audio.
- GPU recomendadas: no disponibles de forma especifica. Por tamano, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en GPUs de datacenter como A10, L4, A100 o H100 si se despliega en produccion.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: `transformers` (libreria declarada), descarga con `hf download zenlm/zen-tts-1.7b --local-dir ./zen-tts-1.7B`. Compatibilidad con vLLM, llama.cpp u Ollama no esta declarada en la informacion disponible (el tag `endpoints_compatible` sugiere despliegue via endpoints).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zen TTS 1.7B | 1.928.677.440 | en, zh | Apache-2.0 | Safetensors | Pipeline text-to-speech, 12 Hz, clonacion de voz |
| Zen TTS 0.6B | No disponible | no disponible | Apache-2.0 (segun suite Zen) | no disponible | Variante menor de la misma suite |
| Zen Custom Voice | No disponible | no disponible | no disponible | no disponible | Modelo complementario de la suite |
| Zen Voice Design | No disponible | no disponible | no disponible | no disponible | Modelo complementario de la suite |

No se dispone en la informacion proporcionada de comparativas con modelos TTS de otros proveedores (por ejemplo, los de la familia de codigo abierto de XTTS o Kokoro). Por tanto, la comparativa se limita a los modelos de la propia suite Zen LM.

## Limitaciones y advertencias

- Idiomas limitados: solo ingles (`en`) y chino (`zh`). El castellano no figura como idioma soportado oficialmente, por lo que su uso en espanol requeriria adaptacion o fine-tuning.
- Riesgo de alucinacion en audio: como todo modelo generativo TTS, puede producir prosodia incorrecta, artefactos o pronunciaciones erroneas en textos fuera de dominio; no se dispone de datos de evaluacion en la model card.
- Clonacion de voz y consideraciones eticas: la etiqueta `voice-cloning` implica la posibilidad de imitar voces de referencia, lo que debe gestionarse con consentimiento del hablante y control de uso, especialmente en produccion.
- Sesgos: no se ha publicado informacion sobre sesgos de genero, acento, edad o etnia en las voces generadas.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el repositorio incluye un fichero `NOTICE` cuya contencion no se detalla en la informacion disponible y que conviene revisar antes de redistribuir.
- Carencia de datos tecnicos: no se publican longitud de contexto, cuantizaciones compatibles, ni requisitos minimos de hardware, lo que complica el dimensionamiento de despliegues en produccion.
- Popularidad baja: 22 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa de robustez y soporte comunitario.
- Fecha de creacion: el modelo se creo el 2026-05-30 y la ultima actualizacion es del 2026-12-25, por lo que es un lanzamiento reciente con poca validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen LM: https://zenlm.io
- Documentacion de Zen LM: https://docs.zenlm.io
- Blog de Zen LM: https://blog.zenlm.io
- Papers de Zen LM: https://papers.zenlm.io
- Coleccion Zen TTS: https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design
- Zen TTS 0.6B: https://huggingface.co/zenlm/zen-tts-0.6b
- Zen Custom Voice: https://huggingface.co/zenlm/zen-custom-voice
- Zen Voice Design: https://huggingface.co/zenlm/zen-voice-design
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil de la CEO Antje Worring: https://www.linkedin.com/in/antje-worring/
- Perfil del Founding CTO Zach Kelling: https://www.linkedin.com/in/zeekay/
