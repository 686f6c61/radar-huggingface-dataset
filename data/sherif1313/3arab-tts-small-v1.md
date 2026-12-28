# sherif1313/3arab-TTS-Small-v1

## Resumen

3arab-TTS-Small-v1 es un modelo de sintesis de voz (text-to-speech) en arabe desarrollado por el usuario sherif1313, ajustado a partir del modelo base kyutai/pocket-tts. Su proposito principal es la lectura de audiolibros en arabe sobre CPU, sin necesidad de GPU, con un tamano de aproximadamente 107,5 millones de parametros (unos 100 M segun el autor) y un repositorio de 0,5 GB en formato safetensors.

El modelo incorpora un pipeline de generacion en streaming propio del proyecto, con un tiempo hasta el primer fragmento de audio de unos 200 ms y una velocidad aproximada de 6 veces tiempo real en un MacBook Air M4 usando solo 2 nucleos de CPU. El autor indica que fue entrenado con unas 400 horas de voz en arabe, con tokenizador y configuracion especificos para arabe, incluyendo tratamiento de diacriticos (tashkeel), numeros y puntuacion arabe.

Resulta relevante para desarrolladores que necesiten TTS en arabe de bajo coste computacional, desplegable en entornos sin GPU (servidores modestos, portatiles o incluso navegador), y con soporte de clonacion de voz mediante grabaciones de referencia (el autor menciona mas de 27 voces de referencia). Es un modelo reciente (publicado en diciembre de 2026) con muy poca traccion en el Hub (37 descargas, 0 likes), por lo que debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (heredada de kyutai/pocket-tts; orientada a inferencia eficiente en CPU) |
| Parametros totales | 107.461.314 (~107,5 M; el autor indica ~100 M) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el autor indica que maneja texto de longitud arbitraria mediante troceado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | kyutai/pocket-tts (fine-tune) |
| Tamano del repositorio | 0,5 GB |
| Pipeline | text-to-speech |
| Descargas / likes | 37 / 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de kyutai/pocket-tts que reutiliza la arquitectura y el diseno de software del modelo original de Kyutai, orientado a generacion de voz eficiente en CPU. Segun la model card, no se limita a un cambio de idioma de entrada: emplea pesos independientes entrenados con unas 400 horas de voz en arabe, junto con un tokenizador y una configuracion especificos para arabe.

El procesamiento linguistico esta adaptado al arabe: letras y formas contextuales, diacriticos (tashkeel), puntuacion arabe, numerales dentro del texto, frases y parrafos largos, y ajustes de vocabulario del tokenizador. El pipeline de streaming es un modulo independiente del proyecto, con flujo de control propio, salida incremental de fragmentos de audio, continuidad de identidad vocal entre fragmentos y cooperacion con el troceador de texto largo. No se dispone de informacion sobre detalles del dataset de entrenamiento (composicion, si hubo RLHF o DPO) ni sobre innovaciones tecnicas adicionales mas alla del streaming y la clonacion de voz.

## Capacidades

- Sintesis de voz en arabe a partir de texto, orientada a lectura de audiolibros.
- Generacion de audio en streaming, con salida incremental de fragmentos.
- Tiempo hasta el primer fragmento de audio de aproximadamente 200 ms.
- Velocidad aproximada de 6 veces tiempo real en MacBook Air M4, usando 2 nucleos de CPU.
- Manejo de texto de longitud arbitraria mediante troceado inteligente (capitulos, parrafos, frases).
- Clonacion de voz a partir de grabaciones de referencia; el autor menciona mas de 27 voces de referencia y soporte para anadir voces adicionales.
- Interfaz Python, CLI y servidor HTTP local basado en FastAPI.
- Posibilidad de ejecucion en el cliente (navegador).
- Procesamiento de texto arabe: limpieza, puntuacion, diacriticos y numerales.
- No se mencionan capacidades de tool calling, razonamiento, vision ni audio de entrada.

## Casos de uso

