# suatkocar/BuzzASR-afrikaans-GGUF

## Resumen

BuzzASR-afrikaans-GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático del habla BuzzASR/afrikaans, especializado en la transcripción de audio en afrikáans. Lo publica el usuario suatkocar y deriva del trabajo de Shivam Singh, Aditya Yadavalli, Catherine Arnett y Alex Warstadt (Findings of EMNLP 2026), a su vez ajustado a partir de Whisper large v3 de OpenAI. El modelo original resuelve la transcripción de voz en un idioma con relativamente pocos recursos, y esta conversión lo empaqueta en un único archivo de 1,09 GB para ejecutarlo en local en un Mac sin conexión a internet.

La conversión está orientada al motor transcribe.cpp (versión 0.6.0) y a la aplicación de dictado Talkzz. El proceso no implicó ningún entrenamiento adicional: se trasladaron los pesos de `model.safetensors` (commit `5099dcbb`) a GGUF y se redondearon las matrices grandes a 5 bits (esquema Q5_K). El repositorio completo ocupa 1,1 GB y los metadatos del Hub indican 1.543.516.688 parámetros en los pesos completos.

Su relevancia es práctica: ofrece una alternativa de inferencia local, sin dependencia de la nube, para transcripción en afrikáans, con licencia MIT y trazabilidad completa del origen de los pesos hasta Whisper large v3 (Apache 2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), segun el modelo base BuzzASR/afrikaans derivado de Whisper large v3 |
| Parametros totales | 1.543.516.688 (metadatos del Hub, pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper large v3 usa ventanas de 30 s de audio; no se declara en la informacion) |
| Tipos de cuantizacion | Q5_K (matrices grandes redondeadas a 5 bits) |
| Idiomas soportados | Afrikan (af) |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico archivo: `buzzasr-afrikaans-whisper-large-v3-Q5_K.gguf`, 1,09 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI (encoder-decoder basado en transformer para reconocimiento automático del habla), en la variante large v3, sobre la que BuzzASR realizo un ajuste adicional para afrikáans. Los datos y el procedimiento de entrenamiento del modelo original no se detallan en la información disponible; se remite a la página de BuzzASR/afrikaans. Tampoco se indica si hubo RLHF, DPO u otras fases de alineación.

La innovación de esta ficha concreta no es arquitectónica sino de empaquetado: la conversión a GGUF con cuantización Q5_K permite ejecutar el modelo en hardware de consumo (Mac) con transcribe.cpp, sin conexión a internet. El autor indica explícitamente que no se entrenó nada adicional: solo se transformó el formato y se cuantizaron las matrices grandes.

## Capacidades

- Transcripción de voz a texto en afrikáans (pipeline `automatic-speech-recognition`).
- Entrada de audio en WAV, 16 kHz, un canal, segun las instrucciones de uso.
- Ejecución en local y offline mediante transcribe.cpp 0.6.0.
- Uso documentado en un caso real: dictado en la aplicación Talkzz.
- No se declaran capacidades de tool calling, agentes, visión, audio contextual ni razonamiento multi-paso.
- No se declara soporte multilingüe: la etiqueta de idioma es únicamente `af`.

## Casos de uso

- Dictado por voz en escritorio: la aplicación Talkzz usa el archivo para convertir dictado en texto en local; la cuantización Q5_K lo hace viable en un Mac sin GPU dedicada ni conexión.
- Transcripción offline en entornos sin red: el archivo único de 1,09 GB con transcribe.cpp permite transcribir grabaciones en equipos aislados, por ejemplo en trabajo de campo o entornos con restricciones de conectividad.
- Procesamiento por lotes de grabaciones en afrikáans: el CLI `transcribe-cli` admite invocación directa sobre archivos WAV, lo que facilita integrarlo en scripts para transcribir archivos de entrevistas o notas de voz.
- Subtitulado de contenido en afrikáans: el modelo produce transcripciones que pueden alimentar una etapa posterior de segmentación temporal y generación de subtítulos.
- Protección de datos en transcripción de reuniones: al ejecutarse en local, el audio no sale del equipo, lo que encaja en flujos con requisitos de privacidad.
- Base para aplicaciones de accesibilidad: integración en herramientas de dictado o lectura de voz para usuarios de afrikáans con un coste de despliegue reducido (licencia MIT).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la página del modelo base (BuzzASR/afrikaans) para conocer su rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q5_K ocupa 1,09 GB, por lo que una implementación de 8 bits/5 bits ronda ~1-2 GB de memoria en uso, sin dato oficial de pico.
- GPU recomendadas: no se especifican; el autor valida su uso en un Mac (Apple Silicon), sin detallar chip ni memoria.
- Cabe en GPU de consumo: si, previsiblemente, por el tamaño del archivo; no se declara un modelo concreto verificado.
- Despliegue: transcribe.cpp 0.6.0 con `transcribe-cli`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|---|
| BuzzASR-afrikaans-GGUF (Q5_K) | 1.543.516.688 | No disponible | af | MIT | GGUF, 1,09 GB, transcribe.cpp |
| BuzzASR/afrikaans (original) | No disponible en la info | No disponible | af | MIT | safetensors (commit `5099dcbb`) |
| Whisper large v3 (OpenAI) | No disponible en la info | No disponible | No disponible en la info (multilingue segun el autor) | Apache 2.0 | No disponible en la info |

La ventaja del GGUF frente al original es el tamaño reducido y la inferencia local con transcribe.cpp; el original permite cuantizaciones alternativas y puede ofrecer mayor fidelidad por no estar cuantizado.

## Limitaciones y advertencias

- Modelo de un solo idioma (`af`): no está pensado para transcribir otros idiomas.
- La cuantización a 5 bits introduce pérdida de precisión respecto al modelo en safetensors; no hay datos publicados sobre el impacto exacto en la tasa de error de palabra.
- Riesgo de alucinación típico de Whisper en segmentos de silencio, ruido o audio de baja calidad; el autor remite a la página del modelo base para su evaluación.
- El formato y las instrucciones exigen audio WAV a 16 kHz mono; otros formatos o frecuencias no están cubiertos.
- Licencia MIT, pero el autor pide conservar la atribución a BuzzASR y a Whisper large v3 (Apache 2.0) al redistribuir el archivo.
- Es una conversión sin entrenamiento adicional: no mejora el rendimiento del modelo base y no incorpora mejoras posteriores de BuzzASR.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni soporte comunitario demostrado.
- El autor indica que los errores de conversión deben reportarse en el repositorio Talkzz-models, y las preguntas sobre el modelo a su creador.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/suatkocar/BuzzASR-afrikaans-GGUF
- Modelo base: https://huggingface.co/BuzzASR/afrikaans
- Repositorio de conversión (make): https://github.com/suatkocar/Talkzz-models/tree/main/make
- Incidencias del archivo: https://github.com/suatkocar/Talkzz-models/issues
- Motor de inferencia transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación Talkzz: https://talkzz.app
- Licencia MIT: https://opensource.org/license/mit
