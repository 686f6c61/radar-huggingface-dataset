# Omega-Factory/Muse-Glimmer-30B-Turbo-GGUF

## Resumen

Muse-Glimmer-30B-Turbo-GGUF es una compilación cuantizada y estructuralmente podada del modelo denso multimodal Muse-Glimmer-30B de meta-models, publicada por Omega-Factory. El artefacto principal reduce el peso original en BF16 de 55,73 GB a 16,87 GB en la variante Q4_K_M (compresión 3,30x) manteniendo, según la evaluación emparejada del autor, la precisión del modelo base dentro del margen de error estadístico. El modelo procesa entradas de texto e imagen (pipeline image-text-to-text) e incluye un proyector multimodal separado en BF16 (`Muse-Glimmer-30B-Turbo-mmproj-BF16.gguf`).

La arquitectura es un transformer denso de 52 capas con un ancho de FFN reducido de 19968 a 17152 como parte de la poda, y un total de 24.930.840.064 parámetros según los pesos en safetensors del modelo base (la model card cita 26.852.672.512 parámetros, discrepancia que conviene tener en cuenta). La longitud de contexto declarada es de 131072 tokens. El modelo está pensado para despliegue en llama.cpp, llama-server y Ollama, con soporte de offload completo a GPU y Flash Attention.

Su relevancia práctica reside en que permite ejecutar un modelo multimodal de ~25-27B parámetros con contexto de 128K en hardware de gama alta para consumidores o en un par de GPUs de datacenter, con tres niveles de cuantización (Q8_0, Q4_K_M, Q2_K) y verificación SHA-256 por fichero. La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, FFN 19968 -> 17152 tras poda) |
| Parametros totales | 24.930.840.064 (safetensors del base); la model card cita 26.852.672.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131072 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q2_K; proyector multimodal en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); base original en safetensors |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B es un transformer denso de 52 capas con atención estándar y un FFN de anchura 19968. Esta compilación concreta aplica una poda estructural de las capas feed-forward, reduciendo la anchura a 17152, y posteriormente cuantiza el resultado. El campo `base_model_relation` del Hub solo admite los valores adapter, finetune, merge y quantized, por lo que el autor lo marca como `quantized` (el valor aceptado más cercano) y documenta la poda en la model card. La revisión del modelo base utilizada es `1297fd7dfeac4598948a5d15886968435c81c2b7`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron etapas de RLHF o DPO en el modelo base. La model card no documenta innovaciones de decodificación (por ejemplo, decodificación especulativa) ni mecanismos de atención lineal o híbridos. El proyector multimodal se distribuye como fichero separado en BF16 y se carga mediante `llama-mtmd-cli` para tareas de imagen a texto.

## Capacidades

- Generación de texto conversacional multi-turno, con contexto de hasta 131072 tokens.
- Comprensión de imágenes (image-text-to-text) mediante el proyector multimodal incluido; tareas de descripción, VQA y razonamiento sobre imágenes.
- Razonamiento matemático y aritmético (evaluado en GSM8K y MATH-500).
- Razonamiento de sentido común y conocimiento general (evaluado en ARC-MC).
- Ejecución local vía llama.cpp, llama-server y Ollama, con offload completo a GPU y Flash Attention.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue gestionado.
- Capacidades de tool calling y function calling: no documentadas en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: limitadas a inglés según la model card (`language: en`).

## Casos de uso

- Asistente conversacional local con contexto largo: con 131072 tokens de ventana, el modelo puede mantener conversaciones multi-turno extensas o procesar documentos largos completos sin truncamiento, desplegado en llama-server con `-ngl 99 -fa on`.
- Análisis de imágenes en local: usando `llama-mtmd-cli` con el proyector BF16, se puede describir imágenes, responder preguntas visuales o extraer información de capturas y fotografías sin enviar datos a servicios externos.
- Razonamiento matemático asistido: útil para resolución de problemas aritméticos y de competición (GSM8K ~93% en Q4_K_M), adecuado en entornos educativos o de validación de cálculos donde la privacidad importa.
- Despliegue en hardware de consumidor de gama alta: la variante Q4_K_M (16,87 GB) permite servir el modelo en una GPU con 24 GB de VRAM o en configuraciones multi-GPU domésticas, habilitando prototipado sin infraestructura de datacenter.
- Evaluación y benchmarking reproducible: cada fichero está vinculado por SHA-256 a benchmarks emparejados BF16 vs. cuantizado con pruebas McNemar, lo que permite auditar el impacto de la cuantización en pipelines de investigación.
- Escenarios de borde con recursos muy limitados: la variante Q2_K (11,84 GB) sacrifica precisión en matemáticas (MATH-500 cae 8 puntos) pero permite ejecutar el modelo en GPUs de 12-16 GB para tareas de baja exigencia.
- Prototipado de aplicaciones multimodales con licencia permisiva: Apache 2.0 permite integrar el modelo en productos comerciales sin obligaciones de atribución más allá de las estándar.

