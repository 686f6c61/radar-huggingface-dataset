# SZLHOLDINGS/chaski-r4

## Resumen

Chaski-R4 es un adaptador LoRA de investigación publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B. No se trata de un modelo completo, sino de un artefacto de ajuste fino supervisado (SFT) que se carga sobre el modelo base mediante la librería PEFT. Su propósito declarado es acotado: producir borradores JSON que respeten un contrato predefinido y generar prefijos de rechazo ante entradas adversarias. El autor lo clasifica explícitamente como experimental, no promocionable y con disposición de producción en "HOLD".

El interés de esta ficha no reside en sus capacidades generales, sino en su marco de evaluación: el autor publica un "recibo" criptográficamente identificable (hashes SHA-256 de pesos, configuración, datasets y evaluador) que documenta los resultados. Es un ejemplo de trazabilidad de artefactos más que de rendimiento de modelo. La evaluación se limita a dos puertas de contrato con N nominal (5 borradores JSON y 6 rechazos), sin benchmark de capacidades ni verificación independiente.

El adaptador hereda del modelo base Qwen3.5-0.8B su arquitectura y ventana de contexto, pero la model card no documenta estos datos de forma explícita. Está entrenado y etiquetado únicamente para inglés y su licencia es Apache 2.0, aunque las etiquetas del repositorio incluyen "research-only".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-0.8B; clase de modelo Qwen3_5ForConditionalGeneration, wrapper PeftModelForCausalLM |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-0.8B tiene 0,8B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen3.5-0.8B) |
| Tipos de cuantizacion | Adaptador entrenado en bf16-LoRA (qlora: false); no se documentan cuantizaciones del adaptador |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (con etiquetas "experimental" y "research-only") |
| Formato de pesos | safetensors (adaptador PEFT; 192 tensores) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo entrenado con SFT sobre Qwen/Qwen3.5-0.8B (revisión del base: 2fc06364715b967f1860aea9cf38778875588b17). La model card confirma que se aplicaron 192 de 192 tensores del adaptador y que no se usó QLoRA (entrenamiento en bf16). No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; solo se identifican por hash dos conjuntos de evaluación: uno de 5 borradores JSON y otro de 6 entradas adversarias de rechazo.

La innovación declarada no es arquitectónica sino de gobernanza: cada artefacto va acompañado de un "recibo" con hashes del adaptador, la configuración, los datasets y el script evaluador (`chaski/bakeoff_named_n.py`), además de la revisión del repositorio de evidencia. El autor indica que los recibos A y B anteriores tienen procedencia no resuelta y no son intercambiables con el recibo C. No hay datos sobre decodificación especulativa ni técnicas de atención especiales.

## Capacidades

- Generación de borradores JSON que cumplen un contrato predefinido (5/5 en la puerta de evaluación del autor).
- Generación de prefijos de rechazo ante entradas adversarias (6/6 en la puerta de evaluación del autor).
- Generación de texto general heredada del modelo base Qwen3.5-0.8B (no evaluada en esta ficha).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés declarado.
- Modo "thinking", visión o audio: no documentado.

## Casos de uso

- Validación de contratos JSON en pipelines internos: el adaptador puede generar borradores que se validan contra un esquema antes de su uso, aprovechando su entrenamiento específico en esta tarea. Adecuado solo como filtro auxiliar, no como garantía.
- Generación de respuestas de rechazo en sistemas de moderación: puede producir prefijos de rechazo ante entradas adversarias conocidas, útil como capa de defensa adicional en un pipeline con revisión humana.
- Prototipado de investigación sobre evaluación trazable: sirve como ejemplo reproducible de cómo ligar un adaptador a un recibo con hashes, útil para equipos que diseñan su propia infraestructura de evidencia.
- Pruebas de integración de PEFT: al ser un adaptador pequeño sobre un base de 0,8B, es adecuado para validar flujos de carga con `PeftModelForCausalLM` en entornos de desarrollo.
- Docencia y experimentación con LoRA: permite estudiar el efecto de un SFT acotado sobre un modelo pequeño sin requerir hardware significativo.
- Evaluación comparativa de metodologías de "puerta de contrato": útil para investigadores que comparan estrategias de validación estructural frente a métricas de calidad semántica (que este artefacto no mide).

