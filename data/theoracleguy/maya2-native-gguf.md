# theoracleguy/Maya2-Native-GGUF

## Resumen

Maya2 Native GGUF es una conversión al formato GGUF del modelo text-to-speech Maya2 Native, desarrollado por Maya Research y empaquetada por el usuario theoracleguy para su uso con audio.cpp, la librería empleada por OpenVox en Windows. El modelo resuelve síntesis de voz multilingüe con clonación de voz a partir de audio de referencia, cubriendo inglés y once idiomas de la India (hindi, bengalí, maratí, guyaratí, panyabí, odia, asamés, tamil, telugu, canarés y malabar).

La arquitectura combina un backbone Qwen3 con un decodificador de profundidad, el códec de audio Mimi de Kyutai y un codificador de hablante SpeechBrain ECAPA-TDNN. El paquete incluye 20 voces integradas y permite clonar voces desde audio de referencia. Cada archivo GGUF es autocontenido e incluye pesos, códec, codificador de hablante, tokenizador y especificación del modelo.

Su relevancia radica en ofrecer una alternativa Apache-2.0 para TTS multilingüe con clonación de voz, ejecutable localmente mediante audio.cpp con cuantización Q8_0, sin necesidad de reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3 + decodificador de profundidad + códec Mimi (Kyutai) + codificador de hablante ECAPA-TDNN (SpeechBrain) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y precisión original (Mimi y ECAPA a precisión original en ambos) |
| Idiomas soportados | Inglés y 11 idiomas de la India: hindi, bengalí, maratí, guyaratí, panyabí, odia, asamés, tamil, telugu, canarés, malabar |
| Licencia | Apache-2.0 (con componentes CC BY 4.0 de Kyutai Mimi) |
| Formato de pesos | GGUF (dos archivos: maya2-q8_0.gguf de 3,27 GiB y maya2-orig.gguf de 5,11 GiB) |

## Arquitectura y entrenamiento

El modelo emplea un backbone Qwen3 como componente principal de modelado, acoplado a un decodificador de profundidad para la generación de tokens de audio. La síntesis de voz se realiza mediante el códec neural Mimi de Kyutai (procedente de kyutai/moshiko-pytorch-bf16), que codifica y decodifica audio, y un codificador de hablante ECAPA-TDNN de SpeechBrain (spkrec-ecapa-voxceleb) que permite la clonación de voz a partir de audio de referencia.

Los pesos se convirtieron a GGUF sin reentrenamiento. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la integración del backbone Qwen3 con el códec Mimi y el codificador de hablante.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés y once idiomas de la India.
- Clonación de voz a partir de audio de referencia mediante el codificador ECAPA-TDNN.
- 20 voces integradas listas para usar.
- Paquete autocontenido que incluye backbone, decodificador de profundidad, códec Mimi, codificador de hablante, tokenizador y lista de voces.
- Ejecución local mediante audio.cpp (integración con OpenVox en Windows).
- Dos niveles de precisión: Q8_0 (3,27 GiB) y precisión original (5,11 GiB).

## Casos de uso

- Atención al cliente automatizada en inglés e idiomas de la India: el modelo puede generar respuestas habladas naturales en 12 idiomas, cubriendo mercados donde el multilingüismo es crítico.
- Doblaje y localización de contenido: permite generar locuciones en hindi, tamil, telugu, bengalí y otros idiomas a partir de texto, con la posibilidad de clonar la voz del locutor original mediante audio de referencia.
- Audiolibros y narración personalizada: las 20 voces integradas y la clonación de voz permiten producir narraciones con voces consistentes a lo largo de capítulos extensos.
- Asistentes de voz embebidos en aplicaciones: la ejecución local con audio.cpp y el formato GGUF facilitan la integración en aplicaciones de escritorio sin depender de servicios en la nube.
- Accesibilidad y lectura de texto: conversión de documentos, correos o noticias a audio para usuarios con discapacidad visual, con soporte para múltiples idiomas regionales.
- Generación de contenido para vídeo y redes sociales: producción rápida de voces en off con clonación de voz para creadores que necesitan varias voces sin grabar sesiones.
- Pruebas de concepto de TTS en investigación: el paquete autocontenido y la licencia Apache-2.0 permiten experimentar con el pipeline completo (backbone, códec y codificador de hablante) en un único archivo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,3 GiB para maya2-q8_0.gguf y 5,1 GiB para maya2-orig.gguf, más el overhead de audio.cpp y del códec Mimi en ejecución.
- GPU recomendadas: no disponible de forma específica; por tamaño, el modelo Q8_0 cabe en GPUs consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) y el archivo original en GPUs con 8 GB o más. Para despliegues de mayor escala, A100 o H100 son compatibles pero no están documentados como requisito.
- Cabe en GPU consumer: sí, ambas variantes en GPUs con 6-8 GB de VRAM.
- Opciones de despliegue: audio.cpp (con loader maya2; OpenVox aplica el parche scripts/patches/audio-cpp-maya2.patch), OpenVox en Windows.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Maya2 Native GGUF | No disponible | No disponible | 12 (inglés + 11 indios) | Apache-2.0 (Mimi CC BY 4.0) | GGUF |
| Maya2 Native (original) | No disponible | No disponible | 12 | Apache-2.0 | Pesos originales |
| Kyutai Mimi (códec) | No disponible | No disponible | No aplica (códec de audio) | CC BY 4.0 | Pesos originales |
| SpeechBrain ECAPA-TDNN | No disponible | No disponible | No aplica (encoder de hablante) | Apache-2.0 | Pesos originales |

No se dispone de datos de benchmarks ni de modelos TTS comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, por lo que el rendimiento en calidad de voz o inteligibilidad no está verificado en la información disponible.
- La conversión a GGUF se realizó sin reentrenamiento; cualquier limitación del modelo base Maya2 Native se mantiene.
- Requiere una build de audio.cpp que incluya el loader maya2 (OpenVox aplica el parche correspondiente); no funciona con builds estándar sin ese loader.
- El códec Mimi de Kyutai está bajo CC BY 4.0, lo que exige atribución en usos derivados, aunque el resto del modelo sea Apache-2.0.
- La clonación de voz plantea riesgos de uso indebido (suplantación, deepfakes); no se documentan salvaguardas específicas en la información disponible.
- El modelo no incluye capacidades de visión, tool calling ni razonamiento multi-paso; su alcance es exclusivamente text-to-speech.
- La longitud de contexto y el número de parámetros no están disponibles, lo que dificulta estimar límites de entrada de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/theoracleguy/Maya2-Native-GGUF
- Modelo base: https://huggingface.co/maya-research/maya2-native
- audio.cpp: https://github.com/0xShug0/audio.cpp
- Kyutai Mimi: https://huggingface.co/kyutai/mimi
- Kyutai moshiko-pytorch-bf16: https://huggingface.co/kyutai/moshiko-pytorch-bf16
- SpeechBrain ECAPA-TDNN: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
