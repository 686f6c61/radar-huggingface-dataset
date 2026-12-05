# pnnbao-ump/VieNeu-TTS-v2-Turbo

## Resumen

VieNeu-TTS v2 Turbo es un sistema de síntesis de voz (text-to-speech) bilingüe vietnamita-inglés desarrollado por el usuario pnnbao-ump. Se construye sobre una arquitectura de transformer decoder-only de tipo LLM (etiquetada como qwen3 en los metadatos) que predice tokens de audio discretos, los cuales son posteriormente decodificados por un códec neuronal VQ-VAE propio (VieNeu-Codec) para generar una forma de onda a 24 kHz. El modelo totaliza 111.597.824 parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

Su propuesta principal es la clonación de voz zero-shot instantánea: basta con 3-5 segundos de audio de referencia para replicar una voz, sin necesidad de transcripción de referencia en esta versión. Además, maneja code-switching entre vietnamita e inglés dentro de una misma frase, lo que lo hace relevante para aplicaciones de asistentes interactivos y contenido creativo en entornos bilingües.

Es importante señalar que el autor ha marcado este modelo como obsoleto (deprecated) y recomienda migrar a VieNeu-TTS v3 Turbo, que ofrece audio a 48 kHz, clonación instantánea y ejecución en tiempo real sobre CPU. Aun así, la ficha se centra en v2 Turbo por ser el objeto de esta evaluación, con las advertencias correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LLM backbone, etiquetado qwen3) + codec neuronal VQ-VAE (VieNeu-Codec) |
| Parametros totales | 111.597.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), ingles (en); soporta code-switching vi-en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Frecuencia de muestreo de audio | 24 kHz |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea una pipeline de dos etapas. La primera es un backbone transformer decoder-only que recibe texto y embeddings de hablante y predice tokens de audio discretos. La segunda es VieNeu-Codec, un decodificador VQ-VAE de alto rendimiento que convierte esos tokens en una forma de onda a 24 kHz con artefactos mínimos. Esta separación entre modelado de tokens y decodificación de waveform es habitual en TTS neuronales modernos y permite optimizar la latencia de la etapa autorregresiva.

El entrenamiento se realizó sobre más de 20.000 horas de habla de alta calidad, combinando cuatro corpus: VieNeu-TTS-1000h (vietnamita, corpus de estudio), vietnamese-audio-corpus (vietnamita multi-acento a gran escala), Emilia-Dataset (multilingüe) y multilingual_librispeech (inglés de lectura). La model card no detalla el número exacto de tokens de texto, la composición precisa del dataset ni si se aplicaron etapas de RLHF o DPO; tampoco especifica innovaciones como decodificación especulativa o atención lineal. La clonación zero-shot se logra mediante un encoder de referencia que extrae un embedding de hablante a partir de 3-5 segundos de audio, sin requerir texto de referencia en esta versión.

## Capacidades

