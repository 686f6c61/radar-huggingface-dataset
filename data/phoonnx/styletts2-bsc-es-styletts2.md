# Phoonnx/styletts2-bsc-es-styletts2

## Resumen

StyleTTS2-es-bsc es un modelo de síntesis de voz (text-to-speech) en castellano empaquetado en formato ONNX por Phoonnx a partir del modelo original `BSC-LT/styletts2-spanish-multispeaker`, desarrollado por el grupo de tecnologías del lenguaje del Barcelona Supercomputing Center (BSC-LT). El modelo implementa la arquitectura StyleTTS2, un sistema TTS neuronal de dos etapas que combina un codificador acústico basado en difusión estilística con un decodificador y un vocoder integrado, y que permite clonar la voz de un hablante a partir de audio de referencia.

Este repositorio no contiene los pesos originales en PyTorch, sino una conversión a ONNX pensada para ejecutarse con la librería `phoonnx`, que a su vez se integra en el asistente de voz OVOS. El modelo es multihablante: expone siete voces predefinidas (identificadas como `bsc/es-cml10246`, `bsc/es-cml11797`, entre otras) y admite clonación zero-shot desde un clip de referencia. La entrada de texto se procesa mediante fonemización con espeak-ng en alfabeto IPA, lo que condiciona tanto la calidad de pronunciación como los requisitos de instalación.

La relevancia de esta ficha radica en que ofrece una alternativa open source (licencia Apache 2.0) para TTS en castellano de calidad investigadora, ejecutable en CPU mediante ONNX Runtime y desplegable en asistentes domésticos sin depender de servicios en la nube. El tamaño del repositorio (0,8 GB) sugiere pesos en precisión reducida o un vocoder compacto, aunque el autor no detalla la cuantización exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS neuronal de dos etapas con style diffusion y vocoder integrado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; longitud limitada por la frase de entrada) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el autor no especifica precisión) |
| Idiomas soportados | es (castellano) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetado para la librería phoonnx) |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de síntesis de voz que separa el modelado acústico del estilístico. La primera etapa predice representaciones acústicas intermedias condicionadas por un vector de estilo extraído de audio de referencia; la segunda etapa refina esas representaciones y las convierte en forma de onda mediante un decodificador y un vocoder. Esta separación permite transferencia de estilo y clonación de hablante sin reentrenamiento, y es la base de las siete voces predefinidas que expone el paquete.

El modelo original fue entrenado por BSC-LT sobre un corpus multihablante en castellano (el nombre del repositorio upstream, `styletts2-spanish-multispeaker`, así lo indica). No se dispone en la información proporcionada del número de horas de audio, de la composición del dataset, ni de si se aplicaron etapas de RLHF, DPO o ajuste fino perceptual. El empaquetado de Phoonnx no modifica los pesos más allá de la conversión a ONNX y la integración del front-end de texto, que utiliza `scriptconv` y el fonemizador de espeak-ng en alfabeto IPA.

## Capacidades

- Síntesis de voz en castellano a partir de texto plano, con salida en formato WAV.
- Fonemización mediante espeak-ng en alfabeto IPA; el front-end normaliza el texto con `scriptconv` antes de la inferencia.
- Multihablante: siete voces predefinidas (`bsc/es-cml10246`, `bsc/es-cml11797`, `bsc/es-cml12367`, `bsc/es-cml3946`, `bsc/es-cml8882`, `bsc/es-cml9972`, `bsc/es-styletts2`).
- Clonación de hablante a partir de audio de referencia (zero-shot), según indica la model card.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en CPU y GPU mediante ONNX Runtime (implícito en el formato ONNX).
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz domésticos con OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz en `mycroft.conf` y generar respuestas habladas localmente, sin depender de APIs externas, lo que encaja en despliegues de privacidad estricta.
- Lectura de documentos y accesibilidad: conversión de artículos, correos o avisos a audio en castellano para usuarios con discapacidad visual, usando la API `synthesize_wav` sobre frases cortas.
- Generación de audiolibros y pódcasts: las siete voces permiten alternar narradores en un mismo proyecto y la clonación zero-shot facilita mantener la identidad de una voz concreta a lo largo de capítulos.
- Pruebas de voz en aplicaciones móviles o de escritorio: al distribuirse en ONNX, puede integrarse en apps que ya usan ONNX Runtime sin añadir dependencias de PyTorch.
- Localización de contenido: doblaje de vídeos o tutoriales al castellano a partir de guiones de texto, con la posibilidad de clonar la voz del presentador original si se dispone de un clip de referencia.
- Investigación en TTS y evaluación de modelos: al ser Apache 2.0 y estar empaquetado, sirve como baseline reproducible para comparar calidad, prosodia y naturalidad frente a otros sistemas en castellano.
- Sistemas de megafonía o avisos automatizados: generación por lotes de mensajes pregrabados en castellano para transporte, comercio o industria, ejecutando la inferencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,8 GB y el modelo está en ONNX, por lo que es probable que quepa en GPUs de gama baja, pero el autor no publica cifras.
- GPU recomendadas: no disponible. Al ejecutarse con ONNX Runtime, puede usar CUDA o CPU; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no disponible la confirmación explícita, aunque el tamaño del paquete sugiere que cabría en GPUs consumer con 4-8 GB de VRAM.
- Opciones de despliegue: ONNX Runtime a través de `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/styletts2-bsc-es-styletts2 | no disponible | no aplica | Apache 2.0 | ONNX | Hugging Face, vía phoonnx |
| BSC-LT/styletts2-spanish-multispeaker | no disponible | no aplica | Apache 2.0 | PyTorch (upstream) | Hugging Face |
| Otros TTS en castellano open source (p. ej. Coqui TTS, Piper) | no disponible | no aplica | variable | varios | Hugging Face / repos propios |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; solo se confirma que este paquete deriva directamente del modelo de BSC-LT y que su valor diferencial es el empaquetado ONNX y la integración con OVOS.

## Limitaciones y advertencias

- Solo soporta castellano (`es`); no se han validado otros idiomas y la fonemización con espeak-ng puede pronunciar mal palabras de otros idiomas o neologismos.
- La calidad de pronunciación depende de espeak-ng: si se usa el port `espyak` en lugar de espeak-ng nativo, algunos fonemas difieren y ciertas palabras pueden sonar incorrectas, según advierte la propia model card.
- Riesgo de alucinación acústica: como todo TTS neuronal, puede generar artefactos, prosodia extraña o repeticiones en frases largas o con puntuación atípica.
- No se documentan sesgos de género, acento o edad en las voces predefinidas; las siete voces proceden de un corpus multihablante cuyo balance no se detalla.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y de espeak-ng (GPL) por separado, ya que el pipeline completo combina componentes con licencias distintas.
- No hay datos publicados de latencia, throughput ni consumo de memoria, lo que dificulta planificar despliegues en producción con requisitos de tiempo real.
- El proyecto tiene pocas descargas (152) y cero likes en el momento de la consulta, lo que sugiere una comunidad reducida y menor soporte.
- La fecha de creación del repositorio (2026-11-14) es posterior a la de esta ficha; conviene verificar la vigencia y posibles actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoonnx/styletts2-bsc-es-styletts2
- Modelo upstream: https://huggingface.co/BSC-LT/styletts2-spanish-multispeaker
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
- Proyecto OVOS: no disponible en la información proporcionada.
