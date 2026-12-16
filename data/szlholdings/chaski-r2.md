# SZLHOLDINGS/chaski-r2

## Resumen

chaski-r2 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generación de texto conversacional en inglés. El repositorio se presenta como un artefacto de investigación ("proposal-only", "research-only") con fines de propuesta y no de producción: la propia model card declara `publication_eligible: false` y `autonomy_eligible: false`, y marca las evaluaciones como registros históricos del propietario sin cualificar.

El adaptador se entrenó mediante SFT (supervised fine-tuning) con el dataset `SZLHOLDINGS/verticals-sft-v1`, usando el stack transformers/trl/unsloth en precisión bf16 (sin QLoRA). El repositorio, de 6,1 GB, contiene además del adaptador un checkpoint fusionado a precisión completa (`model.safetensors` + `config.json`) generado por una fusión en CPU documentada en `merge_receipt.json`, aunque el artefacto de registro oficial sigue siendo el adaptador.

Su relevancia es limitada y fundamentalmente metodológica: la model card documenta de forma explícita una frontera de clase de cargador (loader-class boundary) que provoca que, bajo transformers 5.18, `AutoModelForCausalLM` aplique 0 de los 192 tensores del adaptador y reproduzca el modelo base byte a byte. Es un caso ilustrativo de por qué las evaluaciones de adaptadores deben verificar la cobertura de claves (192/192) y la clase de cargador empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-0.8B; el repositorio también incluye un checkpoint fusionado a precisión completa) |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento en bf16-LoRA; QLoRA: false) |
| Idiomas soportados | Inglés (según YAML de la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT y checkpoint fusionado) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de 192 tensores sobre Qwen/Qwen3.5-0.8B, entrenado con SFT supervisado (supervised fine-tuning) sobre el dataset `SZLHOLDINGS/verticals-sft-v1` mediante transformers, trl y unsloth, en precisión bf16 y sin QLoRA. El repositorio declara `artifact_class: ADAPTER`, `originality: FINETUNE_DISCLOSED_BASE` y una relación `base_model_relation: adapter` con el modelo base.

Un detalle técnico relevante es que los tensores del adaptador están indexados para el layout del módulo multimodal (`base_model.model.model.language_model.layers.*`, clase `Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`). Bajo transformers 5.18, `AutoModelForCausalLM` instancia `Qwen3_5ForCausalLM` (`model.layers.*`), de modo que PEFT aplica 0 de 192 tensores, emite solo un aviso y el resultado reproduce el modelo base byte a byte en los prompts de held-out. La model card exige que cualquier ejecución que reporte una puntuación para este adaptador muestre la cobertura de claves (192/192) y la clase de cargador utilizada. No se documentan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen/Qwen3.5-0.8B.
- Ajuste fino supervisado (SFT) sobre un dataset propio de verticales (`SZLHOLDINGS/verticals-sft-v1`), cuyo alcance concreto no está detallado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card marca `autonomy_eligible: false`.
- Capacidades multilingües: solo inglés declarado en el YAML; el campo de idiomas del Hub figura como no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible. Aunque el adaptador está indexado para un layout multimodal, no se declara ninguna capacidad de visión o audio funcional.

## Casos de uso

- Evaluación metodológica de adaptadores LoRA: el caso de uso más sólido documentado es reproducir la frontera de cargador descrita en la model card y verificar la cobertura de claves (192/192) frente a la clase de cargador, para auditar si un adaptador se aplica realmente o solo reproduce el modelo base.
- Investigación sobre fine-tuning con SFT en modelos pequeños: sirve como ejemplo reproducible de un pipeline transformers + trl + unsloth en bf16 sobre un modelo de 0,8B, útil para comparar recetas de entrenamiento.
- Experimentos académicos de bajo coste: el tamaño del modelo base (0,8B) permite iterar en CPU o en GPU de consumo, adecuado para prototipos de investigación que no requieren calidad de producción.
- Auditoría de artefactos y trazabilidad: el repositorio incluye recibos (`merge_receipt.json`, referencias a receipts en GitHub) que lo convierten en un caso de estudio sobre documentación de evidencia en modelos publicados en el Hub.
- Referencia negativa en guías de despliegue: ilustra los riesgos de cargar adaptadores PEFT con la clase de modelo equivocada en transformers 5.x, útil para documentar buenas prácticas de verificación en pipelines de despliegue.
- No se recomienda su uso en aplicaciones de producción, atención al cliente, generación de código o cualquier escenario con requisitos de calidad, dado que la propia model card lo declara no elegible para publicación ni autonomía.

