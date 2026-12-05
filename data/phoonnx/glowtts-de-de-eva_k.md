# Phoonnx/glowtts-de-de-eva_k

## Resumen

Glow-TTS es un modelo de síntesis de voz (text-to-speech) basado en arquitectura Glow-TTS, originalmente desarrollado por Rhasspy como parte del proyecto Larynx. Esta variante concreta, `glowtts-de-de-eva_k`, corresponde a la voz alemana `de-de_eva_k` y ha sido reempaquetada por Phoonnx en formato ONNX para su uso con la librería `phoonnx`, una biblioteca de TTS en Python orientada a entornos OVOS (Open Voice OS). El modelo genera un espectrograma a partir de fonemas IPA y delega la síntesis de audio final en el vocoder HiFi-GAN `hifigan-multi-vctk-small`.

El modelo resuelve el problema de la síntesis de voz offline para alemán estándar (`de-DE`) en asistentes de voz y sistemas embebidos, sin dependencia de servicios en la nube. Su relevancia actual radica en que permite integrar TTS local de baja latencia en pipelines de asistentes domésticos y aplicaciones de accesibilidad, aunque se trata de un modelo heredado de la familia Larynx v1.0, con un tamaño de repositorio de 0,1 GB y una adopción muy limitada (120 descargas, 0 likes en Hugging Face).

No se dispone de información sobre el número de parámetros, la longitud de contexto o los datos de entrenamiento en la documentación proporcionada. La licencia figura como "other" sin especificarse, y el autor advierte explícitamente que no hay licencia registrada, por lo que debe consultarse el repositorio upstream antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico generador de espectrogramas) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase, no por contexto largo) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | aleman (`de-DE`) |
| Licencia | `other` (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder asociado | `hifigan-multi-vctk-small` (Phoonnx) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz de tipo flow-based que aprende una correspondencia monotónica entre fonemas y frames de espectrograma mediante normalizing flows y alineamiento monotónico (MAS, Monotonic Alignment Search). A diferencia de los modelos autorregresivos tipo Tacotron, Glow-TTS permite síntesis paralela, lo que reduce la latencia de generación del espectrograma. La salida del modelo es un espectrograma mel que posteriormente es convertido a forma de onda por el vocoder HiFi-GAN `hifigan-multi-vctk-small`, descargado automáticamente por `phoonnx` junto con la voz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. El modelo procede del release v1.0 de Larynx (`github.com/rhasspy/larynx`), un proyecto de TTS offline de Rhasspy, y ha sido únicamente reempaquetado en ONNX por Phoonnx; no se documenta ningún reentrenamiento ni modificación de pesos. La entrada de texto se procesa mediante `scriptconv` con el fonemizador `GruutPhonemizer` del paquete `scriptconv.phonemizers.mul`, que normaliza el texto y lo convierte a fonemas IPA antes de la inferencia.

## Capacidades

- Síntesis de voz en alemán estándar (`de-DE`) a partir de texto plano.
- Generación de espectrogramas mel y conversión a audio WAV mediante vocoder HiFi-GAN.
- Fonemización automática de texto alemán mediante gruut e IPA.
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución offline en Python mediante la librería `phoonnx`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada exclusivamente al alemán en esta variante.

## Casos de uso

- Asistentes de voz domésticos offline: el modelo puede sintetizar respuestas en alemán dentro de OVOS sin conexión a internet, integrándose mediante `mycroft.conf` con el plugin `ovos-tts-plugin-phoonnx` y la voz `larynx/de-de-eva_k-glow_tts`.
- Sistemas de accesibilidad para lectura de texto: conversión de documentos o notificaciones a voz en alemán en aplicaciones de escritorio o móviles que requieran privacidad y funcionamiento local.
- Generación de avisos y locuciones en dispositivos embebidos: por su reducido tamaño (0,1 GB) y su formato ONNX, es adecuado para Raspberry Pi u otros dispositivos de recursos limitados que necesiten TTS en alemán.
- Prototipado rápido de interfaces conversacionales: la instalación vía `pip install --pre phoonnx "scriptconv[gruut]"` permite tener un pipeline TTS funcional en minutos para pruebas de concepto en alemán.
- Síntesis por lotes de contenido educativo o audiolibros cortos: la generación paralela de Glow-TTS permite procesar frases de forma eficiente sin dependencia de API externas.
- Integración en pipelines de investigación en TTS: como referencia reproducible de la familia Larynx v1.0 para comparativas con modelos más modernos (VITS, FastSpeech 2, etc.) en alemán.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño del repositorio (0,1 GB) se estima un consumo bajo, inferior a 1 GB, aunque no se confirma.
- GPU recomendadas: no especificadas por el autor; el modelo está empaquetado en ONNX, por lo que puede ejecutarse en CPU o en GPU con runtime ONNX.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no hay confirmación oficial.
- Opciones de despliegue: `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Phoonnx/glowtts-de-de-eva_k` | Glow-TTS + HiFi-GAN | de-DE | 0,1 GB (repo) | other (sin registrar) | Hugging Face (Phoonnx) |
| Otras voces Larynx v1.0 (Rhasspy) | Glow-TTS + HiFi-GAN | varios | similar | otras licencias upstream | GitHub Rhasspy |
| Modelos VITS multilingües | VITS | multilingüe | mayor | variable | Hugging Face |
| Piper (Rhasspy) | VITS | multilingüe | variable | MIT (mayoría) | GitHub Rhasspy |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no registrada: el autor indica explícitamente que no hay licencia documentada y recomienda consultar el release upstream antes de usar el modelo; esto supone un riesgo para uso comercial.
- Modelo heredado: procede del release v1.0 de Larynx, sin reentrenamiento ni actualizaciones documentadas; puede quedar por detrás de modelos TTS más recientes en naturalidad.
- Idioma restringido: solo alemán (`de-DE`); no soporta otros idiomas ni cambio de voz.
- Entrada dependiente de fonemización: requiere el fonemizador gruut y el paquete `scriptconv[gruut]`; errores en la normalización del texto pueden degradar la síntesis.
- Sin datos de sesgos: no se documentan sesgos conocidos, pero al ser una voz única (`eva_k`) no hay diversidad de hablantes.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí puede producir prosodia incorrecta o artefactos en frases fuera del dominio de entrenamiento.
- Adopción muy limitada (120 descargas, 0 likes): escasa validación comunitaria y soporte.
- No apto para tareas de lenguaje: no genera texto, no razona ni soporta tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-de-de-eva_k
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_eva_k-glow_tts.tar.gz
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
