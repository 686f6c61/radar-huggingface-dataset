# theoracleguy/maya2-native-mlx-8bit

## Resumen

Maya2-native-mlx-8bit es una conversión del modelo de síntesis de voz maya-research/maya2-native, adaptada para ejecutarse en Macs con Apple Silicon mediante la librería mlx-audio. El modelo original lo desarrolla Maya Research y está diseñado para generar voz de forma fluida (streaming) en once lenguas indias y en inglés, con veinte voces predefinidas y capacidad de clonación de voz entre idiomas. Esta versión concreta, publicada por theoracleguy, no es un modelo nuevo: es una conversión de formato y una cuantización del backbone a 8 bits (afín, tamaño de grupo 64) para reducir el peso a 3,1 GB y permitir la inferencia en hardware de Apple.

La relevancia de esta ficha radica en que amplía el acceso al modelo original a un ecosistema (MLX) que hasta ahora no lo soportaba de forma nativa, manteniendo la licencia Apache 2.0. El pipeline declarado es text-to-speech y la arquitectura subyacente combina un backbone de lenguaje Qwen3-1.7B-Base con un decodificador de profundidad, el códec Mimi de Kyutai y un codificador de hablante ECAPA-TDNN de SpeechBrain, que se descargan por separado en tiempo de ejecución.

Al tratarse de una conversión comunitaria, conviene tratar los detalles de entrenamiento y benchmarks como no disponibles en esta información; la ficha se centra en lo que la model card documenta explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; backbone de lenguaje Qwen3-1.7B-Base con decodificador de profundidad, códec Mimi y codificador de hablante ECAPA-TDNN |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afín con tamaño de grupo 64 en el backbone; decodificador de profundidad y rutas de hablante sin cuantizar |
| Idiomas soportados | as, bn, en, gu, hi, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (diseño de mlx-audio); tamaño del repo 3,3 GB |

## Arquitectura y entrenamiento

La model card de esta conversión no documenta el proceso de entrenamiento del modelo original. Lo que sí se detalla es la composición técnica: un backbone de lenguaje Qwen3-1.7B-Base (incluido en los pesos, Apache 2.0), un decodificador de profundidad y rutas de hablante que permanecen sin cuantizar, y dos componentes que se descargan en tiempo de ejecución y no se redistribuyen en el repo: el códec Mimi de Kyutai (CC-BY-4.0) y el codificador de hablante ECAPA-TDNN de SpeechBrain (Apache 2.0). La salida de audio es mono a 24 kHz.

La conversión se realizó con el conversor estándar de mlx-audio mediante el comando `python -m mlx_audio.convert --hf-path maya-research/maya2-native --mlx-path maya2-native-mlx-8bit --model-domain tts --quantize --q-bits 8 --q-group-size 64`. Los cambios respecto al original son dos: la conversión del layout de safetensors al de mlx-audio y la cuantización a 8 bits del backbone. No se documentan innovaciones de entrenamiento adicionales (RLHF, DPO, decodificación especulativa) en la información disponible.

## Capacidades

- Síntesis de voz en streaming para once lenguas indias (asamés, bengalí, guyaratí, hindi, kannada, malayalam, maratí, oriya, punyabí, tamil, telugu) y en inglés.
- Veinte voces predefinidas, accesibles mediante `model.voices`; la voz por defecto es `Ahana`.
- Clonación de voz entre idiomas: se pasa `ref_audio`, `ref_text` y `ref_lang` con un clip limpio de 3 a 10 segundos, y el idioma de salida puede diferir del de la referencia.
- Normalización de texto activada por defecto (números, moneda, fechas, teléfonos, URLs), desactivable con `normalize=False`.
- Generación con streaming (`stream=True`) para reproducir audio a medida que se sintetiza.
- Ejecución en Apple Silicon mediante MLX y la librería mlx-audio.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento en la información disponible.

## Casos de uso

