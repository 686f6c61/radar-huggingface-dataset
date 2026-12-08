# PL-HFT/qwen3-asr-0.6b-ko-dysarthria-GGUF

## Resumen

Qwen3-ASR-0.6B Korean Dysarthria GGUF es una exportación en formato GGUF del modelo PL-HFT/qwen3-asr-0.6b-ko-dysarthria, un ajuste fino del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B-hf desarrollado por el equipo Qwen de Alibaba. El modelo está especializado en transcripción de habla coreana, con especial énfasis en habla disártrica (alteraciones del habla de origen neurológico), un dominio donde los sistemas ASR genéricos suelen degradarse notablemente.

El autor, PL-HFT, entrenó un adaptador LoRA de rango 64 y alpha 128 sobre el checkpoint base y lo fusionó en los pesos originales, generando posteriormente varias cuantizaciones GGUF (Q8_0, Q6_K, Q5_0 y Q4_K_M). El modelo tiene 782.452.240 parámetros totales (aproximadamente 0,78 mil millones) y está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que cubre un nicho poco atendido: accesibilidad y transcripción clínica para hablantes con disartria en coreano, con métricas CER/WER reportadas tanto sobre un corpus público (FLEURS coreano) como sobre una muestra interna de habla disártrica, y con evaluación comparativa entre cuantizaciones que permite elegir el compromiso adecuado entre tamaño y precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (Qwen3-ASR), exportado a GGUF; arquitectura interna detallada no disponible |
| Parametros totales | 782.452.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_0, Q4_K_M (mas referencia BF16 GGUF) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-ASR-0.6B-hf, del equipo Qwen de Alibaba, un sistema de reconocimiento automático del habla de aproximadamente 0,78 mil millones de parámetros. Sobre ese checkpoint, PL-HFT entrenó un adaptador LoRA con rango 64 y alpha 128, que posteriormente fusionó en los pesos del modelo original. La adaptación se realizó sobre una combinación de habla coreana disártrica y habla típica procedente de los corpus AI Hub 013 y 109.

El conjunto de entrenamiento consta de 321.135 enunciados (514,37 horas) y el de validación de 38.459 enunciados (64,77 horas). La conversión a GGUF remapeó los nombres de tensores al layout Qwen3-ASR de transcribe.cpp y reutilizó los ajustes y ficheros de tokenizador de la revisión fijada de Qwen3-ASR-0.6B. Cada preset de cuantización se aplicó directamente sobre el mismo GGUF BF16, lo que garantiza que todas las variantes comparten los pesos fusionados como fuente. El manifiesto de exportación registra revisiones fijadas y hashes de ficheros.

## Capacidades

- Reconocimiento automático del habla en coreano, con especialización en habla disártrica.
- Transcripción de audio de entrada en formato WAV mono a 16 kHz.
- Soporte de indicación de idioma mediante el parámetro `-l ko`.
- Funcionamiento sobre CPU/GPU mediante transcribe.cpp, con soporte de Metal en Apple Silicon.
- Cuantizaciones que permiten ejecución en entornos con recursos limitados (desde 558,7 MB en Q5_0).
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al coreano según la model card.

## Casos de uso

- Transcripción clínica de habla disártrica: el modelo puede convertir grabaciones de pacientes con disartria en texto para documentación médica, con la advertencia de revisar siempre las transcripciones contra el audio original en usos sensibles.
- Accesibilidad y comunicación asistida: integración en aplicaciones que dan voz escrita a personas con dificultades motoras del habla, ejecutando la cuantización Q6_K en dispositivos de gama media.
- Subtitulado de contenido en coreano: generación de subtítulos para vídeos o reuniones en coreano con un modelo de 0,78 mil millones de parámetros desplegable en local.
- Investigación en ASR para habla patológica: evaluación de técnicas de adaptación LoRA sobre corpus coreanos (AI Hub 013 y 109) y comparación de cuantizaciones sobre las mismas entradas.
- Despliegue en dispositivos con recursos limitados: la variante Q5_0 (558,7 MB) permite ejecutar transcripción en portátiles o sistemas embebidos sin GPU dedicada mediante transcribe.cpp.
- Prototipado rápido de pipelines ASR en coreano: el formato GGUF y la CLI `transcribe-cli` permiten validar un flujo de transcripción en minutos antes de invertir en infraestructura mayor.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas CER/WER por variante, útil para decidir el compromiso tamaño-precisión en producción.

