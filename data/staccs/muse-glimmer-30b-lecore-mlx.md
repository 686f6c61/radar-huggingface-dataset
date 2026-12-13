# staccs/Muse-Glimmer-30B-lecore-mlx

## Resumen

Muse-Glimmer-30B-lecore-mlx es una cuantización de 3 bits en formato MLX del modelo base meta-models/Muse-Glimmer-30B, publicada por el usuario staccs. El modelo base pertenece a la familia MuseGlimmerForConditionalGeneration (model_type: muse_glimmer) y está orientado a generación de texto conversacional. Esta variante concreta aplica una mezcla de cuantización por capas ("leCore Unicron mix") que asigna 4 bits a las matrices lineales del decodificador, 4 bits a los embeddings y 6 bits al lm_head, con grupo de 64, buscando un compromiso entre tamaño en disco y fidelidad respecto al modelo en bf16.

El resultado son unos 27.854 millones de parámetros reales (27,85 B) empaquetados en aproximadamente 16,01 GB de pesos safetensors repartidos en tres ficheros. El modelo está pensado para ejecutarse con mlx-lm sobre Apple Silicon, y la model card indica que cabe en máquinas de 24 GB, 36 GB y en un Strix Halo de 128 GB. La licencia es Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización mixta guiada por daño medido (KL entre fp16 y cuantizado) que obtiene perplejidades notablemente mejores que una cuantización MLX 3-bit estándar; por otro, la propia model card es explícita sobre el estado incompleto de verificación del artefacto (sección "Gate"), con varias filas en estado pendiente o fallido, lo que conviene tener en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia MuseGlimmerForConditionalGeneration, model_type: muse_glimmer); detalles internos de atención no disponibles |
| Parametros totales | 27.854.780.928 (27,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 3-bit/4-bit/6-bit mixta ("leCore Unicron mix"): lineales 4-bit, embeddings 4-bit, lm_head 6-bit, group size 64; bpw efectivo 4,597 |
| Idiomas soportados | en (inglés) según la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 ficheros de ~5,3 GB cada uno |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia MuseGlimmerForConditionalGeneration. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones de arquitectura como atención lineal, decodificación especulativa o mecanismos híbridos SSM; esos datos figuran como no disponibles.

Lo que sí está documentado es el proceso de cuantización. Cada tensor lineal del decodificador se cuantizó de forma aislada (MLX affine, grupo 64 durante la medición) a 2, 3 y 4 bits, y el daño se midió como divergencia KL entre la distribución fp16 y la cuantizada sobre una mezcla de calibración: 3066 tokens de WikiText-2 de entrenamiento, 1022 tokens de código Python y una sonda estructurada de leCore (prosa, código, SQL, markdown). La asignación de bits fue voraz: se parte de 4 bits en todo y se aplica repetidamente la degradación con menor daño medido por byte ahorrado hasta encajar en el presupuesto de tamaño. El histograma final de tensores lineales es {'2': 0, '3': 0, '4': 416, '8': 0, '16': 0}, es decir, todos los lineales quedaron a 4 bits, con embeddings a 4 bits y lm_head a 6 bits. La conversión se hizo con mlx_lm.convert y un quant_predicate por capa.

## Capacidades

- Generación de texto conversacional en inglés, según la pipeline_tag y el idioma declarado.
- Plantilla de chat incluida (chat_template.jinja), apta para diálogo multi-turno.
- Cuantización mixta que preserva mejor la distribución de siguiente token que un 3-bit estándar, según las mediciones de perplejidad de la model card.
- Ejecución nativa en Apple Silicon mediante mlx-lm.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (solo se declara inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado local en Mac: cargar el modelo con mlx-lm para experimentar con generación de texto en un portátil de 24 GB o 36 GB, aprovechando que los pesos ocupan unos 16 GB y caben en memoria unificada.
- Evaluación de técnicas de cuantización: usar este checkpoint como referencia práctica para comparar la mezcla leCore frente a un 3-bit affine estándar, ya que la model card publica perplejidades de ambos sobre los mismos conjuntos de validación.
- Generación de código asistida en local: la mezcla de calibración incluye tokens de código Python y la perplejidad en código medida (3,4615 frente a 3,2983 en bf16) sugiere un uso razonable para autocompletado o explicación de fragmentos, siempre validando la salida.
- Chat conversacional de un solo idioma: con la plantilla de chat incluida se puede montar un asistente en inglés para tareas de redacción, resumen o preguntas-respuestas sobre documentos cortos.
- Investigación sobre fidelidad de cuantización: reproducir el protocolo de medición de KL y perplejidad descrito en la model card para estudiar cómo se degrada un modelo de ~28 B al bajar a 4,6 bits por peso.
- Docencia y divulgación: demostrar en un equipo de sobremesa Apple cómo se ejecuta un modelo de decenas de miles de millones de parámetros cuantizado, sin GPU dedicada.

## Benchmarks y rendimiento

Los datos proceden de la model card y se obtuvieron con lm-eval-harness 0.4.9 sobre los pesos publicados, de-cuantizados a bf16 en GPU. MMLU se evaluó en 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K en 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2 a 4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 81,8 % | 96,0 % | 96,0 % |
| 3-bit affine estándar, grupo 64 (simulado) | 78,6 % | 90,0 % | 90,0 % |

Perplejidad sobre pesos retenidos (WikiText-2 test, 32704 tokens; código Python, 8176 tokens; secuencia 512):

| Modelo | Tamaño (GB, pesos) | bpw | WikiText-2 ppl | Python-code ppl |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 8,2001 | 3,2983 |
| Este repo (leCore Unicron mix) | 16,01 | 4,597 | 8,4699 | 3,4615 |
| MLX 3-bit estándar, grupo 64 | 12,19 | 3,500 | 9,8255 | 4,1635 |

No se han publicado resultados de benchmarks de tareas downstream adicionales en la información disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan unos 16,01 GB (14,91 GiB de pesos más overhead). En la tabla de la model card se indica compatibilidad con equipos de 24 GB, 36 GB y un Strix Halo de 128 GB.
- GPU recomendadas: el formato es MLX, por lo que el destino natural es Apple Silicon (M-series). En un Mac de 36 GB puede ser necesario elevar el límite de memoria cableada de la GPU, por ejemplo con `sudo sysctl iogpu.wired_limit_mb=30000`.
- GPU de consumidor NVIDIA: no hay soporte documentado en esta información. La model card menciona TensorFold (ROCm, MLX, MPS) como trabajo en curso con PRs abiertos, pero afirma que todavía no se ha generado ningún token desde ningún checkpoint con esos cargadores.
- Despliegue: mlx-lm es la vía documentada (`mlx_lm.generate --model staccs/Muse-Glimmer-30B-lecore-mlx --prompt "Hello" --max-tokens 256 --max-kv-size 8192`). vLLM, llama.cpp, Ollama o TGI no están mencionados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Muse-Glimmer-30B-lecore-mlx) | 27,85 B | no disponible | MLX mixta 4/6 bits, 16,01 GB | apache-2.0 | Hugging Face, ejecutable con mlx-lm |
| meta-models/Muse-Glimmer-30B (base) | ~30 B nominales (27,85 B reales) | no disponible | bf16 | apache-2.0 (según este repo) | Hugging Face |
| MLX 3-bit affine estándar del mismo base | 27,85 B | no disponible | 3 bits, grupo 64, 12,19 GB | apache-2.0 | Referencia de comparación en la model card |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La model card dedica una sección "Gate" al estado de verificación del artefacto: la carga con el cargador estándar figura como pendiente, la identidad respecto al checkpoint base como pendiente, la comprobación de que el forward lee el circuito como fallida, y las trazas SHA-256, Leanify y de invariantes de nodo como pendientes. Solo la fila "card" está en verde.
- La propia model card retira afirmaciones de versiones anteriores de la tarjeta (circuitos generados, hashes SHA-256, QWork/1, Leanify/1) para este commit, y advierte de que "una tarjeta no hace un bake; el forward pass sí".
- Existe un fichero `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre, según la propia model card.
- El idioma declarado es únicamente inglés; el rendimiento en castellano u otras lenguas no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados.
- La cuantización introduce degradación medible: la perplejidad en WikiText-2 sube de 8,2001 (bf16) a 8,4699, y en código Python de 3,2983 a 3,4615. Los benchmarks son subconjuntos con ruido de ±2 a 4 puntos, según el autor.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base antes de desplegar en producción.
- El soporte fuera de Apple Silicon es, a fecha de la model card, inexistente en la práctica: los cargadores para ROCm/MPS están en PRs abiertos y no se ha generado ningún token con ellos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Muse-Glimmer-30B-lecore-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
