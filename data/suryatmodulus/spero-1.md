# suryatmodulus/spero-1

## Resumen

Spero-1 es un modelo de síntesis de voz (text-to-speech) en inglés publicado por PatientDesk AI / Spero Voice Lab, distribuido con licencia Apache-2.0 tanto en pesos como en el código de inferencia. Se construye como un ajuste fino (LoRA) sobre el backbone `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, que opera a 12,5 Hz de representación acústica y sintetiza audio a 24 kHz. El repositorio incluye los pesos post-entrenados (aproximadamente 462 MB en FP32 `.safetensors`) junto con un stack de inferencia propio llamado `spero_tts`.

El modelo incorpora dos voces predefinidas: `spero-f1`, afinada mediante DPO, y `spero-m1`, afinada mediante GRPO. El autor declara que el modelo alcanzó el puesto número 1 en Design Arena. La propuesta técnica se centra en la velocidad y la calidad de producción: decodificación causal en streaming con un TTFA (time to first audio) de 152 ms, decodificación en un único grafo Triton en BF16 sin pérdida, y muestreo heterogéneo de 6 flujos.

Es relevante ahora porque combina un backbone abierto de Qwen3-TTS con un pipeline de inferencia optimizado y licencia permisiva, lo que permite despliegue comercial sin restricciones de pesos. No obstante, el entrenamiento (datos y código) no se ha liberado, y el soporte lingüístico se limita al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en Qwen3-TTS-12Hz-1.7B-Base con adaptadores LoRA; decodificación Triton en grafo único |
| Parametros totales | Backbone de 1.7B; adaptadores LoRA liberados de ~462 MB en FP32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos liberados en FP32; inferencia en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (pesos y código de inferencia; datos y código de entrenamiento no liberados) |
| Formato de pesos | `.safetensors` (LoRA FP32) + speaker tags de 2048 dimensiones |

## Arquitectura y entrenamiento

Spero-1 parte del backbone Qwen3-TTS-12Hz-1.7B-Base, un modelo de síntesis de voz que trabaja con representaciones acústicas a 12,5 Hz y genera audio a 24 kHz. Sobre esta base se aplican adaptadores LoRA entrenados con técnicas de alineamiento por preferencias: la voz `spero-f1` se ajustó con DPO y la voz `spero-m1` con GRPO. El repositorio no especifica el volumen de datos de entrenamiento, la composición del dataset ni el número de tokens utilizados.

La innovación técnica principal está en el stack de inferencia `spero_tts`: decodificación en un único grafo Triton en BF16 sin pérdida, muestreo heterogéneo de 6 flujos, normalización de texto dentro del lote, gating de defectos `D-sel` en paralelo por lotes, reranking de prosodia física sin MOS, y streaming causal con aproximadamente 150 ms de latencia hasta el primer audio. El autor declara velocidades de 2,85–3,74× tiempo real para una generación completa de 6 tomas en hardware Blackwell.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con dos voces predefinidas (`spero-f1` y `spero-m1`).
- Streaming causal con TTFA de aproximadamente 152 ms, apto para aplicaciones conversacionales en tiempo real.
- Normalización de texto dentro del lote, incluyendo números, fechas y expresiones difíciles.
- Muestreo de 6 tomas en paralelo con reranking de prosodia para seleccionar la mejor salida.
- Gating de defectos `D-sel` para filtrar artefactos acústicos antes de la entrega.
- Integración con API alojada compatible con el SDK de OpenAI en `spero.audio`.
- No se documentan capacidades de clonación de voz, multilingüismo ni control emocional explícito.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas habladas en inglés con latencia de primer audio de ~152 ms, adecuado para agentes telefónicos que requieren respuestas naturales en conversaciones multi-turno.
- Lectura de correos electrónicos y notificaciones: la normalización de texto dentro del lote permite sintetizar correos con fechas, cifras y nombres propios de forma fiable, como muestran los ejemplos del repositorio.
- Anuncios y avisos corporativos: la voz `spero-m1` (ajustada con GRPO) está orientada a comunicaciones internas y avisos de oficina, con prosodia estable en textos cortos.
- Narración de contenido editorial: la voz `spero-f1` (DPO) se emplea en los ejemplos para prosa narrativa y correos profesionales, con calidad adecuada para audiolibros breves o boletines.
- Sistemas de IVR y respuestas de voz interactivas: el streaming causal y el gating de defectos permiten integrar el modelo en flujos telefónicos donde la latencia y la ausencia de artefactos son críticos.
- Generación de audio para prototipos y demos: la licencia Apache-2.0 y el tamaño manejable del repositorio (0,5 GB) facilitan su uso en entornos de desarrollo y pruebas sin restricciones comerciales.
- Despliegue mediante API compatible con OpenAI: equipos que ya usan el SDK de OpenAI pueden migrar a `spero.audio` sin cambiar su código de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente declara métricas de velocidad: TTFA de 152 ms en streaming y 2,85–3,74× tiempo real para la generación completa de 6 tomas en hardware Blackwell. También menciona el puesto número 1 en Design Arena, sin detallar la metodología ni las puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone de 1.7B en BF16 requiere aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y del stack Triton.
- GPU recomendadas: el autor reporta mediciones en hardware Blackwell; no se especifican modelos concretos (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño del backbone, es plausible en GPUs con 8–12 GB de VRAM, pero no está verificado.
- Opciones de despliegue: stack propio `spero_tts` con decodificación Triton; API alojada en `spero.audio` compatible con el SDK de OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA de 152 ms y 2,85–3,74× tiempo real en generación completa de 6 tomas (hardware Blackwell).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spero-1 | 1.7B (backbone) + LoRA | No disponible | Inglés | Apache-2.0 | Pesos + código de inferencia |
| Qwen3-TTS-12Hz-1.7B-Base | 1.7B | No disponible | No disponible | Apache-2.0 | Pesos base |
| Alternativas TTS open source de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta multilingüismo.
- Solo se liberan dos voces predefinidas (`spero-f1` y `spero-m1`); no se documenta clonación de voz ni voces personalizadas.
- Los datos y el código de entrenamiento no se han liberado, lo que limita la reproducibilidad y la auditoría del ajuste.
- Riesgo de alucinación acústica y artefactos en textos fuera de distribución; el gating `D-sel` mitiga pero no elimina este riesgo.
- No se documentan sesgos demográficos, acento o género en las voces liberadas.
- La licencia Apache-2.0 permite uso comercial de pesos y código de inferencia, pero no cubre los datos de entrenamiento no liberados.
- El rendimiento reportado (TTFA de 152 ms, 2,85–3,74× RT) se midió en hardware Blackwell; en GPUs anteriores los valores pueden degradarse.
- La librería `spero-tts` es específica del proyecto y no está integrada en ecosistemas estándar como Hugging Face Transformers.

## Enlaces

- [Hugging Face: suryatmodulus/spero-1](https://huggingface.co/suryatmodulus/spero-1)
- [GitHub: 0daycloud/spero-1](https://github.com/0daycloud/spero-1)
- [Playground y API: spero.audio](https://spero.audio)
- [Modelo base: Qwen/Qwen3-TTS-12Hz-1.7B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base)
- [Licencia Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)
