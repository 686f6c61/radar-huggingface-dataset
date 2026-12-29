# webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Sakura-Muse-Glimmer-1.5-30B-GGUF es una cuantización comunitaria e independiente, publicada por el usuario webmp3, del modelo Muse-Glimmer-1.5-30B en formato GGUF. El modelo original está desarrollado por Meta (repositorio meta-models/Muse-Glimmer-1.5-30B) y la cuantización parte de la versión BF16 GGUF distribuida por ggml-org. No se trata de un lanzamiento oficial del autor original, sino de una redistribución derivada con licencia Apache 2.0.

El modelo base cuenta con 27.854.794.240 parámetros (aproximadamente 30B), arquitectura `muse-glimmer` e idiomas declarados inglés y chino. La aportación de esta ficha es empaquetar el modelo en cuatro niveles de cuantización (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) que reducen el peso original de 55,7 GB (BF16 GGUF) entre un 64 % y un 81 %, permitiendo ejecución local en GPU de consumo.

Es relevante ahora porque amplía el acceso al modelo a hardware con 12-24 GB de VRAM mediante llama.cpp, Ollama o LM Studio, manteniendo el proyector de visión (mmproj, 3,9 GB) para entrada de imágenes. La comunidad lo usa como alternativa portable al modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | muse-glimmer |
| Parámetros totales | 27.854.794.240 (~30B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (GGUF) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); proyector de visión en BF16 GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos del GGUF es `muse-glimmer`, según la model card. No se dispone de detalles sobre número de capas, tipo de atención, dimensiones ocultas ni mecanismo de mezcla de expertos en la información proporcionada. El modelo base pertenece a Meta (meta-models/Muse-Glimmer-1.5-30B y su variante assistant), y esta cuantización se ha generado a partir del fichero BF16 GGUF de ggml-org.

No hay información sobre volumen de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones de decodificación. La cuantización se realizó con llama.cpp sobre el commit 4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa del repositorio ggml-org, con verificación de provenance y validación de estructura GGUF.

## Capacidades

- Generación de texto en inglés y chino.
- Conversación multi-turno (la model card declara la etiqueta `conversational`).
- Razonamiento en modo de esfuerzo máximo según la información del modelo original (Meta publicó benchmarks a máximo esfuerzo de razonamiento).
- Entrada de imágenes mediante el proyector `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` (no probado en esta release).
- Compatible con servidores OpenAI-compatible vía llama-server.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agentes y multi-step reasoning: no disponible en la información.

## Casos de uso

- **Asistente conversacional local**: el modelo puede gestionar diálogos multi-turno en inglés o chino ejecutándose en una GPU de consumo con Q4_K_M (24 GB de VRAM), sin depender de APIs externas.
- **Chat con imágenes (experimental)**: cargando el proyector `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` junto a cualquier cuantización se puede describir imágenes con llama-mtmd-cli; requiere 3,6 GiB adicionales de VRAM.
- **Servidor OpenAI-compatible interno**: mediante `llama-server -hf webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF:Q2_K` se expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, útil para integrar el modelo en herramientas existentes sin modificar el código cliente.
- **Prototipado en LM Studio**: búsqueda en la pestaña Discover y descarga de un solo fichero para pruebas rápidas en estaciones de trabajo con 12-24 GB de VRAM, sin configuración de servidores.
- **Evaluación de calidad vs. tamaño**: los cuatro niveles permiten comparar pérdida de calidad frente a tamaño en Q2_K (10,7 GB) y Q5_K_M (19,8 GB), útil para equipos que ajustan presupuesto de VRAM.
- **Reproducción en entornos aislados o air-gapped**: al ser ficheros GGUF autocontenidos con hashes SHA-256 publicados, se puede desplegar en máquinas sin acceso a internet, con verificación de integridad.
- **Ollama / despliegue local en developer machines**: `ollama run hf.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF:Q2_K` permite ejecutar el modelo en una máquina de desarrollo sin GPU dedicada lo suficientemente grande, aceptando mayor latencia por capas en RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta cuantización. La model card enlaza la figura de benchmarks publicados por Meta del modelo original a máximo esfuerzo de razonamiento, pero no se miden sobre estos ficheros cuantizados y no se proporcionan valores numéricos en la información disponible.

