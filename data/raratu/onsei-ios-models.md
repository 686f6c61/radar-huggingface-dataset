# raratu/Onsei-iOS-Models

## Resumen

Onsei-iOS-Models es un repositorio de artefactos de inferencia para el cliente Onsei en iOS, publicado por el usuario raratu. No contiene pesos de un modelo nuevo, sino conversiones a ONNX y Core ML de varios modelos de síntesis de voz (TTS) de la familia Irodori-TTS, desarrollados originalmente por Chihiro Arata (Aratako). El objetivo es permitir la ejecución de TTS japonés completamente en el dispositivo, sin depender de servicios en la nube.

El repositorio agrupa cuatro packs (`v4.1-small-mf`, `v4.1-small`, `500m-v3` y `600m-v3-vd`) que cubren síntesis estándar, clonación de voz por audio de referencia y Voice Design mediante condicionamiento por caption. Cada pack incluye la ruta de ejecución dividida en `context_kv.onnx` y `dit_step.onnx`, codificadores DACVAE, codificadores de hablante y texto, predicción de duración, configuración y tokenizer.

La relevancia actual reside en que demuestra un flujo de conversión completo de modelos de difusión/flow matching a formatos ejecutables en dispositivos Apple, con verificación por SHA-256 y selección dinámica del decodificador (CPU frente a GPU) según paridad numérica y velocidad medida en el dispositivo. El tamaño del repositorio es de 10,1 GB y la licencia se declara como "other", con componentes sujetos a MIT, Apache 2.0 y MIT según el caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) condicional con flow matching; variante MeanFlow destilada en v4.1-small-mf; codificador de texto ModernBERT-ja-310m; códec DACVAE |
| Parametros totales | no disponible (los nombres de pack sugieren 500M y 600M en las variantes v3; v4.1 Small sin cifra publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuye decodificador Core ML en float32 verificado |
| Idiomas soportados | japonés (ja) |
| Licencia | other; componentes MIT (Irodori-TTS, Semantic-DACVAE-Japanese-32dim, ModernBERT-ja-310m), Apache 2.0 (DACVAE de Meta, tokenizer llm-jp-3-150m), MIT (Descript DAC) |
| Formato de pesos | ONNX (packs divididos) y Core ML (decodificador float32) |

## Arquitectura y entrenamiento

Los modelos subyacentes de Irodori-TTS son modelos de TTS basados en flow matching con un transformer de difusión (DiT) condicional. La generación se organiza en pasos de evaluación del DiT condicional; la variante `v4.1-small-mf` aplica destilación MeanFlow, lo que permite una única evaluación condicional del DiT por paso y reduce el número de pasos necesarios (la app fija cuatro por defecto). Las variantes v4.1 incorporan un predictor de duración mejorado y un codificador de texto compartido basado en ModernBERT-ja-310m que produce tanto `text_state` como `caption_state`, eliminando la necesidad de un `caption_encoder.onnx` separado.

El audio se codifica y descodifica mediante DACVAE, con adaptaciones al japonés en el modelo `Semantic-DACVAE-Japanese-32dim` (32 dimensiones semánticas). El tokenizer de las variantes v3 procede de `llm-jp-3-150m`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; estos datos corresponden a las model cards upstream, no incluidas aquí. La conversión a ONNX y Core ML no introduce nuevos pesos: son artefactos de ejecución derivados de revisiones concretas de los modelos originales.

## Capacidades

- Síntesis de voz en japonés a partir de texto (TTS estándar).
- Clonación de voz mediante audio de referencia en los packs `v4.1-small`, `v4.1-small-mf` y `500m-v3`.
- Voice Design: condicionamiento por caption descriptivo en `v4.1-small`, `v4.1-small-mf` y `600m-v3-vd`.
- Condicionamiento por duración en las variantes v4.1.
- Ejecución completamente on-device en iOS mediante ONNX Runtime y Core ML.
- Decodificador Core ML nativo en float32 con verificación SHA-256 y selección automática entre CPU y GPU según paridad numérica y velocidad.
- Verificación de integridad de descargas mediante `manifest.json` con tamaños y digests SHA-256.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de TTS, no un LLM.
- No se documentan capacidades multimodales de visión o audio de entrada más allá del audio de referencia para clonación.

## Casos de uso

- Lectura por voz de contenido japonés en aplicaciones iOS: el pack `v4.1-small` permite narrar artículos o textos largos sin conexión, con el codificador ModernBERT compartido reduciendo el número de sesiones necesarias.
- Accesibilidad para usuarios con discapacidad visual: integración de TTS on-device en apps de lectura, con latencia baja al no requerir round-trip a servidor y funcionamiento sin red.
- Asistentes de voz personales en el dispositivo: el pack `v4.1-small-mf`, con cuatro pasos por defecto y destilación MeanFlow, reduce el coste computacional por utterance, adecuado para respuestas conversacionales frecuentes.
- Audiolibros y podcasts sintéticos: la clonación por audio de referencia permite mantener una voz consistente a lo largo de capítulos, siempre con consentimiento explícito del hablante.
- Prototipado de personajes con Voice Design: el pack `600m-v3-vd` acepta captions descriptivos para explorar timbres vocales sin disponer de muestras de audio.
- Aprendizaje de japonés: generación de pronunciaciones sintéticas para material didáctico, con condicionamiento por duración para ajustar el ritmo de lectura.
- Pruebas de regresión de pipelines de audio en CI: los artefactos ONNX con digests SHA-256 permiten verificar que la conversión produce salidas reproducibles antes de publicar una build.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona que la app mide velocidad y paridad numérica del decodificador CPU frente a GPU en el dispositivo antes de seleccionar el más rápido, sin cifras concretas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el despliegue objetivo es on-device en iOS, no en GPU de servidor.
- GPU recomendadas: no aplica para el caso de uso previsto; el decodificador Core ML se ejecuta en la GPU integrada del dispositivo Apple.
- Cabe en consumer GPU: no disponible; el repositorio está orientado a ONNX Runtime y Core ML en iPhone/iPad, no a GPUs de escritorio.
- Opciones de despliegue: ONNX Runtime (packs `context_kv.onnx` + `dit_step.onnx`) y Core ML (decodificador float32), integrados en el cliente Onsei para iOS.
- Latencia y throughput estimados: no disponibles; dependen del dispositivo y del pack seleccionado (cuatro pasos por defecto en `v4.1-small-mf`).
- Almacenamiento: el repositorio completo ocupa 10,1 GB; cada pack se descarga por separado y se verifica con SHA-256.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onsei-iOS-Models (Irodori-TTS convertido) | TTS flow matching / DiT, ONNX + Core ML | ja | no disponible | other (componentes MIT y Apache 2.0) | Hugging Face, 8 descargas |
| Irodori-TTS-v4.1-Small (upstream) | TTS flow matching / DiT | ja | no disponible | MIT | Hugging Face |
| Irodori-TTS-600M-v3-VoiceDesign (upstream) | TTS con condicionamiento por caption | ja | no disponible | MIT | Hugging Face |
| Semantic-DACVAE-Japanese-32dim (upstream) | Códec neuronal de audio | ja | no disponible | MIT | Hugging Face |

La comparación con alternativas de otros autores (por ejemplo, modelos TTS multilingües de gran escala) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Son artefactos de conversión, no pesos nuevos: no deben citarse como un modelo original ni atribuirse a los autores upstream como si lo fueran.
- El export ONNX no incorpora marca de agua SilentCipher; las aplicaciones deben divulgar claramente que el audio es sintético.
- Riesgo de suplantación de voz: la clonación requiere consentimiento explícito del hablante y no debe usarse para deepfakes o desinformación.
- El texto puede parecerse casualmente a una voz real; no hay garantía de que la salida sea distinguible de una grabación auténtica.
- Solo soporta japonés; no se documentan otros idiomas.
- La licencia "other" obliga a revisar `LICENSES/` y `THIRD_PARTY_NOTICES.md`: cada componente mantiene su licencia propia y no se implica relicencia.
- El pack `v4.1-small` requiere un cliente iOS compatible con v4.1; los packs v3 y v4.1 no son intercambiables sin la versión de app adecuada.
- En `v4.1-small-mf` la app ignora los controles CFG, sway, rescale y speaker-KV propios de flow matching clásico, lo que limita el ajuste fino en tiempo de inferencia.
- No hay datos publicados de sesgos, tasas de alucinación acústica ni métricas de calidad (MOS) en la información disponible.
- El repositorio tiene un volumen de descargas muy bajo (8) y ninguna validación comunitaria registrada (0 likes), por lo que la robustez en producción no está contrastada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/raratu/Onsei-iOS-Models
- Irodori-TTS-v4.1-Small-MF: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Irodori-TTS-v4.1-Small: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Irodori-TTS-500M-v3: https://huggingface.co/Aratako/Irodori-TTS-500M-v3
- Irodori-TTS-600M-v3-VoiceDesign: https://huggingface.co/Aratako/Irodori-TTS-600M-v3-VoiceDesign
- Semantic-DACVAE-Japanese-32dim: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Tokenizer llm-jp-3-150m: https://huggingface.co/llm-jp/llm-jp-3-150m
