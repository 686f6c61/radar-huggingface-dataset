# pitcany/gemma-4-31B-it-uncensored-heretic

## Resumen

Gemma-4-31B-it-uncensored-heretic es una variante "decensurada" del modelo multimodal google/gemma-4-31B-it, publicada por el usuario independiente pitcany (con material de model card heredado del ecosistema llmfan46). El modelo conserva la arquitectura y los pesos del Gemma 4 de 31.000 millones de parámetros de Google, pero aplica una ablación de direcciones en el espacio de activaciones para reducir la tasa de rechazos ante peticiones que el modelo original bloquearía. El pipeline declarado es image-text-to-text, por lo que mantiene la capacidad de entrada de imagen además de texto.

La modificación se realiza con Heretic v1.2.0 y el método Arbitrary-Rank Ablation (ARA), que actúa sobre la proyección de salida de la atención (attn.o_proj) en las capas 30 a 48. El autor reporta una reducción de rechazos del 99/100 al 10/100 en un conjunto de prueba de 100 prompts, con una divergencia KL de 0,0541 respecto al modelo base y una caída de precisión en MMLU de 86,44 % a 85,90 %.

Es relevante para desarrolladores que necesitan un modelo multimodal de gran contexto sin las restricciones de rechazo del modelo original, pero debe evaluarse con cautela: la licencia declarada es Apache-2.0 aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, y el modelo no incluye datos de idiomas ni resultados de benchmarks más allá de MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en google/gemma-4-31B-it |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (license_link apunta a ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors |
| Tamano del repo | 62,6 GB |
| Modelo base | google/gemma-4-31B-it |
| Metodo de decensurado | Heretic v1.2.0 + Arbitrary-Rank Ablation (ARA) |
| Capas objetivo | 30 a 48 |
| Componentes objetivo | attn.o_proj |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer multimodal de 31.273 millones de parámetros que acepta entradas de imagen y texto. No se ha reentrenado: la modificación es una ablación de direcciones (abliteration) aplicada sobre los pesos del modelo base. Heretic v1.2.0 identifica direcciones en el espacio de activaciones asociadas a comportamientos de rechazo y las proyecta fuera, con un método de rango arbitrario (ARA) que permite controlar la intensidad de la ablación por capa.

Los hiperparámetros declarados por el autor son: start_layer_index 30, end_layer_index 48, preserve_good_behavior_weight 0,5437, steer_bad_behavior_weight 0,0005, overcorrect_relative_weight 0,9949 y neighbor_count 15, actuando únicamente sobre attn.o_proj. No se especifican datos de entrenamiento adicionales, número de tokens, composición del dataset ni uso de RLHF/DPO, porque no hay fine-tuning: solo la intervención sobre pesos. La innovación técnica es, por tanto, el propio pipeline de ablación selectiva por capas, que busca minimizar la divergencia KL respecto al original (0,0541 reportado) mientras reduce los rechazos.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del Gemma 4 base.
- Entrada de imagen (pipeline image-text-to-text): descripción, razonamiento visual y respuesta sobre imágenes.
- Razonamiento y conocimiento general, con precisión MMLU del 85,90 % en la evaluación del autor.
- Reducción drástica de rechazos: 10/100 en el conjunto de prueba del autor frente a 99/100 del original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; se asume el del modelo base, sin confirmación.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking: la model card no lo menciona; no disponible.
- Etiquetas think: no se documentan en la información disponible.

## Casos de uso

- Generación de contenido creativo sin filtros: el modelo responde a peticiones narrativas o de ficción que el Gemma 4 original rechazaría, manteniendo coherencia conversacional gracias a los 31B parámetros.
- Investigación sobre alineación y seguridad: permite estudiar qué comportamientos se eliminan con la ablación y medir el coste en calidad (KL 0,0541, MMLU -0,54 puntos) como caso de estudio reproducible con Heretic.
- Asistente multimodal en entornos controlados: al aceptar imagen y texto, puede describir capturas, diagramas o documentos escaneados en flujos internos donde el filtrado estricto no es requisito.
- Evaluación de robustez de filtros: útil para probar la eficacia de clasificadores de contenido o guardarraíles externos frente a un modelo con rechazos reducidos.
- Red teaming y pruebas de seguridad ofensiva controlada: sirve como sujeto de prueba para medir la resistencia de pipelines de moderación ante respuestas no censuradas.
- Despliegue en investigación académica: con licencia declarada Apache-2.0, encaja en proyectos de estudio que necesitan un modelo multimodal grande sin restricciones de rechazo, siempre que se verifiquen los términos reales de Gemma 4.

## Benchmarks y rendimiento

| Benchmark | Original (gemma-4-31B-it) | Este modelo (Heretic) |
|---|---|---|
| MMLU (accuracy, 7021 preguntas) | 86,44 % (6069 correctas) | 85,90 % (6031 correctas) |
| MMLU parse failures | 53 | 37 |
| Rechazos (100 prompts) | 99/100 | 10/100 |
| KL divergence vs base | 0 (por definición) | 0,0541 |

Desglose MMLU destacado del original (el autor solo publica parcialmente el del modelo Heretic): professional_law 76,43 %, moral_scenarios 83,03 %, high_school_psychology 96,67 %, elementary_mathematics 94,02 %, high_school_mathematics 54,33 %, virology 50,56 %, college_chemistry 55,32 %, global_facts 60,78 %. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 62,6 GB solo de pesos, más overhead de activaciones y KV cache; se recomienda 80 GB o más.
- VRAM en cuantización de 8 bits: alrededor de 32-35 GB; en 4 bits, alrededor de 17-20 GB (estimación por tamaño, no confirmada por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o multi-GPU con 2×RTX 4090 (24 GB) en tensor parallel para FP16.
- Consumer GPU: en 4 bits podría caber en una RTX 4090 (24 GB) o RTX 3090, con margen ajustado; en FP16 no cabe en ninguna consumer actual.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servidor; llama.cpp/Ollama requerirían convertir a GGUF, no publicado en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|---|
| pitcany/gemma-4-31B-it-uncensored-heretic | 31,27B | no disponible | 85,90 % | apache-2.0 (enlace a Gemma 4) | Sí | Abliterado con Heretic/ARA |
| google/gemma-4-31B-it | 31,27B | no disponible | 86,44 % | Gemma 4 license | Sí | Modelo base, rechazos 99/100 |
| Otras variantes heretic/abliterated de Gemma | no disponible | no disponible | no disponible | variable | variable | Ecosistema llmfan46/Heretic |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoría (31B multimodal) a partir de la información proporcionada.

## Limitaciones y advertencias

- La ablación puede degradar sutilmente la calidad en tareas sensibles: la caída de MMLU es pequeña (-0,54 puntos), pero el desglose completo del modelo Heretic no se publica.
- Riesgo de alucinación: inherente al modelo base; la ablación no lo corrige y puede aumentar respuestas confiadas en dominios donde el original rechazaba por incertidumbre.
- Sesgos: no se documentan evaluaciones de sesgo; el proceso de decensurado puede amplificar respuestas estereotipadas o dañinas.
- Idiomas: no se declaran; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Licencia: se declara apache-2.0, pero license_link remite a los términos de Gemma 4 de Google, que imponen restricciones de uso comercial y de redistribución; verificar antes de producción.
- Contexto: no se especifica la longitud de ventana; no asumir valores del Gemma 4 base sin confirmación.
- Tool calling y agentes: no confirmados en esta variante; probar antes de integrar en pipelines.
- Repo sin descargas ni likes y con aviso del autor sobre límite de almacenamiento: riesgo de que el modelo se elimine o no reciba mantenimiento.
- Uso responsable: al reducir rechazos, requiere guardarraíles externos si se despliega en aplicaciones de cara al público.

## Enlaces

- Hugging Face: https://huggingface.co/pitcany/gemma-4-31B-it-uncensored-heretic
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Pull request ARA: https://github.com/p-e-w/heretic/pull/211
- Ko-fi del autor del ecosistema: https://ko-fi.com/llmfan46
- Patreon: https://patreon.com/LLMfan46
