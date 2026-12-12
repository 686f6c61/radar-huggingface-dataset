# rayan-m/kokoro-82M-coreml

## Resumen

Kokoro-82M-coreml es una conversión a Core ML del modelo de síntesis de voz hexgrad/Kokoro-82M, publicada por el usuario rayan-m. Se trata de un modelo text-to-speech de 82 millones de parámetros que transforma texto en audio a 24 kHz, empaquetado en dos módulos Core ML independientes (predictor y decoder) junto con los datos auxiliares necesarios para ejecutarlo en aplicaciones de Apple. El objetivo es permitir la inferencia en dispositivo (CPU) sin depender del stack de PyTorch.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un fine-tune de capacidades, sino un artefacto de despliegue derivado del modelo base. Su interés reside en que facilita integrar TTS ligero en apps iOS y macOS mediante Core ML, con pesos en float16 y cómputo en float32. El repositorio ocupa 0,3 GB y la licencia es Apache-2.0, heredada del modelo original.

El modelo cubre únicamente síntesis de voz en inglés con cinco voces predefinidas (af_heart, af_bella, am_michael, bf_emma, bm_george). No incorpora capacidades de generación de texto, razonamiento ni visión, y no hay información publicada sobre benchmarks estándar de TTS como MOS o WER en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (estilo Kokoro), dividida en predictor y decoder; conversión Core ML |
| Parametros totales | 82 millones (modelo base Kokoro-82M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencia de entrada de hasta 256 tokens fonéticos (input_ids [1,N], N hasta 256, sin padding) |
| Tipos de cuantizacion | Pesos float16, cómputo float32; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (voces americanas y británicas); no se documentan otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | mlpackage (Core ML), comprimido en ZIP; tablas de estilo en .bin float32; vocabulario en JSON |

## Arquitectura y entrenamiento

La conversión replica la arquitectura del Kokoro-82M original (commit f3ff357), un modelo TTS ligero que opera sobre secuencias de fonemas. La implementación Core ML se divide en dos componentes: un predictor que recibe input_ids [1,N] int32 y un vector de estilo ref_s_style [1,128], y produce duración, d_for_align y t_en; y un decoder con tres funciones (decoder_128, decoder_256, decoder_512) que reciben las representaciones alineadas y ref_s [1,256] y generan audio de frames x 600 muestras a 24 kHz.

No se aportan datos sobre el entrenamiento original en esta información; el modelo base fue entrenado por hexgrad y esta conversión no reentrena pesos. La innovación técnica del artefacto es la conversión a Core ML con pesos float16 y cómputo float32 orientada a CPU. El autor verificó la fidelidad frente a la salida de PyTorch: las duraciones redondeadas coinciden en cada token y la convergencia espectral del decoder se sitúa en torno a 0,02-0,03 (float16 frente a float32 en Core ML), medida sobre cinco frases en inglés. Se incluyen diccionarios de misaki 0.9.4 (us_gold.json, us_silver.json) y un vocabulario fonema-token.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de fonemas, con salida de audio a 24 kHz.
- Cinco voces en inglés: af_heart, af_bella (femeninas americanas), am_michael (masculina americana), bf_emma (femenina británica) y bm_george (masculina británica).
- Control de estilo mediante tablas de estilo de 510 x 256 en float32 por voz.
- Procesamiento de secuencias de hasta 256 tokens fonéticos sin padding.
- Ejecución en CPU mediante Core ML, pensada para apps de Apple.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni generación de texto.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Lectura por voz en apps iOS y macOS: el modelo se integra como mlpackage y genera audio localmente en CPU, sin enviar texto a servidores, lo que resulta adecuado para apps de accesibilidad o lectura de artículos.
- Asistentes de voz sin conexión: al ejecutarse en dispositivo, permite respuestas habladas en entornos sin red, con latencia dependiente del hardware Apple.
- Audiolibros y podcasts generados: las cinco voces permiten alternar narradores y producir audio a 24 kHz para contenido en inglés.
- Prototipado de interfaces conversacionales: el predictor y el decoder separados facilitan experimentar con duraciones y estilos sin reentrenar.
- Sistemas de aviso y notificaciones habladas: la ventana de 256 tokens fonéticos cubre frases cortas típicas de alertas y confirmaciones.
- Evaluación de pipelines TTS en Apple Silicon: sirve como referencia para comparar la fidelidad de la conversión Core ML frente a PyTorch en tareas de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de fidelidad de la conversión: igualdad de duraciones redondeadas por token y convergencia espectral del decoder de aproximadamente 0,02-0,03 (float16 frente a float32 en Core ML) sobre cinco frases en inglés.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU. El repositorio ocupa 0,3 GB, por lo que el peso en memoria es reducido.
- GPU recomendadas: no se documentan; la conversión está orientada a CPU. Podría ejecutarse en Apple Silicon, pero no hay datos de rendimiento en GPU o Neural Engine.
- Cabe en cualquier Mac o dispositivo Apple con Core ML; no se especifican requisitos mínimos de memoria.
- Opciones de despliegue: Core ML (mlpackage), integración nativa en apps iOS y macOS; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| rayan-m/kokoro-82M-coreml | 82 M | 256 tokens fonéticos | Inglés | Apache-2.0 | Core ML |
| hexgrad/Kokoro-82M | 82 M | No disponible en esta información | Inglés | Apache-2.0 | PyTorch/safetensors |
| Otros TTS ligeros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de otras lenguas en esta conversión.
- Limitado a síntesis de voz: no genera texto, no razona y no admite entradas multimodales.
- La ventana de 256 tokens fonéticos restringe la longitud de las frases por invocación.
- La fidelidad es aproximada: la convergencia espectral de 0,02-0,03 implica diferencias menores frente a la salida float32 de PyTorch.
- Riesgo de artefactos prosódicos o de pronunciación en textos con nombres propios o dominios especializados, al depender de diccionarios de misaki 0.9.4.
- No se documentan sesgos específicos; al ser un modelo de voz, puede reflejar sesgos de los datos originales de Kokoro.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse LICENSE y NOTICE con la atribución y los cambios realizados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria amplia.
- No hay información sobre latencia ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/rayan-m/kokoro-82M-coreml
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio Kokoro (referencia del proyecto original): https://github.com/hexgrad/kokoro
