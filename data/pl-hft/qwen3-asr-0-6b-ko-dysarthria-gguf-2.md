# PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF

## Resumen

Qwen3-ASR-0.6B-ko-dysarthria-GGUF es una exportación en formato GGUF del modelo de reconocimiento automático del habla PL-HFT/qwen3-asr-0.6b-ko-dysarthria, un ajuste fino del Qwen3-ASR-0.6B del equipo Qwen de Alibaba especializado en coreano, con énfasis en habla con disartria (trastorno motor del habla). Lo publica el usuario PL-HFT bajo licencia Apache 2.0 y está pensado para su uso con transcribe.cpp, una implementación de inferencia en C++.

El modelo parte de un checkpoint base de aproximadamente 782 millones de parámetros (dato real de safetensors) sobre el que se aplicó un adaptador LoRA de rango 64 y alpha 128, posteriormente fusionado. La adaptación se realizó sobre un corpus combinado de habla coreana típica y disártrica procedente de AI Hub (conjuntos 013 y 109), con 321.135 enunciados (514,37 horas) para entrenamiento y 38.459 enunciados (64,77 horas) para validación.

Su relevancia radica en dos factores: por un lado, aborda un dominio poco cubierto como es el reconocimiento de habla disártrica en coreano, donde los sistemas ASR genéricos suelen degradarse notablemente; por otro, ofrece variantes cuantizadas de entre 558 MB y 850 MB que permiten desplegar el modelo en hardware modesto, incluyendo equipos de consumo, mediante transcribe.cpp. La release incluye cuatro cuantizaciones (Q8_0, Q6_K, Q5_0 y Q4_K_M) con evaluaciones CER/WER publicadas sobre dos muestras coreanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR (Qwen3-ASR-0.6B base, adaptado con LoRA fusionado) |
| Parametros totales | 782.452.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_0, Q4_K_M (y BF16 de referencia; 12 formatos evaluados en total) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (exportado desde BF16 GGUF; safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-ASR-0.6B-hf del equipo Qwen de Alibaba, un sistema de reconocimiento automático del habla de tipo transformer con aproximadamente 782 millones de parámetros. Sobre este checkpoint, PL-HFT entrenó un adaptador LoRA de rango 64 y alpha 128 que después fusionó en los pesos base; todas las variantes GGUF derivan de ese checkpoint fusionado. La exportación remapeó los nombres de tensores al layout Qwen3-ASR de transcribe.cpp y reutilizó el tokenizer y la configuración de la revisión fijada de Qwen3-ASR-0.6B.

El entrenamiento se realizó sobre habla coreana combinada, típica y disártrica, procedente de los conjuntos AI Hub 013 y 109: 321.135 enunciados (514,37 horas) para entrenamiento y 38.459 enunciados (64,77 horas) para validación. No se documenta en la información disponible el uso de RLHF o DPO, ni el número total de tokens de audio procesados más allá de las horas indicadas. Cada preset de cuantización se aplicó directamente sobre el mismo GGUF BF16, y el manifiesto de exportación registra revisiones fijadas y hashes de archivos.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano, con especial adaptación a habla disártrica.
- Transcripción de audio de entrada a 16 kHz mono en formato WAV mediante transcribe.cpp.
- Soporte de indicación de idioma mediante el parámetro `-l ko` (language hint coreano).
- Manejo de habla típica y disártrica dentro del mismo modelo, gracias al entrenamiento combinado.
- Ejecución en CPU/GPU mediante transcribe.cpp con cuantizaciones de 4 a 8 bits.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido; se trata de un modelo puramente ASR.

## Casos de uso

- Transcripción de habla disártrica en coreano: el modelo está específicamente adaptado a este dominio, con CER del 0,65 % en la muestra interna de habla disártrica (Q6_K), lo que lo hace adecuado para aplicaciones de accesibilidad y comunicación asistida.
- Subtitulado y documentación clínica: puede transcribir grabaciones de pacientes con trastornos del habla para su revisión posterior por profesionales, si bien la model card recomienda contrastar las transcripciones con el audio original en usos médicos.
- Despliegue en dispositivos de borde: las variantes Q5_0 (558,7 MB) y Q6_K (690,4 MB) permiten ejecutar el modelo en equipos con recursos limitados mediante transcribe.cpp, sin necesidad de GPUs de datacenter.
- Procesamiento por lotes de corpus de audio coreano: la integración con transcribe-cli facilita la transcripción automatizada de archivos WAV en pipelines de datos.
- Investigación en ASR para habla atípica: sirve como línea base cuantizada para comparar el rendimiento en habla disártrica frente a habla típica (FLEURS coreano frente a la muestra interna).
- Aplicaciones de voz a texto en coreano para entornos con hardware modesto: al ser un modelo de 0,6B, el coste computacional es bajo y permite integraciones en tiempo casi real con la cuantización adecuada.

## Benchmarks y rendimiento

Resultados de CER / WER (%) sobre las dos muestras evaluadas, con Metal en Apple M5, batch size 1 e indicación de idioma coreano. El CER excluye espacios tras la normalización del texto coreano.

| GGUF | FLEURS coreano (50 enunciados) | Habla disártrica interna (90 enunciados) |
|---|---:|---:|
| BF16 GGUF referencia | 7,87 / 19,89 | 0,89 / 2,17 |
| Q8_0 | 7,82 / 19,63 | 0,89 / 2,17 |
| Q6_K | 7,82 / 20,03 | 0,65 / 1,84 |
| Q5_0 | 8,44 / 19,23 | 0,65 / 2,34 |
| Q4_K_M | 9,44 / 22,41 | 1,65 / 3,34 |

La muestra interna contiene un enunciado de cada uno de 90 identificadores de grabación reservados. Q4_K_M presenta mayores tasas de error que Q5_0 en ambas muestras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los archivos, entre aproximadamente 0,6 GB (Q5_0) y 0,9 GB (Q8_0) de memoria para los pesos, más overhead de inferencia.
- GPU recomendadas: la evaluación se realizó en Apple M5 con Metal; no se documentan GPU NVIDIA concretas. Por tamaño, cualquier GPU con al menos 2 GB de memoria libre debería poder alojar las variantes cuantizadas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) e incluso en hardware integrado, dado el reducido tamaño del modelo.
- Opciones de despliegue: transcribe.cpp (revisión validada con transcribe-cli); no se documenta soporte verificado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card indica que el rendimiento en latencia, memoria y dispositivos objetivo requiere benchmarking separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-ko-dysarthria-GGUF (este) | ~782 M | No disponible | Coreano | Apache 2.0 | GGUF, transcribe.cpp |
| Qwen3-ASR-0.6B-hf (base) | ~782 M | No disponible | Multilingue (segun modelo base) | Apache 2.0 | Safetensors |
| Whisper small (referencia ASR) | ~244 M | No disponible | Multilingue | MIT | Multiples formatos |

