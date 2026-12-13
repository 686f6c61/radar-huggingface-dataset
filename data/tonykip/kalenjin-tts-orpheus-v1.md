# Tonykip/kalenjin-tts-orpheus-v1

## Resumen

Kalenjin TTS Orpheus v1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Tony Kipkemboi que adapta el modelo Orpheus-3B de Unsloth al kalenjin (`kln`), una lengua nilótica meridional hablada por aproximadamente 6,3 millones de personas en el valle del Rift, Kenia. Se trata del primer modelo TTS de pesos abiertos para esta lengua, un caso claro de transferencia de un modelo multilingüe de gran tamaño a un idioma de bajos recursos.

El modelo parte de `unsloth/orpheus-3b-0.1-ft`, un transformer tipo Llama de 3.300.867.072 parámetros (3,3B) que genera tokens de códec de audio en lugar de texto, y que se decodifican posteriormente con el vocoder SNAC de 24 kHz. El ajuste se realizó mediante LoRA (rango 64) sobre 66,9 horas de audio kalenjin del corpus AfriVoices-KE, y el resultado se distribuye como safetensors fusionados en bf16 (unos 6,6 GB), de modo que no requiere cargar el modelo base por separado en inferencia.

Su relevancia radica en la escasez de recursos TTS para lenguas africanas de bajos recursos y en la licencia permisiva (Apache 2.0) que hereda del modelo base, si bien el uso derivado queda sujeto a las restricciones del dataset de origen. Es una versión v1 sin evaluación con hablantes nativos ni benchmarks de calidad publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (Orpheus-3B, generación de tokens de códec de audio) |
| Parametros totales | 3.300.867.072 (3,3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en bf16 (16 bits); no se documentan otras cuantizaciones |
| Idiomas soportados | Kalenjin (`kln`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado, ~6,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama con 3,3B parámetros, heredado de Orpheus-3B. En lugar de emitir texto, Orpheus genera tokens de un códec de audio neuronal que se decodifican con el vocoder SNAC de 24 kHz (`hubertsiuzdak/snac_24khz`) para producir audio PCM mono a 24 kHz. El ajuste se hizo con Unsloth mediante LoRA de rango 64 (rank-stabilized desactivado) sobre los módulos q/k/v/o y gate/up/down, con optimizador adamw_8bit, learning rate 2e-4 con decaimiento lineal, precisión bf16, batch efectivo de 4 (batch 1 con acumulación de gradiente 4) y una sola época. El entrenamiento se completó en una única GPU NVIDIA H100 de 80 GB en aproximadamente 2 horas, con una pérdida final de 4,42.

Los datos de entrenamiento proceden del corpus AfriVoices-KE (Wanzare et al. 2026, CC BY 4.0): 66,9 horas de audio kalenjin limpio y guionizado, repartidas en 42.106 clips a 24 kHz mono. La distribución dialectal es Nandi 52,3% y Kipsigis 47,7%, con hablantes anónimos y múltiples voces. No se documenta el número de tokens de texto ni si hubo etapas de RLHF o DPO específicas para este ajuste; la adaptación es exclusivamente supervisada sobre pares texto-audio.

## Capacidades

- Síntesis de voz en kalenjin a partir de texto, con salida de audio decodificada vía SNAC a 24 kHz.
- Generación de audio multi-hablante anónima (el dataset de entrenamiento contiene múltiples voces).
- Cobertura de dos clústeres dialectales: nandi y kipsigis.
- Soporte del idioma inglés heredado del modelo base Orpheus, aunque el ajuste se centra en kalenjin.
- Generación de tokens de códec de audio (no texto), por lo que no es un modelo de chat ni de razonamiento textual.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio de entrada ni modo thinking.

## Casos de uso

- Lectura de noticias y contenidos locales en kalenjin: el modelo puede sintetizar texto escrito en kalenjin para medios de comunicación del valle del Rift, aprovechando que es el primer TTS abierto para esta lengua.
- Accesibilidad para personas con discapacidad visual: conversión de textos digitales en kalenjin a audio, con la salvedad de que la calidad no está evaluada formalmente.
- Preservación lingüística y documentación: generación de material sonoro de apoyo para archivos y proyectos de revitalización del kalenjin, en las variantes nandi y kipsigis.
- Aplicaciones educativas: lectura en voz alta de materiales escolares en kalenjin para escuelas de primaria de la región, con la limitación de que solo cubre dos dialectos.
- Interfaces de voz para servicios públicos locales: avisos y mensajes automatizados en kalenjin en kioscos o líneas telefónicas, integrando el modelo en un pipeline que reciba texto y devuelva audio.
- Prototipado de asistentes conversacionales en lengua local: combinación con un modelo de lenguaje que genere el texto en kalenjin y este TTS que lo vocalice, útil para investigación en sistemas de diálogo de bajos recursos.
- Investigación en TTS de bajos recursos: base reproducible (LoRA sobre Orpheus, dataset público) para experimentar con otras lenguas kenianas o con las variantes no cubiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay evaluación de calidad frente a hablantes nativos ni conjunto de test oculto (el 5% reservado lo retienen los autores del dataset).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7 GB solo para los pesos, más el vocoder SNAC y las cachés de activación; en la práctica se recomienda al menos 12-16 GB para trabajar con comodidad.
- GPU recomendadas: NVIDIA H100 o A100 para entrenamiento o inferencia de alta concurrencia; para inferencia individual bastan GPUs consumer con 16 GB o más (RTX 4080, RTX 4090, RTX 3090).
- Cabe en GPU consumer: sí, en modelos con 16 GB o más de VRAM en bf16. No se documentan cuantizaciones GGUF ni versiones de 4 u 8 bits, por lo que no se puede confirmar su funcionamiento en GPUs de 8-12 GB.
- Opciones de despliegue: carga directa con `transformers` (modelo fusionado, sin base separado) más el vocoder `hubertsiuzdak/snac_24khz`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles. El entrenamiento requirió una H100 durante aproximadamente 2 horas para una época, dato que no permite extrapolar latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kalenjin TTS Orpheus v1 (este modelo) | 3,3B | No disponible | kln, en | Apache 2.0 (con restricciones del dataset) | Hugging Face, safetensors bf16 |
| unsloth/orpheus-3b-0.1-ft (base) | 3,3B | No disponible | Multilingüe (inglés principalmente) | Apache 2.0 | Hugging Face |
| Orpheus-3B original (Canopy Labs) | 3,3B | No disponible | Inglés | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparación se limita a parámetros, licencia y disponibilidad; no hay benchmarks de calidad TTS publicados para ninguno de ellos en esta ficha.

## Limitaciones y advertencias

- Solo cubre dos clústeres dialectales (nandi y kipsigis); las variedades tugen, marakwet, sabaot y sebei no están representadas.
- Sesgo demográfico del dataset: 51,8% hombres frente a 35,1% mujeres, 71% con educación terciaria y predominio del grupo de edad 18-29; la salida del modelo refleja esta distribución.
- No hay evaluación con conjunto de test oculto ni comparación con hablantes nativos; la calidad de la síntesis no está validada formalmente.
- Riesgo de alucinación acústica y de pronunciación incorrecta en palabras o nombres propios no vistos durante el entrenamiento.
- Licencia Apache 2.0 heredada del modelo base, pero el uso derivado debe cumplir la prohibición de AfriVoices-KE (CC BY 4.0) sobre vigilancia, discriminación o explotación.
- Es una versión v1 con 11 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan cuantizaciones ligeras, lo que limita el despliegue en hardware de gama baja.
- El modelo genera tokens de audio, no texto: no debe emplearse como modelo de lenguaje ni de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonykip/kalenjin-tts-orpheus-v1
- Modelo base: https://huggingface.co/unsloth/orpheus-3b-0.1-ft
- Vocoder SNAC 24 kHz: https://huggingface.co/hubertsiuzdak/snac_24khz
- Notebook de inferencia de Orpheus (Unsloth): https://github.com/unslothai/notebooks/blob/main/nb/Orpheus_(3B)-TTS.ipynb
- Paper del dataset AfriVoices-KE: https://arxiv.org/abs/2604.08448
- Perfil del autor: https://huggingface.co/Tonykip
