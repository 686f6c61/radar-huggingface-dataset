# tts-hub/parallel_wavegan-de-thorsten

## Resumen

Parallel WaveGAN (alemán, Thorsten) es un vocoder neuronal basado en la arquitectura Parallel WaveGAN que convierte espectrogramas mel de 80 bandas en audio de 22,05 kHz. Lo publica el repositorio `tts-hub` a partir de un checkpoint originalmente distribuido en la release v0.6.1 de Coqui TTS, y está entrenado sobre el conjunto de datos Thorsten, un corpus alemán de un único hablante masculino.

El modelo resuelve la etapa de síntesis de forma de onda dentro de un pipeline TTS en dos fases (texto a mel, mel a audio). Su relevancia práctica es que Coqui TTS lo registra como el vocoder por defecto del modelo Tacotron2-DDC holandés de `@r-dh` (`tts_models/nl/rdh/tacotron2-DDC`), por lo que se carga automáticamente al usar ese pipeline, aunque el entrenamiento real corresponde al corpus alemán Thorsten y no al conjunto holandés.

La model card documenta una discrepancia de etiquetado: Coqui TTS lo registró como vocoder holandés entrenado con M-AILABS, pero las rutas de `config.json`, las estadísticas de `scale_stats.npy` y la fecha del checkpoint (septiembre de 2020) indican que fue entrenado por `@erogol` sobre Thorsten. El checkpoint se ha vuelto a guardar en formato zipfile de PyTorch para permitir su carga con `weights_only=True` en PyTorch 2.16 o posterior, sin cambios en su contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parallel WaveGAN (vocoder neuronal, generador no autorregresivo con convoluciones dilatadas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de síntesis de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | alemán (de); etiquetado también como holandés en Coqui TTS por error de registro |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint de PyTorch en formato zipfile (compatible con `weights_only=True` en PyTorch 2.16+) |
| Frecuencia de muestreo de salida | 22,05 kHz |
| Entrada | espectrograma mel de 80 bandas |
| Librería | Coqui TTS |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

Parallel WaveGAN es un vocoder neuronal no autorregresivo descrito en el paper arXiv:1910.11480. Genera la forma de onda completa en paralelo a partir del espectrograma mel, evitando la generación paso a paso típica de los vocoders autorregresivos como WaveNet. El entrenamiento combina una pérdida adversarial (GAN) con una pérdida auxiliar de espectrograma multi-resolución, lo que permite obtener audio de calidad razonable con un coste de inferencia mucho menor.

El checkpoint fue entrenado sobre el conjunto de datos Thorsten (Thorsten-Voice), un corpus de voz alemana de un único hablante masculino, con salida a 22,05 kHz. La model card no proporciona el número de tokens, horas de audio ni detalles del proceso de entrenamiento (épocas, tamaño de lote, configuración del discriminador). Tampoco se documenta el uso de técnicas como decodificación especulativa, ya que no aplican a un vocoder.

La evidencia que respalda el origen alemán es triple: las rutas de datos y estadísticas en `config.json` y `scale_stats.npy` apuntan a una carpeta `thorsten-german`; las estadísticas de espectrograma mel de `scale_stats.npy` coinciden casi exactamente con las del corpus Thorsten y no con las del conjunto `dutch-vl-tts`; y el checkpoint está fechado en septiembre de 2020, antes de la publicación de `dutch-vl-tts`.

## Capacidades

- Conversión de espectrogramas mel de 80 bandas en audio de 22,05 kHz.
- Síntesis de voz en alemán (hablante masculino único, según el corpus Thorsten).
- Integración como vocoder por defecto en el pipeline `tts_models/nl/rdh/tacotron2-DDC` de Coqui TTS.
- Uso combinado con otros modelos de texto a mel mediante el parámetro `vocoder_name`.
- Inferencia no autorregresiva, con generación paralela de la forma de onda.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo de razonamiento.
- Capacidad multilingüe limitada al alemán; el etiquetado holandés es un artefacto del registro en Coqui TTS.

## Casos de uso

- Síntesis de voz en alemán dentro de un pipeline TTS en dos fases: se usa como etapa final que convierte el espectrograma mel producido por un modelo texto-a-mel (por ejemplo, Tacotron2) en audio reproducible a 22,05 kHz. Es adecuado porque está entrenado específicamente sobre voz alemana masculina.
- Generación de audiolibros o locuciones en alemán: el vocoder produce audio de forma rápida al ser no autorregresivo, lo que permite sintetizar textos largos con latencia baja por fragmento.
- Integración en el pipeline por defecto de Coqui TTS para holandés: al cargar `tts_models/nl/rdh/tacotron2-DDC`, el vocoder se carga automáticamente, lo que simplifica el despliegue de demos existentes sin configuración adicional.
- Sistemas de accesibilidad y lectura de texto en alemán: conversión de contenido textual a voz para interfaces de lectura, con la ventaja de una licencia Apache 2.0 permisiva para uso comercial.
- Prototipado de pipelines TTS personalizados: se puede combinar con otros modelos de texto a mel mediante `vocoder_name`, útil para experimentar con distintas combinaciones de modelo acústico y vocoder.
- Evaluación y reproducción de investigaciones sobre vocoders: al ser un checkpoint de referencia de Coqui TTS v0.6.1, sirve como línea base para comparar calidad de audio frente a otros vocoders (HiFi-GAN, MelGAN) en el mismo pipeline.
- Generación de voces para asistentes o sistemas de anuncios en alemán con hablante masculino: el modelo es de hablante único, por lo que encaja en escenarios donde no se requiere variedad de voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, PESQ, MCD) ni comparativas con otros vocoders.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un vocoder Parallel WaveGAN de tamaño moderado, es previsible que quepa en GPU de consumo, pero no se documenta la cifra exacta.
- GPU recomendadas: no disponible. El modelo no especifica requisitos mínimos.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; por la naturaleza de la arquitectura (generador convolucional no autorregresivo), es esperable que funcione en tarjetas de gama media, pero no hay datos oficiales.
- Opciones de despliegue: Coqui TTS (librería `coqui-tts`), con carga mediante `TTS.api.TTS` y el parámetro `vocoder_name`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia de salida | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parallel WaveGAN (alemán, Thorsten) | Vocoder GAN no autorregresivo | 22,05 kHz | Alemán | Apache 2.0 | Hugging Face (`tts-hub/parallel_wavegan-de-thorsten`) |
| HiFi-GAN | Vocoder GAN no autorregresivo | Variable (22,05–44,1 kHz según checkpoint) | Multilingüe según checkpoint | MIT (implementación de referencia) | Múltiples checkpoints en Coqui TTS |
| MelGAN | Vocoder GAN no autorregresivo | 22,05 kHz típico | Multilingüe según checkpoint | MIT (implementación de referencia) | Coqui TTS y repositorios asociados |
| WaveNet | Vocoder autorregresivo | Variable | Multilingüe según checkpoint | Según implementación | Implementaciones de investigación |

