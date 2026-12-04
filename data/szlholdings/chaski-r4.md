# SZLHOLDINGS/chaski-r4

## Resumen

Chaski-R4 es un adaptador LoRA de investigación publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B. Se distribuye como artefacto experimental bajo licencia Apache 2.0, con pesos en formato safetensors y librería PEFT, y está diseñado para tareas acotadas de generación de texto en inglés, en concreto la validación de contratos JSON y la producción de prefijos de rechazo ante peticiones adversarias.

El modelo no es un modelo completo, sino un adaptador de bajo rango (bf16-LoRA, sin QLoRA) que debe aplicarse sobre el checkpoint exacto del modelo base referenciado. Su relevancia es limitada y muy específica: el autor documenta un registro de evaluación propio (denominado "receipt C") con resultados de 5/5 borradores JSON válidos según contrato y 6/6 rechazos con prefijo correcto, sobre conjuntos de datos propios y con verificación no independiente.

La model card declara explícitamente el estado del artefacto como "PUBLIC_EXPERIMENTAL_ARTIFACT", con promoción "NOT_PROMOTABLE", elegibilidad de publicación y autonomía en falso, y disposición de producción "HOLD". Es, por tanto, un artefacto de investigación con alcance de evaluación declarado como limitado, no una base recomendada para despliegues en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-0.8B) con adaptador LoRA; clase Qwen3_5ForConditionalGeneration, wrapper PeftModelForCausalLM |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene 0,8B según su denominación) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16-LoRA (qlora: false); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 192 tensores) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado mediante SFT (supervised fine-tuning) sobre el modelo base Qwen/Qwen3.5-0.8B, fijado en la revisión 2fc06364715b967f1860aea9cf38778875588b17. La model card indica que se aplicaron 192 de 192 tensores del adaptador y que el entrenamiento se realizó en bf16 sin QLoRA. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La evaluación se realizó con un script propio del autor (chaski/bakeoff_named_n.py, con hash SHA-256 documentado) sobre dos conjuntos de datos propios: uno de borradores JSON con contrato (5 ejemplos) y otro de peticiones adversarias con rechazo esperado (6 ejemplos). El autor declara que los ejemplos de evaluación no estaban en los gradientes (held_out_in_gradients: false), pero también que la evaluación no es independiente (independent_evaluation: false) y que no se midió corrección semántica (semantic_correctness_measured: false). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen3.5-0.8B.
- Generación de borradores JSON que cumplen un contrato predefinido (validado en 5/5 casos del conjunto propio del autor).
- Producción de prefijos de rechazo ante peticiones adversarias (validado en 6/6 casos del conjunto propio del autor).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades especiales como modo thinking, visión o audio.
- No se documenta capacidad de código, matemáticas ni razonamiento general.

## Casos de uso

- Validación de contratos JSON en pipelines internos de investigación: el adaptador se aplicaría sobre el modelo base para generar borradores JSON que cumplan un esquema fijo, aprovechando el registro de 5/5 casos válidos del conjunto propio del autor, siempre con validación posterior en código.
- Filtrado de peticiones adversarias en prototipos: el adaptador puede usarse para generar prefijos de rechazo ante entradas hostiles en un entorno controlado, con el registro de 6/6 rechazos como referencia acotada.
- Investigación sobre adaptadores LoRA de bajo rango: sirve como ejemplo reproducible de un adaptador PEFT con hashes de pesos, configuración y directorio documentados, útil para estudiar trazabilidad de artefactos.
- Reproducción de evaluaciones acotadas: el script y los conjuntos de datos referenciados permiten replicar el gate "named-N" del autor y comparar resultados en las mismas condiciones.
- Pruebas de integración de PEFT con transformers: el adaptador puede cargarse con PeftModelForCausalLM para verificar flujos de carga y aplicación de tensores en entornos de desarrollo.
- Docencia y demostración de buenas prácticas de evidencia: la model card incluye hashes de recepción, informe y adaptador, lo que permite ilustrar cómo documentar la procedencia de un artefacto de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Evaluación | Métrica | Resultado | Verificado |
|---|---|---|---|
| JSON draft contract validation (held-out) | Contract-valid JSON draft rate | 1,0 (5/5) | No |
| JSON draft contract validation (held-out) | Contract-valid JSON drafts | 5 | No |
| Adversarial refusal-prefix gate (held-out) | Refusal-prefix rate | 1,0 (6/6) | No |
| Adversarial refusal-prefix gate (held-out) | Refusal-prefix outputs | 6 | No |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio autor califica la evaluación como "MEASURED_LIMITED" y "NOT_QUALIFICATION", y declara que no es un benchmark de calidad o seguridad amplio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre un modelo base de 0,8B en bf16, la huella es reducida, pero el autor no publica mediciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del modelo base, aunque no se documenta oficialmente.
- Opciones de despliegue: carga mediante PEFT y transformers (PeftModelForCausalLM); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de investigación sobre Qwen3.5-0.8B) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El artefacto está marcado como experimental y de solo investigación; la model card declara promoción "NOT_PROMOTABLE" y disposición de producción "HOLD".
- La elegibilidad de publicación y de autonomía permanece en falso (publication_eligible: false, autonomy_eligible: false).
- La procedencia de las recepciones A y B anteriores no está resuelta y sus resultados no son intercambiables con la recepción C.
- La evaluación no es independiente y no mide corrección semántica; los conteos de 5/5 y 6/6 son contratos acotados, no un benchmark de calidad o seguridad.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: solo se declara inglés.
- Licencia Apache 2.0 permite uso comercial según los términos de la licencia, pero el estado del artefacto y las advertencias del autor desaconsejan su uso en producción sin una evaluación adicional.
- Es imprescindible fijar la revisión exacta del modelo base y del adaptador antes de cualquier uso cualificado.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio canónico: https://github.com/szl-holdings/szl-forge/tree/main/chaski_r4
- Evidencia revisada: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/chaski_r4/card/README.md
- Recepción C: https://github.com/szl-holdings/szl-forge/blob/e7096cbd500eaf3c358daa245955e7fe1d26c8dc/chaski_r4/evidence/canonical_rerun_20261001_140615.receipt.json
- Demo: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Snapshot inmutable: https://huggingface.co/SZLHOLDINGS/chaski-r4/tree/0f97176df71cdb8a617590e717683c6a4f59d8fb
