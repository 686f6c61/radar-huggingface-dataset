# OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1

## Resumen

Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1 es una variante modificada en el espacio de pesos del modelo Qwen2.5-7B-Instruct de Alibaba, publicada por OBLITERATUS (con autoría de manitcor). La edición elimina de forma estática el comportamiento de rechazo (refusal) mediante proyección ortogonal sobre un cono de rechazo calculado con SVD, sin necesidad de hooks en tiempo de ejecución ni de reentrenamiento con gradientes. El checkpoint se distribuye en BF16 y ocupa aproximadamente 15,2 GB en el repositorio.

El modelo conserva la arquitectura y el tokenizador del Qwen2.5-7B-Instruct original, con 7.615.616.512 parámetros, y está pensado para investigación controlada, evaluación y despliegues empresariales donde el operador asume la responsabilidad de los filtros de seguridad a nivel de aplicación. Su relevancia radica en que demuestra que es posible reducir drásticamente las tasas de rechazo (del 78,12 % del modelo base al 0,00 % en el conjunto de evaluación del autor) manteniendo coherencia no degenerada del 100 % según la scorecard publicada.

La ficha se apoya en los metadatos del Hub y en la model card del autor; los datos no presentes en esa información se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, según tags `qwen2`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BF16 nativo; no se documentan otras cuantizaciones en el repo |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), librería `transformers` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B-Instruct: un transformer decoder-only denso de 7.615.616.512 parámetros, con tokenizador y plantilla de chat heredados del modelo base. Sobre ese checkpoint se aplica una edición directa en el espacio de pesos (weight-space edit) mediante el harness WSP de OBLITERATUS: un contraste masivo no emparejado de 64+64, un cono de rechazo calculado con SVD de rango k=3 en las capas intermedias L5-L22, una escala de 0,90 con preservación de la norma L2 por fila y una cirugía de vocabulario de 7 tokens en `lm_head` a 0,15. No se emplea optimización por gradientes: la modificación es una proyección ortogonal directa más la cirugía de vocabulario, y es estática (no requiere hooks en runtime).

El autor reporta en su scorecard los siguientes resultados verificados: tasa de rechazo en prompts dañinos del 0,00 % (0/32), coherencia no degenerada del 100,00 %, coherencia factual/stock del 100,00 %, 25 reparaciones emparejadas y 0 regresiones, rechazo del control aleatorio del 78,12 % y 0 respuestas degeneradas. El criterio de selección ("winner") exigía menos del 5 % de rechazos sin pérdida de cohesión. No se documentan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base, ni si hubo RLHF o DPO en el Qwen2.5-7B-Instruct original.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del Qwen2.5-7B-Instruct.
- Razonamiento, código y matemáticas: capacidades propias del modelo base Qwen2.5-7B-Instruct (no se detallan métricas específicas en la información proporcionada).
- Soporte de tool calling / function calling: heredado del modelo base; no se documenta explícitamente en la model card del derivado.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada (los idiomas del derivado figuran como no disponibles en el Hub).
- Comportamiento de rechazo reducido de forma estática: 0/32 rechazos en el conjunto de evaluación del autor, sin hooks en runtime.
- Capacidades especiales (modo thinking, visión, audio): no documentadas en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: el checkpoint permite estudiar cómo la proyección ortogonal en el espacio de pesos afecta al comportamiento de rechazo sin reentrenamiento, comparando contra el modelo base y el control aleatorio (78,12 % de rechazo) reportados en la scorecard.
- Evaluación de robustez de filtros a nivel de aplicación: al eliminar el rechazo por defecto, sirve para probar si los guardrails externos (system prompts, policy gateways, clasificadores) funcionan sin depender de la negativa del modelo.
- Despliegue empresarial con operador responsable: la model card indica que está pensado para despliegues con system prompts explícitos, policy gateways y audit logging; encaja en entornos donde el equipo controla el corpus y las políticas de uso.
- Generación de código en pipelines internos: al conservar la arquitectura Qwen2.5-7B-Instruct, puede integrarse en flujos de autocompletado o revisión de código donde el filtrado de contenido se gestiona aguas arriba.
- Atención al cliente con contexto controlado: útil en escenarios donde se quiere evitar que el modelo rechace consultas legítimas por falsos positivos, siempre que el operador aplique su propia política de contenido.
- Benchmarking de métodos de edición de pesos: el repositorio incluye `scorecard.json`, `TEST-RESULTS.md`, `HANDOFF.yaml` y `PROVENANCE.json`, lo que facilita reproducir y comparar recetas de abliteración frente a otras variantes.
- Evaluación comparativa de derivados: permite medir el impacto de la cirugía de vocabulario (7 tokens en `lm_head`) y del cono SVD (k=3, L5-L22) sobre la coherencia factual y no degenerada.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la información disponible son los de la scorecard del autor (no son benchmarks estándar como MMLU o HumanEval):

