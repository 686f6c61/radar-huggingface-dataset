# SZLHOLDINGS/chaski-5050

## Resumen

chaski-5050 es un adaptador LoRA (formato PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generación de texto conversacional en inglés. No es un modelo entrenado desde cero: se trata de un fine-tune declarado sobre el checkpoint de Qwen, con 192 tensores de adaptador y una pérdida de entrenamiento registrada de 2,228 (valor medido según la propia model card). El repositorio incluye además, en su raíz, un checkpoint fusionado en precisión completa (`model.safetensors` + `config.json`) generado mediante una fusión CPU documentada del adaptador en su base.

La relevancia de esta ficha es más metodológica que de rendimiento: el autor etiqueta el artefacto como `research-only` y `proposal-only`, marca `publication_eligible: false` y `autonomy_eligible: false`, y declara explícitamente que no se han ejecutado benchmarks estándar (`STD BENCH: NOT_RUN`, `EVAL: UNKNOWN`, `HELD-OUT: FAIL`). La model card documenta un problema técnico concreto de carga bajo transformers 5.18: el adaptador está indexado según el layout multimodal (`Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`) y, al instanciarse con `AutoModelForCausalLM` (`Qwen3_5ForCausalLM`), PEFT aplica 0 de los 192 tensores y el resultado es el modelo base sin modificar.

Por tanto, chaski-5050 debe tratarse como un adaptador experimental de trazabilidad detallada, no como un modelo listo para producción. Cualquier evaluación que se publique sobre él debe reportar la cobertura de claves del adaptador (192/192) y la clase de loader empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA PEFT sobre Qwen/Qwen3.5-0.8B; layout de módulo multimodal `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | No disponible (recuento de parámetros sin verificar; el tamaño de pesos no debe inferirse del mismo) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT + checkpoint fusionado `model.safetensors` en la raíz del repo) |

## Arquitectura y entrenamiento

El artefacto de registro es un adaptador LoRA de 192 tensores sobre Qwen/Qwen3.5-0.8B, con `artifact_class: ADAPTER` e `originality: FINETUNE_DISCLOSED_BASE`. Según la model card, las claves de los tensores corresponden al layout del módulo de lenguaje del modelo multimodal (`base_model.model.model.language_model.layers.*`), lo que impone una restricción de carga: con `AutoModelForCausalLM` bajo transformers 5.18 se instancia `Qwen3_5ForCausalLM` (`model.layers.*`), PEFT aplica 0/192 tensores y solo emite un aviso, devolviendo el modelo base. El autor documenta que este comportamiento se observó y registró en el adaptador hermano `SZLHOLDINGS/chaski-r2`, que comparte el mismo layout de claves.

El entrenamiento se realizó sobre el dataset `SZLHOLDINGS/verticals-sft-v1` (SFT), con una pérdida final de 2,228136855544466 etiquetada como `MEASURED`. No se documentan el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. El repositorio incluye un checkpoint fusionado en precisión completa obtenido mediante una fusión CPU con recibo (`merge_receipt.json`); el autor aclara que las cifras de la model card corresponden al adaptador y que los bytes fusionados no añaden ninguna afirmación ni recibo held-out propio. El hash SHA-256 del adaptador es `620b3488fac2ebc6518090424de5b3c6a182293cf52dfd5bd9f886f54aef0df5`.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, `conversational`).
- Fine-tune de instrucciones (SFT) sobre el dataset `verticals-sft-v1`.
- Distribución tanto como adaptador LoRA PEFT como checkpoint fusionado cargable con `transformers`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multietapa, matemáticas, código, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; la model card declara únicamente inglés.
- No se documenta ningún modo especial (thinking, visión, audio).

## Casos de uso

- Evaluación de adaptadores LoRA en pipelines de investigación: el repositorio sirve como caso de estudio reproducible de carga PEFT con layout multimodal, incluyendo el fallo silencioso de cobertura 0/192 bajo `AutoModelForCausalLM` en transformers 5.18.
- Auditoría de trazabilidad de artefactos: permite comparar el adaptador de registro con el checkpoint fusionado mediante `merge_receipt.json` y el hash SHA-256 del adaptador, útil en flujos internos de control de versiones de modelos.
- Experimentos de fine-tune de bajo coste sobre modelos de menos de 1B de parámetros: el adaptador se apoya en Qwen3.5-0.8B, lo que permite iterar en CPU o en GPU de gama de consumo para tareas de generación de texto en inglés.
- Validación de gate de publicación: los campos `evals: HISTORICAL_TRAINING_NONE_SEPARATE_GATE_FAIL`, `publication_eligible: false` y `HELD-OUT: FAIL` lo convierten en un ejemplo de artefacto retenido por un gate de calidad, útil para diseñar procesos de aprobación internos.
- Reproducción de entrenamiento SFT sobre un dataset propio: el dataset `SZLHOLDINGS/verticals-sft-v1` y la pérdida de entrenamiento medida permiten contrastar recetas de fine-tune conversacional en inglés.
- Pruebas de compatibilidad de loader: sirve para verificar que una versión de transformers/PEFT aplica correctamente los 192 tensores antes de desplegar cualquier adaptador con este layout de claves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente `standard_benchmarks: NOT_RUN`, `EVAL: UNKNOWN`, `HELD-OUT: FAIL` y `STD BENCH: NOT_RUN`. El único dato numérico de entrenamiento es `train_loss: 2.228136855544466` (etiquetado como `MEASURED`).

## Requisitos de hardware

- VRAM estimada: no disponible para este adaptador. El autor advierte explícitamente que el alcance del recuento de parámetros no está verificado y que no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El tamaño total del repositorio es de 7,7 GB, dato que corresponde al conjunto del repositorio (adaptador más checkpoint fusionado) y no a un requisito de inferencia del adaptador.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no determinado; el modelo base declarado es Qwen/Qwen3.5-0.8B, pero no se documentan requisitos de memoria para el adaptador ni para el checkpoint fusionado.
- Opciones de despliegue: PEFT + `transformers` es la ruta documentada. El checkpoint fusionado de la raíz es cargable con `transformers`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Advertencia de despliegue: si se usa `AutoModelForCausalLM` con transformers 5.18, el adaptador no se aplica (0/192 tensores) y se obtiene el modelo base. Debe verificarse la cobertura de claves del adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SZLHOLDINGS/chaski-5050 | Adaptador LoRA sobre Qwen3.5-0.8B | No disponible (recuento sin verificar) | No disponible | Sin benchmarks (`STD BENCH: NOT_RUN`) | Apache 2.0 | Público en Hugging Face, `research-only` en metadatos |
| SZLHOLDINGS/chaski-r2 | Adaptador LoRA sobre el mismo layout de claves | No disponible | No disponible | No disponible | No disponible | Público en Hugging Face (citado en la model card) |
| Qwen/Qwen3.5-0.8B | Modelo base | 0,8B (según el identificador) | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Público en Hugging Face |

No se dispone de datos de rendimiento comparativos para ninguno de los modelos de la tabla, por lo que la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- No apto para producción según los propios metadatos: `research-only`, `proposal-only`, `publication_eligible: false`, `autonomy_eligible: false`.
- Sin evaluación independiente: `EVAL: UNKNOWN`, `HELD-OUT: FAIL`, `SIGNED: GAP`, `STD BENCH: NOT_RUN`. No existe evidencia de rendimiento fuera del conjunto de entrenamiento.
- Riesgo de fallo silencioso en la carga: con `AutoModelForCausalLM` en transformers 5.18, se aplican 0 de los 192 tensores del adaptador; cualquier resultado debe acompañarse de la cobertura de claves y de la clase de loader.
- El recuento de parámetros no está verificado; no debe deducirse tamaño de pesos ni de VRAM a partir del mismo.
- El checkpoint fusionado de la raíz no dispone de recibo held-out propio y no añade afirmaciones respecto al adaptador.
- Idioma: únicamente inglés; no se documenta soporte multilingüe ni de otros idiomas.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos.
- Riesgo de alucinación: no evaluado, al no existir benchmarks ni pruebas held-out.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero los metadatos del artefacto lo restringen a uso de investigación y propuesta (`research-only`, `proposal-only`), lo que debe considerarse antes de cualquier uso comercial.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas.
- La model card declara la doctrina `v11-LOCKED` del autor y un campo `lambda` descrito como conjetura asesora, no como teorema; no constituye una garantía técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-5050
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Adaptador hermano citado: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Repositorio citado en la model card: `szl-holdings/szl-forge` (evidencia en `tools/geh_v8/evidence_sandbox/chaski_probe/`, referencia #444) – sin URL directa disponible en la información proporcionada.
