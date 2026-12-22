# SZLHOLDINGS/chaski-r2

## Resumen

chaski-r2 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generación de texto conversacional en inglés. No es un modelo entrenado desde cero: se trata de un ajuste fino supervisado (SFT) con LoRA en precisión bf16 sobre el modelo base, distribuido como adaptador y acompañado en el mismo repositorio por un checkpoint fusionado en precisión completa (`model.safetensors` + `config.json`) generado mediante una fusión en CPU documentada en `merge_receipt.json`.

El modelo se presenta explícitamente como un artefacto de investigación y propuesta ("proposal-only", "research-only"), con `publication_eligible: false` y `autonomy_eligible: false` en sus metadatos. La model card advierte de un problema técnico relevante: los tensores del adaptador están indexados para el diseño multimodal (`Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`), por lo que cargarlo con `AutoModelForCausalLM` bajo transformers 5.18 aplica 0 de 192 tensores del adaptador y reproduce el modelo base sin cambios.

Su relevancia es limitada y de carácter experimental: el único resultado declarado es una tasa de aprobación de 1/5 (0,2) en una puerta de evaluación propia ("canonical held-out gate"), marcada como no verificada, y no se han ejecutado benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (clase de carga multimodal `Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el modelo base es Qwen/Qwen3.5-0.8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (LoRA en bf16; `qlora: false`) |
| Idiomas soportados | Inglés (según YAML de la model card: `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y checkpoint fusionado `model.safetensors` + `config.json` en la raíz del repo |

## Arquitectura y entrenamiento

chaski-r2 es un adaptador LoRA de rango bajo (PEFT) con 192 tensores, entrenado mediante SFT (supervisión de ajuste fino) sobre el modelo base Qwen/Qwen3.5-0.8B. El entrenamiento se realizó con las librerías transformers, TRL y Unsloth, según las etiquetas de la model card, y utilizó el dataset `SZLHOLDINGS/verticals-sft-v1`. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Un detalle técnico importante es el desajuste de claves del adaptador: los tensores están nombrados según el layout del módulo multimodal (`base_model.model.model.language_model.layers.*`). Bajo transformers 5.18, `AutoModelForCausalLM` instancia `Qwen3_5ForCausalLM` con claves `model.layers.*`, por lo que PEFT aplica 0 de 192 tensores y solo emite un aviso, reproduciendo el modelo base byte a byte. Cualquier evaluación que reporte una puntuación para este adaptador debe documentar la cobertura de claves (192/192) y la clase de cargador utilizada. El repositorio incluye además un checkpoint fusionado en precisión completa producido por una fusión en CPU del adaptador sobre su base, sin recibo de held-out independiente.

## Capacidades

- Generación de texto conversacional en inglés.
- Ajuste fino supervisado (SFT) sobre un modelo base pequeño de 0,8B de parámetros.
- Distribución como adaptador LoRA (PEFT) y como checkpoint fusionado cargable con transformers.
- Capacidades de tool calling, function calling o razonamiento multi-paso: no disponibles (no declaradas).
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles (no declaradas).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Investigación de metodologías de ajuste fino: el adaptador sirve como caso de estudio reproducible de SFT con LoRA sobre Qwen3.5-0.8B, incluyendo el análisis del desajuste de claves entre el layout multimodal y el de causal LM.
- Experimentos académicos de evaluación de adaptadores: útil para probar protocolos de verificación de cobertura de claves (192/192) y de comparación frente al modelo base en prompts held-out.
- Prototipado de asistentes conversacionales en inglés de baja huella: al partir de un modelo de 0,8B, puede desplegarse en entornos con recursos muy limitados para pruebas de concepto conversacionales.
- Auditoría de artefactos de modelos: el repositorio documenta recibos de fusión, límites de cargador y una red de evidencia (evidence lattice) que puede usarse como ejemplo de trazabilidad en revisiones de modelos publicados.
- Generación de texto en pipelines de investigación con transformers y PEFT: integrable en cuadernos y scripts de evaluación que requieran cargar el adaptador explícitamente con la clase correcta.
- Docencia y formación en ingeniería de modelos: ejemplo práctico de por qué la clase de cargador y el nombrado de tensores condicionan la aplicación efectiva de un adaptador LoRA.

## Benchmarks y rendimiento

| Tarea | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| text-generation ("canonical held-out gate") | SZL canonical held-out gate (n=5) | pass_rate | 0,2 (1/5) | No |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros): la model card indica `standard_benchmarks: NOT_RUN` y `evals: HISTORICAL_OWNER_RECORDS_UNQUALIFIED`. El único dato disponible es el declarado por el autor en el model-index, con n=5 y sin verificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros del repo no está verificado y la model card advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él. Como referencia, el modelo base declarado es Qwen/Qwen3.5-0.8B.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no determinada; el tamaño del repo es de 6,1 GB (incluye adaptador y checkpoint fusionado).
- Opciones de despliegue: carga con transformers y PEFT (librería declarada: `peft`), usando la clase de cargador correcta (`Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`) para aplicar los 192 tensores del adaptador. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chaski-r2 | No disponible (base 0,8B) | No disponible | 0,2 pass rate en gate propio (n=5, no verificado); benchmarks estándar no ejecutados | Apache 2.0 | Hugging Face (308 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B (según nombre del repo) | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de modelos comparables adicionales; la única comparación posible es frente al modelo base declarado, del que no se aportan cifras de rendimiento.

## Limitaciones y advertencias

- Artefacto marcado como "proposal-only" y "research-only", con `publication_eligible: false` y `autonomy_eligible: false`: no está pensado para uso en producción.
- Riesgo de carga silenciosa incorrecta: con `AutoModelForCausalLM` en transformers 5.18 se aplican 0 de 192 tensores del adaptador y se reproduce el modelo base sin cambios; cualquier evaluación debe reportar cobertura de claves y clase de cargador.
- Evaluación insuficiente: el único resultado es 1/5 en una puerta propia no verificada; no hay benchmarks estándar ejecutados (`standard_benchmarks: NOT_RUN`).
- El checkpoint fusionado de la raíz no tiene recibo de held-out independiente y no añade ninguna afirmación de rendimiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idioma: solo inglés según la model card; sin soporte multilingüe declarado.
- Licencia Apache 2.0 en el YAML, pero las etiquetas "research-only" y "proposal-only" introducen ambigüedad sobre el uso comercial; conviene revisar las condiciones del autor antes de cualquier despliegue.
- El nombre en quechua ("Hamut'aq r2") es solo de visualización y proviene de un registro propuesto; el identificador real es el repo id.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Revisión citada en el recibo de evaluación: https://huggingface.co/SZLHOLDINGS/chaski-r2/tree/25451cf8298962cea18413dbbf38dc88574f01b1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Repositorio de código citado en la model card: szl-forge (github_source; sin URL directa en la información proporcionada)
