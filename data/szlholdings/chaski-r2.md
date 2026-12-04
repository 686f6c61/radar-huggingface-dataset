# SZLHOLDINGS/chaski-r2

## Resumen

chaski-r2 es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 752 millones de parámetros. El repositorio se distribuye bajo licencia apache-2.0 y la librería declarada es peft, con pipeline de text-generation. Además del adaptador, la raíz del repositorio contiene un checkpoint fusionado en precisión completa (`model.safetensors` + `config.json`) generado por una fusión en CPU documentada en `merge_receipt.json`.

El modelo se presenta explícitamente como un artefacto de investigación y propuesta ("proposal-only", "research-only"), con `publication_eligible: false` y `autonomy_eligible: false` en sus metadatos. Su relevancia actual es limitada y fundamentalmente metodológica: la propia model card documenta un problema serio de carga (loader-class boundary) por el cual, bajo transformers 5.18, `AutoModelForCausalLM` instancia `Qwen3_5ForCausalLM` mientras los tensores del adaptador están indexados para el layout multimodal (`Qwen3_5ForConditionalGeneration`), de modo que PEFT aplica 0 de 192 tensores y el resultado reproduce el modelo base byte a byte.

El rendimiento declarado es muy bajo: la única métrica del model-index es un pass rate de 0,2 (1 de 5) en un "canonical held-out gate" propio, marcado como no verificado, y la evidencia interna califica el held-out como FAIL y los benchmarks estándar como NOT_RUN. En conjunto, debe tratarse como un artefacto experimental con trazabilidad documental, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5), adaptador LoRA; tensores indexados para layout multimodal `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 752.393.024 (según safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador en bf16-LoRA (qlora: false); checkpoint fusionado en precisión completa; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | en (inglés), según el campo `language` de la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT + checkpoint fusionado) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3.5-0.8B, un transformer denso de unos 752 millones de parámetros. Sobre él se aplica un adaptador LoRA entrenado mediante SFT con la librería TRL y el stack Unsloth, según los tags del repositorio. El dataset declarado es `SZLHOLDINGS/verticals-sft-v1`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

Un detalle técnico relevante es la discrepancia de clases de carga: los tensores del adaptador están keyed para el módulo de lenguaje dentro de un layout multimodal (`base_model.model.model.language_model.layers.*`), lo que exige instanciar `Qwen3_5ForConditionalGeneration` o `AutoModelForImageTextToText`. Con `AutoModelForCausalLM` en transformers 5.18, PEFT aplica 0 de 192 tensores y emite solo un warning, produciendo salidas idénticas al modelo base. La model card exige que cualquier evaluación reportada incluya la cobertura de claves del adaptador (192/192) y la clase de loader utilizada. El repositorio incluye además un checkpoint fusionado resultante de una fusión en CPU registrada, que no aporta evidencia held-out adicional.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-0.8B.
- Ajuste fino supervisado orientado a dominios verticales, según el nombre del dataset de entrenamiento (`verticals-sft-v1`).
- Carga como adaptador PEFT sobre el modelo base declarado, siempre que se use la clase de loader correcta.
- Carga alternativa como checkpoint fusionado en precisión completa mediante `transformers`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: solo inglés declarado; no hay evidencia de soporte de otros idiomas.
- No se documentan capacidades especiales adicionales más allá de las del modelo base.

## Casos de uso

- Investigación sobre metodología de evaluación de adaptadores LoRA: el repositorio documenta de forma explícita el fallo de cobertura de claves (0/192) y sirve como caso de estudio reproducible sobre por qué una evaluación sin verificación de loader no demuestra que el adaptador se aplicó.
- Reproducción de pipelines de fusión adaptador-base: el `merge_receipt.json` y el checkpoint fusionado permiten auditar el proceso de merge en CPU y comparar los bytes resultantes con el adaptador original.
- Experimentos controlados de SFT sobre modelos pequeños: con 752 millones de parámetros, el ciclo completo de entrenamiento y evaluación cabe en hardware modesto, lo que facilita iterar sobre datasets verticales como `verticals-sft-v1`.
- Docencia y formación técnica: el caso ilustra de forma práctica las diferencias entre `AutoModelForCausalLM`, `Qwen3_5ForCausalLM` y `Qwen3_5ForConditionalGeneration`, y el comportamiento silencioso de PEFT ante desajustes de claves.
- Pruebas de infraestructura de evaluación: el gate propio de 5 ejemplos y la disciplina de recibos permiten validar herramientas de evaluación interna antes de aplicarlas a modelos mayores.
- Generación de texto conversacional en inglés en entornos de prototipado sin requisitos de producción, aprovechando el checkpoint fusionado para una carga directa con transformers.
- No se recomienda su uso en atención al cliente, generación de código en producción ni flujos agentivos: no hay evidencia de calidad ni de soporte de tool calling, y el propio autor marca el artefacto como no elegible para publicación ni autonomía.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Verificado | Notas |
|---|---|---|---|---|
| SZL canonical held-out gate (n=5) | pass_rate | 0,2 (1/5) | No | Registro histórico del propietario, sin cualificar |
| Benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) | — | no ejecutados | — | `standard_benchmarks: NOT_RUN` |

No se han publicado resultados de benchmarks estándar en la información disponible. La única cifra declarada procede de un gate interno de cinco ejemplos, marcada como no verificada, y la propia evidencia del repositorio califica el held-out como FAIL.

## Requisitos de hardware

- VRAM estimada para el adaptador LoRA en bf16: aproximadamente 1,5 GB para los pesos del adaptador más el modelo base, que en bf16 ocupa en torno a 1,5 GB adicionales; el total ronda los 3-4 GB con overhead de runtime.
- VRAM estimada para el checkpoint fusionado en bf16: alrededor de 1,5 GB de pesos, con 3-4 GB de pico durante la inferencia según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; para entrenamiento del adaptador conviene 16 GB o más. En A100 o H100 el modelo queda sobredimensionado en memoria y el cuello de botella es el overhead de lanzamiento.
- Cabe holgadamente en GPU consumer; también es viable en CPU para inferencia con el checkpoint fusionado, aunque con latencia alta.
- Opciones de despliegue: transformers con PEFT (usando la clase de loader correcta), vLLM y TGI sobre el checkpoint fusionado, y llama.cpp u Ollama si se generan cuantizaciones GGUF a partir del modelo fusionado, que no se distribuyen en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| chaski-r2 (este) | 752 M (adaptador sobre Qwen3.5-0.8B) | no disponible | apache-2.0 | Adaptador + checkpoint fusionado; publication_eligible false | Gate interno 1/5; benchmarks estándar no ejecutados |
| Qwen/Qwen3.5-0.8B | ~0,8 B | no disponible | no disponible en la información | Modelo base oficial | Referencia directa; el adaptador reproduce su salida si no se aplica correctamente |
| Qwen2.5-0.5B / 1.5B (familia anterior) | 0,5-1,5 B | 32 K en variantes estándar | apache-2.0 en la mayoría de variantes | Modelos publicados con benchmarks estándar | Alternativa consolidada para tareas ligeras de generación de texto |
| Llama 3.2 1B | 1,2 B | 128 K | Llama 3.2 Community License | Modelo publicado con benchmarks estándar | Alternativa de tamaño comparable con evaluación pública |

La comparación de rendimiento con alternativas no es posible: chaski-r2 no ha ejecutado benchmarks estándar y su única métrica es un gate propietario de cinco ejemplos. Cualquier comparación numérica con los modelos anteriores carecería de base.

## Limitaciones y advertencias

- El adaptador no se aplica bajo `AutoModelForCausalLM` en transformers 5.18: PEFT carga 0 de 192 tensores y emite solo un warning, de modo que la inferencia reproduce el modelo base. Es imprescindible verificar la cobertura 192/192 y documentar la clase de loader.
- El único resultado declarado (pass rate 0,2 en n=5) está marcado como no verificado y procede de registros históricos del propietario sin cualificar; la evidencia interna califica el held-out como FAIL.
- No se han ejecutado benchmarks estándar (MMLU, HumanEval, GSM8K u otros), por lo que no existe base para afirmar calidad en razonamiento, código o matemáticas.
- El autor marca el artefacto como `publication_eligible: false` y `autonomy_eligible: false`, y lo etiqueta como "proposal-only" y "research-only": no está pensado para producción ni para uso autónomo.
- Idioma: solo inglés declarado; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada; no se puede planificar su uso en conversaciones multi-turno largas sin medirla.
- Riesgo de alucinación: no evaluado; al ser un modelo de 0,8 B con SFT sobre un dataset vertical no descrito, la fiabilidad factual no está caracterizada.
- Sesgos: no documentados. El dataset de entrenamiento no se describe en composición ni procedencia, lo que impide auditar sesgos.
- Licencia apache-2.0 declarada en el YAML, pero conviene verificar la compatibilidad con la licencia del modelo base Qwen3.5-0.8B antes de un uso comercial, ya que la información disponible no detalla la licencia del base.
- El repositorio incluye tanto el adaptador como un checkpoint fusionado; mezclar ambos artefactos en un mismo despliegue puede generar confusión sobre qué pesos se están sirviendo.
- El estado del borrador de la model card es `HUB_PR_UNMERGED` y la firma figura como GAP en la lattice de evidencia: la cadena de custodia no está cerrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Revisión citada en el recibo de evaluación: https://huggingface.co/SZLHOLDINGS/chaski-r2/tree/25451cf8298962cea18413dbbf38dc88574f01b1
- Dataset de SFT declarado: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código citado (szl-forge): https://github.com/szl-holdings/szl-forge
- Evidencia de la sonda de carga (ruta interna citada en la model card): `tools/geh_v8/evidence_sandbox/chaski_probe/` dentro de szl-forge, issue #444
