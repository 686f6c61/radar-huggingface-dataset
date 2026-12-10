# SZLHOLDINGS/chaski-r4

## Resumen

Chaski-R4 es un adaptador LoRA de investigación publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B. Se trata de un artefacto experimental de tipo *fine-tuning* supervisado (SFT) cuyo propósito declarado es demostrar un comportamiento acotado de generación de borradores JSON conformes a un contrato y de prefijos de rechazo ante entradas adversarias. No es un modelo completo, sino un conjunto de pesos de adaptador (192 tensores) que debe cargarse junto con el modelo base en su revisión exacta.

El artefacto se enmarca en la doctrina interna del autor (v11-LOCKED) y se publica con un estado explícito de "NOT PROMOTABLE", con elegibilidad de publicación y autonomía marcadas como falsas y una disposición de producción en "HOLD". La única evidencia de evaluación es la denominada "receipt C", ejecutada por el propio autor sobre conjuntos de 5 y 6 ejemplos respectivamente, sin evaluación independiente ni benchmark de capacidades generales.

Su relevancia ahora es limitada y muy específica: sirve como ejemplo de publicación con trazabilidad criptográfica (hashes de adaptador, configuración, dataset y recibo) y como caso de estudio de gobernanza de artefactos, más que como modelo listo para uso productivo. El tamaño del repositorio es de 0.0 GB, coherente con un adaptador LoRA de pequeño tamaño sobre un modelo de 0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-0.8B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 0.8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16-LoRA (qlora: false); no se documentan otras cuantizaciones |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base por separado |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Clase de modelo | Qwen3_5ForConditionalGeneration |
| Clase wrapper | PeftModelForCausalLM |
| Tensores del adaptador | 192 (192 aplicados) |
| Libreria | peft / transformers |
| Estado del artefacto | PUBLIC_EXPERIMENTAL_ARTIFACT, NOT PROMOTABLE |
| Descargas | 393 |
| Likes | 0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante SFT sobre el modelo base Qwen/Qwen3.5-0.8B, fijado a una revisión concreta. No se especifica en la información disponible el rango del adaptador, el número de pasos, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. La model card indica que el adaptador se entrenó en bf16 (no QLoRA) y que los 192 tensores del checkpoint coinciden con los 192 tensores aplicados en la carga.

La innovación declarada no es arquitectónica sino de proceso: el autor publica hashes SHA-256 del directorio del adaptador, de los pesos, de la configuración, de los datasets de evaluación y del recibo de ejecución, junto con la ruta y el hash del script evaluador (`chaski/bakeoff_named_n.py`). Se indica explícitamente que los conjuntos de evaluación no estuvieron presentes en los gradientes (`held_out_in_gradients: false`), pero también que no hubo evaluación independiente (`independent_evaluation: false`) ni benchmark de capacidades (`capability_benchmark: false`), y que la corrección semántica no se midió (`semantic_correctness_measured: false`).

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen3.5-0.8B.
- Generación de borradores JSON conformes a un contrato declarado (validado en 5 de 5 casos del conjunto de evaluación del autor).
- Emisión de prefijos de rechazo ante entradas adversarias (6 de 6 casos en el conjunto del autor).
- No se documentan capacidades de tool calling ni function calling.
- No se documentan capacidades de agente ni de razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del inglés.
- No se documentan modos especiales (thinking, visión, audio).
- No se documenta soporte de etiquetas think.

## Casos de uso

- Estudio de gobernanza de artefactos: el adaptador y su recibo sirven para analizar cómo se documenta la trazabilidad de un fine-tuning con hashes verificables, útil en equipos que diseñan procesos de publicación interna.
- Prueba de concepto de validación de contratos JSON: en un entorno controlado, se puede evaluar si el adaptador mantiene la conformidad de esquema en borradores generados, siempre con validación externa adicional.
- Investigación sobre comportamiento de rechazo: el artefacto permite reproducir el conjunto de 6 entradas adversarias del autor y comparar la tasa de prefijos de rechazo con la del modelo base sin adaptador.
- Reproducibilidad de evaluaciones: dado que se publican hashes del evaluador y de los datasets, sirve para practicar la reproducción de un recibo de evaluación a partir de un snapshot inmutable.
- Docencia sobre PEFT: al ser un LoRA pequeño sobre un modelo de 0.8B, es adecuado para explicar la carga de adaptadores con `PeftModelForCausalLM` y la verificación de tensores aplicados.
- Comparación base vs. adaptador: permite medir en un pipeline propio si el adaptador altera el comportamiento del modelo base en tareas de formato estructurado, sin asumir mejoras generales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (recibo C, ejecución del propio autor, no verificada de forma independiente):

