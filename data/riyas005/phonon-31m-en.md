# Riyas005/phonon-31m-en

## Resumen

phonon-31m-en es un modelo de texto a voz (TTS) en inglés desarrollado por Gradium (publicado en Hugging Face bajo el usuario Riyas005), miembro de la familia Phonon. Convierte texto en audio mono a 24 kHz y está diseñado específicamente para inferencia en dispositivo: su tamaño reducido permite ejecutarlo en una pestaña del navegador, en un teléfono o en la CPU de un portátil. La arquitectura combina un transformer de flow matching que predice latentes de audio frame a frame (80 ms por frame) con el decodificador del códec Mimi de Kyutai, sobre el que se apoya el proyecto Pocket TTS.

El modelo declara 31M de parámetros (excluyendo el tokenizador de audio), aunque el archivo safetensors del repositorio suma 41.096.035 parámetros, probablemente porque incluye componentes auxiliares. Los pesos cuantizados a 8 bits ocupan 64,5 MB en formato GGUF, lo que lo sitúa en la categoría de modelos ultraligeros para síntesis de voz.

Su relevancia actual radica en la combinación de licencia Apache 2.0 (a diferencia del resto de la familia, que usa CC BY-NC 4.0), streaming nativo de audio durante la generación y un ecosistema de runtimes multiplataforma (Python, navegador vía WASM, Core ML en Apple, Android y una vista previa para NPU Snapdragon). Esto lo hace apto para uso comercial en aplicaciones embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching (predicción de latentes de audio) + decodificador del códec Mimi |
| Parametros totales | 31M según model card; 41.096.035 según safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (8 bits, archivo `model.q8.gguf` de 64,5 MB); otros tipos no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de flow matching que genera latentes de audio de forma autorregresiva, un frame de 80 ms cada vez, condicionado por el texto de entrada y por un latente de voz de referencia (speaker embedding). El decodificador del códec Mimi, desarrollado por Kyutai, transforma esos latentes en audio PCM mono a 24 kHz. La arquitectura se apoya en Pocket TTS, el proyecto de TTS ligero de Kyutai Labs, y el runtime propio del autor (xn-ptts) implementa la inferencia en múltiples plataformas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste fino con preferencias. Tampoco se detalla el proceso de destilación o compresión que permite reducir el modelo a 31M de parámetros manteniendo calidad. La innovación técnica destacable es el streaming nativo: los chunks de audio se emiten mientras el resto de la secuencia aún se está generando, lo que reduce la latencia percibida en aplicaciones interactivas. El modelo utiliza voces preentrenadas almacenadas como safetensors en el repositorio `gradium/phonon-voices` (por ejemplo, la voz "Easton" para inglés estadounidense), con un latente de forma `(num_frames, 512)`.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida mono a 24 kHz.
- Streaming de audio: emisión de chunks PCM float32 mientras se genera el resto de la locución.
- Selección de voz mediante latentes de referencia descargables del repositorio de voces.
- Normalización de texto configurable por idioma en el runtime (`lang=en`): expansión de números, símbolos, fechas y direcciones; en la ruta de Transformers esta normalización no está incluida y el texto largo debe dividirse con `processor.split_text`.
- Ejecución en dispositivo: CPU de portátil, navegador (WASM), Core ML en iOS/iPadOS/macOS, Android y vista previa para NPU Qualcomm Snapdragon.
- Integración con la librería Transformers mediante `GradiumPhononTTSForConditionalGeneration` y `AutoProcessor`.
- Interfaz de línea de comandos (`ptts`), paquete Python (`ptts`) y paquete npm (`phonon-tts`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá del latente de voz.

## Casos de uso

- Lectura por voz de artículos y notificaciones en aplicaciones móviles: el modelo cabe en el dispositivo y evita enviar texto a servidores externos, lo que reduce costes y mejora la privacidad; su streaming permite empezar a reproducir audio antes de terminar la síntesis.
- Asistentes de voz en el navegador: con el paquete npm `phonon-tts` y compilación WASM, se puede ofrecer TTS en una web sin backend, usando la voz "Easton" u otras del repositorio de voces.
- Audiolibros y contenido largo: la función `processor.split_text` permite trocear textos extensos en fragmentos que el modelo sintetiza de forma secuencial, manteniendo una voz consistente mediante el mismo latente de referencia.
- Accesibilidad en interfaces de escritorio: integración vía Core ML en apps macOS/iOS para leer contenido de pantalla o mensajes, con latencia baja al ejecutarse localmente en CPU o NPU.
- Sistemas de navegación y avisos en vehículo o dispositivos embebidos: el tamaño de 64,5 MB en q8 y la licencia Apache 2.0 permiten incorporarlo en firmware o apps comerciales sin restricciones de uso no comercial.
- Generación de voces para prototipos y demos: el espacio de Hugging Face y el CLI `uvx ptts` permiten probar el modelo sin instalación, útil para validar la calidad antes de integrarlo en producción.
- Doctores y pipelines de CI para generar avisos pregrabados: el CLI acepta texto y produce archivos WAV, lo que facilita la automatización de locuciones en pruebas o entornos de staging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo q8 ocupa 64,5 MB en disco; en memoria, con el decodificador Mimi y los buffers de inferencia, el consumo es del orden de cientos de MB, aunque no se publica una cifra exacta.
- GPU recomendadas: no requiere GPU; está diseñado para CPU. Puede ejecutarse en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) si se desea, pero no es su objetivo.
- Cabe en cualquier GPU consumer y en CPU de portátil; también en navegador y en dispositivos móviles.
- Opciones de despliegue: runtime propio `ptts` (Python, CLI, binario independiente, Homebrew), paquete npm `phonon-tts` (WASM), Core ML (Swift), Android, vista previa QNN para NPU Snapdragon, y la integración con Transformers (`GradiumPhononTTSForConditionalGeneration`).
- Latencia y throughput: no se publican cifras concretas; el diseño orientado a streaming y a ejecución en dispositivo sugiere latencias bajas, pero no hay datos medidos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phonon-31m-en | 31M (41,1M en safetensors) | no disponible | inglés | Apache 2.0 | Hugging Face, runtimes propios |
| phonon-40m-en | 40M | no disponible | inglés | CC BY-NC 4.0 | Hugging Face, mismo runtime |
| phonon-40m-multilingual | 40M | no disponible | 5 idiomas | CC BY-NC 4.0 | Hugging Face, mismo runtime |
| Pocket TTS (Kyutai) | no disponible | no disponible | no disponible | no disponible | GitHub |

