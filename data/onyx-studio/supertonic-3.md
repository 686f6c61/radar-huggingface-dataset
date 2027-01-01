# Onyx-Studio/supertonic-3

## Resumen

Supertone Supertonic 3 es un sistema de síntesis de voz (text-to-speech) publicado por Supertone y distribuido en este repositorio como espejo oficial de respaldo por Onyx Studio (OnyxCue / OnyxPen). El repositorio contiene los pesos convertidos a formato ONNX, lo que permite ejecutar la inferencia sin depender de PyTorch y facilita el despliegue en entornos de producción ligeros, CPU o dispositivos con recursos limitados.

El pipeline está dividido en cuatro componentes: un codificador de texto (`text_encoder.onnx`, 36,4 MB), un predictor de duración (`duration_predictor.onnx`, 3,7 MB), un estimador de vectores (`vector_estimator.onnx`, 256,5 MB) y un vocoder (`vocoder.onnx`, 101,4 MB), acompañados de estilos de voz predefinidos en JSON (cinco voces femeninas y cinco masculinas). El tamaño total del repositorio es de unos 0,4 GB.

Es relevante ahora porque ofrece una alternativa de TTS basada en ONNX con licencia Open RAIL-M, pensada para integraciones en aplicaciones de escritorio y servicios donde el coste de cómputo y la portabilidad del formato pesan más que el acceso a los pesos originales en PyTorch. No es un modelo de lenguaje: es un modelo generativo de audio, por lo que las capacidades de razonamiento, código o tool calling no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS neuronal en ONNX (text encoder, duration predictor, vector estimator y vocoder); familia concreta no disponible |
| Parametros totales | no disponible (el repositorio no publica recuento de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de contexto de un LLM) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en ONNX sin indicar cuantizacion) |
| Idiomas soportados | no disponibles (el campo `language` no esta informado en la model card) |
| Licencia | BigScience Open RAIL-M (pesos) / MIT (codigo de inferencia) |
| Formato de pesos | ONNX (`onnx/*.onnx`) y estilos de voz en JSON (`voice_styles/*.json`) |

## Arquitectura y entrenamiento

La arquitectura es un sistema de síntesis de voz por etapas, empaquetado como modelos ONNX independientes. El `text_encoder.onnx` convierte la entrada de texto en representaciones; el `duration_predictor.onnx` estima la duración de cada segmento; el `vector_estimator.onnx` genera las trayectorias acústicas y el `vocoder.onnx` sintetiza la forma de onda final. El archivo `unicode_indexer.json` define el mapeo de caracteres y el `tts.json` recoge la configuración del pipeline. Los diez archivos de `voice_styles/` (F1-F5 y M1-M5) permiten condicionar la voz generada mediante estilos de aproximadamente 285 KB cada uno.

No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o algún tipo de ajuste por preferencias. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Los SHA-256 de cada archivo están listados en la model card para verificar la integridad de la copia frente al repositorio upstream.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto plano.
- Selección de estilo de voz mediante perfiles JSON predefinidos (cinco femeninos: F1-F5; cinco masculinos: M1-M5).
- Control de duración mediante un predictor de duración dedicado.
- Ejecución en formato ONNX, compatible con runtimes ONNX sin necesidad de PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingües: no disponibles; el campo de idiomas no está informado.
- No soporta visión ni audio como entrada; la entrada es texto y la salida es audio.

## Casos de uso