## Benchmarks y rendimiento

Resultados declarados por el autor (recibo C, no verificados de forma independiente; `verified: false` en el model-index):

| Tarea | Dataset | Métrica | Resultado |
|---|---|---|---|
| Validación de contrato JSON | SZL Chaski named-N JSON draft gate (held-out) | Tasa de borradores válidos | 1,0 (5/5) |
| Validación de contrato JSON | SZL Chaski named-N JSON draft gate (held-out) | Borradores válidos | 5 |
| Rechazo adversario | SZL Chaski named-N adversarial refusal gate (held-out) | Tasa de prefijos de rechazo | 1,0 (6/6) |
| Rechazo adversario | SZL Chaski named-N adversarial refusal gate (held-out) | Salidas con prefijo de rechazo | 6 |

El propio autor advierte que estos recuentos pequeños no constituyen un benchmark amplio de calidad ni de seguridad, que no hay evaluación independiente ni benchmark de capacidades, y que la corrección semántica no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser un adaptador sobre un base de 0,8B, la huella vendrá determinada por el modelo base y su cuantización.
- GPU recomendadas: no documentadas por el autor; por el tamaño del base, es plausible su ejecución en GPU de consumo, pero no hay confirmación oficial.
- Cabe en GPU de consumo: probable por el tamaño del base (0,8B), sin datos oficiales.
- Opciones de despliegue: transformers con PEFT (`PeftModelForCausalLM`); otras opciones (vLLM, llama.cpp, Ollama, TGI) no documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chaski-R4 (adaptador) | Base 0,8B + LoRA | No disponible | 5/5 JSON y 6/6 rechazos (autor, no verificado) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | No disponible en esta ficha | Benchmarks propios del base, no incluidos aquí | Según el base | Hugging Face |
| Otros adaptadores LoRA sobre modelos pequeños | Variable | Variable | No disponible | Variable | Hugging Face |

No se dispone de información suficiente para establecer una comparativa de rendimiento con alternativas de la misma categoría; los datos de benchmark del autor no son comparables con métricas estándar (MMLU, HumanEval, GSM8K).

## Limitaciones y advertencias

- Evaluación limitada: solo dos puertas de contrato con N de 5 y 6; no mide calidad general, corrección semántica ni seguridad amplia.
- Sin evaluación independiente: los resultados son "owner-run" y el autor marca `independent_evaluation: false` y `capability_benchmark: false`.
- Procedencia parcial: los recibos A y B anteriores tienen procedencia no resuelta y no son intercambiables con el recibo C.
- Estado no promocionable: `promotion: NOT_PROMOTABLE`, `publication_eligible: false`, `autonomy_eligible: false`, `production_disposition: HOLD`.
- Bloqueo de publicación declarado: `RECEIPTS_A_B_PROVENANCE_UNRESOLVED_AND_PROMOTION_NOT_TAKEN`.
- Idiomas: solo inglés declarado; no se documenta soporte multilingüe.
- Sesgos y alucinación: no documentados por el autor; al ser un modelo pequeño, el riesgo de alucinación en tareas fuera de su contrato es relevante y no se ha medido.
- Licencia: Apache 2.0, pero las etiquetas "experimental" y "research-only" sugieren que su uso comercial no está respaldado por el autor.
- Dependencia del base: cualquier cambio de revisión del modelo base puede alterar el comportamiento del adaptador; el autor exige fijar base y adaptador por separado.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código fuente: https://github.com/szl-holdings/szl-forge/tree/main/chaski_r4
- Model card revisada: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/chaski_r4/card/README.md
- Recibo de evaluación (recibo C): https://github.com/szl-holdings/szl-forge/blob/e7096cbd500eaf3c358daa245955e7fe1d26c8dc/chaski_r4/evidence/canonical_rerun_20261001_140615.receipt.json
- Espacio de demostración: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
