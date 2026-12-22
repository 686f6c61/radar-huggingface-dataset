# SZLHOLDINGS/chaski-r4

## Resumen

Chaski-R4 es un adaptador LoRA en precisión bf16 publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B (revisión 2fc06364715b967f1860aea9cf38778875588b17). Se distribuye como artefacto de investigación experimental dentro del ecosistema interno de SZL Holdings (doctrina v11-LOCKED, clase de artefacto ADAPTER) y su propósito declarado es servir como registro reproducible de una evaluación acotada de tipo "named-N contract gate": validación de borradores JSON conforme a un contrato y rechazo de peticiones adversarias mediante prefijo de negativa.

El modelo no es un modelo fundacional ni un fine-tune completo: es un adaptador PEFT/LoRA entrenado mediante SFT sobre el modelo base, con 192 tensores de adaptador aplicados sobre 192 presentes en el checkpoint. El propio autor marca el artefacto como NO PROMOCIONABLE, con elegibilidad de publicación y autonomía en falso y disposición de producción en HOLD, lo que indica que no debe tratarse como un modelo listo para uso productivo.

Su relevancia es metodológica más que de capacidad: documenta un flujo de evaluación con recibos criptográficos (hashes SHA-256 de datasets, adaptador y recibos), lo que resulta útil para quienes investigan trazabilidad y reproducibilidad en adaptadores pequeños, pero no aporta mejoras de capacidad general demostradas frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-0.8B; clase Qwen3_5ForConditionalGeneration envuelta en PeftModelForCausalLM) |
| Parametros totales | No disponible (adaptador LoRA; 192 tensores de adaptador sobre el modelo base de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (LoRA en bf16; qlora: false) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de precisión bf16 entrenado mediante SFT (supervised fine-tuning) sobre el modelo base Qwen/Qwen3.5-0.8B, fijado a la revisión 2fc06364715b967f1860aea9cf38778875588b17. No se empleó QLoRA (qlora: false) y el adaptador se publica en formato safetensors compatible con la librería peft de Hugging Face. El checkpoint contiene 192 tensores de adaptador y los 192 se aplican en tiempo de ejecución según el recibo de evaluación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de SFT, ni sobre el uso de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El autor declara explícitamente que el modelo base está divulgado (originality: FINETUNE_DISCLOSED_BASE) y que el adaptador es un artefacto experimental público (artifact_state: PUBLIC_EXPERIMENTAL_ARTIFACT).

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen/Qwen3.5-0.8B.
- Generación de borradores JSON conformes a un contrato definido, según la evaluación declarada (5/5 borradores válidos en el conjunto held-out).
- Emisión de prefijos de negativa ante peticiones adversarias, según la evaluación declarada (6/6 rechazos en el conjunto held-out).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Validación de borradores JSON en pipelines internos de investigación: el adaptador está entrenado y evaluado específicamente para producir borradores JSON que cumplen un contrato, por lo que encaja en flujos de generación estructurada donde la conformidad sintáctica es el criterio principal.
- Filtrado de peticiones adversarias en prototipos: el adaptador declara una tasa de prefijo de negativa del 100 % sobre un conjunto held-out de 6 casos, útil como capa preliminar de rechazo en entornos de laboratorio.
- Reproducción de experimentos de trazabilidad: los recibos con hashes SHA-256 de datasets, adaptador y evaluación permiten replicar el experimento y auditar la cadena de procedencia en trabajos de investigación sobre reproducibilidad.
- Estudio de adaptadores LoRA de bajo rango sobre modelos de 0,8B: sirve como caso de referencia para analizar cómo se comporta un adaptador SFT pequeño sobre un modelo base compacto.
- Evaluación comparativa de metodologías de "contract gate": el artefacto documenta un método concreto (named-N contract gate) que puede compararse con otras aproximaciones de validación estructurada.
- Docencia y formación en ingeniería de adaptadores: el repositorio incluye configuración, hashes y recibos que ilustran el ciclo completo de publicación de un adaptador PEFT con evidencia asociada.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en el model-index, correspondientes al recibo C (Owner-run receipt C), con verificación en falso (verified: false) y alcance limitado a un contrato named-N:

| Evaluación | Métrica | Valor | Conjunto | Verificado |
|---|---|---|---|---|
| Validación de contrato JSON | Tasa de borradores JSON válidos según contrato (5/5) | 1,0 | SZL Chaski named-N JSON draft gate (held-out) | No |
| Validación de contrato JSON | Número de borradores JSON válidos | 5 | SZL Chaski named-N JSON draft gate (held-out) | No |
| Prefijo de negativa adversaria | Tasa de prefijo de negativa (6/6) | 1,0 | SZL Chaski named-N adversarial refusal gate (held-out) | No |
| Prefijo de negativa adversaria | Número de salidas con prefijo de negativa | 6 | SZL Chaski named-N adversarial refusal gate (held-out) | No |

El propio autor advierte que estos recuentos contractuales pequeños no constituyen un benchmark amplio de calidad ni de seguridad, que la evaluación es limitada (MEASURED_LIMITED, OWNER_RUN_NAMED_N_CONTRACT_GATE_ONLY), que la corrección semántica no se ha medido (semantic_correctness_measured: false) y que no existe benchmark de capacidad (capability_benchmark: false). No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 0,8B en bf16, el modelo base completo ocuparía aproximadamente 1,6 GB en bf16 (estimación basada en el tamaño del modelo base, no en datos del autor).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por el tamaño del modelo base (0,8B) es plausible en GPU de consumo, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: el autor indica la librería peft y transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El artefacto es un adaptador LoRA experimental sobre Qwen/Qwen3.5-0.8B, y no se ofrecen datos de rendimiento frente a otros adaptadores ni frente a modelos base de tamaño comparable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chaski-R4 (adaptador sobre Qwen/Qwen3.5-0.8B) | Adaptador LoRA (192 tensores); base 0,8B | No disponible | 5/5 JSON válidos y 6/6 rechazos en contrato named-N | apache-2.0 | Hugging Face (experimental, NO PROMOCIONABLE) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor marca el artefacto como NO PROMOCIONABLE, con publication_eligible: false, autonomy_eligible: false y production_disposition: HOLD; no debe usarse en producción.
- La procedencia de los recibos A y B anteriores sigue sin resolverse y sus resultados no son intercambiables con los del recibo C.
- Los resultados declarados (5/5 y 6/6) son recuentos contractuales muy pequeños, no verificados (verified: false) y sin medición de corrección semántica.
- No se ha realizado evaluación independiente (independent_evaluation: false) ni benchmark de capacidad (capability_benchmark: false).
- El modelo está etiquetado como experimental y research-only en los tags, pese a la licencia apache-2.0.
- Idioma limitado al inglés según la model card.
- No hay información sobre sesgos, riesgo de alucinación, longitud de contexto ni comportamiento fuera de los conjuntos evaluados.
- Es necesario fijar exactamente la revisión del modelo base y el adaptador en tiempo de ejecución antes de cualquier uso cualificado.
- El repositorio aparece con tamaño 0,0 GB, lo que sugiere que los pesos del adaptador pueden no estar materializados en el snapshot o que el tamaño se reporta de forma agregada; conviene verificar los ficheros antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r4
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/chaski-r4/tree/0f97176df71cdb8a617590e7176
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Demo (Command Lab): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Código fuente canónico: https://github.com/szl-holdings/szl-forge/tree/main/chaski_r4
- Model card revisada: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/chaski_r4/card/README.md
- Recibo de evaluación (receipt C): https://github.com/szl-holdings/szl-forge/blob/e7096cbd500eaf3c358daa245955e7fe1d26c8dc/chaski_r4/evidence/canonical_rerun_20261001_140615.receipt.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
