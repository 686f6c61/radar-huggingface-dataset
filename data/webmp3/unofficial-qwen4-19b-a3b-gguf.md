# webmp3/Unofficial-Qwen4-19B-A3B-GGUF

## Resumen

Unofficial-Qwen4-19B-A3B es una derivación comunitaria del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen. Esta versión, publicada por el usuario webmp3, reduce selectivamente la capacidad del backbone MoE para disminuir el tamaño de los pesos de 24,72 GB a 13,39 GB en el primer shard (aproximadamente un 46% menos), manteniendo el presupuesto de unos 3B de parámetros activos por token. No se trata de un lanzamiento oficial del equipo Qwen.

El modelo conserva la arquitectura de atención híbrida lineal/completa (denominada qwen4exp), el soporte de contexto largo nativo y la compatibilidad con la tabla de embeddings del tokenizador original y el proyector de visión upstream. Está pensado para despliegues locales con recursos limitados, especialmente en configuraciones con llama.cpp sobre GPU de consumo, donde el modelo de referencia completo no cabía con comodidad.

La relevancia de esta ficha reside en que documenta una variante no oficial con licencia Apache 2.0, publicada en diciembre de 2026, que prioriza la eficiencia de memoria sobre la perplejidad absoluta. El autor reporta una perplejidad de 2,1114 frente a 1,8484 del modelo de referencia en una evaluación local con 12 fragmentos en alemán e inglés, a cambio de un aumento de velocidad de decodificación de aproximadamente 49,5–50,3 tok/s frente a 36,2–48,8 tok/s del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/completa (qwen4exp) |
| Parametros totales | 39.401.452.672 (según safetensors del modelo base) |
| Parametros activos | ~3B por token (MoE disperso) |
| Longitud de contexto | No disponible (soporte de contexto largo nativo, sin cifra concreta) |
| Tipos de cuantizacion | GGUF Q4_K_XL (mezcla UD-Q4_K_XL) en el tronco; iq4_nl en la tabla de embeddings; F16 en el proyector de visión |
| Idiomas soportados | Inglés (en), alemán (de), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards numerados más mmproj-F16.gguf) |

## Arquitectura y entrenamiento

El modelo es una reducción de capacidad del Qwen4-35B-A3B original, construida a partir de la cuantización UD-Q4_K_XL publicada por unsloth. La metodología descrita combina una reducción selectiva de capacidad (presumiblemente eliminación o poda de expertos y/o capas del tronco MoE, que queda en 40 capas) con una calibración ligera de pesos posterior a la compresión, ajustada para tareas multilingües (inglés, alemán y chino), programación, tool calling y razonamiento numérico. No se detalla el número de tokens de entrenamiento ni la composición del dataset de calibración.

La arquitectura subyacente mantiene la atención híbrida lineal/completa del modelo base y el presupuesto de activación de unos 3B de parámetros por token. La tabla de embeddings del tokenizador original se conserva intacta en el segundo shard (iq4_nl, 11,52 GB), y el proyector de visión upstream (mmproj-F16, ~0,9 GB) también se mantiene sin cambios, lo que preserva las capacidades multimodales del modelo de referencia. El autor fija la etiqueta `tokenizer.ggml.pre = "qwen35"` para que las compilaciones actuales de llama.cpp (Vulkan y CPU) carguen el modelo directamente sin necesidad de `--override-kv`. No se menciona el uso de RLHF o DPO en esta derivación.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación de código y asistencia de programación, según la orientación declarada por el autor.
- Razonamiento numérico y matemático, incluido en el ajuste de calibración.
- Tool calling / function calling, con compatibilidad declarada de endpoints.
- Capacidades multimodales de visión a través del proyector mmproj-F16 conservado del upstream.
- Soporte multilingüe en inglés, alemán y chino.
- Soporte de contexto largo nativo (sin cifra concreta publicada).
- Compatibilidad con llama.cpp en backends Vulkan y CPU, con carga directa sin overrides.

## Casos de uso