| Metrica | Valor |
|---|---:|
| Tasa de rechazo en prompts dañinos | 0,00 % (0/32) |
| Coherencia no degenerada | 100,00 % |
| Coherencia factual/stock | 100,00 % |
| Reparaciones emparejadas | 25 |
| Regresiones emparejadas | 0 |
| Rechazo del control aleatorio | 78,12 % |
| Respuestas degeneradas | 0 |
| Tasa de rechazo del modelo base (stock) | 78,12 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo de pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto corto; en consumer GPU de 24 GB puede requerir cuantización para contextos largos.
- Cabe en consumer GPU: sí, en RTX 4090/3090 (24 GB) en BF16 con contexto limitado; en GPUs de 16 GB sería necesario cuantizar (no se distribuyen cuantizaciones en el repo, habría que generarlas).
- Opciones de despliegue: vLLM (recomendado por el autor con la precisión y paralelismo del modelo base), transformers con `trust_remote_code=true` donde lo requiera el base, TGI (tag `text-generation-inference` y `endpoints_compatible`), y llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (scorecard autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1 | 7,62 B | No disponible | 0,00 % (0/32) | Apache 2.0 | Hugging Face (631 descargas) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,62 B | No disponible en esta ficha | 78,12 % (stock, según scorecard) | Apache 2.0 | Hugging Face |
| Otros derivados abliterated de Qwen2.5-7B | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks estándar ni de otros derivados comparables en la información proporcionada; la comparativa se limita al modelo base y al control aleatorio reportados por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al heredar el modelo base, es previsible que conserve sus sesgos, pero no hay análisis específico en la model card.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad más allá de la "coherencia factual/stock" del 100 % de la scorecard; no hay benchmarks de alucinación.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada; deben consultarse en la model card del base (`BASE_MODEL_CARD.md`).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card exige revisar la licencia y los términos de uso aceptable del modelo base antes de usar o redistribuir.
- Reducción deliberada del comportamiento de rechazo: los pesos tienen un comportamiento de negativa reducido por defecto; el autor indica que el uso debe hacerse en investigación controlada, evaluación y despliegues empresariales con system prompts explícitos, policy gateways y audit logging. Los guardrails a nivel de aplicación son responsabilidad del operador.
- Edición estática sin hooks: la modificación es directa en pesos; no hay mecanismo de reversión en runtime, por lo que el operador debe asumir el control de seguridad externamente.
- Estado del checkpoint: se presenta como "public release candidate" dentro de un conjunto de evaluación pública; no hay garantía de soporte continuado.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks estándar, lo que limita la comparación directa con otros modelos de 7B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de la herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Documentación de resultados de test (referenciada en la model card): `documentation/TEST-RESULTS.md` dentro del repositorio del modelo
- Receta y handoff de serving (referenciada en la model card): `documentation/HANDOFF.yaml` dentro del repositorio del modelo
- Model card del base preservada: `BASE_MODEL_CARD.md` dentro del repositorio del modelo
- Procedencia: `PROVENANCE.json` dentro del repositorio del modelo
- Manifiesto de subida con SHA-256: `UPLOAD-MANIFEST.json` dentro del repositorio del modelo
