# stfotso/omniasr-ctc-300m-v2_fine_tuned_ghomala

## Resumen

OmniASR CTC 300M v2 fine-tuned para ghomala (bbj) es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario stfotso a partir del modelo base `hf-audio/omniasr-ctc-300m-v2` de Meta AI y Hugging Face Audio. El modelo está especializado en ghomala', una lengua grassfields bantú del grupo bamileke hablada en el oeste de Camerún (dialecto de Bandjoun), y resuelve el problema de la transcripción automática de audio en una lengua de bajos recursos que carece de sistemas ASR comerciales.

El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) con 325.982.768 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0. Ha sido ajustado con 8.119 enunciados (17,04 horas) procedentes de la Biblia hablada en ghomala y del corpus de audio de jw.org, y alcanza un CER del 7,45 % y un WER del 23,94 % en el conjunto de test reservado.

Su relevancia actual radica en que demuestra que un ajuste fino ligero (unos 51 minutos en una única GPU NVIDIA L4) sobre un modelo multilingüe de 300M puede producir un ASR funcional para una lengua africana de bajos recursos, preservando además los diacríticos tonales del ghomala, un aspecto crítico en lenguas bantúes donde el tono es fonémico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) sobre encoder transformer, modelo base omniasr-ctc-300m-v2 |
| Parametros totales | 325.982.768 (326M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite cuantizacion estandar, pero no se documenta) |
| Idiomas soportados | Ghomala (bbj, ISO 639-3), dialecto de Bandjoun, Camerun |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un sistema ASR de tipo CTC construido sobre el encoder de `hf-audio/omniasr-ctc-300m-v2`, un modelo multilingüe de Meta AI y Hugging Face Audio. La cabeza CTC permite alineamientos monotonos entre frames de audio y tokens de salida sin necesidad de decodificador autorregresivo, lo que simplifica el despliegue y reduce la latencia de inferencia. El vocabulario emplea ortografía ghomala normalizada en Unicode NFC con diacríticos tonales, un detalle relevante porque el tono es distintivo en esta lengua.

El ajuste fino se realizó con 8.119 enunciados (17,04 horas) procedentes de la Ghomala Spoken Bible y del corpus de audio de jw.org en ghomala. El entrenamiento usó AdamW con learning rate 1e-5, warmup lineal de 300 pasos, decaimiento lineal, precisión bfloat16 y 5.000 pasos totales, ejecutado en una única NVIDIA L4 de 24 GB durante aproximadamente 3.050 segundos (unos 51 minutos). El conjunto de test reservado comprende 426 enunciados limpios (0,95 horas) de 16 capítulos no vistos.

## Capacidades

- Transcripción automática de audio en ghomala (dialecto de Bandjoun) a partir de entradas de 16 kHz mono.
- Preservación de diacríticos tonales en la salida, con una precisión de marcado tonal del 24,33 % según el autor.
- Decodificación CTC no autorregresiva, adecuada para inferencia por lotes y de baja latencia.
- Funcionamiento en CPU, CUDA y MPS (Apple Silicon), según el ejemplo de uso de la model card.
- Integración con Hugging Face Transformers (`AutoModelForCTC`, `AutoProcessor`) a partir de `transformers >= 5.24`.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso

- Transcripción de sermones y material religioso: el modelo fue entrenado con la Biblia hablada en ghomala y el corpus de jw.org, por lo que es directamente aplicable a la digitalización y subtitulado de grabaciones de iglesia y reuniones comunitarias.
- Documentación lingüística: investigadores pueden transcribir corpus orales de ghomala para estudios fonéticos y tonales, aunque la precisión tonal limitada exige revisión humana de los diacríticos.
- Subtitulado de vídeo y audio comunitario: integrable en pipelines de procesamiento por lotes con Transformers para generar subtítulos en ghomala de contenido local.
- Preservación de lenguas de bajos recursos: sirve como base para ajustes finos en otras lenguas grassfields bantúes con corpus pequeños, dado su bajo coste de entrenamiento (una GPU L4, menos de una hora).
- Aplicaciones de accesibilidad: transcripción de voz a texto para hablantes de ghomala en entornos con recursos limitados, ejecutable en CPU o Apple Silicon.
- Investigación en ASR multilingüe: punto de comparación para estudiar el rendimiento de modelos CTC de 300M frente a variantes de 1B y 3B en lenguas africanas.
- Prototipado rápido de ASR de dominio específico: el bajo coste de ajuste permite iterar sobre nuevos corpus de audio en horas.

