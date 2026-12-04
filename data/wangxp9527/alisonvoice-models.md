# wangxp9527/alisonvoice-models

## Resumen

AlisonVoice Models es un repositorio espejo que agrupa tres modelos auxiliares de audio utilizados por la aplicación de macOS «AlisonVoice / 灵声配音». No se trata de un modelo generativo de lenguaje, sino de un paquete de artefactos convertidos a Core ML para su ejecución local en Apple Silicon: un separador de fuentes HTDemucs, un conversor de grafemas a fonemas para inglés basado en Kokoro/Misaki y un sistema de diarización de hablantes derivado de pyannote Community-1.

El repositorio lo mantiene el usuario wangxp9527 y su función es servir de espejo de descarga para usuarios de China continental, con Hugging Face como fuente de respaldo. Todos los ficheros se copian sin modificar desde los repositorios upstream y se verifican por SHA-256, por lo que el valor técnico reside en los modelos originales (Meta Demucs, pyannote, WeSpeaker, BUT Speech@FIT) más que en una aportación propia del autor.

La relevancia es acotada: es material de infraestructura para una app de doblaje y separación de audio, no un modelo evaluable de forma aislada. No hay información sobre parámetros totales, contexto ni idiomas de un modelo de lenguaje, porque el repositorio no contiene ninguno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: HTDemucs (separación de fuentes), red de grafemas a fonemas (Kokoro/Misaki), pipeline de diarización pyannote (segmentation + embedding + PLDA) |
| Parametros totales | no disponible (no se especifica recuento; el peso mayor es `weight.bin` de HTDemucs con 190.099.328 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | FP16 en HTDemucs (`HTDemucs_CoreML_FP16`); Core ML con pesos binarios en los modelos auxiliares; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés para el módulo G2P (ficheros `us_*`); el resto de módulos son independientes del idioma |
| Licencia | Mixta: MIT (HTDemucs y Kokoro G2P) y CC-BY-4.0 (diarización) |
| Formato de pesos | Core ML (`.mlpackage`, `.mlmodelc`), safetensors (`us_bart.safetensors`) y JSON (tablas G2P, parámetros PLDA) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: agrega conversiones a Core ML de tres sistemas upstream. El primero es HTDemucs, el separador de fuentes de Meta publicado bajo MIT, convertido a Core ML en FP16 por dexxdean; su peso principal ocupa unos 190 MB y el modelo completo ronda los 43 MB de definición más los pesos. El segundo es el módulo de grafemas a fonemas de Kokoro (port de Misaki), que incluye un modelo BART en safetensors de unos 3 MB y tablas léxicas `us_gold.json` y `us_silver.json` de aproximadamente 3 MB cada una.

El tercer componente es la diarización de hablantes, construida sobre pyannote `speaker-diarization-community-1`, con embeddings de hablante WeSpeaker ResNet34 y parámetros PLDA de BUT Speech@FIT, convertida a Core ML por Fluid Inference. Se compone de cuatro submodelos (`Segmentation`, `Embedding`, `FBank`, `PldaRho`) más ficheros de configuración (`plda-parameters.json`, `xvector-transform.json`). No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF o DPO, porque son modelos de audio preentrenados por terceros.

## Capacidades

- Separación de voces e instrumentales en pistas musicales mediante HTDemucs (voz frente a acompañamiento).
- Diarización de hablantes: identificación de quién habla y cuándo en audio multipersona.
- Extracción de embeddings de hablante (WeSpeaker ResNet34) para verificación o agrupación de voces.
- Segmentación de actividad de voz y extracción de características FBank.
- Conversión de texto inglés a fonemas (G2P) para síntesis de voz.
- Ejecución local en Apple Silicon mediante Core ML, sin dependencia de servidores externos.
- No incluye generación de texto, razonamiento, código, matemáticas, visión ni tool calling.

## Casos de uso

- Doblaje y posproducción de vídeo: la app usa HTDemucs para aislar la voz del acompañamiento musical y facilitar el reemplazo de pistas de diálogo.
- Transcripción con etiquetado de hablantes: la diarización de pyannote permite atribuir cada fragmento a un interlocutor en reuniones o entrevistas, combinable con un ASR externo.
- Limpieza de audio para podcast: separación de voz y música para aplicar reducción de ruido o ecualización solo a la pista de voz.
- Verificación biométrica de voz: los embeddings de hablante permiten comparar muestras y decidir si pertenecen a la misma persona.
- Preparación de datos para TTS: el módulo G2P en inglés convierte texto en fonemas antes de alimentar un sintetizador Kokoro.
- Herramientas de accesibilidad en macOS: subtitulado con identificación de interlocutor integrado en la app de escritorio.
- Investigación en procesamiento de audio: uso de los modelos Core ML como referencia para comparar latencia y calidad frente a implementaciones PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución exclusiva en plataformas Apple compatibles con Core ML (macOS/iOS con Neural Engine o GPU integrada); no hay versiones para CUDA ni ROCm.
- HTDemucs en FP16 ocupa aproximadamente 190 MB de pesos, por lo que cabe holgadamente en cualquier Mac con Apple Silicon.
- El conjunto de diarización suma alrededor de 22 MB de pesos entre `Segmentation`, `Embedding`, `FBank` y `PldaRho`.
- El módulo G2P ocupa unos 9 MB en total (modelo BART más tablas léxicas).
- No se documentan latencias ni throughput; al ser Core ML, el rendimiento depende del chip (M1, M2, M3, M4) y del uso del Neural Engine.
- Opciones de despliegue: Core ML nativo en apps macOS/iOS; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos formatos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AlisonVoice Models (este repo) | Paquete de audio Core ML | ~0,3 GB en total | MIT + CC-BY-4.0 | Core ML, safetensors | Hugging Face (espejo) |
| dexxdean/htdemucs-coreml | Separación de fuentes | ~233 MB (modelo + pesos) | MIT | Core ML | Hugging Face |
| FluidInference/speaker-diarization-coreml | Diarización | ~22 MB | CC-BY-4.0 | Core ML | Hugging Face |
| pyannote/speaker-diarization-community-1 | Diarización | no disponible | CC-BY-4.0 (con condiciones de acceso) | PyTorch | Hugging Face |

La comparativa se limita a los upstream directos, ya que el repositorio no compite con modelos de lenguaje ni de propósito general.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni responde a prompts; cualquier evaluación tipo MMLU o HumanEval no aplica.
- Dependencia de Core ML: solo funciona en el ecosistema Apple; no hay pesos para PyTorch, ONNX o CUDA en este repositorio.
- Licencia mixta: el componente de diarización es CC-BY-4.0 y exige atribución a pyannote, WeSpeaker y BUT Speech@FIT; el uso comercial requiere revisar los términos de cada upstream.
- El módulo G2P solo cubre inglés (`us_*`); no hay soporte documentado para otros idiomas.
- El repositorio es un espejo sin modificaciones: los errores o limitaciones de los modelos originales se heredan íntegramente.
- Riesgo de deriva si los upstream cambian: la verificación por SHA-256 protege la integridad, pero no hay garantía de actualizaciones.
- Sin métricas publicadas de calidad (DER en diarización, SDR en separación), por lo que la evaluación debe hacerse de forma empírica.
- El tamaño del repo (0,3 GB) y las 5 descargas indican un uso muy minoritario; no hay comunidad ni soporte documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wangxp9527/alisonvoice-models
- Upstream HTDemucs Core ML: https://huggingface.co/dexxdean/htdemucs-coreml
- Upstream G2P Kokoro/Misaki: https://huggingface.co/beshkenadze/kitten-tts-g2p
- Upstream diarización Core ML: https://huggingface.co/FluidInference/speaker-diarization-coreml
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