## Benchmarks y rendimiento

Métricas CER / WER (%) sobre las mismas entradas, con Metal en Apple M5, batch size 1 e indicación de idioma coreano. CER excluye espacios tras normalización de texto coreano.

| GGUF | FLEURS coreano (50 enunciados) | Habla disártrica interna (90 enunciados) |
|---|---:|---:|
| BF16 GGUF (referencia) | 7,87 / 19,89 | 0,89 / 2,17 |
| Q8_0 | 7,82 / 19,63 | 0,89 / 2,17 |
| Q6_K | 7,82 / 20,03 | 0,65 / 1,84 |
| Q5_0 | 8,44 / 19,23 | 0,65 / 2,34 |
| Q4_K_M | 9,44 / 22,41 | 1,65 / 3,34 |

La muestra interna contiene un enunciado por cada uno de 90 identificadores de grabación reservados. Q4_K_M presenta tasas de error superiores a Q5_0 en ambas muestras.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para todas las cuantizaciones (Q5_0 558,7 MB, Q4_K_M 589,6 MB, Q6_K 690,4 MB, Q8_0 850,4 MB); el modelo completo en BF16 ronda 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; probado en Apple M5 con Metal. Para producción a escala, GPU de datacenter (A100, H100) no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso iGPU recientes) y en CPU.
- Opciones de despliegue: transcribe.cpp (validado por el autor, con binario `transcribe-cli`); otras herramientas GGUF compatibles con Qwen3-ASR no están documentadas en la información disponible.
- Latencia y throughput: no disponibles; el autor indica que el rendimiento en dispositivos objetivo requiere benchmarking separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PL-HFT/qwen3-asr-0.6b-ko-dysarthria-GGUF | 0,78 B | no disponible | coreano | Apache 2.0 | GGUF |
| Qwen/Qwen3-ASR-0.6B-hf (base) | 0,78 B | no disponible | multilingüe (según model card base) | no disponible en la información | safetensors |
| Whisper small (referencia genérica) | ~0,24 B | 30 s de audio | multilingüe | MIT | safetensors, GGUF, etc. |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; la comparación con Whisper small se incluye solo como referencia de categoría y tamaño, no de rendimiento.

## Limitaciones y advertencias

- Las métricas se basan en dos muestras pequeñas de habla coreana (50 y 90 enunciados); el rendimiento por hablante o por grado de severidad de la disartria requiere evaluación independiente.
- Q4_K_M mostró tasas de error superiores a Q5_0 en ambas muestras; para producción se recomienda Q6_K o superior.
- El modelo está limitado al coreano; no se documenta soporte de otros idiomas.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con solapamiento de hablantes no cuantificado en la información disponible.
- En usos médicos o documentación sensible, el autor recomienda revisar las transcripciones contra el audio original.
- La latencia, el uso de memoria y el comportamiento en dispositivos objetivo no han sido benchmarkeados por el autor.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución al equipo Qwen de Alibaba por el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/qwen3-asr-0.6b-ko-dysarthria-GGUF
- Modelo base (safetensors): https://huggingface.co/PL-HFT/qwen3-asr-0.6b-ko-dysarthria
- Modelo original de Alibaba Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Revisión validada de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/5700f127e38dd53c4735ea23ef743b4b538eacd4
- Manifiesto de exportación: metadata/export_manifest.json (dentro del repositorio)
- Métricas de evaluación agregadas: metadata/evaluation_metrics.json (dentro del repositorio)
- Comparativa completa de cuantizaciones: metadata/quantization_comparison.csv (dentro del repositorio)
- Checksums: SHA256SUMS (dentro del repositorio)
