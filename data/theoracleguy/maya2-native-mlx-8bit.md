# theoracleguy/maya2-native-mlx-8bit

## Resumen
Maya 2 Native es un modelo de texto-a-voz (TTS) multilingue de pesos abiertos desarrollado por Maya Research, disenado para generar voz natural en 11 idiomas de la India (assames, bengali, gujarati, hindi, kannada, malayalam, marathi, odia, punyabi, tamil y telugu) ademas de ingles. Este repositorio concreto, `theoracleguy/maya2-native-mlx-8bit`, es una conversion cuantizada a 8 bits en formato MLX del modelo base `maya-research/maya2-native`, pensada para inferencia local en Apple Silicon (macOS) sin necesidad de GPU NVIDIA ni CUDA.

La relevancia del modelo radica en ofrecer sintesis de voz y clonacion de voz zero-shot para idiomas indios con una huella de memoria reducida: la variante cuantizada ocupa aproximadamente 3,1 GB, excluyendo dependencias externas de codec y codificador de hablante. Incluye 20 voces integradas, clonacion de voz zero-shot y entre idiomas, sintesis en streaming y normalizacion de texto.

El modelo esta orientado a desarrolladores que necesitan TTS offline y privado en Mac, con integracion en flujos de agentes de voz, narracion de audiolibros, doblaje y asistentes conversacionales multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con backbone de modelo de lenguaje, decodificador de profundidad y acondicionamiento de hablante; detalles no especificados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (cuantizacion afin con tamano de grupo 64 en el backbone; decodificador de profundidad y componentes de acondicionamiento de hablante sin cuantizar) |
| Idiomas soportados | 12: assames (as), bengali (bn), ingles (en), gujarati (gu), hindi (hi), kannada (kn), malayalam (ml), marathi (mr), odia (or), punyabi (pa), tamil (ta), telugu (te) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-audio) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura completa del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card indica que el backbone del modelo de lenguaje se cuantiza a 8 bits mediante cuantizacion afin con tamano de grupo 64, mientras que el decodificador de profundidad y los componentes de acondicionamiento de hablante permanecen sin cuantizar.

Los tags del repositorio mencionan `mimi` (posible codec de audio), `mlx-audio` como libreria de inferencia y capacidades de streaming, normalizacion de texto y clonacion de voz zero-shot e interidioma. No se proporcionan mas detalles tecnicos sobre innovaciones de arquitectura, decodificacion especulativa ni atencion lineal.

## Capacidades
- Sintesis de voz (text-to-speech) en 12 idiomas: 11 idiomas indios e ingles.
- Clonacion de voz zero-shot a partir de grabaciones de referencia autorizadas.
- Clonacion de voz entre idiomas: generar voz en un idioma soportado usando las caracteristicas de un hablante de referencia.
- 20 voces integradas.
- Sintesis en streaming.
- Normalizacion de texto para mejorar la naturalidad de la lectura.
- Integracion con agentes de voz y IA conversacional (tags `voice-agents`, `conversational-ai`, `ai-agents`).
- Exposicion mediante API REST local y servidor MCP (Model Context Protocol) segun la model card.
- Ejecucion offline y en dispositivo en Apple Silicon.

## Casos de uso
- Locucion de voz en hindi y otros idiomas indios para YouTube: el modelo genera narracion natural en hindi, tamil, telugu, bengali, marathi y otros idiomas regionales, adecuado para creadores que producen contenido para audiencias locales sin depender de servicios en la nube.
- Generacion de audiolibros: convierte libros, documentos y guiones extensos en audio narrado en cualquiera de los 12 idiomas soportados, con normalizacion de texto para manejar numeros y abreviaturas correctamente.
- Clonacion de voz local: genera voces sinteticas reutilizables a partir de grabaciones de referencia autorizadas, util para mantener una identidad de voz consistente en producciones de audio.
- Doblaje multilingue: produce locuciones en varios idiomas a partir de flujos basados en subtitulos, aprovechando la clonacion de voz entre idiomas para conservar las caracteristicas del hablante original.
- Asistentes de voz y agentes conversacionales: el modelo puede integrarse mediante API REST local o MCP en aplicaciones de escritorio y agentes de IA que necesiten sintesis de voz privada y sin latencia de red.
- Podcasts y dialogos multipersona: permite crear conversaciones con varios hablantes combinando las 20 voces integradas o perfiles de voz guardados.
- Automatizacion local en macOS: desarrolladores que necesitan un backend TTS offline integrado en scripts o pipelines de automatizacion en Apple Silicon sin GPU NVIDIA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: aproximadamente 3,1 GB para el modelo 8-bit, excluyendo codec y codificador de hablante externos.
- Plataforma objetivo: Apple Silicon (macOS) con backend MLX; no requiere GPU NVIDIA ni CUDA.
- No se indica compatibilidad con GPU consumer NVIDIA ni con CUDA; la cuantizacion MLX esta orientada a Mac.
- Opciones de despliegue: libreria `mlx-audio`, aplicacion OpenVox AI (interfaz grafica con gestor de modelos, biblioteca de voces, API REST local y servidor MCP).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, la model card menciona que OpenVox ofrece una alternativa local a plataformas en la nube como ElevenLabs y APIs de voz indias alojadas, pero no se aportan cifras comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maya 2 Native MLX 8-bit | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (este repo) |
| Maya 2 Native (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (maya-research/maya2-native) |
| Alternativas TTS indias | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No se han publicado datos de benchmarks ni evaluaciones objetivas de calidad de voz en la informacion disponible.
- La cuantizacion a 8 bits puede introducir perdida de calidad respecto al modelo base sin cuantizar; no se documenta el impacto medido.
- El modelo esta disenado para Apple Silicon con MLX; no se indica soporte para GPU NVIDIA, CUDA ni otras plataformas.
- La clonacion de voz plantea riesgos de uso indebido (suplantacion, deepfakes); la model card exige grabaciones de referencia autorizadas.
- No se documentan sesgos conocidos ni limitaciones especificas de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de las dependencias externas (codec, codificador de hablante) no incluidas en el repo.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La model card incluye contenido promocional de OpenVox AI; las afirmaciones sobre funcionalidades dependen de la version instalada y del backend de inferencia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/theoracleguy/maya2-native-mlx-8bit
- Modelo base: https://huggingface.co/maya-research/maya2-native
- OpenVox AI: https://openvoxai.com/
- Descarga para Mac: https://openvoxai.com/text-to-speech-for-mac
- API REST local: https://openvoxai.com/local-tts-api
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- MLX (Apple): https://github.com/ml-explore/mlx