La comparativa se limita a la propia familia Phonon y a Pocket TTS, del que deriva; no se dispone de datos de benchmarks que permitan comparar calidad con otras alternativas de TTS ligero.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado para otros idiomas.
- No se documentan sesgos específicos, pero al ser un modelo de voz entrenado con datos no descritos, puede heredar sesgos de pronunciación, acento o género presentes en el corpus.
- Riesgo de alucinación en la pronunciación: la normalización de texto solo está disponible en el runtime `ptts`; en la ruta de Transformers, números, símbolos y fechas no se expanden, lo que puede producir lecturas incorrectas.
- La longitud de contexto no está documentada; para textos largos es necesario trocear con `processor.split_text`.
- La licencia Apache 2.0 permite uso comercial, pero el resto de la familia Phonon (40m) usa CC BY-NC 4.0, lo que puede generar confusión si se mezclan modelos.
- El modelo depende del códec Mimi de Kyutai y de Pocket TTS; conviene revisar las licencias de esos componentes en producción.
- No se publican métricas de calidad (MOS, WER) ni benchmarks, por lo que la evaluación debe hacerse empíricamente antes de desplegar.
- El repositorio tiene pocas descargas (131) y ningún "like", lo que sugiere un modelo reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Riyas005/phonon-31m-en
- Modelo en el espacio de Gradium: https://huggingface.co/gradium/phonon-31m-en
- Colección Phonon: https://huggingface.co/collections/gradium/phonon
- Repositorio de voces: https://huggingface.co/gradium/phonon-voices
- Demo en el navegador: https://huggingface.co/spaces/gradium/phonon
- Runtime en GitHub: https://github.com/gradium-ai/xn-ptts
- Paquete Python: https://pypi.org/project/ptts/
- Paquete npm: https://www.npmjs.com/package/phonon-tts
- Pocket TTS (Kyutai): https://github.com/kyutai-labs/pocket-tts
- Documentación de Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/gradium_phonon_tts
- Guía Python: https://github.com/gradium-ai/xn-ptts/blob/main/ptts-pyo3/README.md
- Guía navegador: https://github.com/gradium-ai/xn-ptts/blob/main/ptts-wasm/js/README.md
- Guía Swift/Core ML: https://github.com/gradium-ai/xn-ptts/blob/main/ios/PhononTTS/README.md
- Guía Android: https://github.com/gradium-ai/xn-ptts/blob/main/android/README.md
- Vista previa NPU Snapdragon: https://github.com/gradium-ai/xn-ptts/blob/main/qnn/android
- Releases del binario: https://github.com/gradium-ai/xn-ptts/releases
- Discord: https://discord.gg/T85yt8kD33
