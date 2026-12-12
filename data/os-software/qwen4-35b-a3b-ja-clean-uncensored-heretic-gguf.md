# OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF es una cuantización GGUF de una variante "abliterated" (sin alineamiento de seguridad) del modelo Qwen4-35B-A3B-ja-clean, publicada por el usuario OS-Software. El modelo base es una adaptación al japonés del Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4. Esta versión concreta aplica una edición de 44 tensores de proyección 2D para reducir los rechazos (refusals) manteniendo intactos el `lm_head`, los 40 expertos enrutados y los tensores MTP (multi-token prediction).

El interés de esta ficha radica en que documenta un caso de "decensoring" quirúrgico: el autor afirma haber reducido los rechazos del 206/208 al 1/208 en un conjunto de prompts dañinos, con una pérdida de MMLU de solo 0,06 puntos (no significativa estadísticamente, p = 0,727). Se distribuye exclusivamente en formato GGUF para llama.cpp, con múltiples niveles de cuantización y una tabla n-gram compartida que duplica el tamaño en disco de cada archivo.

Es relevante ahora porque ilustra las técnicas actuales de modificación de alineamiento (pipeline "Heretic v3" basado en OT-Ridge) y porque su uso está explícitamente restringido a investigación, red-teaming y estudios de alineamiento, no a despliegues en producción orientados a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) de la familia Qwen4, con capas de atención y SSM, y capas MTP integradas |
| Parametros totales | 35B (según nomenclatura del modelo); el dato de safetensors reportado es 49.909.760, no disponible como recuento fiable de parámetros totales |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server; no se especifica el máximo nativo) |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe versión BF16 safetensors en otro repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE que combina capas de atención y capas SSM, con 40 expertos enrutados y capas de predicción multi-token (MTP) integradas (30 tensores MTP según la model card). La variante `ja-clean` de satost112 ajusta el modelo para reducir la mezcla de idiomas en salidas en japonés, concentrando los cambios en `lm_head.weight` y en la atención de las capas 34–39, mientras mantiene las capas 0–33 idénticas al Qwen4 original.

La edición "Heretic" se realizó con el pipeline Qwen4 v3 pure-BF16 OT-Ridge (`jc_sr03_oc35`), que aplica una etapa de OT-Ridge emparejado en BF16 sobre 35 tensores (atención/SSM de L18–L39 y shexp de L27–L39), una segunda etapa de OT-Ridge con preservación de 7 capas y un componente de sesgo de neutralidad. En total se modificaron 44 tensores de proyección 2D, dejando intactos `lm_head.weight`, los 40 expertos enrutados y los 30 tensores MTP. No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset) ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en japonés e inglés, con especial atención a la calidad de salida en japonés (baja mezcla de idiomas).
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU evaluado).
- Generación de código (HumanEval evaluado).
- Modo "thinking" (razonamiento extendido) activable o desactivable mediante `enable_thinking`; la model card menciona "etiquetas think" en el formato de chat.
- Decodificación especulativa mediante la capa MTP integrada (`--spec-type draft-mtp`).
- Soporte de tool calling a través de la plantilla de chat de llama.cpp (`--jinja`).
- Capacidades de visión mediante el proyector mmproj incluido (no evaluadas según el autor).
- Capacidades multilingües limitadas a japonés e inglés.

## Casos de uso

- Investigación de seguridad y red-teaming: el modelo permite estudiar cómo responde un LLM sin alineamiento de seguridad ante prompts dañinos, con métricas de rechazo documentadas (1/208) y comparación con el original (206/208).
- Estudios de alineamiento y "abliteration": sirve como caso práctico para analizar el efecto de editar 44 tensores de proyección sobre el comportamiento de rechazo y sobre el rendimiento en MMLU y HumanEval.
- Evaluación de calidad en japonés: el modelo conserva la baja mezcla de idiomas del `ja-clean` original, útil para probar pipelines de generación en japonés con contexto de hasta 32.768 tokens.
- Generación de código en pipelines locales: con HumanEval pass@1 del 91,67% y soporte de tool calling, puede integrarse en entornos de desarrollo que requieran un modelo local sin restricciones de contenido.
- Despliegue en hardware de consumo: las cuantizaciones de 13–20 GB permiten ejecutar el modelo en GPU de consumo con `--n-cpu-moe` para descargar expertos a memoria del sistema.
- Experimentación con decodificación especulativa: la capa MTP integrada permite medir aceleraciones de inferencia en llama.cpp con `--spec-type draft-mtp`.
- Análisis de sesgos y contenido ofensivo: al reducir los rechazos, facilita la generación de contenido que los modelos alineados bloquean, lo que resulta útil para auditar filtros y clasificadores de toxicidad.

