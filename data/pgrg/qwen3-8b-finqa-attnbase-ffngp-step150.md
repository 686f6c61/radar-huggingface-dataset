# PGRG/Qwen3-8B-FinQA-AttnBase-FFNGp-step150

## Resumen

Qwen3-8B-FinQA-AttnBase-FFNGp-step150 es un checkpoint de análisis ensamblado por el usuario PGRG a partir de tensores BF16 copiados íntegramente de otros checkpoints públicos. No es un modelo entrenado de forma independiente: se trata de un híbrido artificial construido para estudios de atribución de módulos (module attribution studies), es decir, para aislar qué papel desempeñan las proyecciones de atención frente a las capas feed-forward en el comportamiento resultante.

El modelo toma la totalidad de los pesos de atención (proyecciones Q, K, V, O y las normalizaciones de Q/K) de Qwen/Qwen3-8B en el commit `b968826d9c46dd6066d109eabc6255188de91218`, mientras que las proyecciones feed-forward (gate, up y down) provienen de PGRG/Qwen3-8B-FinQA-Gp-step150 en el commit `53f45d655bd485df339ccc3d3926b7267f4229d1`. El resto de parámetros (embeddings, layer norms y LM head), así como el tokenizador y la configuración, proceden igualmente de la versión base de Qwen3-8B.

Su relevancia es exclusivamente metodológica: permite comparar experimentalmente la contribución de atención y FFN dentro de una misma arquitectura de 8.190.735.360 parámetros, sin necesidad de reentrenar. No está destinado a uso productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-8B (atención de Qwen3-8B + FFN de Qwen3-8B-FinQA-Gp-step150), pesos en BF16 |
| Parametros totales | 8.190.735.360 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de la configuración de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen3-8B, un transformer decoder-only denso con 8.190.735.360 parámetros, pero el reparto de pesos es artefactual: las proyecciones de atención (Q, K, V, O y Q/K norm) se copian del checkpoint base de Qwen3-8B y las proyecciones FFN (gate, up y down) se copian del checkpoint PGRG/Qwen3-8B-FinQA-Gp-step150. Embeddings, layer norms, LM head, tokenizador y configuración coinciden con Qwen3-8B en el commit `b968826d9c46dd6066d109eabc6255188de91218`.

Según la model card, el ensamblaje se realizó copiando tensores BF16 completos de checkpoints públicos y el modelo no fue entrenado como pieza independiente. No se documenta información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO para este checkpoint concreto. El sufijo "step150" en el nombre del modelo fuente (Qwen3-8B-FinQA-Gp-step150) sugiere un ajuste fino de 150 pasos sobre un dominio FinQA, pero el README no aporta detalles del proceso de ajuste.

## Capacidades

- Generación de texto y conversación en el mismo formato que el modelo base Qwen3-8B (pipeline text-generation, tags conversational).
- Compatibilidad con el ecosistema transformers y con Text Generation Inference (endpoints_compatible).
- Capacidad de razonamiento, código o matemáticas heredada del checkpoint base, aunque no verificada ni evaluada en este híbrido.
- Soporte de tool calling y agentes: no documentado para este checkpoint.
- Capacidades multilingües: no documentadas; los idiomas figuran como "no disponibles".
- Capacidad especial: uso diseñado para estudios de atribución de módulos (separación de atención y FFN).

## Casos de uso

- Estudios de atribución de módulos: servir como brazo experimental donde la atención proviene del modelo base y las FFN del modelo ajustado, permitiendo medir el efecto de las FFN ajustadas manteniendo la atención intacta.
- Análisis de ablaciones de dominios específicos (FinQA): comparar su comportamiento frente a Qwen3-8B y frente a Qwen3-8B-FinQA-Gp-step150 para determinar si la mejora en tareas financieras depende de las FFN o de la atención.
- Investigación de interpretabilidad: evaluar cambios en representaciones y atención al sustituir únicamente capas FFN entre checkpoints emparentados.
- Validación de pipelines de ensamblaje de checkpoints: comprobar que la sustitución por bloques de tensores produce modelos funcionales y compatibles con transformers.
- Experimentos de reproduction para papers de atribución: replicar resultados de atribución de componentes en una arquitectura de 8B parámetros sin coste de entrenamiento.
- Benchmarking de robustez de formatos (safetensors/transformers): probar la carga del modelo y la inferencia en entornos como TGI o transformers puros con un modelo de tamaño realista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos, por lo que se necesitan del orden de 18-22 GB de VRAM sumando overhead de activaciones y contexto (estimación orientativa a partir del tamaño del repo de 16,4 GB; no documentada por el autor).
- El tamaño del repositorio (16,4 GB) coincide con el peso en BF16 de 8.190.735.360 parámetros.
- GPU recomendadas: no documentadas por el autor; por tamaño, modelos con 24 GB o más (RTX 3090/4090, L40S, A5000, A6000, A100, H100) son necesarios para BF16. Una RTX 4090 (24 GB) resulta justa pero viable para inferencia en BF16 con contexto moderado.
- Cuantización a 8 bits o 4 bits no documentada para este checkpoint; permitiría ejecutarlo en GPUs de 12-16 GB si se genera.
- Opciones de despliegue: transformers (biblioteca declarada), Text Generation Inference (tag endpoints_compatible); llama.cpp, Ollama o vLLM no están documentados, aunque el formato safetensors es convertible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-FinQA-AttnBase-FFNGp-step150 | 8,19B (BF16) | no disponible | Apache-2.0 | HF (PGRG) | Híbrido de análisis: atención de Qwen3-8B, FFN de Qwen3-8B-FinQA-Gp-step150 |
| Qwen/Qwen3-8B | 8,19B | no disponible en la información | Apache-2.0 | HF (Qwen) | Modelo base oficial; fuente de atención, embeddings, norms, LM head y tokenizador |
| PGRG/Qwen3-8B-FinQA-Gp-step150 | no disponible (referido como fuente de FFN) | no disponible | no disponible | HF (PGRG) | Fuente de las proyecciones FFN del híbrido |
| Otro modelo de análisis equivalente | no disponible | no disponible | no disponible | no disponible | No se ha identificado en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo entrenado: según la model card, fue ensamblado copiando tensores BF16 de checkpoints públicos y solo sirve para estudios de atribución de módulos. Su comportamiento puede ser inconsistente al mezclar módulos de checkpoints distintos.
- Riesgo elevado de degradación de calidad y de alucinación: la separación artificial entre atención y FFN de dos ajustes diferentes puede romper la coherencia interna aprendida conjuntamente por el modelo original.
- Idiomas no especificados; no hay garantía de multilingüismo más allá de la del base.
- No hay benchmarks publicados que respalden su rendimiento frente a Qwen3-8B o frente al checkpoint FinQA.
- Restricciones de licencia: Apache-2.0 permite uso comercial siempre que se respeten las condiciones del modelo base de origen; es necesario revisar también las licencias de Qwen3-8B y de PGRG/Qwen3-8B-FinQA-Gp-step150.
- Sesgos conocidos: no documentados para este checkpoint; heredados previsiblemente del modelo base Qwen3-8B.
- No está recomendado para uso en producción ni para tareas de generación en las que se espere la fidelidad de un modelo ajustado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/PGRG/Qwen3-8B-FinQA-AttnBase-FFNGp-step150
- Modelo base Qwen3-8B (commit utilizado): https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Fuente de las FFN, PGRG/Qwen3-8B-FinQA-Gp-step150 (commit utilizado): https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gp-step150/tree/53f45d655bd485df339ccc3d3926b7267f4229d1
