# turkishai/magibu-melez-304m

## Resumen

MagibuMelez 304M es un modelo de lenguaje causal de 304.379.316 parámetros desarrollado por el equipo Magibu AI Lab y publicado originalmente en el repositorio `alibayram/magibu-melez-304m`. La versión aquí catalogada, `turkishai/magibu-melez-304m`, es un espejo mantenido por la comunidad Turkish AI con la misma licencia Apache 2.0 y sin cambios en los pesos. Está orientado al turco (con soporte secundario de inglés) y su diseño combina capas Mamba-3 con capas de atención global en una arquitectura híbrida de 18 capas.

El modelo emplea 15 capas Mamba-3 (estado recurrente de tamaño fijo y regla trapezoidal con estado rotacional complejo) y 3 capas de atención global (en los índices 5, 11 y 17), con dimensión oculta de 768 y MLP de 2.048 con GeLU con compuerta. El vocabulario es de 204.800 tokens (tokenizer Magibu4). Se entrenó sobre 53.575.681 tokens con datos mayoritariamente en turco (bilge, hikaye, diálogo, derecho, entre otros) y se sometió después a un ajuste fino conversacional con plantilla de chat propia.

Su relevancia ahora radica en que es un ejemplo práctico de arquitectura híbrida Mamba/atención de tamaño pequeño, publicado con código de modelado propio (`trust_remote_code=True`) y con evaluación de bits/byte sobre conjuntos no vistos. No obstante, los resultados de generación publicados muestran un modelo aún muy débil en hechos y coherencia, por lo que debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 + atención global (transformer recurrente); 18 capas: 15 Mamba-3 y 3 de atención global (capas 5, 11 y 17) |
| Parametros totales | 304.379.316 (incluye 157.286.400 de embeddings y cabeza de salida ligada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la información proporcionada) |
| Tipos de cuantizacion | No disponible (el repo distribuye safetensors y ONNX; no se listan cuantizaciones GGUF/INT8 oficiales) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

Detalles arquitectónicos adicionales: dimensión oculta 768, MLP 2.048 (GeLU con compuerta), Mamba-3 con 4 cabezas × 256, estado 256 (3.746.828 parámetros por capa), atención global con 4 cabezas de query, 1 cabeza KV, dimensión de cabeza 256 y RoPE con theta = 1M (1.966.592 parámetros por capa). Clase de modelado `MagibuMelezForCausalLM` definida en `modeling_magibu_melez.py`. Tamaño del repositorio: 1,3 GB.

## Arquitectura y entrenamiento

La arquitectura es híbrida: la mayoría de las capas son Mamba-3 con estado recurrente de tamaño fijo (h: 4 × 256 × 256), lo que implica que durante la generación solo crece la caché KV de las 3 capas de atención global. Mamba-3 incorpora la regla trapezoidal y un estado rotacional complejo. El prellenado (prefill) se realiza con la forma paralela O(L²) de Mamba, y se soporta batching con relleno por la izquierda. El tokenizer es Magibu4, con un vocabulario de 204.800 tokens.

El entrenamiento consistió en una fase de preentrenamiento con pérdida de modelado de lenguaje estándar (cross-entropy de siguiente token) sobre 53.575.681 tokens, con distribución aproximada de bilge (47,5 %), hikaye (10,3 %), no_robots (6,4 %), tekrar (5,0 %), doktor (4,3 %), diálogo (3,5 %), sentetik_tr (1,1 %), hukum (0,8 %), sentetik_en (0,6 %) e identidad (0,2 %). Los embeddings se actualizaron con SGD plano (norma de gradiente por fila ≤ 1) y el resto de parámetros con AdamW (warmup + coseno). Posteriormente se aplicó un ajuste fino conversacional con la misma pérdida, calculando el pérdida solo sobre los tokens de respuesta del modelo. El entrenamiento consta de 1.635 pasos y figura como completado. No se menciona RLHF ni DPO. La plantilla de chat es `<|turn>user\n…<turn|>\n<|turn>model\n` y, si no se proporciona mensaje de sistema, el tokenizer antepone un mensaje de sistema por defecto en turco ("Sen Magibu'sun: …"), comportamiento con el que el modelo fue entrenado.

## Capacidades

- Generación de texto en turco e inglés con formato conversacional de un turno o multi-turno mediante la plantilla propia.
- Decodificación autoregresiva con caché eficiente: estado fijo en capas Mamba y caché KV únicamente en 3 capas de atención global.
- Procesamiento por lotes con relleno por la izquierda (left padding).
- Respuestas de identidad y saludos ajustados por datos de "kimlik" (0,2 % del corpus).
- Formato de chat aplicado automáticamente con mensaje de sistema por defecto, desactivable mediante `sistem_mesaji=False` o reemplazable con un mensaje de rol `system`.
- Capacidades de razonamiento, matemáticas, código, tool calling, function calling, agentes, visión o audio: no disponibles o no demostradas en la información proporcionada.

## Casos de uso

