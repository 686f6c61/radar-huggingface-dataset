# SZLHOLDINGS/chaski-r2

## Resumen

chaski-r2 es un adaptador LoRA de generación de texto publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B. Se distribuye como artefacto PEFT (librería `peft`, pipeline `text-generation`) y su propósito declarado es el ajuste supervisado (SFT) sobre el conjunto de datos SZLHOLDINGS/verticals-sft-v1, orientado a conversación en inglés. El repositorio declara licencia Apache 2.0 y el autor lo etiqueta explícitamente como "proposal-only" y "research-only".

Su relevancia es limitada pero metodológica: el autor documenta de forma inusualmente detallada las condiciones de auditoría del artefacto (lattice de evidencias, recibos de evaluación, restricciones de publicación), lo que permite evaluar con precisión qué afirma y qué no afirma el modelo. No obstante, los datos de rendimiento disponibles son mínimos: un único resultado declarado de 0,2 (1 de 5) en una puerta de validación propia no verificada, y el estado de los benchmarks estándar es "NOT_RUN".

El repositorio incluye, además del adaptador LoRA, un checkpoint fusionado en precisión completa en la raíz (`model.safetensors` + `config.json`), generado por una fusión en CPU documentada en `merge_receipt.json`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B; el repositorio declara las claves del adaptador para el layout multimodal `Qwen3_5ForConditionalGeneration` |
| Parámetros totales | No disponible (el recuento del Hub no está verificado y el autor no publica el tamaño del adaptador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Adaptador entrenado en bf16-LoRA (`qlora: false`); cuantizaciones GGUF, AWQ o GPTQ no disponibles |
| Idiomas soportados | Inglés (`en` según la model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | Apache 2.0 (etiquetado además como "proposal-only" y "research-only") |
| Formato de pesos | safetensors (adaptador PEFT y checkpoint fusionado `model.safetensors`) |

## Arquitectura y entrenamiento

chaski-r2 es un adaptador LoRA entrenado mediante SFT sobre Qwen/Qwen3.5-0.8B, un modelo base de la familia Qwen3.5 con 0,8 mil millones de parámetros según su identificador. El adaptador contiene 192 tensores según el autor (se cita la cobertura "192/192" de claves de adaptador) y fue entrenado en bf16 sin QLoRA, usando el stack transformers/trl/unsloth. El conjunto de entrenamiento declarado es SZLHOLDINGS/verticals-sft-v1; no se documentan el número de tokens, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO.

Un detalle técnico relevante es la restricción de clase de cargador documentada por el autor: los tensores del adaptador están indexados para el layout multimodal (`base_model.model.model.language_model.layers.*`, clase `Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`). Si se carga con `AutoModelForCausalLM` en transformers 5.18, se instancia `Qwen3_5ForCausalLM` (`model.layers.*`), PEFT aplica 0 de 192 tensores, emite solo un aviso y el resultado reproduce el modelo base byte a byte. El autor exige, por tanto, verificar la cobertura de claves del adaptador (192/192) y la clase de cargador usada en cualquier evaluación. El repositorio incorpora también un checkpoint fusionado en precisión completa en la raíz, producido por fusión en CPU del adaptador en su base declarada (`merge_receipt.json`), sin recibo de validación independiente.

## Capacidades

- Generación de texto conversacional en inglés, según el pipeline declarado (`text-generation`) y el idioma de la model card.
- Ajuste supervisado orientado a dominios verticales, a partir del dataset SZLHOLDINGS/verticals-sft-v1.
- Razonamiento, código, matemáticas, visión, audio, tool calling, function calling, agentes y modo de pensamiento: no disponible; la información proporcionada no documenta ninguna de estas capacidades. Aunque el layout del adaptador corresponde a la clase multimodal del base, el repositorio declara únicamente capacidad de texto.
- Capacidades multilingües: no disponibles; solo se declara inglés.
- Etiquetas think: no mencionadas en la información proporcionada.

## Casos de uso

- Evaluación de adaptadores LoRA en pipelines de investigación: el modelo sirve como caso de estudio para reproducir el procedimiento de carga (clase de cargador correcta, cobertura 192/192 de tensores) y verificar que el adaptador se aplica efectivamente y no se degrada silenciosamente al modelo base.
- Experimentación académica con SFT de baja escala: un adaptador sobre un base de 0,8B entrenado en bf16 con SOOT sobre un dataset vertical es adecuado para estudiar el efecto del ajuste con presupuesto reducido en un entorno de laboratorio.
- Banco de pruebas de auditoría de artefactos: el repositorio documenta recibos, lattice de evidencias y restricciones de publicación, por lo que puede usarse para diseñar o validar procesos internos de trazabilidad de modelos.
- Prototipado de prototipos de conversación en inglés fuera de producción: con 199 descargas y estado "research-only", puede emplearse en demos locales para comparar respuestas del adaptador frente al base Qwen3.5-0.8B.
- Estudio de fusión de adaptadores: el par adaptador + checkpoint fusionado (`model.safetensors` + `merge_receipt.json`) permite reproducir la fusión en CPU y verificar equivalencia numérica entre ambos formatos.
- Docencia sobre licencias y etiquetado de modelos: la coexistencia de licencia Apache 2.0 con etiquetas "proposal-only" y "research-only" lo convierte en material didáctico sobre ambigüedad de licenciamiento en el Hub.
- No se recomienda su uso en atención al cliente, generación de código en producción, agentes ni ninguna aplicación donde se requiera rendimiento verificado: no hay benchmarks estándar ni evidencia de despliegue.

## Benchmarks y rendimiento

| Tarea | Dataset | Métrica | Valor | Verificado | Fuente |
|---|---|---|---|---|---|
| Generación de texto | SZL canonical held-out gate (n=5) | Tasa de aprobación (pass rate) | 0,2 (1 de 5) | No | Recibo SZL (revisión 25451cf) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; el campo del autor indica "NOT_RUN". El único resultado declarado proviene de una puerta propia de 5 ejemplos, no verificada, con una tasa de acierto del 20 %, y el propio autor clasifica las evaluaciones como "HISTORICAL_OWNER_RECORDS_UNQUALIFIED".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El recuento de parámetros del Hub no está verificado y el autor no publica el tamaño del adaptador ni del checkpoint fusionado; infierir la VRAM a partir de esos campos no es válido.
- El tamaño del repositorio es de 6,1 GB, lo que incluye el checkpoint fusionado en precisión completa además del adaptador; el tamaño de este último no se documenta.
- GPU recomendadas: no disponibles; dependen del modelo base Qwen/Qwen3.5-0.8B y de su clase de carga concreta, que no se detalla.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica carga mediante `transformers` y PEFT; la clase de cargador debe ser compatible con los tensores del adaptador (`Qwen3_5ForConditionalGeneration` o `AutoModelForImageTextToText`), y con `AutoModelForCausalLM` el adaptador no se aplica. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chaski-r2 | Adaptador LoRA sobre Qwen3.5-0.8B | No disponible | No disponible | Pass rate 0,2 (n=5, no verificado); benchmarks estándar no ejecutados | Apache 2.0 (etiquetado como research-only) | Hugging Face, 199 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B | Modelo base de chaski-r2 | 0,8B según identificador | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hub de Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-0.8B | Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos suficientes para una comparativa cuantitativa con alternativas concretas: no hay resultados de benchmarks estándar de chaski-r2 ni de modelos equivalentes en la búsqueda. La única comparación soportada por los datos es que, sin la clase de cargador correcta, chaski-r2 reproduce byte a byte al base Qwen/Qwen3.5-0.8B en los prompts de la puerta de validación.

## Limitaciones y advertencias

- Estado de publicación: el autor marca `publication_eligible: false` y `autonomy_eligible: false`, y etiqueta el modelo como "proposal-only" y "research-only". El borrador de la model card figura como "HUB_PR_UNMERGED".
- Evaluación insuficiente: un único pass rate de 0,2 sobre 5 ejemplos propios y no verificados; benchmarks estándar no ejecutados ("NOT_RUN") y lattice de evidencias con "HELD-OUT: FAIL", "SIGNED: GAP" y "STD BENCH: NOT_RUN".
- Riesgo de fallo silencioso en la carga: con transformers 5.18 y `AutoModelForCausalLM`, PEFT aplica 0 de 192 tensores y solo emite un aviso, reproduciendo el base byte a byte. Cualquier resultado sin verificación de cobertura 192/192 y de la clase de cargador no demuestra que el adaptador se haya aplicado.
- Ambigüedad de licencia: la licencia declarada es Apache 2.0, pero las etiquetas "research-only" y "proposal-only" introducen restricciones o expectativas de uso que conviene aclarar con el autor antes de cualquier uso comercial.
- Idiomas: solo se declara inglés; la información de idiomas del Hub figura como no disponible.
- Ausencia de datos de contexto, cuantizaciones, hardware y sesgos: no disponibles en la información proporcionada; no debe asumirse ninguno.
- Checkpoint fusionado sin recibo independiente: la raíz del repositorio contiene un `model.safetensors` fusionado en precisión completa cuyas cifras no cuentan con validación held-out propia según la propia model card.
- Riesgo de alucinación: no evaluado ni documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Revisión citada con recibo de evaluación: https://huggingface.co/SZLHOLDINGS/chaski-r2/tree/25451cf8298962cea18413dbbf38dc88574f01b1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de SFT declarado: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Repositorio de código mencionado (szl-forge; bindeo a commit fijado, sin URL directa en la información): no disponible como enlace verificado
- Banner del repositorio: https://huggingface.co/SZLHOLDINGS/chaski-r2/resolve/main/assets/banner.svg