La comparativa se limita a características generales de arquitectura y licencia; no se dispone de datos de rendimiento objetivo para establecer una comparación cuantitativa con estos modelos.

## Limitaciones y advertencias

- Hablante único: el modelo está entrenado sobre una sola voz masculina alemana (Thorsten), por lo que no permite variar el timbre ni el género del hablante.
- Discrepancia de etiquetado: Coqui TTS lo registra como vocoder holandés entrenado con M-AILABS, pero la evidencia apunta a entrenamiento sobre Thorsten (alemán). Usarlo en un pipeline holandés puede producir audio con acento o prosodia alemana.
- Sin datos de calidad objetiva: no hay métricas MOS, PESQ ni MCD publicadas, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de artefactos: como vocoder GAN, puede generar artefactos en espectrogramas fuera de distribución (voces, ruido o condiciones acústicas distintas a las del corpus de entrenamiento).
- Contexto y alcance: no es un modelo de lenguaje; no procesa texto ni mantiene contexto conversacional.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el corpus Thorsten está bajo CC0 1.0, sin restricciones adicionales.
- Compatibilidad de carga: requiere PyTorch 2.16 o posterior para cargar el checkpoint con `weights_only=True`; versiones anteriores pueden necesitar ajustes.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face, lo que sugiere que no es un artefacto mantenido activamente.

## Enlaces

- Hugging Face: https://huggingface.co/tts-hub/parallel_wavegan-de-thorsten
- Paper Parallel WaveGAN: https://arxiv.org/abs/1910.11480
- Corpus Thorsten-Voice: https://github.com/thorstenMueller/Thorsten-Voice
- Release original de Coqui TTS v0.6.1: https://github.com/coqui-ai/TTS/releases/v0.6.1_models/
- Documentación de Coqui TTS: https://coqui-tts.readthedocs.io
- Modelo Tacotron2-DDC flamenco relacionado: https://huggingface.co/tts-hub/tacotron2_ddc-flemish-rdh
- Pull request mozilla/TTS#662: https://github.com/mozilla/TTS/pull/662
- Conjunto de datos dutch-vl-tts: https://github.com/r-dh/dutch-vl-tts
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