## Benchmarks y rendimiento

Evaluado en el split de test reservado de Ghomala Spoken Bible (426 enunciados, 0,95 horas, 16 capítulos no vistos). Datos declarados por el autor, no verificados de forma independiente.

| Modelo | Parametros | CER (con tonos) | CER (sin tonos) | WER (con tonos) | WER (sin tonos) | Precision tonal |
|---|---|---|---|---|---|---|
| CTC 300M v2 (este modelo) | 326M | 7,45 % | 4,12 % | 23,94 % | 12,42 % | 24,33 % |
| CTC 1B v2 | 1,05B | 6,81 % | 3,47 % | 21,98 % | 10,48 % | 28,59 % |
| CTC 3B v2 | 3,08B | ~5,8 % | ~2,9 % | ~18,9 % | ~9,1 % | 32,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los 326M parámetros ocupan aproximadamente 1,3 GB; en bfloat16 o fp16, unos 0,65 GB, más el overhead de activaciones y del procesador de audio.
- GPU recomendadas: NVIDIA L4 (la usada en entrenamiento), A100, H100 o RTX 4090 para inferencia por lotes de alta concurrencia; cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia individual.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores; también en CPU y Apple Silicon (MPS).
- Opciones de despliegue: Hugging Face Transformers (`AutoModelForCTC`), con posibilidad de exportación a ONNX o TorchScript; no se documenta soporte específico para vLLM, llama.cpp u Ollama (son herramientas orientadas a LLM, no a CTC ASR).
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento de 5.000 pasos en una L4 sugiere una inferencia muy ligera, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (con tonos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniasr-ctc-300m-v2 fine-tuned ghomala | 326M | No disponible | 7,45 % | Apache 2.0 | Hugging Face |
| omniasr-ctc-1b-v2 (ghomala) | 1,05B | No disponible | 6,81 % | Apache 2.0 (base) | Hugging Face |
| omniasr-ctc-3b-v2 (ghomala) | 3,08B | No disponible | ~5,8 % | Apache 2.0 (base) | Hugging Face |

La comparativa se limita a las variantes del mismo linaje OmniASR ajustadas al mismo corpus; no se dispone de información sobre otros ASR específicos para ghomala con los que contrastar.

## Limitaciones y advertencias

- Precisión tonal baja: solo el 24,33 % de los diacríticos tonales se predicen correctamente, lo que limita el uso del modelo para transcripción lingüística sin revisión humana.
- Sesgo de dominio: entrenado exclusivamente con la Biblia hablada y el corpus de jw.org, por lo que el rendimiento puede degradarse en habla espontánea, conversacional o con ruido de fondo.
- Corpus de evaluación pequeño: 426 enunciados y 0,95 horas, insuficiente para estimaciones robustas de generalización.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false` y proceden del propio autor.
- Cobertura dialectal limitada: solo se documenta el dialecto de Bandjoun; otros dialectos del ghomala pueden tener peor rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen audio de jw.org cuyo régimen de uso debe verificarse por separado; la Biblia hablada se distribuye bajo CC-BY-4.0.
- Requiere audio de 16 kHz mono; no se documenta manejo de otras frecuencias de muestreo ni de audio multicanal.
- Riesgo de alucinación en segmentos de silencio o ruido, habitual en modelos CTC sin mecanismo de detección de voz.
- Sin soporte de puntuación, mayúsculas ni normalización avanzada más allá de la ortografía ghomala documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stfotso/omniasr-ctc-300m-v2_fine_tuned_ghomala
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-300m-v2
- Dataset Ghomala Spoken Bible: https://huggingface.co/datasets/flagship-ai/ghomala-spoken-bible
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
