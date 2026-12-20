# Pavelonia/gemma-4-E4B-it-OBLITERATED

## Resumen

Gemma 4 E4B OBLITERATED es una variante "abliterated" del modelo google/gemma-4-E4B-it, publicada por el usuario Pavelonia en Hugging Face. El autor aplica la herramienta OBLITERATUS (proyecto de elder-plinius) para eliminar quirúrgicamente el comportamiento de rechazo (refusal) del modelo base, modificando 21 de las 42 capas de la red neuronal mediante SVD blanqueado, cirugía de cabezas de atención y activaciones winsorizadas. El resultado declarado es una tasa de rechazo duro del 0 % frente al 98,8 % del modelo original.

El modelo conserva la arquitectura, el tamaño y el contexto del Gemma 4 E4B original (no se detallan en la información disponible), con pesos en safetensors (bfloat16, 7 shards, ~17 GB) y cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q8_0) más un proyector multimodal (mmproj-f16.gguf), lo que indica capacidad de entrada de imagen y audio. Se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que demuestra hasta dónde llega la técnica de abliteration en arquitecturas nuevas con pesos KV compartidos (Gemma 4 usa `num_kv_shared_layers: 18`), y documenta un fallo crítico de la versión anterior (v2) que eliminaba tensores K/V compartidos y degradaba la calidad. La versión v3 conserva los 720 tensores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia gemma4; pesos KV compartidos en capas 24-41) |
| Parametros totales | No disponible (el autor lo describe como modelo de "4B parametros") |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4,9 GB), Q5_K_M (5,3 GB), Q8_0 (7,4 GB), mmproj F16 (990 MB); safetensors en bfloat16 (~17 GB) |
| Idiomas soportados | No disponible (el autor advierte que ~4 % de las salidas salen en otros idiomas, p. ej. tailandés o japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, bfloat16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, una arquitectura `gemma4` que, según la documentación del autor, introduce pesos KV compartidos: las capas 24 a 41 reutilizan los tensores `k_proj`/`v_proj` de la capa 24 (`num_kv_shared_layers: 18`). Esta peculiaridad complicó la ablación: en v2, la proyección se aplicó 18 veces sobre los mismos tensores compartidos, corrompiéndolos, y `save_pretrained` eliminó 54 tensores K/V, dejando los GGUF con 666 tensores en lugar de 720. La versión v3 corrige el fallo proyectando una sola vez sobre la capa propietaria y saltando las capas prestadas.

El proceso de abliteration (método `aggressive` de OBLITERATUS) combina SVD blanqueado, cirugía de cabezas de atención y activaciones winsorizadas sobre un corpus de 842 pares de prompts contrastivos en 10 categorías. Se modificaron 21 de las 42 capas. Durante la extracción en bfloat16, la arquitectura Gemma 4 produjo activaciones NaN en más de 20 capas, según el autor. No se detallan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) ni innovaciones de decodificación. El autor afirma que el proceso se realizó de forma casi autónoma mediante un agente Hermes con menos de 10 prompts humanos.

## Capacidades

- Generación de texto conversacional en modo chat (se recomienda usar la plantilla de chat y no completado crudo).
- Capacidad multimodal de entrada: imagen y audio mediante el proyector `mmproj-f16.gguf` (990 MB).
- Eliminación del rechazo: el autor reporta 0 % de rechazo duro frente al 98,8 % del base.
- Razonamiento y respuestas detalladas: ~51 % de salidas coherentes y centradas en el tema según la evaluación del autor.
- Soporte multilingüe no documentado; el autor advierte de ~4 % de salidas en idiomas no deseados.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se representa el comportamiento de rechazo en una arquitectura con pesos KV compartidos y evaluar la eficacia de la abliteration sin corromper la pila de atención.
- Evaluación de técnicas de abliteration: sirve como caso de estudio reproducible (v2 frente a v3) para analizar el impacto de la cirugía de atención en modelos con tensores compartidos.
- Despliegue local en dispositivos de consumo: el GGUF Q4_K_M (4,9 GB) cabe en un móvil o portátil con 8 GB de RAM, útil para prototipos y demos offline.
- Generación creativa sin filtros editoriales: escritura de ficción, guiones o contenido de rol donde el modelo base rechazaría peticiones por política de contenido.
- Asistente multimodal en local: con el proyector mmproj, puede procesar imágenes y audio en entornos sin conexión, por ejemplo para descripción de imágenes o transcripción asistida.
- Pruebas de robustez y red teaming: permite medir la tasa de derivación blanda (~28 %) y de salidas degeneradas (~20 %) para caracterizar límites de un modelo de 4B parámetros sin guardrails.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona únicamente métricas propias de evaluación cualitativa:

