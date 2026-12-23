# tts-hub/fullband_melgan-en-libritts

## Resumen

Full-band MelGAN (English, LibriTTS) es un vocoder neuronal desarrollado por Erogol (Coqui) que convierte espectrogramas mel de 80 bandas en audio de 24 kHz. Se entrenó sobre el subconjunto `train-clean-360` del dataset multi-hablante LibriTTS y se publica bajo licencia MPL 2.0 en el repositorio `tts-hub/fullband_melgan-en-libritts`.

El modelo resuelve la segunda etapa de un pipeline TTS: recibe la representación mel que produce un modelo acústico (por ejemplo, Tacotron 2) y la reconstruye como forma de onda. Aunque se entrenó solo con voz en inglés, la model card lo describe como vocoder universal y se utiliza por defecto con los modelos `tts_models/es/mai/tacotron2-DDC` y `tts_models/fr/mai/tacotron2-DDC` de Coqui TTS.

Su relevancia práctica es doble: por un lado, es el vocoder por defecto de varios modelos TTS en español y francés de Coqui; por otro, el checkpoint se ha re-guardado en formato zipfile de PyTorch para poder cargarse con `weights_only=True` en PyTorch 2.16 y posteriores, sin cambios en su contenido. El repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN generativa (MelGAN full-band) para síntesis de forma de onda a partir de espectrograma mel |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch zipfile, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | inglés (entrenamiento); uso declarado como vocoder universal para otros idiomas |
| Licencia | MPL 2.0 |
| Formato de pesos | checkpoint de PyTorch en formato zipfile (compatible con `weights_only=True` en PyTorch 2.16+) |

## Arquitectura y entrenamiento

MelGAN es una red generativa adversarial (GAN) que actúa como vocoder: un generador convolucional transforma el espectrograma mel de 80 bandas en una forma de onda de 24 kHz, mientras un discriminador multi-escala supervisa la fidelidad de la señal durante el entrenamiento. La variante "full-band" de este checkpoint (referencia arXiv:2005.05106) opera a 24 kHz de frecuencia de muestreo, frente a las variantes de banda limitada habituales.

El entrenamiento se realizó sobre el subconjunto `train-clean-360` de LibriTTS, un corpus multi-hablante de habla inglesa (licencia CC BY 4.0). No se dispone de datos sobre número de tokens, número de pasos, composición exacta del dataset ni uso de técnicas de refinamiento adicionales. El checkpoint original se publicó en la release `v0.6.1_models` de Coqui TTS y se ha re-guardado en el formato zipfile de PyTorch sin modificar su contenido.

## Capacidades

- Conversión de espectrogramas mel de 80 bandas a audio de 24 kHz (síntesis de forma de onda).
- Integración con modelos acústicos de Coqui TTS como vocoder independiente.
- Uso declarado como vocoder universal: aunque se entrenó con inglés, puede emplearse con modelos acústicos de otros idiomas (español y francés en la configuración por defecto de Coqui).
- Compatible con la API de Coqui TTS (`TTS.api`), tanto como vocoder por defecto como especificado mediante `vocoder_name`.
- Carga segura con `weights_only=True` en PyTorch 2.16 y posteriores.
- No es un modelo de texto: no realiza generación de lenguaje, tool calling, razonamiento ni capacidades multimodales de texto.

## Casos de uso

- Síntesis de voz en español con Tacotron 2: el modelo se carga automáticamente como vocoder por defecto de `tts_models/es/mai/tacotron2-DDC`, de modo que un pipeline `TTS("tts_models/es/mai/tacotron2-DDC")` produce audio a 24 kHz sin configuración adicional.
- Síntesis de voz en francés con Tacotron 2: mismo caso para `tts_models/fr/mai/tacotron2-DDC`, donde el vocoder está integrado por defecto.
- Reutilización con otros modelos acústicos: se puede combinar con cualquier modelo acústico de Coqui que emita espectrogramas mel de 80 bandas mediante `vocoder_name="vocoder_models/universal/libri-tts/fullband-melgan"`.
- Generación de audiolibros y narración: al ser un vocoder universal y operar a 24 kHz, permite convertir texto largo en audio de calidad aceptable para lectura sintética en pipelines por lotes.
- Prototipado de sistemas TTS multilingües: sirve como vocoder compartido entre modelos acústicos de distintos idiomas, reduciendo el número de componentes a mantener en un stack TTS.
- Integración en aplicaciones de accesibilidad: lectura de texto en voz alta en aplicaciones de escritorio o web que ya usan Coqui TTS, aprovechando que es el vocoder por defecto de varios modelos.
- Migración a PyTorch reciente: al estar re-guardado en formato zipfile, permite cargar el checkpoint con `weights_only=True` en PyTorch 2.16+, evitando fallos de carga en entornos actualizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeño, pero no se confirma el tamaño exacto de parámetros ni el pico de memoria en inferencia.
- GPU recomendadas: no disponible. Al ser un vocoder convolucional de tamaño reducido (repo de 0,1 GB), es previsible que funcione en GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no disponible de forma explícita; el tamaño del repositorio (0,1 GB) es compatible con GPUs de gama baja, pero no se aporta medición.
- Opciones de despliegue: Coqui TTS (librería `coqui`), con la API `TTS.api`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a un vocoder).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia de muestreo | Idioma de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Full-band MelGAN (English, LibriTTS) | Vocoder MelGAN | 24 kHz | Inglés (LibriTTS) | MPL 2.0 | Hugging Face `tts-hub/fullband_melgan-en-libritts` |
| Vocoder MelGAN estándar de Coqui TTS | Vocoder MelGAN | no disponible | no disponible | MPL 2.0 (según release original) | Coqui TTS |
| HiFi-GAN (vocoder alternativo en Coqui TTS) | Vocoder GAN | no disponible | no disponible | no disponible | Coqui TTS |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada; la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado únicamente con habla inglesa (LibriTTS `train-clean-360`); el uso con otros idiomas se declara como vocoder universal, pero no hay evaluación publicada de calidad en español, francés u otros idiomas.
- No es un modelo de texto ni de lenguaje: no debe evaluarse con benchmarks de NLP (MMLU, HumanEval, GSM8K, etc.).
- Riesgo de artefactos de audio propios de vocoders GAN (ruido, inestabilidad en entradas fuera de distribución); no se documentan métricas objetivas (MOS, PESQ) en la información disponible.
- Requiere un modelo acústico previo que genere espectrogramas mel de 80 bandas; por sí solo no convierte texto en voz.
- Licencia MPL 2.0: permite uso comercial, pero impone obligaciones de copyleft a nivel de archivo y de distribución del código fuente modificado; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- El dataset LibriTTS está bajo CC BY 4.0, con obligación de atribución.
- El checkpoint solo se distribuye en formato PyTorch zipfile; no hay variantes cuantizadas ni exportaciones ONNX/GGUF documentadas.
- La model card indica que el contenido del checkpoint no ha cambiado respecto a la release original, solo el formato de guardado; no se han publicado evaluaciones tras el re-guardado.

## Enlaces

- Hugging Face: https://huggingface.co/tts-hub/fullband_melgan-en-libritts
- Paper Full-band MelGAN: https://arxiv.org/abs/2005.05106
- Dataset LibriTTS: https://www.openslr.org/60/
- Release original de Coqui TTS (v0.6.1_models): https://github.com/coqui-ai/TTS/releases/v0.6.1_models/
- Documentación de Coqui TTS: https://coqui-tts.readthedocs.io
- Perfil del autor original: https://huggingface.co/erogol
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
