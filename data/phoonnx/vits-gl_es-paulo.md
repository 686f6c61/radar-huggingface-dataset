# Phoonnx/vits-gl_es-paulo

## Resumen

vits-gl_es-paulo es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el HiTZ Center (Universidad del País Vasco) y empaquetado por Phoonnx para su uso con su librería de inferencia ONNX. El modelo convierte texto en gallego (código `gl-ES`) en audio inteligible, partiendo del modelo upstream `HiTZ/TTS-gl_paulo`. Su relevancia radica en que ofrece TTS neuronal en una lengua de bajos recursos como el gallego, con un empaquetado ligero (0,1 GB) y licencia Apache 2.0 que facilita su integración en producción.

El modelo emplea VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento para generar waveforms directamente desde fonemas. El front-end de texto utiliza el fonemizador Cotovia, que convierte el texto gallego en la secuencia de fonemas que espera el modelo.

El empaquetado de Phoonnx exporta los pesos a formato ONNX y los integra en su ecosistema de plugins, incluyendo soporte para OVOS (Open Voice OS). Esto lo hace adecuado para asistentes de voz locales, lectores de pantalla y aplicaciones de accesibilidad en gallego que necesiten inferencia sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con flujos normalizadores y aprendizaje adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; el repo pesa 0,1 GB) |
| Idiomas soportados | gallego (`gl`, variante `gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que integra en un único modelo la predicción de duraciones fonéticas, la generación de representaciones latentes mediante flujos normalizadores y la síntesis de waveform con un decoder basado en HiFi-GAN. El entrenamiento combina pérdidas de reconstrucción, pérdida adversarial y pérdida de coincidencia de duraciones (duration matching), lo que permite generar audio de forma directa desde la secuencia de fonemas sin necesidad de un vocoder externo.

El modelo fue entrenado por el HiTZ Center sobre datos de voz en gallego y posteriormente empaquetado por Phoonnx, que exportó los pesos a ONNX para su inferencia con la librería `phoonnx`. El front-end de texto emplea el fonemizador Cotovia (`CotoviaPhonemizer` de `scriptconv_copyleft.phonemizers.gl`), que normaliza el texto y lo convierte al alfabeto de fonemas Cotovia. No se dispone de información sobre el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional en la información proporcionada.

## Capacidades

- Síntesis de voz a partir de texto en gallego (`gl-ES`).
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Conversión de texto a fonemas Cotovia como paso previo a la síntesis.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución local mediante ONNX, sin dependencia de servicios en la nube.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo puramente TTS).
- Capacidad multilingüe limitada al gallego; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz locales en gallego: el modelo puede integrarse en OVOS como motor TTS para responder a comandos de voz sin conexión, gracias a su empaquetado ONNX ligero (0,1 GB) y su licencia permisiva.
- Lectores de pantalla y accesibilidad: aplicaciones que conviertan texto gallego en audio para personas con discapacidad visual, usando la API `synthesize_wav` para generar fragmentos de audio bajo demanda.
- Audiolibros y contenido educativo: generación de narraciones en gallego a partir de textos largos, dividiendo el texto en frases y sintetizando cada una con el fonemizador Cotovia.
- Sistemas de anuncios públicos: síntesis de mensajes en gallego para estaciones, aeropuertos o comercios, con inferencia local que evita latencia de red.
- Integración en pipelines de CI/CD para pruebas de TTS: verificación automatizada de que el modelo genera audio válido para un conjunto de frases de referencia en gallego.
- Prototipado de interfaces conversacionales: desarrollo de demos de asistentes en gallego con phoonnx y OVOS, aprovechando la instalación vía `pip install --pre phoonnx "scriptconv[gl]"`.
- Investigación en TTS de bajos recursos: uso del modelo como línea base para experimentos con el gallego, dado su origen académico (HiTZ Center) y su licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo pesa 0,1 GB, por lo que la huella en memoria es reducida y cabe en GPUs de gama baja o incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 4090, etc.), e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-gl_es-paulo (este) | VITS | gallego (gl-ES) | no aplica | Apache 2.0 | ONNX | Hugging Face |
| HiTZ/TTS-gl_paulo | VITS | gallego (gl-ES) | no aplica | Apache 2.0 | no disponible | Hugging Face (upstream) |
| Otros modelos VITS de la colección Phoonnx | VITS | varias lenguas | no aplica | según modelo | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en TTS en gallego; no realiza otras tareas de lenguaje.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio de entrenamiento, neologismos o nombres propios no cubiertos por el fonemizador Cotovia.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con una voz concreta ("paulo"), la diversidad de hablantes es limitada a esa voz.
- La calidad de síntesis depende del front-end Cotovia; errores de normalización textual pueden degradar el audio.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream `HiTZ/TTS-gl_paulo` y de las dependencias (`scriptconv`, `phoonnx`).
- No se dispone de información sobre el dataset de entrenamiento, lo que limita la evaluación de sesgos y cobertura lingüística.
- El modelo está empaquetado para phoonnx; su uso fuera de ese ecosistema requiere manejar directamente el grafo ONNX y el front-end de fonemas.

## Enlaces

- [Hugging Face: Phoonnx/vits-gl_es-paulo](https://huggingface.co/Phoonnx/vits-gl_es-paulo)
- [Modelo upstream: HiTZ/TTS-gl_paulo](https://huggingface.co/HiTZ/TTS-gl_paulo)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
