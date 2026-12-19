# SahanaAshwath/whisper-tiny-en-US

## Resumen

`SahanaAshwath/whisper-tiny-en-US` es un ajuste fino de `openai/whisper-tiny`, el modelo de reconocimiento automático del habla (ASR) de OpenAI, especializado en el subconjunto en inglés estadounidense del dataset `PolyAI/minds14`. Lo publica la usuaria SahanaAshwath en Hugging Face con licencia Apache 2.0 y pipeline `automatic-speech-recognition`.

El modelo resuelve la transcripción de audio a texto en dominios de atención al cliente y consultas bancarias, el ámbito que cubre `minds14`. Con 37.760.640 parámetros, es un modelo muy pequeño que puede ejecutarse en CPU y en GPUs de consumo, lo que lo hace útil para prototipado rápido y despliegues con recursos limitados.

Su relevancia es limitada: se trata de un experimento de ajuste fino con 500 pasos de entrenamiento, sin model card completada (el autor deja varios apartados como "More information needed"), 0 descargas y 0 likes en el momento de la consulta. Debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), variante tiny |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper tiny procesa ventanas de audio de 30 segundos; el dato no figura en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran cuantizaciones) |
| Idiomas soportados | no disponible en metadatos; el nombre del modelo indica ingles estadounidense (en-US) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante tiny: un transformer encoder-decoder entrenado originalmente para transcripción y traducción de voz, con 37,76 millones de parámetros. El ajuste fino se realizó con la librería `transformers` (versión 5.24.1), PyTorch 2.14.1+cu130, Datasets 3.6.0 y Tokenizers 0.23.3, sobre el dataset `PolyAI/minds14`.

Los hiperparámetros declarados en la model card son: learning rate de 1e-05, batch size de 16 (entrenamiento y evaluación), semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler `constant_with_warmup` con 50 pasos de calentamiento, 500 pasos totales y precisión mixta nativa (Native AMP). No se documenta el número de tokens de audio procesados, la composición exacta del subconjunto utilizado ni si hubo etapas de RLHF o DPO; la model card indica "More information needed" en las secciones de descripción, usos previstos y datos de entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés estadounidense, orientado a dominios de atención al cliente y consultas bancarias del dataset `minds14`.
- Transcripción de audio a texto mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se declara soporte de visión, audio generativo ni otras modalidades más allá de la entrada de audio para transcripción.
- Capacidades multilingües: no disponibles; el ajuste se orienta al subconjunto en inglés estadounidense.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo puede convertir grabaciones de llamadas bancarias o de soporte en texto para su posterior análisis, aprovechando que el ajuste se hizo sobre `minds14`, un dataset de intenciones en servicios financieros.
- Prototipado de asistentes de voz: al ser un modelo de 37,76 millones de parámetros, permite iterar rápidamente en demos de dictado o comandos de voz sin requerir GPU dedicada.
- Enrutamiento de intenciones en IVR: la transcripción generada puede alimentar un clasificador posterior que dirija la llamada al departamento adecuado en un sistema de telefonía automatizada.
- Generación de subtítulos para contenido interno en inglés: útil para transcribir vídeos o audios corporativos en inglés estadounidense cuando no se requiere alta precisión.
- Evaluación comparativa de ajustes finos: sirve como referencia para investigar el efecto de 500 pasos de ajuste sobre Whisper tiny en un subconjunto específico de `minds14`.
- Pipelines de investigación académica: adecuado para experimentos de ASR de bajo coste computacional en entornos con CPU o GPUs de gama de entrada.
- Preprocesado de datos de voz para minería de texto: transcripción masiva de audios en inglés para construir corpus textuales de análisis.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Automatic Speech Recognition | PolyAI/minds14 | WER | 0,3229 |

Evolución durante el entrenamiento (según la model card):

| Training Loss | Epoch | Step | Validation Loss | Wer Ortho | Wer |
|---|---|---|---|---|---|
| 0,2666 | 3,5714 | 100 | 0,4848 | 0,3473 | 0,3394 |
| 0,0258 | 7,1429 | 200 | 0,5654 | 0,3362 | 0,3235 |
| 0,0019 | 10,7143 | 300 | 0,6065 | 0,3337 | 0,3318 |
| 0,0009 | 14,2857 | 400 | 0,6375 | 0,3331 | 0,3323 |
| 0,0006 | 17,8571 | 500 | 0,6566 | 0,3257 | 0,3270 |

En el conjunto de evaluación final se reporta Loss 0,5650, Wer Ortho 0,3356 y Wer 0,3229. No se han publicado resultados de benchmarks adicionales (por ejemplo, LibriSpeech o Common Voice) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (37,76 millones de parámetros en fp32 ocupan aproximadamente 150 MB de pesos); el repositorio completo pesa 0,9 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con al menos 1-2 GB de VRAM es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100).
- Cabe en cualquier GPU de consumo, incluidas integradas con soporte de PyTorch.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face. No se declaran integraciones específicas con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de audio, las opciones habituales de servido de LLM no aplican directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SahanaAshwath/whisper-tiny-en-US | 37,76 M | no disponible | WER 0,3229 en PolyAI/minds14 (no verificado) | Apache 2.0 | Hugging Face, 0 descargas |
| openai/whisper-tiny | 37,76 M | ventanas de audio de 30 s | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, ampliamente utilizado |
| openai/whisper-base | 74 M | ventanas de audio de 30 s | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | ventanas de audio de 30 s | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Whisper porque no se dispone de datos de rendimiento de otros modelos ASR en la información proporcionada. El ajuste fino no declara mejoras verificadas frente al modelo base `openai/whisper-tiny`.

## Limitaciones y advertencias

- Model card incompleta: las secciones de descripción, usos previstos y datos de entrenamiento figuran como "More information needed", lo que dificulta evaluar su comportamiento fuera del dominio de `minds14`.
- Métricas no verificadas: el WER de 0,3229 está marcado como `verified: false` en el `model-index`.
- Riesgo de alucinación en ASR: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en audio con ruido, acentos no representados o vocabulario fuera de dominio.
- Dominio muy restringido: el ajuste se realizó sobre el subconjunto en inglés estadounidense de `minds14` (consultas bancarias), por lo que el rendimiento fuera de ese dominio no está documentado.
- Idioma: no se declaran idiomas soportados en los metadatos; el nombre sugiere inglés estadounidense, pero no hay confirmación explícita.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de `openai/whisper-tiny` conviene revisar las condiciones del modelo base.
- Sin tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.
- Sobreajuste aparente: la training loss cae a 0,0006 mientras la validation loss sube de 0,4848 a 0,6566 entre los pasos 100 y 500, lo que sugiere sobreajuste al conjunto de entrenamiento.
- No apta para producción sin evaluación adicional: al no haber benchmarks fuera de `minds14` ni documentación de limitaciones, se recomienda validarla en el dominio objetivo antes de desplegarla.

## Enlaces

- Hugging Face: https://huggingface.co/SahanaAshwath/whisper-tiny-en-US
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/PolyAI/minds14
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