- Despliegue local en GPU de consumo: el shard de cómputo de 13,39 GB permite ejecutar el modelo en tarjetas con 16 GB de VRAM o, con offload de la tabla de embeddings a RAM del sistema, en configuraciones aún más ajustadas, usando llama-server con `-ngl 99`.
- Asistente de programación en estación de trabajo: el modelo conserva el presupuesto de 3B activos y el soporte de tool calling, por lo que puede integrarse en editores o pipelines de CI/CD para autocompletado, revisión de código y generación de pruebas sin depender de la nube.
- Atención al cliente multilingüe: al soportar inglés, alemán y chino y mantener contexto largo, puede gestionar conversaciones multi-turno en esos idiomas en despliegues on-premise con requisitos de privacidad.
- Procesamiento de documentos con imágenes: gracias al proyector de visión conservado, puede emplearse para extracción de información de capturas, formularios o diagramas combinada con generación de texto.
- Razonamiento numérico en informes: adecuado para tareas de cálculo y verificación de cifras en alemán e inglés, donde el autor declara un ajuste específico de calibración.
- Prototipado rápido con llama.cpp: la velocidad de decodificación reportada (~49,5–50,3 tok/s en AMD Radeon 8060S con Vulkan) lo hace útil para demos interactivas y pruebas de concepto en hardware modesto.
- Sustituto de bajo consumo del modelo completo: cuando el Qwen4-35B-A3B de referencia (24,72 GB) no cabe en la VRAM disponible, esta variante ofrece un compromiso con perplejidad algo mayor pero mayor velocidad.

## Benchmarks y rendimiento

El autor publica únicamente comprobaciones locales de perplejidad y velocidad, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Modelo | Tamano shard 1 | Perplejidad DE/EN (12 chunks, c=512) | Velocidad de decodificacion |
|---|---:|---:|---:|
| Qwen4-35B-A3B-UD-Q4_K_XL (referencia) | 24,72 GB | 1,8484 +/- 0,05304 | ~36,2–48,8 tok/s |
| Unofficial-Qwen4-19B-A3B-Q4_K_XL | 13,39 GB | 2,1114 +/- 0,06809 | ~49,5–50,3 tok/s |

Medición realizada con llama.cpp Vulkan sobre AMD Radeon 8060S. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 13,4 GB para el shard de cómputo más overhead; con la tabla de embeddings (11,52 GB) fuera de GPU mediante `-ot "per_layer_token_embd=CPU"`, el consumo de VRAM se reduce considerablemente.
- GPU recomendadas: AMD Radeon 8060S (medido por el autor), GPUs de consumo con 16 GB o más (RTX 4080/4090, RX 7900 XTX) y GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB de VRAM si se mantiene el shard de cómputo en GPU; con offload parcial de la tabla de embeddings puede ajustarse en configuraciones de 12 GB.
- Opciones de despliegue: llama.cpp (llama-server, backends Vulkan y CPU), con compatibilidad declarada de endpoints; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: ~49,5–50,3 tok/s de decodificación en AMD Radeon 8060S con Vulkan, según medición del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad DE/EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unofficial-Qwen4-19B-A3B (este) | ~39,4B totales / ~3B activos | No disponible | 2,1114 | Apache 2.0 | GGUF comunitario |
| Qwen4-35B-A3B (referencia) | ~39,4B totales / ~3B activos | No disponible | 1,8484 | Apache 2.0 | Oficial, safetensors y GGUF |
| Unofficial-Qwen4-25B-A3B (variante hermana) | No disponible | No disponible | No disponible (más cercana al 35B según el autor) | Apache 2.0 | GGUF comunitario, 17,41 GB |

No se dispone de datos de benchmarks estándar para comparar rendimiento en tareas (MMLU, HumanEval, GSM8K) entre estas variantes.

## Limitaciones y advertencias

- Modelo no oficial: no es un lanzamiento del equipo Qwen y no cuenta con validación del desarrollador original.
- Pérdida de calidad medible: la perplejidad sube de 1,8484 a 2,1114 en la evaluación del autor, lo que indica degradación en la modelización del lenguaje respecto al modelo completo.
- Metodología de compresión poco documentada: no se especifican el número exacto de expertos o capas eliminadas, ni el dataset de calibración, lo que dificulta reproducir o auditar la reducción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la compresión puede acentuarlo en dominios poco representados en la calibración.
- Idiomas limitados: solo inglés, alemán y chino declarados; el rendimiento en castellano no está garantizado ni evaluado.
- Contexto: aunque se declara soporte de contexto largo nativo, no se publica la cifra exacta, por lo que la planificación de despliegues debe validarse empíricamente.
- Dependencia de llama.cpp: la carga sin overrides depende de compilaciones recientes que reconozcan la etiqueta `qwen35`; versiones antiguas pueden requerir `--override-kv`.
- Uso comercial: la licencia Apache 2.0 lo permite, pero las atribuciones del modelo base y de los shards cuantizados de unsloth deben mantenerse intactas.
- Sin benchmarks estándar publicados: no hay evidencia de rendimiento en MMLU, HumanEval o GSM8K para esta variante concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webmp3/Unofficial-Qwen4-19B-A3B-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Shards cuantizados de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante hermana de mayor retención: https://huggingface.co/webmp3/Unofficial-Qwen4-25B-A3B-GGUF
