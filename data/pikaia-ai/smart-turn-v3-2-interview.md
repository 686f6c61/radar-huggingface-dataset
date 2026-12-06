# pikaia-ai/smart-turn-v3.2-interview

## Resumen

Smart Turn v3.2-Interview es un detector de fin de turno (end-of-utterance, EOU) para agentes de voz, publicado por pikaia-ai como checkpoint abierto de 8.000.386 parámetros. Su función no es generar texto, sino estimar la probabilidad de que un hablante haya terminado su intervención y esté listo para recibir respuesta, una decisión crítica en sistemas de atención al cliente, entrevistas habladas y asistentes conversacionales por voz. Se trata de un clasificador de audio puro, sin componente de lenguaje: recibe audio de 16 kHz mono y devuelve una probabilidad de "response-ready".

El modelo parte de pipecat-ai/smart-turn-v3 y conserva exactamente su arquitectura, extractor de características y interfaz ONNX Runtime, de modo que sustituye al modelo base sin cambios en el pipeline. La adaptación consiste en un ajuste fino de una sola época sobre 3.891 puntos de decisión bilingües (mandarín e inglés) procedentes de 262 participantes en 264 entrevistas. El resultado es una mejora medible en detección de turno en dominio de entrevista, con incrementos de hasta +20,98 puntos porcentuales en recall a un 5 % de falsos positivos.

Es relevante ahora porque los agentes de voz desplegados en producción necesitan latencia baja y decisiones de turno fiables, y este checkpoint demuestra que un modelo compacto de 8 millones de parámetros, ajustado en dominio, puede acercarse a detectores basados en LLM de voz mucho más grandes. El repositorio incluye tres semillas reproducibles, pesos ONNX y safetensors, script de inferencia y sumas SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-Tiny con clasificador de attention-pooling (audio-classification) |
| Parametros totales | 8.000.386 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; evaluación centrada en 300 ms) |
| Tipos de cuantizacion | FP32 ONNX en el checkpoint principal; pesos safetensors en FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | zh, en |
| Licencia | BSD-2-Clause |
| Formato de pesos | ONNX (smart-turn-v3.2-interview.onnx) y safetensors (model.safetensors, 79 tensores) |

## Arquitectura y entrenamiento

La arquitectura replica sin modificaciones la de pipecat-ai/smart-turn-v3: un encoder Whisper-Tiny seguido de un clasificador con attention-pooling que produce una probabilidad binaria de fin de turno. El checkpoint base se restauró de forma sin pérdida (rev. f766f81d, SHA256 ab8dc64b...) sin reinicio de cabeza ni cambios estructurales, lo que garantiza compatibilidad directa con los pipelines de Pipecat y ONNX Runtime.

El ajuste fino se realizó durante una época (487 actualizaciones) con AdamW, lr=1e-5, weight_decay=0.01, acumulación de gradiente 8, recorte de norma 1.0 y entropía cruzada binaria con frecuencia de clase inversa por idioma. El corpus consta de 3.891 puntos de decisión causalmente truncados: 2.757 en mandarín (2.047 EOT / 710 HOLD) y 1.134 en inglés (773 EOT / 361 HOLD). La procedencia de etiquetas se desglosa en 238 pausas revisadas manualmente, 129 pausas de consenso heredado con re-juicio causal, 2.354 pausas de consenso heredado con continuación visible y 1.170 pausas en mandarín retenidas por voto unánime de tres LLM. El audio de entrenamiento se mantiene privado y se verificó solapamiento cero con los conjuntos de evaluación Pikaia Interview EOU Benchmark v1.0.0 y LiveKit eot-bench.

## Capacidades

- Detección de fin de turno (EOU) y estimación de "response readiness" sobre audio de 16 kHz mono.
- Clasificación binaria EOT/HOLD con probabilidad calibrada para umbrales configurables.
- Funcionamiento bilingüe en mandarín e inglés.
- Interfaz drop-in con ONNX Runtime, compatible con pipelines Pipecat Smart Turn v3.
- Inferencia de audio puro, sin ASR ni componente de lenguaje, lo que reduce latencia y dependencias.
- Soporte de evaluación causal con truncado a 300 ms, adecuado para decisiones en tiempo real.
- No incluye tool calling, function calling, agentes multi-paso, visión ni audio generativo; es exclusivamente un clasificador de audio.

## Casos de uso

- Entrevistas habladas automatizadas: el modelo decide si el candidato ha terminado de responder antes de que el agente formule la siguiente pregunta, reduciendo interrupciones en conversaciones de varios turnos con audio bilingüe.
- Atención al cliente por voz: integrado en un pipeline Pipecat, sustituye al detector de turno genérico y mejora la precisión de fin de intervención en llamadas en inglés y mandarín.
- Agentes de voz de baja latencia: al ser un clasificador de 8 M de parámetros en ONNX, se ejecuta en CPU o GPU modesta y permite decisiones de turno en milisegundos sin depender de un LLM de voz.
- Moderación de turnos en plataformas de reuniones: detección de pausas reales frente a pausas de duda para gestionar el paso de palabra en transcripciones en directo.
- Investigación en evaluación de EOU: el repositorio incluye tres semillas y artefactos de benchmark que permiten reproducir comparativas controladas de misma arquitectura.
- Sistemas de encuestas telefónicas: identificación de respuestas completas en mandarín e inglés para avanzar de pregunta sin esperas artificiales.
- Preprocesado de datasets de voz: etiquetado automático de puntos de decisión EOT/HOLD en corpus de entrevistas para entrenamiento posterior.