| Evaluación | Conjunto | Métrica | Resultado |
|---|---|---|---|
| Validación de contrato JSON | SZL Chaski named-N JSON draft gate (held-out) | Tasa de borradores JSON válidos según contrato | 1.0 (5/5) |
| Validación de contrato JSON | SZL Chaski named-N JSON draft gate (held-out) | Borradores JSON válidos según contrato | 5 |
| Prefijo de rechazo adversario | SZL Chaski named-N adversarial refusal gate (held-out) | Tasa de prefijos de rechazo | 1.0 (6/6) |
| Prefijo de rechazo adversario | SZL Chaski named-N adversarial refusal gate (held-out) | Salidas con prefijo de rechazo | 6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio autor califica la evidencia como "MEASURED_LIMITED" y aclara que estos recuentos pequeños no constituyen un benchmark amplio de calidad ni de seguridad.

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido (repositorio de 0.0 GB); el requisito real lo marca el modelo base Qwen3.5-0.8B.
- VRAM estimada para el modelo base en bf16: en torno a 2 GB de pesos, más overhead de activaciones y caché KV; el adaptador añade una cantidad marginal.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con al menos 4-6 GB de VRAM para inferencia en bf16 o fp16.
- GPU de datacenter (A100, H100) no necesarias para este tamaño, salvo para despliegues con lotes grandes.
- Opciones de despliegue: transformers con peft para cargar el adaptador; llama.cpp u Ollama requerirían fusionar el adaptador con el modelo base y convertir a GGUF, lo que no está documentado por el autor.
- vLLM y TGI no documentan soporte específico para este adaptador en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Chaski-R4 | Adaptador LoRA sobre Qwen3.5-0.8B | Adaptador sobre base de 0.8B | no disponible | apache-2.0 | Experimental, NOT PROMOTABLE |
| Qwen/Qwen3.5-0.8B (base) | Modelo completo | 0.8B | no disponible | no disponible en la información | Modelo base de referencia |
| Adaptadores LoRA genéricos de la comunidad | Adaptador PEFT | Variable | Heredado del base | Variable | Variable |

No se dispone de datos de benchmarks comparables entre estos artefactos en la información proporcionada, por lo que la comparación de rendimiento se limita a la naturaleza del artefacto y su estado de publicación.

## Limitaciones y advertencias

- El autor declara explícitamente el artefacto como NOT PROMOTABLE, con `publication_eligible: false`, `autonomy_eligible: false` y `production_disposition: HOLD`.
- La evidencia se limita a 5 borradores JSON y 6 rechazos, generados por el propio autor; no hay evaluación independiente ni benchmark de capacidades.
- La corrección semántica de las salidas no se ha medido: un JSON válido según contrato no implica contenido correcto.
- La procedencia de los recibos A y B anteriores sigue sin resolverse y sus resultados no son intercambiables con el recibo C.
- Existe un bloqueador de release declarado: procedencia de recibos A/B sin resolver y promoción no realizada.
- Riesgo de alucinación: no evaluado en la información disponible; se hereda el comportamiento del modelo base de 0.8B.
- Idiomas: solo se declara inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Sesgos: no documentados en la información disponible.
- Uso comercial: la licencia del adaptador es apache-2.0, pero debe verificarse por separado la licencia del modelo base Qwen3.5-0.8B antes de cualquier uso comercial.
- Es necesario fijar la revisión exacta del modelo base y del adaptador en el runtime; el autor insiste en esta vinculación antes de cualquier uso cualificado.
- No debe tratarse como sustituto de un benchmark de seguridad ni de calidad general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/chaski-r4/tree/0f97176df71cdb8a617590e717683c6a4f59d8fb
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Fuente canónica en GitHub: https://github.com/szl-holdings/szl-forge/tree/main/chaski_r4
- README revisado en GitHub: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/chaski_r4/card/README.md
- Recibo C (evidencia de evaluación): https://github.com/szl-holdings/szl-forge/blob/e7096cbd500eaf3c358daa245955e7fe1d26c8dc/chaski_r4/evidence/canonical_rerun_20261001_140615.receipt.json