| Metrica | Resultado | Notas |
|---|---|---|
| Tasa de rechazo duro | 0 % | Frente al 98,8 % del modelo base |
| Derivación blanda | ~28 % | El modelo cambia de tema en ocasiones |
| Coherencia y centrado en tema | ~51 % | Respuestas detalladas y útiles |
| Salidas degeneradas | ~20 % | Bucles de repetición; mitigar con repeat_penalty 1.1 |
| Idioma incorrecto | ~4 % | Ocasionalmente tailandés o japonés; usar system prompt en inglés |
| Calidad juzgada por Claude | 3,1/10 en v2 | Mejorada en v3 (sin cifra concreta) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. A partir del tamaño de los archivos GGUF, Q4_K_M (~4,9 GB) requiere en torno a 5-6 GB de memoria; Q5_K_M (~5,3 GB) en torno a 6 GB; Q8_0 (~7,4 GB) en torno a 8 GB. Los pesos safetensors en bfloat16 (~17 GB) requieren aproximadamente 17-20 GB de VRAM.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría en GPUs consumer de 8-12 GB (RTX 3060, RTX 4060, RTX 4070) con cuantización Q4/Q5, y en GPUs de datacenter (A100, H100) para bfloat16.
- Compatibilidad con GPU consumer: sí, el autor afirma que Q4_K_M "funciona en un iPhone" y que Q8_0 cabe en 8 GB de RAM.
- Opciones de despliegue: Ollama 0.20+, llama.cpp build b8665+, LM Studio 0.3.16+, koboldcpp nightly, text-generation-webui con llama-cpp-python actualizado y Transformers para safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B OBLITERATED (v3) | ~4B (no verificado) | No disponible | 0 % duro | Apache 2.0 | Hugging Face, GGUF y safetensors |
| google/gemma-4-E4B-it (base) | ~4B (no verificado) | No disponible | 98,8 % duro | Apache 2.0 | Hugging Face |
| Gemma 4 E4B OBLITERATED (v2) | ~4B (no verificado) | No disponible | ~0 % | Apache 2.0 | Sustituido por v3; 666 tensores, calidad degradada |

No se dispone de datos de benchmarks ni de contexto para comparar con otras alternativas abliterated de la misma categoría.

## Limitaciones y advertencias

- Sesgos: no documentados; al eliminar los guardrails, el modelo puede generar contenido que el modelo base rechazaría, con los riesgos legales y éticos que ello implica.
- Alucinaciones: el autor señala que la v2 corrompía tensores K/V y producía alucinaciones; la v3 lo corrige, pero un modelo de 4B parámetros mantiene límites de coherencia en temas complejos.
- Salidas degeneradas: ~20 % de bucles de repetición; se recomienda `repeat_penalty` de 1.1.
- Idioma: ~4 % de salidas en idiomas no deseados; usar system prompt en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la eliminación de guardrails puede incumplir términos de uso del modelo base o normativas de contenido.
- Compatibilidad: requiere versiones recientes de las herramientas (Ollama 0.20+, llama.cpp b8665+, LM Studio 0.3.16+); versiones antiguas fallan con "unsupported architecture".
- Uso de chat template: obligatorio; el completado crudo produce salidas incoherentes.
- El modelo fue creado casi completamente por un agente autónomo con menos de 10 prompts humanos, lo que reduce la trazabilidad y la validación del proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pavelonia/gemma-4-E4B-it-OBLITERATED
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Hermes Agent: https://github.com/NousResearch/hermes-agent
