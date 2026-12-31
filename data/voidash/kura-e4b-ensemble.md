# voidash/kura-e4b-ensemble

## Resumen

kura-e4b-ensemble es un paquete publicado por el usuario voidash en Hugging Face, etiquetado como `automatic-speech-recognition` y orientado a voice agents en nepalí e inglés. Se construye sobre el modelo base `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF`, una variante cuantizada en GGUF de la familia Gemma 4 con la etiqueta E4B, sin que la información disponible confirme el número exacto de parámetros ni la arquitectura interna.

El repositorio combina artefactos en formato ONNX y llama.cpp/sherpa-onnx, lo que sugiere un pipeline de extremo a extremo para reconocimiento de voz y generación de respuestas en un asistente vocal. El tamaño del repositorio es de 15,2 GB y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es limitada pero específica: es uno de los pocos paquetes publicados que integra vocabulario nepalí (`ne`) con un modelo de lenguaje cuantizado listo para despliegue local con sherpa-onnx y llama.cpp. No se han publicado métricas de benchmarks ni detalles de entrenamiento en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `automatic-speech-recognition`, con componentes ONNX y llama.cpp) |
| Parámetros totales | no disponible (no verificable; el sufijo E4B no permite inferir el tamaño) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (según el modelo base `gemma-4-E4B-it-ultra-uncensored-heretic-GGUF`); cuantizaciones ONNX no especificadas |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, GGUF (llama.cpp), sherpa-onnx |
| Tamaño del repositorio | 15,2 GB |
| Pipeline declarado | automatic-speech-recognition |
| Acceso | restringido (gated) |
| Modelo base | llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del ensemble: el repositorio se etiqueta como `automatic-speech-recognition` y declara compatibilidad con ONNX, llama.cpp y sherpa-onnx, lo que indica que el paquete contiene al menos un componente de reconocimiento de voz y un modelo de lenguaje cuantizado en GGUF. No se especifica si el ASR y el LLM son dos artefactos separados orquestados por un script o si existe un único modelo multimodal.

El modelo base es `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF`, una variante afinada y cuantizada de la familia Gemma 4 marcada como "uncensored" y "heretic". No se dispone de datos sobre tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se indica si el ajuste para nepalí se realizó mediante fine-tuning supervisado, destilación o simple inclusión de vocabulario.

## Capacidades

- Reconocimiento automático de voz (ASR) en nepalí e inglés, según los idiomas declarados.
- Generación de texto y respuestas conversacionales mediante el modelo base Gemma 4.
- Integración con sherpa-onnx para pipelines de voz en local.
- Ejecución con llama.cpp y ONNX Runtime.
- Etiquetas de modelo orientadas a "voice-agent", es decir, asistente conversacional por voz.
- Capacidad multiflante inglés-nepalí declarada por las etiquetas `en` y `ne`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio nativo del LLM ni modo de razonamiento explícito.
- El modelo base está etiquetado como "uncensored", lo que implica un filtrado de seguridad reducido.

## Casos de uso

- Asistente vocal en nepalí para atención al ciudadano: el paquete se puede desplegar con sherpa-onnx para transcribir consultas en `ne` y responder en el mismo idioma mediante el LLM cuantizado integrado.
- Transcripción de llamadas de centro de soporte: se usaría el componente ASR para generar transcripciones en nepalí e inglés, aptas para búsqueda posterior y análisis de calidad.
- Pruebas de concepto de voice agents en local: al incluir artefactos ONNX y GGUF, permite montar un asistente por voz completamente offline sin dependencias de APIs externas.
- Evaluación comparativa de ASR en nepalí: el repositorio sirve como baseline para comparar con Whisper u otros sistemas multilingües sobre un conjunto de pruebas en nepalí.
- Prototipos de interfaces por voz para aplicaciones en regiones con conectividad limitada: la cuantización GGUF y sherpa-onnx facilitan la ejecución en hardware modesto sin conexión.
- Integración en pipelines de accesibilidad: generar subtítulos y respuestas habladas en tiempo real para hablantes de nepalí en dispositivos de borde.
- Investigación sobre modelos "uncensored": útil como referencia de cómo se comporta un LLM de este tipo frente a entradas sensibles, siempre con las salvaguardas de seguridad pertinentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de WER para el ASR, ni de MMLU, HumanEval o GSM8K para el componente de lenguaje. Tampoco se han publicado medidas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo base está cuantizado en GGUF pero no se especifican variantes (Q4_K_M, Q5_K_M, Q8_0) ni tamaños de archivo por componente.
- El tamaño total del repositorio es de 15,2 GB, lo que incluye modelo(s) ASR en ONNX, GGUF del LLM y otros artefactos; no indica la memoria necesaria en ejecución.
- GPU recomendadas: no disponible.
- GPU consumer: no se puede confirmar si cabe en una RTX 4090 o similar sin conocer el tamaño efectivo de cada artefacto.
- Opciones de despliegue: llama.cpp (por el GGUF), sherpa-onnx (por los tags), ONNX Runtime. No se declara soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información detallada sobre modelos comparables en la misma categoría (ASR + LLM para nepalí en sherpa-onnx). Como referencia genérica:

| Modelo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|
| voidash/kura-e4b-ensemble | ne, en | ONNX, GGUF | Apache 2.0 | Gated; sin benchmarks |
| Whisper large-v3 | multimodelo | safetensors, CT2 | MIT | No incluye LLM ni voice agent |
| Gemma 4 E4B it (base) | múltiple | safetensors, GGUF | Gemma terms | Base sobre el que se construye; no ASR |
| Modelos sherpa-onnx para nepalí | ne (según modelo) | ONNX | Variable | Solo ASR, sin componente LLM |

Las comparaciones sobre rendimiento no están disponibles porque kura-e4b-ensemble no publica métricas.

## Limitaciones y advertencias

- El repositorio tiene acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar y usar el modelo.
- No hay datos de benchmarks ni de evaluación, por lo que no se puede estimar su calidad en ASR ni en generación.
- El modelo base está marcado como "uncensored" y "heretic": el filtrado de seguridad está reducido y puede producir contenido sensible; no es apto para producción sin una capa de moderación.
- No se especifica el tamaño real de los artefactos ni el requisito de memoria, lo que dificulta planificar el despliegue.
- Solo se declaran dos idiomas (`en`, `ne`); en otros idiomas el rendimiento es desconocido.
- La licencia Apache 2.0 aplica al repositorio, pero el modelo base `llmfan46/gemma-4-E4B-it-...` puede estar sujeto a las condiciones de Gemma; conviene verificar la cadena de licencias antes de uso comercial.
- El historial de descargas es muy bajo (2 descargas, 0 likes) y no hay documentación adicional: el soporte de la comunidad es muy limitado.
- No se documentan guardrails, evaluación de sesgos ni riesgos de alucinación.

## Enlaces

- Hugging Face: https://huggingface.co/voidash/kura-e4b-ensemble
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- sherpa-onnx (proyecto referenciado por tags): https://github.com/k2-fsa/sherpa-onnx
- llama.cpp (proyecto referenciado por tags): https://github.com/ggerganov/llama.cpp