- Generación de texto turco en entornos de bajo presupuesto: con 304 M de parámetros y estado de caché fijo, el modelo cabe en GPUs de consumo y permite generar texto en turco sin infraestructura de gran tamaño, aunque con calidad factual limitada.
- Prototipado de asistentes conversacionales en turco: la plantilla de chat incorporada y el ajuste conversacional permiten experimentar con diálogos de un único turno o de varios turnos cortos en un pipeline de investigación.
- Experimentos con arquitecturas híbridas aplicadas al turco: el repositorio incluye el código de modelado y el código de entrenamiento (`magibu_melez/`), por lo que sirve como referencia reproducible para estudiar Mamba-3 con atención intercalada.
- Investigación sobre tokenización de lenguas aglutinantes: el tokenizer Magibu4 de 204.800 tokens y las mediciones de bits/byte en turco (vikipedi, tatoeba, haber) y en inglés (vikipedi) permiten comparar eficiencia de tokenización y compresión de texto.
- Evaluación de eficiencia de inferencia: al tener tres capas de atención global y el resto Mamba de estado fijo, el modelo es útil para medir coste de memoria de caché y latencia frente a transformadores densos de tamaño comparable.
- Demostración docente de limitaciones de LM pequeños: los ejemplos publicados (por ejemplo, "Türkiye'nin başkenti" que genera texto sobre Eurovision o "The capital of France is" con errores) pueden emplearse en formación para ilustrar alucinación y déficit de conocimiento factual en modelos de 304 M.
- Integración ligera en aplicaciones de bajo tráfico y uso interno: al ser Apache 2.0 y de tamaño pequeño, puede desplegarse en un servicio de inferencia para pruebas internas sin GPU dedicada, siempre con supervisión humana.

## Benchmarks y rendimiento

El autor publica evaluaciones de bits/byte sobre conjuntos no vistos (100 textos por conjunto; menor es mejor) y pérdida por token en respuestas conversacionales:

| Modelo | tr_vikipedi | tr_tatoeba | tr_haber | en_vikipedi | sohbet_nll | sohbet_tr_nll | sohbet_sentetik_nll | sohbet_kimlik_nll |
|---|---|---|---|---|---|---|---|---|
| Inicial (no entrenado) | 0.755 | 1.222 | 1.142 | 0.975 | 2.755 | 2.848 | 2.764 | 2.011 |
| MagibuMelez 304M (paso 1.635) | 0.800 | 1.220 | 1.188 | 1.021 | 2.752 | 2.493 | 2.538 | 2.125 |

Los valores de esta tabla indican que el modelo empeora ligeramente en bits/byte en algunos conjuntos (tr_vikipedi, tr_haber, en_vikipedi) respecto a la inicialización y mejora en pérdida conversacional (sohbet_tr_nll y sohbet_sentetik_nll). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 304.379.316 parámetros, aproximadamente 1,2 GB en CDN (FP32) y 0,6 GB en bfloat16 o fp16. Valores estimados por el tamaño de parámetros; no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para FP16/BF16 (el repositorio se distribuye en bfloat16 en el ejemplo de uso). No se indican GPU recomendadas específicas en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con ≥2 GB libres (por ejemplo, GTX 16xx/RTX 20xx o superiores) según el tamaño de pesos; no hay mediciones oficiales.
- Opciones de despliegue: `transformers` (probado con transformers 5.x) con `trust_remote_code=True`; se incluyen pesos ONNX. vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, y la clase de modelado no forma parte de transformers (requiere código personalizado).
- Latencia y throughput estimados: no disponibles. El autor señala que la caché de Mamba es de tamaño fijo y que el prellenado se hace en forma paralela O(L²), lo que reduce el crecimiento de memoria respecto a un transformer denso, pero no publica cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

No se dispone de comparaciones oficiales con otros modelos en la información proporcionada. Como referencia estructural, se indica la inexistencia de datos de rendimiento comparables para otros modelos híbridos Mamba/atención de ~300 M en turco.

| Aspecto | MagibuMelez 304M | Mamba puro/base | Transformer denso ~300M |
|---|---|---|---|
| Parámetros | 304.379.316 | no disponible | no disponible |
| Arquitectura | 15 Mamba-3 + 3 atención global | Mamba | transformer denso |
| Contexto | no disponible | no disponible | no disponible |
| Idioma principal | Turco (tr), inglés (en) | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Disponibilidad | Hugging Face (`turkishai/` y `alibayram/`), safetensors y ONNX | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad factual muy limitada: los ejemplos publicados muestran respuestas erróneas o incoherentes (por ejemplo, "Türkiye'nin başkenti" produce texto sobre Eurovision; "The capital of France is" repite y erra capitales). Alto riesgo de alucinación.
- Entrenamiento de solo 53,5 millones de tokens y 1.635 pasos: corpus muy reducido para un modelo de 304 M, lo que explica el bajo conocimiento factual.
- Riesgo de repetitividad y bucles en la generación, visible en los ejemplos en inglés.
- Identidad inestable: las respuestas sobre "quién te creó" repiten la referencia a "Magibu AI Lab" de forma redundante.
- Multilingüismo limitado al turco e inglés; el rendimiento en inglés es claramente inferior al turco según los ejemplos.
- Longitud de contexto no definida: el repositorio no especifica n_ctx, por lo que el comportamiento en contextos largos no está documentado.
- Requiere `trust_remote_code=True` y su clase de modelado no está integrada en transformers, lo que implica ejecutar código Python del repositorio y revisarlo antes de usar en producción.
- El repositorio catalogado es un espejo: el autor original es alibayram (`alibayram/magibu-melez-304m`); las citas deben referirse al original.
- Licencia Apache 2.0 sin restricción comercial explícita, pero el estado del modelo y la falta de benchmarks estándar desaconsejan su uso en producción sin validación propia.
- El mensaje de sistema por defecto se antepone automáticamente si no se indica uno; si la aplicación no lo espera, altera la entrada real.

## Enlaces

- Repositorio catalogado (espejo): https://huggingface.co/turkishai/magibu-melez-304m
- Repositorio original: https://huggingface.co/alibayram/magibu-melez-304m
