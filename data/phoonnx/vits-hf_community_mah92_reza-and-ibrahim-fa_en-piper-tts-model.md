# Phoonnx/vits-hf_community_mah92_Reza-And-Ibrahim-FA_EN-Piper-TTS-Model

## Resumen

El modelo `Phoonnx/vits-hf_community_mah92_Reza-And-Ibrahim-FA_EN-Piper-TTS-Model` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario mah92 y empaquetado por Phoonnx para su librería de inferencia ONNX homónima. Su función es convertir texto en persa (fa-IR) en audio inteligible, partiendo de una representación fonémica intermedia generada con espeak-ng.

El modelo se distribuye en formato ONNX dentro de un repositorio de apenas 0,1 GB, lo que refleja un tamaño compacto típico de los modelos VITS orientados a despliegue en dispositivos con recursos limitados. Está pensado para integrarse en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, así como en aplicaciones Python que usen la librería phoonnx directamente.

La relevancia de esta ficha radica en que se trata de un modelo de nicho, con muy poca tracción (91 descargas, 0 likes) y documentación mínima, pero con licencia CC0-1.0, lo que lo hace especialmente atractivo para proyectos que necesiten una voz persa sin restricciones de uso comercial. No obstante, la información pública disponible es muy escasa y muchos parámetros técnicos no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de tokens) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | persa (fa-IR) |
| Licencia | CC0-1.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial multiperiodo durante el entrenamiento. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder externo. En este caso concreto, la entrada no es texto crudo sino fonemas espeak-ng en IPA, que phoonnx genera mediante la librería scriptconv.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en TTS). Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de VITS. El modelo es una conversión del original `mah92/Reza-And-Ibrahim-FA_EN-Piper-TTS-Model` al formato ONNX empaquetado por Phoonnx.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en persa (fa-IR).
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemización de entrada mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Integración con OVOS como plugin de TTS (`ovos-tts-plugin-phoonnx`).
- Ejecución en navegador mediante phoonnx.js (según la documentación del proyecto).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en persa: integración en OVOS o en cualquier aplicación Python que use phoonnx para dotar de voz a un asistente conversacional en fa-IR, aprovechando el plugin oficial y la configuración vía `mycroft.conf`.
- Lectura de contenido web en persa: convertir artículos o notificaciones a audio para aplicaciones de accesibilidad o podcasts automatizados, gracias al tamaño reducido del modelo (0,1 GB) que permite ejecución en servidores modestos.
- Sistemas de anuncios públicos: generación de avisos hablados en persa para aeropuertos, estaciones o comercios, con despliegue en dispositivos edge al ser un modelo ONNX ligero.
- Audiolibros y narración automatizada: síntesis de textos largos en persa dividiendo el contenido en frases y concatenando los WAV resultantes, con la ventaja de la licencia CC0 que no impone restricciones comerciales.
- Pruebas de integración en pipelines de CI/CD: verificación automatizada de la calidad de síntesis o de la fonemización espeak en entornos de desarrollo, usando el modelo como referencia ligera.
- Aplicaciones educativas de aprendizaje de persa: generación de pronunciaciones de ejemplo para vocabulario o frases, con la salvedad de que la calidad depende de la fonemización espeak.
- Prototipado rápido de interfaces de voz: al ser un modelo pequeño y con licencia permisiva, sirve para validar ideas de producto antes de invertir en modelos TTS comerciales de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) se infiere un consumo muy bajo, probablemente inferior a 1 GB, aunque no se documenta.
- GPU recomendadas: no disponible; el modelo ONNX puede ejecutarse en CPU sin problemas dados sus requisitos reducidos.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada (CPU, Raspberry Pi y similares), aunque no se aportan cifras oficiales.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), OVOS mediante `ovos-tts-plugin-phoonnx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (mah92 Reza-And-Ibrahim) | VITS | fa-IR | CC0-1.0 | ONNX | Hugging Face, 91 descargas |
| Piper TTS (voces comunitarias) | VITS | Multiples | Varía por voz | ONNX | Amplia coleccion en Hugging Face |
| Coqui TTS (modelos VITS) | VITS | Multiples | Varía (MPL-2.0 en el framework) | Checkpoint PyTorch | Hugging Face, GitHub |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Documentación muy escasa: no se detallan parámetros, datos de entrenamiento ni métricas de calidad.
- Modelo de nicho con solo 91 descargas y 0 likes, lo que sugiere poca validación por parte de la comunidad.
- Dependencia de espeak-ng: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la propia model card.
- Cobertura lingüística limitada al persa (fa-IR); no se documenta soporte multilingüe pese a que el nombre del modelo original incluye "FA_EN".
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí puede producir pronunciaciones incorrectas o audio defectuoso ante fonemas mal formados.
- Licencia CC0-1.0: permisiva para uso comercial, pero conviene verificar que la licencia declarada por Phoonnx coincide con la del modelo original de mah92.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con un corpus no especificado, pueden existir sesgos de pronunciación o prosodia según el hablante de referencia.
- No apto para tareas de razonamiento, generación de texto ni agentes; es exclusivamente un modelo TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_mah92_Reza-And-Ibrahim-FA_EN-Piper-TTS-Model
- Modelo original upstream: https://huggingface.co/mah92/Reza-And-Ibrahim-FA_EN-Piper-TTS-Model
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
