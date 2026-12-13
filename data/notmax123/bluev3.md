# notmax123/BlueV3

## Resumen

BlueV3 es un modelo de síntesis de voz (text-to-speech) multilingüe y zero-shot desarrollado por el usuario notmax123, publicado en Hugging Face bajo licencia MIT. Se trata de un sistema completo de TTS que convierte texto en latentes acústicos mediante flow-matching con classifier-free guidance, y que reconstruye la forma de onda a 44,1 kHz mediante un autoencoder de audio independiente. La identidad de la voz se transfiere a partir de un clip de referencia, lo que permite clonación de voz zero-shot sin reentrenamiento. El modelo cubre siete idiomas: hebreo, inglés, alemán, español, italiano, ruso y yiddish.

La versión v3.0.1 (checkpoint `702000`) incorpora un ajuste fino mediante FlowTTS-GRPO, una técnica de aprendizaje por refuerzo descrita en el paper arXiv 2606.23190, con 1.500 iteraciones iniciales más 500 adicionales orientadas a mejorar la distribución de pausas hacia un ritmo de lectura natural. Según la model card, esto reduce la tasa de error de fonemas en hebreo del 1,85 % al 1,53 % y mejora ligeramente la similitud de hablante tanto en hebreo como en inglés.

El modelo resulta relevante para desarrolladores que necesitan un sistema TTS ligero (repo de 0,6 GB), multilingüe y con clonación de voz, con despliegue tanto en PyTorch como en runtime ONNX. Incluye 15 voces preexportadas a partir de hablantes de LibriTTS-R (CC BY 4.0) y un front-end G2P para los siete idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow-matching text-to-latent con classifier-free guidance, duration predictor y autoencoder de audio (codec) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en PyTorch `.pt`; bundle ONNX disponible) |
| Idiomas soportados | Hebreo, inglés, alemán, español, italiano, ruso, yiddish |
| Licencia | MIT (el decodificador del codec es derivado de OpenRAIL-M) |
| Formato de pesos | PyTorch (`.pt`); bundle ONNX en `notmax123/BlueV3-onnx`; codec en `safetensors` |
| Frecuencia de muestreo | 44,1 kHz |
| Punto de operación | 8 pasos Euler, CFG 4.0, speed 1.0, etiquetas de idioma activadas |
| Voces incluidas | 15 (maya, noa, lily, adam, daniel, tamar, shira, yael, emma, sara, david, jonathan, ethan, michael, ariel) |
| Tamaño del repo | 0,6 GB |

## Arquitectura y entrenamiento

BlueV3 se compone de tres módulos principales: un codificador de texto más un campo vectorial entrenado con flow-matching (con pesos EMA y tokens incondicionales para classifier-free guidance), un predictor de duración que determina la longitud de cada fonema y un autoencoder de audio (codec) que reconstruye la señal a 44,1 kHz desde el espacio latente. La identidad de la voz se extrae de un clip de referencia mediante un codificador de referencia, lo que habilita la clonación zero-shot. El checkpoint principal corresponde al paso 702.000 con pesos EMA.

El entrenamiento combina un modelo base text-to-latent (EMA en el paso 700k) con 1.500 iteraciones de FlowTTS-GRPO y 500 iteraciones adicionales con una recompensa específica de pausas, según se describe en el paper arXiv 2606.23190. Los datos de entrenamiento no se detallan en la información disponible (número de horas de audio, composición del corpus, proporción por idioma). Las voces exportadas provienen de hablantes de LibriTTS-R bajo CC BY 4.0. La versión v3.0.1 introduce además un modelo de duración recalibrado para hebreo y un campo `speed_scale` por voz e idioma que ajusta la velocidad solicitada a un ritmo de lectura natural.

## Capacidades

- Síntesis de voz multilingüe en siete idiomas (hebreo, inglés, alemán, español, italiano, ruso, yiddish) con etiquetas de idioma explícitas.
- Clonación de voz zero-shot a partir de un clip de referencia, sin reentrenamiento.
- Generación a 44,1 kHz, con calidad de audio orientada a uso profesional.
- Control de velocidad de habla calibrado por voz e idioma mediante `speed_scale`.
- Modelado de pausas mejorado mediante RL (recompensa de pausas hacia ritmo de lectura).
- Predictor de duración independiente que permite control fino del ritmo.
- Front-ends G2P incluidos para los siete idiomas en el bundle ONNX.
- Despliegue en PyTorch nativo y en runtime ONNX.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada más allá del clip de referencia.

## Casos de uso