- Síntesis de voz de alta fidelidad a 24 kHz con calidad de estudio.
- Clonación de voz zero-shot instantánea a partir de 3-5 segundos de audio de referencia, sin texto de referencia.
- Soporte bilingüe vietnamita-inglés con code-switching dentro de una misma frase.
- Gestión de voces predefinidas (preset voices) además de voces clonadas.
- Marcado de agua (watermarking) de IA imperceptible en cada salida de audio para trazabilidad responsable.
- Inferencia acelerada por GPU mediante backend estándar de transformers, orientada a baja latencia.
- Integración con el SDK `vieneu` y con una interfaz web local (Gradio en el puerto 7860).
- Compatibilidad con text-generation-inference y endpoints compatibles según los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Asistentes de voz interactivos en vietnamita e inglés: el modelo permite respuestas habladas de baja latencia en GPU, adecuado para agentes conversacionales que alternan idiomas dentro de una misma interacción.
- Clonación de voz para doblaje y localización: con 3-5 segundos de audio de referencia se puede replicar la voz de un actor para generar versiones en vietnamita o inglés sin estudio de grabación.
- Generación de contenido creativo y audiolibros: la salida a 24 kHz y las voces predefinidas permiten producir narraciones de calidad de estudio para pódcast o audiolibros bilingües.
- Atención al cliente automatizada: integrado en un pipeline de TTS sobre GPU, puede sintetizar respuestas dinámicas con voces de marca consistentes mediante clonación de la voz corporativa.
- Pruebas de accesibilidad y lectura de texto: conversión de contenido escrito a voz en vietnamita e inglés para aplicaciones de lectura asistida, con cambio de idioma fluido en textos mixtos.
- Prototipado rápido en Hugging Face Spaces (ZeroGPU): el modelo está optimizado para demos interactivas en GPU compartida, lo que facilita validar experiencias de voz antes de invertir en infraestructura.
- Investigación en clonación de voz y code-switching: sirve como base reproducible (Apache 2.0) para experimentos académicos sobre TTS bilingüe y evaluación de watermarking de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 111,6 millones de parámetros (aproximadamente 0,45 GB en fp32 y 0,22 GB en fp16 para los pesos del backbone); el códec y el encoder de referencia añaden consumo adicional no cuantificado en la información disponible.
- GPU recomendadas: la model card indica inferencia acelerada por GPU y menciona Hugging Face Spaces (ZeroGPU), sin listar modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: por el tamaño reducido del backbone, es plausible que quepa en GPU de consumo, pero no se proporcionan cifras oficiales de VRAM ni modelos validados.
- Opciones de despliegue: SDK `vieneu` (con soporte de llama-cpp-python para CPU y Metal en macOS), backend estándar de transformers, interfaz web Gradio (`vieneu-web`), y compatibilidad declarada con text-generation-inference y endpoints compatibles.
- Latencia y throughput: la model card afirma latencia ultrabaja en GPU y modo Turbo, pero no aporta cifras de RTF, latencia en milisegundos ni throughput de tokens de audio por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| VieNeu-TTS v2 Turbo | 111,6 M | no disponible | vi, en | Apache 2.0 | Obsoleto (migrar a v3) |
| VieNeu-TTS v3 Turbo | no disponible | no disponible | vi, en (segun model card) | no disponible | Activo, recomendado por el autor |
| Alternativas TTS zero-shot de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el autor: no recibe mantenimiento y se recomienda migrar a VieNeu-TTS v3 Turbo.
- Cobertura lingüística limitada a vietnamita e inglés; no se documenta soporte para otros idiomas ni para castellano.
- Riesgo de alucinación acústica y de artefactos en la síntesis, especialmente con voces de referencia ruidosas o textos fuera de dominio; no se publican métricas objetivas (MOS, WER) que lo cuantifiquen.
- Sesgos potenciales derivados de los corpus de entrenamiento (acentos vietnamitas, habla de lectura en inglés, composición de Emilia), no analizados en la model card.
- La clonación de voz plantea riesgos de suplantación y uso indebido; el watermarking de audio ayuda a la trazabilidad, pero no impide el abuso. Es responsabilidad del integrador aplicar consentimiento y controles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de deprecación y la falta de mantenimiento desaconsejan su uso en producción a largo plazo.
- No se documentan límites de longitud de texto de entrada, de contexto ni de duración máxima de audio generado.
- No se especifican requisitos de VRAM ni latencias medidas, lo que dificulta el dimensionamiento de infraestructura en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v2-Turbo
- Versión recomendada (v3 Turbo): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Repositorio GitHub: https://github.com/pnnbao97/VieNeu-TTS
- Comunidad Discord: https://discord.gg/yJt8kzjzWZ
- Perfil del autor en Hugging Face (incluye VieNeu-Codec): https://huggingface.co/pnnbao-ump
- Dataset VieNeu-TTS-1000h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-1000h
- Dataset vietnamese-audio-corpus: https://huggingface.co/datasets/pnnbao-ump/vietnamese-audio-corpus
- Dataset Emilia: https://huggingface.co/datasets/amphion/Emilia-Dataset
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Índice de llama-cpp-python para CPU: https://pnnbao97.github.io/llama-cpp-python-v0.3.16/cpu/
- Índice de llama-cpp-python para Metal: https://abetlen.github.io/llama-cpp-python/whl/metal/
