# Suarify/kapas-katijah-0.1

## Resumen

Kapas Katijah 0.1 es un modelo de síntesis de voz (text-to-speech) en bahasa Malaysia desarrollado por Suarify. Se trata de un modelo destilado de un profesor Piper de origen indonesio (csukuangfj/vits-piper-id_ID-news_tts-medium) al que se le sustituyó la voz de espeak por la variante `ms`, generando una voz femenina en malayo. El modelo es extremadamente pequeño: 513.131 parámetros y 550.383 bytes de pesos, lo que lo sitúa en la categoría de modelos "tiny" orientados a despliegue en dispositivos con recursos mínimos.

La relevancia de este modelo radica en su tamaño reducido y su licencia MIT, que permiten integrarlo en aplicaciones de TTS en malayo sin costes de licencia y con requisitos de hardware prácticamente nulos. La arquitectura subyacente es VITS (variational inference with adversarial learning for end-to-end text-to-speech), heredada del profesor Piper, con una interfaz que acepta secuencias de fonemas de espeak-ng y produce audio a 22050 Hz.

El modelo se publica con el runtime sanoTTS y un formato de pesos propietario denominado `roota.raw-mixed.v1`, que combina tensores en fp16 e int8 por tensor. Está pensado para un único hablante y un único idioma, y su calidad está acotada tanto por el profesor como por el presupuesto de 513k parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, destilado de Piper) |
| Parametros totales | 513.131 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | híbrida: duración fp16, acústico y decoder int8 por tensor |
| Idiomas soportados | malayo (ms) |
| Licencia | MIT (pesos); runtime sanoTTS MIT; tooling GPL-3.0 |
| Formato de pesos | `roota.raw-mixed.v1` (raw con manifest.json de offsets y escalas) |
| Frecuencia de muestreo | 22050 Hz |
| Tamano de pesos | 550.383 bytes |
| Voz | única, femenina (Katijah) |
| Modelo base | csukuangfj/vits-piper-id_ID-news_tts-medium |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema end-to-end que combina un encoder de texto, un predictor de duración, un flujo normalizador y un decoder basado en GAN para generar waveform directamente a partir de fonemas. La entrada son secuencias de IDs de fonemas Piper obtenidas mediante `espeak-ng -v ms`, y la salida es audio a 22050 Hz. El modelo es una destilación de un profesor Piper indonesio al que se le cambió la voz de espeak a `ms`, de modo que el conocimiento acústico del profesor se transfiere a la fonética del malayo.

El entrenamiento se realizó sobre el dataset `malaysia-ai/scripted-malay-daily-use-speech-corpus`. No se especifican en la información disponible el número de tokens, horas de audio, composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables habitualmente en TTS). La innovación técnica destacable es la compresión agresiva: pesos híbridos fp16/int8 por tensor que reducen el modelo a poco más de medio megabyte, con desquantización en runtime según los valores `scale` del `manifest.json`.

## Capacidades

- Síntesis de voz en bahasa Malaysia a partir de texto, con frontend espeak-ng `ms` incluido.
- Generación de waveform a 22050 Hz con una única voz femenina (Katijah).
- Entrada basada en secuencias de IDs de fonemas Piper (no texto crudo directamente en el runtime).
- Desquantización int8 a float32 en tiempo de inferencia mediante escalas por tensor.
- Variante de voz "Kamarul" como pitch-shift de los mismos pesos (no es un modelo entrenado por separado).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo thinking.
- Multilingüe: no, únicamente malayo.

## Casos de uso

- Lectura de noticias y artículos en malayo: el modelo convierte texto en audio a 22050 Hz para aplicaciones de lectura por voz; su tamaño mínimo permite ejecutarlo en servidores modestos o incluso en dispositivos embebidos.
- Asistentes de voz para aplicaciones móviles en Malasia: al ocupar 550 KB de pesos, puede empaquetarse dentro de apps Android/iOS sin inflar el tamaño del binario, ofreciendo TTS offline en malayo.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla que necesiten una voz en malayo con licencia MIT y sin dependencias de servicios en la nube.
- Sistemas de anuncios y megafonía automatizada: generación de avisos pregrabados o dinámicos en malayo para transporte, comercio o industria, donde la naturalidad humana no es crítica.
- Prototipado rápido de interfaces de voz: al ser destilado de Piper y con runtime sanoTTS, sirve para validar pipelines de TTS en malayo antes de invertir en modelos mayores.
- Educación y aprendizaje de idiomas: generación de audio de apoyo para materiales de malayo, con la advertencia de escribir números y abreviaturas como palabras.
- Investigación en destilación de TTS: caso de estudio de cómo destilar un profesor Piper a 513k parámetros con cuantización híbrida y mantener inteligibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 550.383 bytes, por lo que cualquier GPU con al menos 1 GB libre es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en dispositivos embebidos (Raspberry Pi, móviles) gracias a su tamaño inferior a 1 MB.
- Opciones de despliegue: runtime sanoTTS (MIT) con el formato `roota.raw-mixed.v1`; al estar basado en Piper, es compatible conceptualmente con el ecosistema Piper, aunque el formato de pesos es propio y requiere el manifest.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia muy baja en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kapas Katijah 0.1 | 513.131 | ms | MIT | roota.raw-mixed.v1 | Destilado de Piper, voz única, 22.05 kHz |
| csukuangfj/vits-piper-id_ID-news_tts-medium (profesor) | no disponible | id | MIT | Piper | Profesor original, mayor tamaño, voz indonesia |
| Piper voces `ms` estándar | no disponible | ms | MIT (mayoría) | onnx | Alternativa directa del ecosistema Piper para malayo |

No se dispone de datos de rendimiento comparativo (MOS, WER, RTF) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Una sola voz y un solo idioma (malayo); no admite cambio de hablante ni multilingüismo.
- El texto largo debe dividirse en frases; el modelo no gestiona bien secuencias extensas.
- Números y abreviaturas deben escribirse como palabras antes de la síntesis.
- La calidad está acotada por el profesor y por el presupuesto de 513k parámetros; no alcanza naturalidad humana.
- "Kamarul" es una variante con pitch-shift de los mismos pesos, no un modelo entrenado por separado; no debe presentarse como una voz distinta real.
- La licencia MIT aplica a los pesos; el runtime sanoTTS es MIT pero el tooling es GPL-3.0, lo que puede afectar a la distribución de derivados que incluyan las herramientas.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí de pronunciación incorrecta en palabras fuera del dominio del corpus de entrenamiento.
- El formato de pesos propietario (`roota.raw-mixed.v1`) obliga a usar el runtime sanoTTS o implementar la desquantización según el manifest; no es directamente compatible con llama.cpp, vLLM, TGI ni Ollama.
- No se documentan sesgos de género o acento más allá de la voz femenina única; la procedencia indonesia del profesor puede introducir trazas acústicas no nativas del malayo.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kapas-katijah-0.1
- Runtime sanoTTS: https://github.com/Ampixa/sanoTTS
- Modelo profesor: https://huggingface.co/csukuangfj/vits-piper-id_ID-news_tts-medium
- Dataset de entrenamiento: https://huggingface.co/datasets/malaysia-ai/scripted-malay-daily-use-speech-corpus
- Repositorio Piper (ecosistema de referencia): https://github.com/rhasspy/piper