## Benchmarks y rendimiento

Los únicos datos declarados por el autor (model-index de la model card) son los siguientes:

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| SZL canonical held-out gate (n=5) | pass_rate | 0,2 (1/5) | No |

La model card indica además `STD BENCH: NOT_RUN` y `HELD-OUT: FAIL` en su lattice de evidencia, y califica las evaluaciones como `HISTORICAL_OWNER_RECORDS_UNQUALIFIED`. No hay resultados de MMLU, HumanEval, GSM8K ni de ningún benchmark estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros del Hub no está verificado y la información proporcionada advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible. El modelo base declarado es Qwen/Qwen3.5-0.8B, de tamaño reducido, pero no se aportan mediciones de VRAM ni de rendimiento para este adaptador.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño del modelo base (0,8B) sugiere que sí, pero no hay datos verificados en la ficha.
- Opciones de despliegue: PEFT con transformers (con la advertencia de la frontera de cargador: usar la clase `Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`, no `AutoModelForCausalLM` bajo transformers 5.18). También existe un checkpoint fusionado cargable con transformers. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chaski-r2 (adaptador sobre Qwen3.5-0.8B) | No disponible (base 0,8B) | No disponible | Pass rate 0,2 en gate propio (n=5); sin benchmarks estándar | apache-2.0 | Hub de Hugging Face, 290 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B (según nombre) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hub de Hugging Face |
| Otros adaptadores LoRA sobre modelos de ~1B | No disponible | No disponible | No disponible | Variable | Hub de Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Estado de publicación: la model card declara `publication_eligible: false`, `autonomy_eligible: false` y las etiquetas `proposal-only` y `research-only`; no debe tratarse como un modelo listo para producción.
- Frontera de cargador: bajo transformers 5.18, `AutoModelForCausalLM` aplica 0 de 192 tensores del adaptador y reproduce el modelo base byte a byte; cualquier evaluación debe documentar la cobertura de claves (192/192) y la clase de cargador usada.
- Evaluación insuficiente: el único resultado es un pass rate de 0,2 sobre 5 ejemplos, no verificado, con `HELD-OUT: FAIL` y `STD BENCH: NOT_RUN` en el lattice de evidencia.
- Checkpoint fusionado sin recibo propio: el `model.safetensors` fusionado en la raíz no tiene recibo de held-out separado y no añade ninguna afirmación adicional; el artefacto de registro es el adaptador.
- Evidencia incompleta: el lattice marca `SIGNED: GAP` y las evaluaciones como registros históricos del propietario sin cualificar.
- Idiomas: solo inglés declarado; sin soporte multilingüe documentado.
- Sesgos y alucinación: no hay información específica publicada; al ser un ajuste sobre un modelo base pequeño de 0,8B, cabe esperar las limitaciones típicas de esa escala, pero no hay datos verificados en la ficha.
- Licencia: apache-2.0 en el YAML, aunque las etiquetas `research-only` y `proposal-only` introducen restricciones de uso declaradas por el autor que conviene revisar antes de cualquier uso comercial.
- Nombre en quechua ("Hamut'aq r2") y metadatos asociados son solo de visualización y no implican capacidades adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Recibo de evaluación (revisión citada): https://huggingface.co/SZLHOLDINGS/chaski-r2/tree/25451cf8298962cea18413dbbf38dc88574f01b1
- Repositorio GitHub referenciado en la model card: szl-forge (organización szl-holdings/szl-forge; ruta de evidencias `tools/geh_v8/evidence_sandbox/chaski_probe/`, issue #444)
- Banner del repositorio: https://huggingface.co/SZLHOLDINGS/chaski-r2/resolve/main/assets/banner.svg
