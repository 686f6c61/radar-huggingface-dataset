# Phoonnx/vits-pl_pl-justyna

## Resumen

vits-pl_pl-justyna es un modelo de síntesis de voz (text-to-speech) en formato ONNX basado en la arquitectura VITS, especializado en polaco (pl-PL). Lo publica Phoonnx, el proyecto detrás de la librería de TTS ONNX homónima, pero el modelo original lo desarrolla WitoldG dentro del repositorio `WitoldG/polish_piper_models`. Phoonnx se limita a empaquetar y distribuir los pesos para que funcionen con su runtime, de modo que la autoría técnica del modelo corresponde a WitoldG y la del formato de distribución a Phoonnx.

El modelo resuelve el problema de generar voz sintética en polaco a partir de texto, con una voz concreta identificada como "justyna". Es relevante para desarrolladores que necesitan un TTS ligero, ejecutable en local y sin dependencias de servicios en la nube, integrable tanto en Python como en el asistente OVOS. El repositorio ocupa solo 0,1 GB, lo que refleja un modelo compacto pensado para inferencia en CPU o GPU modesta.

La entrada del modelo no es texto plano, sino fonemas espeak en alfabeto IPA, generados por espeak-ng o por el port espyak que incluye el extra `phoonnx[espeak]`. El modelo tiene una licencia MIT y está etiquetado para el pipeline `text-to-speech`. No se dispone de datos sobre número de parámetros, longitud de contexto ni composición del dataset de entrenamiento en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | polaco (pl-PL) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Librería de inferencia | phoonnx |
| Tamaño del repositorio | 0,1 GB |
| Pipeline | text-to-speech |
| Autor original | WitoldG |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción y de confrontación. Genera forma de onda directamente a partir de la representación intermedia, sin necesidad de un vocoder separado en tiempo de inferencia.

En este caso, el modelo se distribuye como un grafo ONNX, lo que permite ejecutarlo con la librería phoonnx en Python y en OVOS, así como en el navegador mediante phoonnx.js. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o ajuste fino adicional. El front-end de texto lo aporta scriptconv, que normaliza el texto y lo convierte a fonemas espeak mediante `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`. La model card advierte que algunos fonemas de espyak difieren de los de espeak-ng, lo que puede provocar pronunciaciones incorrectas en determinadas palabras si se usa el port en lugar del binario nativo.

## Capacidades

- Síntesis de voz a partir de texto en polaco (pl-PL), con salida en formato WAV.
- Generación de audio mediante fonemas espeak en alfabeto IPA como representación intermedia.
- Ejecución local en Python a través de `phoonnx.model_manager.TTSModelManager`.
- Integración con el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecución en navegador con phoonnx.js, con demo en vivo en tigregotico.pt/demo.
- Voz única identificada como "justyna"; no se documentan capacidades de cambio de hablante, emoción ni control de prosodia.
- No se documentan capacidades de clonación de voz, multilingüismo, tool calling ni razonamiento multi-paso, por tratarse de un modelo puramente de TTS.

## Casos de uso

- Lectura de contenido en polaco para accesibilidad: el modelo convierte artículos, documentos o notificaciones en audio, adecuado por su tamaño reducido (0,1 GB) y su ejecución local sin coste por petición.
- Asistente de voz doméstico con OVOS: se selecciona la voz `piper_community/WitoldG/pl-PL_justyna` en `mycroft.conf` y el plugin `ovos-tts-plugin-phoonnx` gestiona la síntesis de respuestas en tiempo real.
- Generación de audiolibros o pódcast en polaco: al ser un modelo ONNX ligero, se puede procesar texto por lotes en CPU sin necesidad de GPU dedicada.
- Sistemas de navegación o avisos por voz: la síntesis local permite generar indicaciones en polaco sin depender de conectividad ni de APIs externas.
- Pruebas de integración continua para pipelines de TTS: al ser un modelo pequeño y con licencia MIT, se puede incluir en tests automatizados que verifiquen la generación de audio en cada build.
- Aplicaciones web con TTS en el navegador: mediante phoonnx.js se puede sintetizar voz polaca en el cliente, reduciendo la latencia y evitando enviar texto a servidores externos.
- Prototipado de interfaces conversacionales en polaco: la licencia MIT y el formato ONNX facilitan incorporar la voz en demos y MVPs sin negociar licencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) se trata de un modelo que cabe holgadamente en memoria de cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, y el modelo está pensado para funcionar también en CPU.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del artefacto.
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx` (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-pl_pl-justyna (este) | VITS | pl-PL | ONNX | MIT | Hugging Face, phoonnx, OVOS |
| WitoldG/polish_piper_models (upstream) | VITS / Piper | pl-PL | Piper | no disponible en la información | Hugging Face |
| Otros modelos VITS de la colección Phoonnx | VITS | varios | ONNX | MIT (según colección) | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo con alternativas. La comparación se limita a arquitectura, idioma, formato y licencia.

## Limitaciones y advertencias

- Modelo monoidioma: solo soporta polaco (pl-PL); no se documenta cobertura de otras lenguas.
- Dependencia de espeak-ng: sin el binario instalado, la síntesis puede producir palabras mal pronunciadas si se usa el port espyak, según advierte la propia model card.
- Voz única: no hay control de hablante, emoción ni prosodia más allá de lo que permita el texto de entrada.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento, siglas o neologismos.
- Sin datos de entrenamiento publicados: se desconoce la composición del dataset, lo que dificulta evaluar sesgos de pronunciación o cobertura dialectal.
- Licencia MIT: permite uso comercial, pero la model card remite a los términos del release upstream, que no se detallan en la información disponible.
- No apto para tareas de razonamiento, código o visión: es exclusivamente un modelo de síntesis de voz.
- Fecha de creación del repositorio (2026-11-14) posterior a la fecha actual de referencia; conviene verificar la vigencia del artefacto antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-pl_pl-justyna
- Repositorio upstream: https://huggingface.co/WitoldG/polish_piper_models
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