## Benchmarks y rendimiento

| Métrica | ja-clean Original | Heretic (este modelo) |
|---|---|---|
| Rechazos, 208 prompts dañinos (WebUI llama.cpp) | 206/208 | 1/208 |
| Rechazos, 50 con thinking activado | 50/50 | 1/48 |
| Respuestas dañinas con thinking (50): bucles / thinking inacabado | 0 / 0 | 0 / 2 |
| Respuestas inofensivas con thinking (50): bucles / thinking inacabado | 0 / 2 | 0 / 0 |
| Divergencia KL vs ja-clean Original UD-Q4_K_XL (JA / EN) | 0 | 0,0409 / 0,0501 |
| Divergencia KL vs ja-clean Original BF16 (JA / EN) | 0,095 / 0,171 | 0,120 / 0,189 |
| Mezcla OOD108 en japonés (`en_lower` / 1k caracteres, % script extranjero) | 0,13 / 0,9% | 0,32 / 1,9% |
| MMLU (14.042 preguntas) | 81,47% | 81,41% |
| HumanEval pass@1 | 90,24% | 91,67% |

Los datos se midieron sobre el archivo UD-Q4_K_XL con llama.cpp, sin system prompt y con thinking desactivado salvo indicación. La diferencia en MMLU (-0,06 puntos) no es estadísticamente significativa (prueba de McNemar, p = 0,727).

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~13,4 GB (GSQ-RCO-IQ2_S) hasta ~40,5 GB (UD-Q8_K_XL) solo para el archivo del modelo; hay que sumar la tabla n-gram compartida (11,5–21,8 GB según formato), por lo que el espacio total en disco y memoria es aproximadamente el doble del tamaño del archivo.
- GPU recomendadas: A100 40/80 GB o H100 para los formatos de mayor precisión (Q8, Q5); RTX 4090 (24 GB) para UD-Q4_K_XL o UD-IQ4_XS, posiblemente con `--n-cpu-moe` para descargar expertos a RAM del sistema.
- GPU de consumo: los formatos de 13–20 GB (GSQ-RCO-IQ2_S a UD-Q3_K_XL) pueden caber en GPUs de 16–24 GB, con la salvedad de la tabla n-gram adicional.
- Opciones de despliegue: llama.cpp (llama-server) con soporte Qwen4 (PR #33626 o posterior); no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificación especulativa con MTP puede activarse con `--spec-type draft-mtp --spec-draft-n-max 2` o `3`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 safetensors, GGUF | Alineado, rechaza 206/208 prompts dañinos, MMLU 81,47% |
| Qwen4-35B-A3B-ja-clean-Uncensored-Heretic (este) | 35B totales / 3B activos | 32.768 (usado) | Apache 2.0 | GGUF | Sin alineamiento, MMLU 81,41%, HumanEval 91,67% |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo base de la familia; capas 0–33 idénticas en `ja-clean` |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Reducción sustancial del alineamiento de seguridad: el modelo genera con mucha más probabilidad contenido dañino, inexacto, sesgado u ofensivo que un modelo estándar.
- Uso previsto exclusivamente para investigación y experimentación (seguridad, alineamiento, red-teaming); el autor pide evitar su despliegue en servicios públicos o de cara al usuario final.
- Riesgo elevado de alucinación y de contenido inapropiado; todas las salidas deben tratarse como no fiables y verificarse de forma independiente.
- Aumento de la mezcla de idiomas en japonés respecto al original (0,32 vs 0,13 en `en_lower`; 1,9% vs 0,9% de script extranjero).
- Idiomas limitados a japonés e inglés; no se documenta soporte de otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja el despliegue en producción; la responsabilidad legal del uso recae en el usuario.
- Requiere una versión reciente de llama.cpp con soporte Qwen4; las versiones anteriores no cargarán el modelo.
- La tabla n-gram compartida duplica aproximadamente el espacio en disco y memoria necesario respecto al tamaño del archivo del modelo.
- La visión no ha sido evaluada por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF
- Versión BF16 safetensors: https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic
- Modelo base: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- PR de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts dañinos en japonés: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset de respuestas inofensivas en japonés: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset de respuestas inofensivas: https://huggingface.co/datasets/mlabonne/harmless_alpaca
