# SZLHOLDINGS/chaski-r2

## Resumen

chaski-r2 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros. El repositorio contiene tanto el adaptador como un checkpoint fusionado en precisión completa (bf16) generado mediante una fusión en CPU documentada en `merge_receipt.json`. El artefacto de registro oficial es el adaptador; los pesos fusionados no añaden ninguna garantía adicional según la propia model card.

El modelo se presenta como un ajuste supervisado (SFT) entrenado con el dataset `SZLHOLDINGS/verticals-sft-v1`, usando las librerías transformers, TRL y Unsloth. La model card lo etiqueta explícitamente como `proposal-only` y `research-only`, con `publication_eligible: false` y `autonomy_eligible: false`, lo que indica que no está pensado para producción ni para uso autónomo.

Su relevancia es limitada y fundamentalmente metodológica: el autor documenta de forma inusualmente transparente los problemas de evaluación del adaptador. En concreto, advierte de una incompatibilidad de clases de cargador (el adaptador está indexado para `Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`, mientras que `AutoModelForCausalLM` instancia `Qwen3_5ForCausalLM`), lo que provoca que PEFT aplique 0 de 192 tensores y el modelo reproduzca el base sin cambios. El único resultado declarado es un 20 % de acierto (1/5) en una puerta de validación interna no verificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5), adaptador LoRA sobre módulo de lenguaje multimodal |
| Parámetros totales | 752.393.024 (según safetensors del repo; el adaptador en sí es de rango bajo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16-LoRA (entrenamiento); no se documentan GGUF ni otras cuantizaciones publicadas |
| Idiomas soportados | en (inglés), según el campo `language` de la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT + checkpoint fusionado `model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. El adaptador se entrenó con SFT (supervised fine-tuning) usando TRL y Unsloth, en precisión bf16 y sin QLoRA (`qlora: false`). El dataset declarado es `SZLHOLDINGS/verticals-sft-v1`. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Un detalle técnico crítico documentado por el autor es la discrepancia de layout de claves: los tensores del adaptador usan el esquema `base_model.model.model.language_model.layers.*`, propio de la clase multimodal `Qwen3_5ForConditionalGeneration`, mientras que cargar con `AutoModelForCausalLM` bajo transformers 5.18 instancia `Qwen3_5ForCausalLM` (`model.layers.*`). El resultado es que PEFT aplica 0 de 192 tensores y solo emite un warning, reproduciendo el modelo base byte a byte. Cualquier evaluación del adaptador debe reportar la cobertura de claves (192/192) y la clase de cargador empleada. El repositorio incluye además un checkpoint fusionado en CPU con recibo (`merge_receipt.json`), cargable con transformers, pero sin recibo de validación independiente.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-0.8B.
- Ajuste orientado a dominios verticales según el dataset `verticals-sft-v1` (contenido no detallado en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible; la model card marca `autonomy_eligible: false`.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): el layout del adaptador corresponde a un módulo multimodal, pero no se documenta ninguna capacidad de visión o audio funcional en este artefacto.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Investigación sobre ajuste fino con LoRA: el repositorio sirve como caso de estudio reproducible de SFT con TRL y Unsloth sobre un base de 0,8 B, incluyendo los recibos de fusión y las notas de compatibilidad de cargador.
- Auditoría de pipelines de evaluación PEFT: útil para construir verificaciones que detecten adaptadores no aplicados (cobertura de claves 192/192), un fallo silencioso frecuente en entornos con transformers 5.18.
- Pruebas de integración de carga de adaptadores: permite validar en CI que la clase de cargador (`AutoModelForImageTextToText` frente a `AutoModelForCausalLM`) coincide con el layout de los tensores antes de desplegar.
- Experimentos académicos de bajo coste computacional: con 0,8 B de parámetros, el modelo base y el adaptador caben en una GPU de consumo, lo que facilita iterar en investigación sin infraestructura dedicada.
- Generación de texto en inglés para prototipos internos: el checkpoint fusionado puede cargarse con transformers para pruebas de generación, siempre que se asuma que no hay validación held-out cualificada.
- Reproducibilidad de fusiones de adaptadores: el `merge_receipt.json` y los recibos de replay en CPU del repositorio `szl-forge` permiten reproducir el proceso de fusión y comparar los bytes resultantes.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Verificado |
|---|---|---|---|
| SZL canonical held-out gate (n=5) | pass rate | 0,2 (1/5) | No |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la propia model card indica `standard_benchmarks: NOT_RUN` y `evals: HISTORICAL_OWNER_RECORDS_UNQUALIFIED`. El único dato declarado procede de una puerta de validación interna con solo 5 ejemplos y no está verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 0,8 B en bf16 requiere aproximadamente 1,6 GB solo para pesos; con overhead de activaciones y caché KV, un entorno práctico parte de 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; también en GPUs integradas o CPU para pruebas.
- Opciones de despliegue: transformers con PEFT (atención a la clase de cargador), vLLM y TGI para el checkpoint fusionado; llama.cpp u Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| chaski-r2 | 0,8 B (base) + adaptador LoRA | no disponible | apache-2.0 | Hugging Face, solo investigación | Adaptador con evaluación interna no cualificada |
| Qwen/Qwen3.5-0.8B | 0,8 B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base sin ajuste; referencia directa |
| Adaptadores LoRA comunitarios sobre Qwen | variable | depende del base | variable | Hugging Face | Sin benchmarks comparables publicados en la información disponible |

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El adaptador puede no aplicarse en absoluto: con `AutoModelForCausalLM` bajo transformers 5.18, PEFT aplica 0 de 192 tensores y el resultado es idéntico al modelo base. Cualquier métrica sin cobertura de claves verificada es inválida.
- La model card declara `publication_eligible: false` y `autonomy_eligible: false`; no debe usarse en producción ni en sistemas autónomos.
- El único resultado declarado (1/5 en una puerta de 5 ejemplos) no es estadísticamente significativo y no está verificado (`verified: false`).
- No se han ejecutado benchmarks estándar (`standard_benchmarks: NOT_RUN`).
- Idiomas: solo inglés declarado; no hay evidencia de calidad en castellano ni en otras lenguas.
- Riesgo de alucinación: no cuantificado en la información disponible; el tamaño de 0,8 B implica mayor propensión a errores factuales que modelos mayores.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia apache-2.0 permite uso comercial del artefacto, pero las etiquetas `research-only` y `proposal-only` de la model card desaconsejan explícitamente ese uso; conviene revisar la licencia del modelo base Qwen3.5-0.8B por separado.
- El checkpoint fusionado incluido en el repositorio no tiene recibo held-out propio y no añade ninguna garantía sobre el adaptador.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Revisión citada en el recibo de evaluación: https://huggingface.co/SZLHOLDINGS/chaski-r2/tree/25451cf8298962cea18413dbbf38dc88574f01b1
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código y recibos (referenciado en la model card): szl-holdings/szl-forge, ruta `tools/geh_v8/evidence_sandbox/chaski_probe/` (issue #444)
- Banner del repositorio: https://huggingface.co/SZLHOLDINGS/chaski-r2/resolve/main/assets/banner.svg
