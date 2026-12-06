# Phoonnx/vits-ru_ru-free_multispeaker-low

## Resumen

El modelo `vits-ru_ru-free_multispeaker-low` es un sistema de síntesis de voz (text-to-speech) en ruso empaquetado por Phoonnx a partir del modelo original de utrobinmv (`utrobinmv/tts_ru_free_hf_vits_low_multispeaker`). Se trata de una implementación de la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) exportada a formato ONNX para su uso con la librería phoonnx, orientada a entornos de inferencia ligera y despliegue en asistentes de voz como OVOS.

El modelo está diseñado específicamente para ruso (ru-RU) y acepta caracteres del texto como entrada directa (front-end basado en grafemas, sin fonemización explícita), lo que simplifica el pipeline pero limita el control prosódico fino. Su etiqueta "low" indica una variante de baja capacidad orientada a eficiencia computacional, y "multispeaker" señala soporte para múltiples voces dentro del mismo modelo.

Es relevante para desarrolladores que necesitan un TTS ruso ligero, con licencia Apache 2.0, ejecutable en CPU mediante ONNX Runtime y con integración directa en el ecosistema OVOS/Mycroft. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja su orientación a despliegues con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end, variacional con aprendizaje adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por caracteres) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~0,1 GB |
| Entrada de texto | caracteres (graphemes) mediante `GraphemePhonemizer` de scriptconv |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de dominio temporal y espectral, además de una alineación monotónica latente que sustituye a los tradicionales modelos de duración separados. El modelo aquí presentado es la variante "low" y "multispeaker" del trabajo de utrobinmv, exportada a ONNX por Phoonnx para su ejecución con ONNX Runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o fine-tuning adicionales. El front-end utiliza un `GraphemePhonemizer` de la librería scriptconv, lo que implica que el modelo consume directamente caracteres del texto ruso sin conversión fonética explícita, una decisión que simplifica el pipeline pero puede afectar a la naturalidad en palabras con pronunciación irregular.

## Capacidades

- Síntesis de voz en ruso (ru-RU) a partir de texto plano.
- Soporte multihablante (multispeaker), con selección de voz mediante la API de phoonnx.
- Entrada directa por grafemas, sin necesidad de fonemización externa.
- Exportación a ONNX para inferencia en CPU y GPU mediante ONNX Runtime.
- Integración con el ecosistema OVOS/Mycroft a través del plugin `ovos-tts-plugin-phoonnx`.
- Generación de audio en formato WAV mediante `synthesize_wav`.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en ruso para OVOS/Mycroft: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar esta voz en `mycroft.conf` y obtener respuestas habladas en ruso con un modelo ligero ejecutable en CPU.
- Sistemas de lectura de notificaciones o alertas en aplicaciones de escritorio: al ocupar ~0,1 GB y ejecutarse sobre ONNX Runtime, puede integrarse en aplicaciones de escritorio o embebidas sin requerir GPU.
- Generación de audiolibros o contenido narrado en ruso: la naturaleza multispeaker permite alternar voces para distintos personajes o secciones.
- Accesibilidad para personas con discapacidad visual: lectura de texto en pantalla en ruso con latencia baja y sin dependencia de servicios en la nube.
- Prototipado rápido de interfaces conversacionales en ruso: la instalación vía `pip install --pre phoonnx` y la API de `TTSModelManager` permiten tener un TTS funcional en pocas líneas de código.
- Sistemas de megafonía o anuncios automatizados en entornos con recursos limitados: la variante "low" prioriza eficiencia sobre calidad máxima, adecuada para anuncios inteligibles en tiempo real.
- Investigación en TTS para ruso: al ser un modelo Apache 2.0 exportado a ONNX, sirve como baseline reproducible para comparativas o para experimentos de fine-tuning sobre la arquitectura VITS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo de ~0,1 GB en ONNX, es probable que quepa holgadamente en memoria de CPU, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; el modelo está pensado para inferencia ONNX, que puede ejecutarse en CPU o en GPU compatibles con ONNX Runtime.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1 GB de memoria, aunque no hay confirmación oficial.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Multihablante | Licencia | Formato | Tamano |
|---|---|---|---|---|---|---|
| Phoonnx/vits-ru_ru-free_multispeaker-low | VITS | ru | Sí | Apache 2.0 | ONNX | ~0,1 GB |
| utrobinmv/tts_ru_free_hf_vits_low_multispeaker | VITS | ru | Sí | Apache 2.0 | no disponible | no disponible |
| Otros modelos VITS de la colección Phoonnx | VITS | varios | variable | variable | ONNX | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso (ru-RU); no es multilingüe.
- Al usar entrada por grafemas, puede presentar errores de pronunciación en palabras con ortografía irregular o extranjerismos.
- La variante "low" prioriza eficiencia sobre calidad, por lo que la naturalidad y prosodia pueden ser inferiores a modelos TTS de mayor tamaño.
- Riesgo de artefactos o entonación plana en textos largos o con puntuación compleja; no se documenta manejo de prosodia avanzada.
- No se dispone de información sobre sesgos de voz (género, edad, acento) ni sobre la composición del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream original.
- No apto para clonación de voz ni control fino de emociones; es un TTS multispeaker básico.
- La fecha de creación indicada (2026-11-14) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ru_ru-free_multispeaker-low
- Modelo upstream: https://huggingface.co/utrobinmv/tts_ru_free_hf_vits_low_multispeaker
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