No se declaran valores de perplejidad, codificación ni puntuación de calidad. La única verificación declarada es que todos los ficheros se cargaron en llama.cpp y generaron texto correctamente.

## Requisitos de hardware

- **VRAM estimada (todos los layers en GPU, `-ngl 99`)**:
  - Q2_K: 9,5 GiB en tarjeta; GPU mínima de 12 GB (RTX 3060 12 GB, RTX 4070).
  - Q3_K_M: 12,2 GiB; GPU mínima de 16 GB (RTX 4060 Ti 16 GB, RX 7800 XT).
  - Q4_K_M: 15,1 GiB; GPU mínima de 24 GB (RTX 3090 / 4090, RX 7900 XTX).
  - Q5_K_M: 17,6 GiB; GPU mínima de 24 GB (RTX 3090 / 4090, RX 7900 XTX).
- **Espacio para contexto**: entre 2,5 GiB (Q2_K) y 8,9 GiB (Q4_K_M) de margen en las tarjetas mínimas; contextos largos necesitan más memoria.
- **Visión**: el proyector BF16 añade 3,6 GiB adicionales de VRAM.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB, RX 7800 XT, RTX 3090, RTX 4090, RX 7900 XTX. A100 y H100 no están explícitamente listadas en la model card pero pueden ejecutar cualquier cuantización.
- **Consumer GPU**: sí, el modelo cabe en GPU de consumo con 12-24 GB según cuantización.
- **Opciones de despliegue**: llama.cpp (llama-cli, llama-mtmd-cli, llama-server), LM Studio (no probado por el autor), Ollama (no probado por el autor). vLLM y TensorRT-LLM no se mencionan en la información disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| Sakura-Muse-Glimmer-1.5-30B-GGUF (esta ficha) | ~27,85B | no disponible | en, zh | Apache 2.0 | GGUF (Q2_K a Q5_K_M) | Cuantización comunitaria |
| Muse-Glimmer-1.5-30B (original, meta-models) | ~27,85B | no disponible | en, zh | Apache 2.0 | safetensors, GGUF BF16 | Modelo oficial |
| Muse-Glimmer-1.5-30B-assistant (meta-models) | no disponible | no disponible | en, zh | Apache 2.0 | no disponible | Variante assistant oficial |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF | ~27,85B | no disponible | en, zh | Apache 2.0 | GGUF BF16 | Fuente de esta cuantización |

Comparativas con modelos no emparentados (Llama, Qwen, Mistral) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización comunitaria no oficial; el autor del modelo original (Meta) no la respalda.
- No se ha medido perplejidad, calidad ni rendimiento en habilidades concretas sobre los ficheros cuantizados; las cuantizaciones Q2_K y Q3_K_M pueden degradar calidad notablemente frente a BF16.
- La entrada de imágenes no ha sido probada en esta release.
- LM Studio y Ollama no han sido probados por el autor; la compatibilidad depende de que la versión de llama.cpp embebida soporte la arquitectura `muse-glimmer`.
- Idiomas soportados limitados a inglés y chino; no se declara soporte para castellano.
- Longitud de contexto no documentada.
- Riesgo de alucinación: no documentado; al no haber benchmarks no se puede caracterizar.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 del modelo original se mantiene, según la model card; los autores originales retienen su atribución.
- El encuadre `-ngl 99` con menos VRAM de la indicada obliga a descargar capas a RAM del sistema, con ralentización significativa.
- Los hashes SHA-256 publicados pueden usarse para verificar integridad de los ficheros antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF
- Modelo base GGUF (ggml-org): https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Modelo original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante assistant (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Benchmarks del modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B#benchmarks
- Model card en el commit de referencia: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF/blob/4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa/README.md