## Benchmarks y rendimiento

Evaluación emparejada publicada por el autor (200 ítems por categoría, decodificación greedy con temperature 0.0 y seed 42):

| Variante | Tamano disco | Compresion | ARC-MC | GSM8K | MATH-500 | Estado |
|---|---:|---|---:|---:|---:|---|
| Base-BF16 | 55,73 GB | 1,00x | 97,00% | 92,00% | 48,00% | Referencia |
| Q8_0 | 26,51 GB | 2,10x | 98,00% (+1,00 pp) | 92,50% (+0,50 pp) | 51,00% (+3,00 pp) | Casi sin pérdida |
| Q4_K_M | 16,87 GB | 3,30x | 98,00% (+1,00 pp) | 93,00% (+1,00 pp) | 48,50% (+0,50 pp) | Recomendada |
| Q2_K | 11,84 GB | 4,71x | 95,00% (-2,00 pp) | 90,50% (-1,50 pp) | 40,00% (-8,00 pp) | Borde restringido |

Detalle de volteos McNemar para Q4_K_M: ARC-MC 196/200 correctos (1 roto, 3 arreglados), GSM8K 186/200 (1 roto, 3 arreglados), MATH-500 97/200 (12 rotos, 13 arreglados). Los intervalos de confianza al 95% cruzan cero en las tres categorías, por lo que el autor no reclama mejora sobre BF16, sino equivalencia dentro del error de medición. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño en disco no equivale a VRAM; el consumo real depende de arquitectura, backend, batch y longitud de contexto. Como orientación, Q4_K_M ocupa 16,87 GB en disco y Q8_0 26,51 GB, a lo que hay que sumar el KV cache (que crece con los 131072 tokens de contexto) y el proyector multimodal.
- GPU recomendadas: el autor evaluó sobre 2x NVIDIA H200; para Q4_K_M es razonable una GPU de 24 GB (RTX 4090, A10G, L4 en configuraciones ajustadas) o dos GPUs de 16-24 GB en paralelo.
- Cabe en GPU de consumidor: Q4_K_M en RTX 4090 (24 GB) con contexto moderado y `-ngl 99 -fa on`; Q2_K en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) con margen limitado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli` para multimodal), Ollama (`ollama run hf.co/Omega-Factory/Muse-Glimmer-30B-Turbo-GGUF`), y descarga directa vía `huggingface-cli`.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del backend, del número de capas offloaded y de la longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, esta compilación compite con otras cuantizaciones GGUF del mismo modelo base Muse-Glimmer-30B y con modelos densos multimodales de tamaño similar (~25-30B parámetros) con contexto largo, pero no se han publicado resultados cruzados en la documentación disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmark publicado |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Turbo Q4_K_M | ~24,9B (base) | 131072 | Apache 2.0 | GGUF | ARC-MC 98%, GSM8K 93%, MATH-500 48,5% |
| Muse-Glimmer-30B (BF16 base) | ~24,9B | 131072 | Apache 2.0 | safetensors | ARC-MC 97%, GSM8K 92%, MATH-500 48% |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo base sin ficha de alineación publicada, conviene auditar sesgos antes de uso en producción.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad ni de calibración.
- Limitación de idioma: el modelo solo declara soporte de inglés (`language: en`); el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- La poda estructural del FFN (19968 -> 17152) puede degradar capacidades no cubiertas por los benchmarks publicados (ARC-MC, GSM8K, MATH-500); la evaluación emparejada solo cubre tres tareas.
- Los benchmarks se basan en muestras de 200 ítems por categoría; los intervalos de confianza al 95% cruzan cero en todas las categorías, por lo que no hay evidencia estadística de mejora ni de degradación significativa, pero tampoco de equivalencia en todos los prompts.
- El tamaño en disco no equivale a VRAM: el KV cache para 131072 tokens puede consumir decenas de GB adicionales según el backend.
- La discrepancia entre el recuento de parámetros de safetensors (24.930.840.064) y el de la model card (26.852.672.512) debe verificarse antes de dimensionar infraestructura.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base original (meta-models/Muse-Glimmer-30B) por si añade restricciones adicionales.
- El campo `base_model_relation` está marcado como `quantized` aunque la derivación incluye poda; los consumidores que dependan de ese metadato deben leer la model card completa.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Muse-Glimmer-30B-Turbo-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Página de release y benchmarks: https://omega-factory.ai/models/muse-glimmer-30b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