La comparación con Whisper small se incluye como referencia de categoría ASR de tamaño reducido; no se dispone de datos de benchmarks comparativos directos entre ambos en la información proporcionada, por lo que no se pueden contrastar cifras de CER/WER.

## Limitaciones y advertencias

- Las mediciones cubren solo dos muestras pequeñas de habla coreana (50 y 90 enunciados); el rendimiento por hablante o por grado de severidad de la disartria requiere evaluación separada.
- Q4_K_M muestra tasas de error superiores a Q5_0 en ambas muestras, por lo que se desaconseja cuando la precisión sea prioritaria.
- El modelo está entrenado exclusivamente para coreano; no se documenta soporte para otros idiomas.
- En usos médicos o documentación sensible, la model card recomienda revisar las transcripciones contra el audio original.
- No se documentan sesgos específicos, pero al derivar de un modelo base multilingüe y entrenarse sobre corpus coreano de AI Hub, pueden persistir sesgos de dominio y de los hablantes del corpus.
- Riesgo de alucinación en ASR: no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución al equipo Qwen de Alibaba como modelo base.
- El rendimiento en latencia y memoria en dispositivos objetivo no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF
- Modelo base (adaptado): https://huggingface.co/PL-HFT/qwen3-asr-0.6b-ko-dysarthria/tree/46ba25a80f6885f6c3912b688dec0a5785a6b4d4
- Modelo original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/5700f127e38dd53c4735ea23ef743b4b538eacd4
- Model card en coreano: README.ko.md (en el repositorio)
- Manifiesto de exportación: metadata/export_manifest.json (en el repositorio)
- Métricas de evaluación: metadata/evaluation_metrics.json (en el repositorio)
- Comparativa de cuantizaciones: metadata/quantization_comparison.csv (en el repositorio)
- Checksums: SHA256SUMS (en el repositorio)
