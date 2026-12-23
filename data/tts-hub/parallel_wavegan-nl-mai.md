# tts-hub/parallel_wavegan-nl-mai

## Resumen

Parallel WaveGAN es un vocoder neuronal basado en redes generativas adversarias (GAN) que convierte espectrogramas mel de 80 bandas en audio de forma paralela, eliminando la naturaleza autoregresiva de vocoders anteriores como WaveNet. Este checkpoint concreto, alojado en el repositorio `tts-hub/parallel_wavegan-nl-mai`, genera audio a 22,05 kHz y fue entrenado originalmente sobre el dataset alemán Thorsten (voz masculina, un solo hablante), aunque Coqui TTS lo registró erróneamente como un vocoder neerlandés entrenado con M-AILABS.

El modelo es relevante porque forma parte del ecosistema Coqui TTS como vocoder por defecto del modelo `tts_models/nl/rdh/tacotron2-DDC`, y porque el checkpoint se ha re-guardado en formato zipfile de PyTorch para garantizar su carga con `weights_only=True` en PyTorch 2.16 y posteriores. Su tamaño de repositorio es de 0,0 GB (prácticamente despreciable), lo que lo hace adecuado para despliegues ligeros de síntesis de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parallel WaveGAN (GAN no autoregresiva con convoluciones dilatadas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en formato zipfile) |
| Idiomas soportados | alemán (según la model card); registrado como neerlandés en Coqui TTS |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch zipfile (compatible con `weights_only=True` en PyTorch 2.16+) |

## Arquitectura y entrenamiento

Parallel WaveGAN es un vocoder generativo adversarial que sintetiza formas de onda de audio en paralelo a partir de espectrogramas mel. A diferencia de WaveNet o WaveRNN, no genera las muestras de audio de forma autoregresiva, lo que reduce drásticamente la latencia de inferencia. La arquitectura combina un generador con convoluciones dilatadas y un discriminador multi-resolución, entrenados con una pérdida adversarial junto con una pérdida auxiliar de espectrograma.

El checkpoint fue entrenado originalmente por Coqui (probablemente por @erogol) sobre el dataset alemán Thorsten, según la evidencia recogida en la model card: las rutas de datos y estadísticas en `config.json` y `scale_stats.npy` apuntan a una carpeta `thorsten-german`, las estadísticas de espectrograma mel coinciden casi exactamente con las del dataset Thorsten y no con el dataset `dutch-vl-tts`, y el checkpoint está fechado en septiembre de 2020, antes de que se publicara `dutch-vl-tts`. Coqui TTS, sin embargo, lo registró como vocoder neerlandés entrenado con M-AILABS y lo atribuyó a @r-dh.

## Capacidades

- Conversión de espectrogramas mel de 80 bandas a audio de 22,05 kHz.
- Síntesis de voz en paralelo (no autoregresiva), con latencia baja.
- Integración como vocoder por defecto del modelo `tts_models/nl/rdh/tacotron2-DDC` en Coqui TTS.
- Combinable con otros modelos de Coqui TTS mediante el parámetro `vocoder_name`.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento, no soporta tool calling ni agentes.
- No dispone de capacidades multilingües más allá del idioma de entrenamiento (alemán según la model card).

## Casos de uso

- Síntesis de voz en pipelines de Coqui TTS: se usa como vocoder por defecto al invocar `tts_models/nl/rdh/tacotron2-DDC`, convirtiendo los espectrogramas mel generados por el modelo Tacotron2 en audio reproducible.
- Combinación con modelos acústicos personalizados: mediante `vocoder_name="vocoder_models/nl/mai/parallel-wavegan"` se puede emparejar con otros modelos de Coqui TTS que generen espectrogramas mel de 80 bandas a 22,05 kHz.
- Generación de audio en aplicaciones de asistencia vocal en alemán: al estar entrenado sobre el dataset Thorsten (voz masculina), es adecuado para prototipos de lectura de texto en alemán con voz masculina.
- Despliegue ligero en entornos con recursos limitados: el tamaño de repositorio es de 0,0 GB y la inferencia paralela reduce la latencia, lo que permite ejecutarlo en CPU o GPU consumer.
- Investigación y reproducción de experimentos: sirve como referencia para comparar vocoders GAN frente a vocoders autoregresivos en tareas de síntesis de voz.
- Integración en sistemas de accesibilidad: lectura de texto a voz en alemán para aplicaciones de apoyo a personas con discapacidad visual, siempre que se respete la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un vocoder GAN de tamaño reducido (repositorio de 0,0 GB), es previsible que requiera poca memoria, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible; por el tamaño del checkpoint es plausible que quepa en GPU consumer, pero no se confirma en la información.
- Opciones de despliegue: Coqui TTS (librería `coqui`), con carga mediante `TTS.api.TTS`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un vocoder).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| parallel_wavegan-nl-mai (este) | Vocoder GAN | Alemán (registrado como neerlandés) | Apache 2.0 | Hugging Face / Coqui TTS |
| Vocoder por defecto de `tts_models/nl/rdh/tacotron2-DDC` | Vocoder | Neerlandés | no disponible | Coqui TTS |
| Otros vocoders de Coqui TTS (p. ej. HiFi-GAN, MelGAN) | Vocoder GAN | Variable | no disponible | Coqui TTS |

No se dispone de datos comparativos de rendimiento (benchmarks, MOS, latencia) en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de idioma: la model card indica que el modelo fue entrenado en alemán (Thorsten), pero Coqui TTS lo registró como neerlandés (M-AILABS). Esto puede provocar resultados deficientes si se usa para síntesis en neerlandés.
- Sesgos conocidos: al estar entrenado sobre una única voz masculina (Thorsten), el modelo no cubre otras voces, géneros ni acentos.
- Riesgo de artefactos: como vocoder GAN, puede introducir artefactos en espectrogramas fuera de la distribución de entrenamiento.
- Limitación de contexto: no aplica (no es un modelo de lenguaje); sin embargo, la calidad depende de que el espectrograma mel de entrada tenga 80 bandas y se ajuste a las estadísticas de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el dataset Thorsten está bajo CC0 1.0. No obstante, la atribución original y la discrepancia de idioma deben tenerse en cuenta en producción.
- Caveat de producción: el checkpoint se ha re-guardado en formato zipfile de PyTorch para compatibilidad con `weights_only=True` en PyTorch 2.16+; su contenido es idéntico al original, pero conviene verificar la versión de PyTorch en el entorno de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/tts-hub/parallel_wavegan-nl-mai
- Paper Parallel WaveGAN: https://arxiv.org/abs/1910.11480
- Dataset Thorsten: https://github.com/thorstenMueller/Thorsten-Voice
- Release original Coqui TTS v0.6.1: https://github.com/coqui-ai/TTS/releases/v0.6.1_models/
- Documentación Coqui TTS: https://coqui-tts.readthedocs.io
- Pull request mozilla/TTS#662: https://github.com/mozilla/TTS/pull/662
- Dataset dutch-vl-tts: https://github.com/r-dh/dutch-vl-tts
- Modelo Tacotron2-DDC flamenco: https://huggingface.co/tts-hub/tacotron2_ddc-flemish-rdh
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