- Lectura automatizada de audiolibros en arabe: el modelo trocea textos largos (TXT y EPUB segun el plan del proyecto), mantiene la identidad vocal entre segmentos y genera audio por fragmentos que pueden fusionarse en un unico archivo.
- Servicio de TTS en servidores sin GPU: al ejecutarse en CPU con 2 nucleos y ~200 ms hasta el primer fragmento, es adecuado para entornos con recursos limitados donde no hay aceleracion grafica.
- Aplicaciones web con sintesis en el cliente: la capacidad de ejecutarse en el navegador permite ofrecer lectura en voz alta sin enviar el texto a un servidor.
- Clonacion de voz para locuciones personalizadas: a partir de grabaciones de referencia con o sin alineacion de texto, se puede generar voz con una identidad concreta para contenidos formativos o narraciones.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de documentos y articulos en arabe con baja latencia y sin infraestructura GPU.
- Integracion en pipelines de generacion de contenido: la API Python, la CLI y el servidor FastAPI facilitan automatizar la conversion de textos a audio en procesos por lotes.
- Prototipado de asistentes conversacionales en arabe: el streaming de audio reduce la latencia percibida en respuestas habladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si proporciona metricas operativas: ~100 M de parametros, ~200 ms hasta el primer fragmento de audio, ~6x tiempo real en MacBook Air M4, 2 nucleos de CPU y 400 horas de entrenamiento.

## Requisitos de hardware

- Inferencia en CPU: disenado para funcionar sin GPU, con un consumo reducido (el autor indica 2 nucleos de CPU).
- VRAM estimada: no disponible; el modelo esta pensado para ejecucion en CPU.
- GPU recomendadas: no disponibles; no se indica que requiera GPU.
- Compatibilidad con GPU de consumo: no aplica segun la documentacion (orientado a CPU); no se detallan requisitos de VRAM.
- Despliegue: API Python, CLI, servidor HTTP local con FastAPI y ejecucion en navegador; el autor no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~200 ms hasta el primer fragmento de audio y ~6x tiempo real en MacBook Air M4.
- Entorno: Python 3.10 a 3.14, gestor uv recomendado, Linux, macOS o Windows.
- Tamano del repositorio: 0,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / texto largo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 3arab-TTS-Small-v1 | ~107,5 M | Texto de longitud arbitraria mediante troceado | Apache 2.0 | Hugging Face y GitHub (sherif1313) | Fine-tune de kyutai/pocket-tts para arabe, CPU-first, streaming y clonacion de voz |
| kyutai/pocket-tts | No disponible | No disponible | No disponible en la informacion | Hugging Face (kyutai) | Modelo base del que deriva 3arab-TTS-Small-v1 |
| Otras alternativas TTS en arabe | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Modelo muy reciente y con poca adopcion (37 descargas, 0 likes): no hay evidencia publica de robustez en produccion.
- No se han publicado benchmarks objetivos de calidad de sintesis (naturalidad, inteligibilidad, MOS) en la informacion disponible.
- Solo soporta arabe; no se indica soporte multilingue.
- No se detallan sesgos conocidos, pero al estar entrenado con 400 horas de voz en arabe puede heredar sesgos de acento, genero y registro del corpus.
- Riesgo de alucinacion o artefactos en la sintesis no documentado; no se especifican tasas de error.
- La clonacion de voz plantea riesgos de uso indebido (suplantacion); la licencia Apache 2.0 no impone restricciones especificas de uso etico en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y las del modelo base kyutai/pocket-tts, cuyos terminos no se detallan en la informacion proporcionada.
- La documentacion menciona objetivos futuros (EPUB, navegacion de capitulos, reanudacion de lectura) que pueden no estar implementados todavia.
- No se dispone de informacion sobre cuantizacion ni sobre despliegue en GPUs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sherif1313/3arab-TTS-Small-v1
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio GitHub: https://github.com/sherif1313/3arab-TTS-Small/
- Demo (Space): https://huggingface.co/spaces/sherif1313/3arab-TTS-Small
- Perfil del autor en Hugging Face: https://huggingface.co/sherif1313/
- Cookbooks (enlace citado en la model card): https://github.com/sherif1313/Arabic-English-handwritten-OCR-v3/tree/main
