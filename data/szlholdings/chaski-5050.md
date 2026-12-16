# SZLHOLDINGS/chaski-5050

## Resumen

chaski-5050 es un adaptador LoRA (formato PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generacion de texto conversacional en ingles. El repositorio contiene tanto el adaptador como un checkpoint fusionado en precision completa (`model.safetensors` + `config.json`) generado mediante una fusion en CPU documentada en `merge_receipt.json`. El artefacto de registro oficial es el adaptador; los pesos fusionados no anaden ninguna garantia adicional.

El modelo forma parte de la familia denominada Hamut'aq (linea A) dentro del ecosistema interno de SZLHOLDINGS, con etiquetas que lo marcan como `governed-ai`, `proposal-only` y `research-only`. La model card declara explicitamente `publication_eligible: false` y `autonomy_eligible: false`, y el estado de evaluacion es `HISTORICAL_TRAINING_NONE_SEPARATE_GATE_FAIL`, lo que indica que no supero una compuerta de evaluacion separada. No se han ejecutado benchmarks estandar (`standard_benchmarks: NOT_RUN`).

Su relevancia es limitada y de caracter experimental: se trata de un fine-tuning declarado sobre un modelo base pequeno (0.8B parametros) con licencia Apache 2.0, pero con multiples advertencias tecnicas documentadas por el propio autor, incluida una frontera de clase de cargador que puede provocar que el adaptador no se aplique en absoluto bajo ciertas versiones de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-0.8B; el base usa el modulo `Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`) |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; el modelo base es de 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador es PEFT/LoRA; el checkpoint fusionado esta en precision completa) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT + checkpoint fusionado `model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de 192 tensores aplicado sobre Qwen/Qwen3.5-0.8B, un transformer de 0.8B parametros. La model card indica que las claves del adaptador estan indexadas para el layout del modulo multimodal (`base_model.model.model.language_model.layers.*`), correspondiente a la clase `Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`. El repositorio incluye ademas un checkpoint fusionado en precision completa producido por una fusion en CPU del adaptador sobre su base declarada, con recibo en `merge_receipt.json`.

El entrenamiento se realizo sobre el dataset `SZLHOLDINGS/verticals-sft-v1` (SFT). La perdida de entrenamiento medida es 2.228136855544466 (`train_loss_label: MEASURED`). No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La model card no reporta ninguna innovacion tecnica destacable (ni decodificacion especulativa, ni atencion lineal, ni modos de razonamiento). El hash SHA-256 del adaptador es `620b3488fac2ebc6518090424de5b3c6a182293cf52dfd5bd9f886f54aef0df5`.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`).
- Fine-tuning de instrucciones (SFT) sobre el modelo base Qwen3.5-0.8B.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue: solo ingles declarado.
- No se documenta vision, audio ni modo de razonamiento (thinking).
- El estado de evaluacion (`HISTORICAL_TRAINING_NONE_SEPARATE_GATE_FAIL`) indica que no hay evidencia de capacidades verificadas en una compuerta separada.

## Casos de uso

- Prototipado de investigacion sobre fine-tuning LoRA: el adaptador sirve como ejemplo reproducible de un SFT sobre Qwen3.5-0.8B, con hash y recibo de fusion documentados, adecuado para estudiar pipelines PEFT.
- Experimentos academicos de alineacion gobernada: las etiquetas `governed-ai` y `proposal-only` lo situan como artefacto de estudio de flujos de publicacion con compuertas de evidencia, no como modelo de produccion.
- Pruebas de integracion de PEFT con transformers: util para validar la frontera de clase de cargador documentada (192/192 tensores del adaptador bajo `Qwen3_5ForConditionalGeneration` frente a 0/192 bajo `Qwen3_5ForCausalLM`).
- Generacion de texto en ingles de baja latencia en entornos con recursos limitados: al partir de un base de 0.8B, puede ejecutarse en GPU de consumo, aunque sin garantias de calidad por falta de benchmarks.
- Evaluacion comparativa de adaptadores: sirve como linea base negativa o de control en estudios que midan el efecto de adaptadores LoRA sobre el mismo base.
- Reproduccion de recibos de fusion: el `merge_receipt.json` y el checkpoint fusionado permiten verificar la fusion en CPU del adaptador sobre el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente `standard_benchmarks: NOT_RUN` y `evals: HISTORICAL_TRAINING_NONE_SEPARATE_GATE_FAIL`. El unico dato numerico de rendimiento es la perdida de entrenamiento medida: 2.228136855544466.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 0.8B parametros; el tamano del repositorio es de 7.7 GB (incluye adaptador y checkpoint fusionado en precision completa).
- GPU recomendadas: no disponible. Por el tamano del base (0.8B), es previsible que quepa en GPU de consumo, pero no se proporciona dato verificado.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del base, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: PEFT + transformers (libreria declarada `peft`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Advertencia de carga: bajo transformers 5.18, `AutoModelForCausalLM` instancia `Qwen3_5ForCausalLM` y PEFT aplica 0 de los 192 tensores del adaptador, devolviendo el modelo base sin cambios. Cualquier evaluacion debe reportar la cobertura de claves del adaptador (192/192) y la clase de cargador utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| chaski-5050 | Base 0.8B (adaptador LoRA) | No disponible | Apache 2.0 | Hugging Face (554 descargas) | `publication_eligible: false`, sin benchmarks |
| Qwen/Qwen3.5-0.8B | 0.8B | No disponible | No disponible en la informacion | Hugging Face | Modelo base declarado |
| SZLHOLDINGS/chaski-r2 | No disponible | No disponible | No disponible | Hugging Face | Adaptador hermano con el mismo layout de claves |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones separadas.
- Limitaciones de contexto o idioma: solo ingles declarado; longitud de contexto no disponible.
- Restricciones de licencia: la licencia YAML es Apache 2.0, pero las etiquetas `proposal-only` y `research-only`, junto con `publication_eligible: false` y `autonomy_eligible: false`, indican que el autor no lo considera apto para publicacion ni para uso autonomo.
- Caveat critico de produccion: la frontera de clase de cargador puede hacer que el adaptador no se aplique (0/192 tensores) bajo transformers 5.18 con `AutoModelForCausalLM`, devolviendo silenciosamente el modelo base.
- El checkpoint fusionado en el repositorio no tiene recibo de held-out separado y no anade ninguna garantia sobre el adaptador.
- Estado de evidencia: `EVAL: UNKNOWN`, `HELD-OUT: FAIL`, `SIGNED: GAP`, `STD BENCH: NOT_RUN`.
- El recuento de parametros del Hub no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El estado del borrador de la model card es `HUB_PR_UNMERGED`.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-5050
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Adaptador hermano: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Repositorio GitHub de origen (szl-forge): no disponible como URL directa en la informacion proporcionada
- Paper, blog o demo: no disponible