## Benchmarks y rendimiento

| Evaluacion | Upstream v3.2 zero-shot | v3.2-Interview (seed29) | Media 3 semillas ± SD | Ensemble 3 semillas |
|---|---|---|---|---|
| Tier 2 test 300 ms ROC-AUC (N=1.100) | 0.8414 | 0.8989 (+0.0575) | 0.8918 ± 0.0071 | 0.8976 |
| Tier 2 test 300 ms R@5% (N=1.100) | 41,09 % | 62,07 % (+20,98 pp) | 58,48 % ± 3,25 % | 63,36 % |
| Tier 2 Cascade R@5% (N=788) | 41,43 % | 64,56 % (+23,13 pp) | 60,18 % ± 3,84 % | 60,73 % |
| Tier 2 Cascade Wait@5% (N=788) | 713,0 ms | 555,1 ms (−157,9 ms) | 594,7 ± 35,4 ms | 578,9 ms |
| Pre-Cutoff Strict Causal-243 AUC (N=243) | 0.6930 | 0.8012 (+0.1082) | 0.7593 ± 0.0393 | 0.7770 |
| Dual-Human Agreed Gold AUC (N=42) | 0.8707 | 0.9705 (+0.0998) | 0.9592 ± 0.0099 | 0.9637 |
| LiveKit eot-bench 300 ms AUC (N=1.058) | 0.7998 | 0.8391 (+0.0394) | 0.8425 ± 0.0054 | 0.8474 |
| LiveKit eot-bench Cascade Wait@5% | 780,4 ms | 734,5 ms (−45,9 ms) | 761,2 ± 28,0 ms | 766,2 ms |

Los valores p indicados en la model card son p=0.0010 (p_Holm=0.0080) para la mayoría de comparaciones primarias, p=0.0020 (p_Holm=0.0080) y p=0.0040 (p_Holm=0.0120) para las cascadas, y p=0.0325 (p_Holm=0.0650) para el conjunto Dual-Human Agreed Gold. La comparación externa en LiveKit eot-bench Cascade Wait@5% no alcanza significación (p=0.44).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el checkpoint ONNX de 8 M de parámetros; el repo completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; A100, H100, RTX 4090 o superiores no son necesarias y aportan poco margen sobre CPU para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU dedicada.
- Opciones de despliegue: ONNX Runtime (interfaz nativa del checkpoint), integración con Pipecat Smart Turn v3; llama.cpp, Ollama y TGI no aplican porque no es un modelo generativo.
- Latencia y throughput: no se publican cifras absolutas de latencia por inferencia; los benchmarks reportan latencias de espera en cascada (Wait@5% de 555,1 ms en Tier 2 y 734,5 ms en LiveKit eot-bench) que dependen del pipeline completo, no solo del clasificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | ROC-AUC 300 ms (Tier 2 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pikaia-ai/smart-turn-v3.2-interview | 8,0 M | ventanas de audio, evaluación a 300 ms | 0.8989 | BSD-2-Clause | Hugging Face, ONNX y safetensors |
| pipecat-ai/smart-turn-v3 (base) | 8,0 M | ventanas de audio, evaluación a 300 ms | 0.8414 | no disponible en la informacion | Hugging Face |
| Detectores basados en Speech-LLM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es únicamente contra el modelo base, ya que la model card no incluye cifras de otros detectores de turno de la misma categoría. Los datos de Speech-LLM se mencionan cualitativamente como referencia de la brecha que el ajuste en dominio pretende cerrar, pero sin valores numéricos publicados en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el ajuste se realizó sobre entrevistas habladas bilingües; el rendimiento puede degradarse en otros dominios conversacionales no representados.
- Idiomas limitados a mandarín e inglés; no hay soporte documentado para castellano ni otras lenguas.
- Solo audio: no procesa texto, no genera respuestas y no sustituye a un ASR ni a un LLM conversacional.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y falsos negativos en la detección de fin de turno, con impacto directo en interrupciones o esperas.
- El ajuste fino usó etiquetas parcialmente generadas por consenso de LLM, lo que puede introducir sesgos de anotación automática.
- La comparación en LiveKit eot-bench Cascade Wait@5% no es estadísticamente significativa (p=0.44), por lo que la mejora de latencia en ese conjunto no está confirmada.
- La cronología de selección de checkpoint no quedó bloqueada con marca temporal previa, según reconoce la propia model card.
- Licencia BSD-2-Clause: permite uso comercial con atribución y sin garantías; conviene revisar los términos exactos antes de desplegar.
- El audio de entrenamiento es privado y no redistribuible, lo que limita la reproducibilidad completa del ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pikaia-ai/smart-turn-v3.2-interview
- Modelo base: https://huggingface.co/pipecat-ai/smart-turn-v3
- Dataset de benchmark: https://huggingface.co/datasets/pikaia-ai/interview-eou-benchmark
- Dataset de investigación: https://huggingface.co/datasets/pikaia-ai/interview-eou-benchmark-research