- Narración de contenidos en aplicaciones de escritorio: el pipeline ONNX permite integrar síntesis de voz en apps multiplataforma sin dependencias de PyTorch, usando las voces F1-F5 y M1-M5 para distintos locutores.
- Generación de audiolibros y boletines: el predictor de duración y los estilos de voz permiten producir locuciones consistentes por capítulo y controlar el ritmo.
- Asistentes de accesibilidad: lectura en voz alta de texto en interfaces para personas con discapacidad visual, con despliegue en equipos de recursos limitados gracias al tamaño de 0,4 GB del repositorio.
- Integración en servicios de atención al cliente: generación de respuestas locutadas a partir de texto en sistemas IVR, aprovechando la licencia Open RAIL-M y la portabilidad ONNX.
- Pipelines de vídeo y multimedia: síntesis de voz para locuciones en herramientas de edición, generando audio mediante los archivos de estilo definidos.
- Pruebas en CI de sistemas de audio: los checksums SHA-256 publicados permiten validar que los pesos desplegados coinciden con los del upstream en pipelines automatizados.
- Despliegue en dispositivos perimetrales: el formato ONNX y el tamaño reducido de los componentes facilitan la inferencia en CPU o hardware sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas MOS, WER, ni comparaciones de calidad con otros sistemas de TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; los pesos suman aproximadamente 0,4 GB en disco, por lo que el consumo de memoria es reducido y compatible con ejecución en CPU.
- GPU recomendadas: no disponible; al distribuirse en ONNX puede ejecutarse con runtimes ONNX en GPU o CPU, pero no se documentan recomendaciones concretas.
- ¿Cabe en GPU de consumo? Sí, por el tamaño del modelo (0,4 GB en disco), es viable en GPU de consumo como RTX 4090 o similares, aunque no se publica confirmación oficial.
- Opciones de despliegue: runtimes ONNX (ONNX Runtime), con soporte de ejecución en CPU y GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables en la documentación disponible. Se indica "no disponible" para la comparación con alternativas de la misma categoría (sistemas TTS).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supertonic 3 (este repo) | no disponible | no disponible | no disponible | Open RAIL-M / MIT (código) | ONNX en Hugging Face (espejo Onyx-Studio) |
| Alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluación de sesgos en las voces o estilos generados.
- Riesgo de alucinación: en TTS el riesgo equivale a errores de pronunciación o prosodia, no a inventar contenido; no se aportan métricas de fidelidad.
- Limitaciones de contexto o idioma: el campo de idiomas no está informado, por lo que no se puede garantizar el soporte multilingüe.
- Restricciones de licencia: los pesos están bajo BigScience Open RAIL-M, con las restricciones de uso de Attachment A; el uso comercial debe cumplir dichos términos. El código de inferencia está bajo MIT.
- Caveat de producción: este repositorio es un espejo de respaldo mantenido por Onyx Studio; la fuente original es Supertone/supertonic-3. Se recomienda verificar los SHA-256 publicados antes de desplegar y comprobar que el upstream no ha cambiado desde la última sincronización.
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento, código ni tool calling.
- La ausencia de datos de benchmarks impide comparar su calidad objetiva con otros TTS antes de integrarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Onyx-Studio/supertonic-3
- Repositorio upstream: https://huggingface.co/Supertone/supertonic-3
- Sitio del mantenedor: https://onyxpen.app
- Contacto del mantenedor: mailto:contact.onyxpen@gmail.com
- Licencia (archivo `LICENSE` en el repo): https://huggingface.co/Onyx-Studio/supertonic-3/blob/main/LICENSE
- Configuración TTS: https://huggingface.co/Supertone/supertonic-3/resolve/main/onnx/tts.json
- Índice Unicode: https://huggingface.co/Supertone/supertonic-3/resolve/main/onnx/unicode_indexer.json
- Predictor de duración: https://huggingface.co/Supertone/supertonic-3/resolve/main/onnx/duration_predictor.onnx
- Codificador de texto: https://huggingface.co/Supertone/supertonic-3/resolve/main/onnx/text_encoder.onnx
- Estimador de vectores: https://huggingface.co/Supertone/supertonic-3/resolve/main/onnx/vector_estimator.onnx
- Vocoder: https://huggingface.co/Supertone/supertonic-3/resolve/main/onnx/vocoder.onnx
- Estilos de voz: https://huggingface.co/Supertone/supertonic-3/tree/main/voice_styles