- Doblaje y localización de contenido audiovisual: el modelo permite generar voces en siete idiomas manteniendo una identidad de hablante consistente a partir de un clip de referencia, lo que facilita adaptar un mismo locutor a versiones en español, inglés o alemán.
- Audiolibros y narración: gracias al modelado de pausas con RL y al predictor de duración calibrado, el ritmo se aproxima al de lectura natural, adecuado para narraciones largas en hebreo e inglés principalmente.
- Asistentes de voz y atención al cliente: la clonación zero-shot permite desplegar una voz corporativa concreta sin entrenamiento adicional, integrándose en pipelines de diálogo mediante el runtime ONNX.
- Accesibilidad: generación de voz de alta fidelidad (44,1 kHz) para lectores de pantalla y aplicaciones de síntesis para personas con discapacidad visual, con soporte multilingüe.
- Creación de contenido para redes y pódcast: producción rápida de locuciones con voces preexportadas (15 disponibles) y control de velocidad por idioma.
- Investigación en TTS: el modelo sirve como base reproducible (licencia MIT, pesos abiertos, codec separado) para experimentar con flow-matching, GRPO y clonación zero-shot en entornos académicos.
- Prototipado web: la demo en bluetts.com y el bundle ONNX permiten probar la síntesis en navegador sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de test no visto (200 frases en hebreo + 100 en inglés, voces no vistas, 8 pasos, CFG 4):

| Métrica | Antes del RL (700k) | v3.0.1 |
|---|---|---|
| Tasa de error de fonemas (hebreo) | 1,85 % | 1,53 % |
| Similitud de hablante (hebreo) | 0,650 | 0,660 |
| DNSMOS OVRL (hebreo) | 3,39 | 3,41 |
| Tasa de error de palabras (inglés) | 1,82 % | 1,88 % |
| Similitud de hablante (inglés) | 0,660 | 0,671 |
| DNSMOS OVRL (inglés) | 3,34 | 3,35 |

Comprobación por idioma (13 voces x 4 frases por idioma):

| Idioma | Similitud de hablante | UTMOS |
|---|---|---|
| Hebreo | 0,496 | 3,54 |
| Inglés | 0,734 | 4,42 |
| Alemán | 0,441 | 3,91 |
| Español | 0,454 | 3,76 |
| Italiano | 0,432 | 3,78 |
| Ruso | 0,402 | 3,74 |
| Yiddish | 0,278 | 3,85 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo completo ocupa 0,6 GB, por lo que el modelo es ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; se espera funcionamiento en RTX 3060/4060 y superiores. Para producción de alta concurrencia, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño del checkpoint principal y del codec.
- Opciones de despliegue: PyTorch nativo (librería `pytorch`), runtime ONNX (`notmax123/BlueV3-onnx`) y el código de referencia BlueTTS en GitHub. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles; el punto de operación es de 8 pasos Euler con CFG 4.0, lo que sugiere una inferencia relativamente rápida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Frecuencia | Licencia | Clonación zero-shot |
|---|---|---|---|---|---|
| BlueV3 | Flow-matching TTS | 7 | 44,1 kHz | MIT | Sí |
| XTTS-v2 (Coqui) | TTS autoregresivo | 17 | 24 kHz | Coqui Public Model License | Sí |
| Bark (Suno) | TTS generativo | Multilingüe | 24 kHz | MIT | Parcial |
| Piper | TTS ligero | Muchos | 22,05 kHz | MIT/GPL según voz | No |

Los datos de XTTS-v2, Bark y Piper se incluyen como referencia de categoría; no se dispone de comparaciones directas de benchmarks entre BlueV3 y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La similitud de hablante es notablemente baja en yiddish (0,278) y ruso (0,402), lo que indica degradación de la identidad de voz cuando el hablante de referencia no habla el idioma objetivo.
- El rendimiento en hebreo es inferior al de inglés en similitud de hablante (0,496 frente a 0,734) y naturalidad percibida.
- No se documentan sesgos de género, acento o demográficos; la ausencia de esta información es en sí una limitación para despliegues sensibles.
- Riesgo de alucinación acústica y artefactos en textos fuera de dominio o con fonética atípica, dado que no se publican métricas de robustez fuera de los conjuntos de test descritos.
- El decodificador del codec es un derivado de OpenRAIL-M, lo que impone restricciones adicionales de uso más allá de la licencia MIT del modelo principal; conviene revisar `notmax123/blue-codec` antes de uso comercial.
- Las voces preexportadas provienen de LibriTTS-R (CC BY 4.0), lo que exige atribución si se redistribuyen.
- Los checkpoints, estadísticas y voces de versiones anteriores no son compatibles con el codec actual.
- El campo `speed_scale` requiere BlueTTS `main` desde 2026-11-15; versiones anteriores ignoran la calibración de velocidad.
- No hay información sobre el corpus de entrenamiento, lo que dificulta evaluar cobertura lingüística y posibles sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notmax123/BlueV3
- Codec de audio: https://huggingface.co/notmax123/blue-codec
- Bundle ONNX: https://huggingface.co/notmax123/BlueV3-onnx
- Código BlueTTS: https://github.com/maxmelichov/BlueTTS
- Demo en navegador: https://bluetts.com
- Paper FlowTTS-GRPO: arXiv 2606.23190