- **Atención al cliente automatizada en lenguas indias**: el modelo permite generar respuestas habladas en hindi, tamil, telugu u otras lenguas del conjunto, lo que encaja en centrales de soporte que atienden a usuarios multilingües sin depender de un TTS distinto por idioma.
- **Locución de contenidos educativos**: con veinte voces y normalización de números y fechas, se pueden producir narraciones para cursos, audiolibros o material de e-learning en varias lenguas indias desde un único modelo.
- **Clonación de voz autorizada para marcas o presentadores**: pasando un clip de referencia de 3 a 10 segundos se obtiene una voz consistente entre idiomas, útil para doblar un mismo locutor a varias lenguas con permiso explícito del hablante.
- **Sistemas de respuesta por voz (IVR)**: la generación en streaming permite empezar a reproducir audio antes de completar la síntesis, lo que reduce la latencia percibida en menús telefónicos y asistentes conversacionales.
- **Accesibilidad**: conversión de texto a voz para lectores de pantalla o aplicaciones de accesibilidad en lenguas indias donde las voces comerciales son escasas, ejecutándose localmente en un Mac con Apple Silicon.
- **Prototipado rápido en desarrollo**: al correr sobre MLX en un Mac, permite a desarrolladores probar integraciones de TTS sin GPU dedicada ni infraestructura en la nube, con un peso de repo de 3,3 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/memoria**: el repo pesa 3,3 GB; el backbone está cuantizado a 8 bits, mientras que el decodificador de profundidad y las rutas de hablante permanecen sin cuantizar. El códec Mimi y el codificador ECAPA se descargan aparte en el primer uso, por lo que el consumo real de memoria es superior al tamaño del repo (cifra exacta no disponible).
- **GPU recomendadas**: hardware Apple Silicon (MLX). No se documentan GPU NVIDIA ni CUDA para esta conversión.
- **Consumer GPU**: no aplica en el sentido habitual; está pensado para Macs con chip de Apple, no para GPUs de consumo NVIDIA.
- **Opciones de despliegue**: mlx-audio (rama `main`; la compatibilidad con Maya-2 llegará en la release posterior a la 0.6.2). Instalación vía `pip install -U "mlx-audio @ git+https://github.com/Blaizzy/mlx-audio"`. También se puede usar desde Python con `mlx_audio.tts.utils.load`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni de otros modelos de la misma categoría que permitan una comparación rigurosa.

## Limitaciones y advertencias

- **Clonación solo con permiso**: debe usarse únicamente con voces propias o con permiso explícito del hablante; las voces integradas son personas sintéticas, no personas reales.
- **Sin marca de agua**: el modelo no añade watermark de audio, por lo que las aplicaciones deben incorporar sus propias salvaguardas.
- **Divulgación de voz sintética**: se recomienda informar a los oyentes de que el audio es generado, especialmente en llamadas y medios.
- **Usos prohibidos**: suplantación engañosa, fraude, acoso, contenido no consentido, desinformación o elusión de autenticación por voz.
- **Licencias de componentes**: los pesos son Apache 2.0, pero Mimi es CC-BY-4.0 y ECAPA-TDNN es Apache 2.0; se descargan en tiempo de ejecución y conservan sus propias licencias.
- **Conversión no oficial**: esta versión no está afiliada ni respaldada por Maya Research.
- **Compatibilidad de librería**: requiere la rama `main` de mlx-audio hasta la release posterior a la 0.6.2, lo que implica riesgo de cambios de API.
- **Idiomas**: cubre once lenguas indias e inglés; no se documenta soporte para otras lenguas.
- **Sesgos y alucinación**: no se documentan sesgos específicos ni tasas de error en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theoracleguy/maya2-native-mlx-8bit
- Modelo base original: https://huggingface.co/maya-research/maya2-native
- Maya Research: https://mayaresearch.ai
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Documentación de Maya-2 en mlx-audio: https://github.com/Blaizzy/mlx-audio/blob/main/mlx_audio/tts/models/maya2/README.md
- Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Códec Mimi de Kyutai: https://huggingface.co/kyutai/mimi
- ECAPA-TDNN de SpeechBrain: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
