# SZLHOLDINGS/chaski-5050

## Resumen

chaski-5050 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generacion de texto conversacional en ingles. El repositorio se presenta explicitamente como un artefacto de investigacion gobernada ("governed-ai", "proposal-only", "research-only") y no como un modelo listo para produccion: la propia model card marca `publication_eligible: false` y `autonomy_eligible: false`, y declara que las evaluaciones estandar no se han ejecutado (`standard_benchmarks: NOT_RUN`, `evals: HISTORICAL_TRAINING_NONE_SEPARATE_GATE_FAIL`).

El adaptador se entreno sobre el dataset SZLHOLDINGS/verticals-sft-v1 con una perdida de entrenamiento medida de 2,2281 (`train_loss_label: MEASURED`). El repositorio, de 7,7 GB, contiene tanto los tensores LoRA como un checkpoint fusionado en precision completa (`model.safetensors` + `config.json`) generado mediante una fusion en CPU documentada en `merge_receipt.json`. La relevancia de esta ficha es principalmente como caso de estudio de trazabilidad y gobernanza de artefactos: el autor documenta un problema concreto de carga (el adaptador esta indexado para el layout multimodal `Qwen3_5ForConditionalGeneration`, por lo que `AutoModelForCausalLM` aplica 0 de los 192 tensores) que invalida silenciosamente cualquier evaluacion mal ejecutada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5; tensores indexados para el layout multimodal `Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText` |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; el autor advierte de no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precision completa fusionados y el adaptador LoRA) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT + checkpoint fusionado `model.safetensors`) |

Datos adicionales del repositorio: 192 tensores de adaptador, SHA-256 del adaptador `620b3488fac2ebc6518090424de5b3c6a182293cf52dfd5bd9f886f54aef0df5`, tamano del repo 7,7 GB, 563 descargas, 0 likes, creado el 2026-08-28 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango sobre Qwen/Qwen3.5-0.8B, cargado mediante la libreria PEFT. La model card documenta que los tensores del adaptador estan indexados con las claves del modulo multimodal (`base_model.model.model.language_model.layers.*`), correspondientes a la clase `Qwen3_5ForConditionalGeneration` o `AutoModelForImageTextToText`. Bajo transformers 5.18, `AutoModelForCausalLM` instancia `Qwen3_5ForCausalLM` con claves `model.layers.*`, de modo que PEFT aplica 0 de los 192 tensores y solo emite un aviso: el resultado es el modelo base sin adaptar. El autor verifico este comportamiento en el adaptador hermano `SZLHOLDINGS/chaski-r2`, que comparte exactamente el mismo layout de claves, obteniendo salidas byte-identicas al modelo base en los prompts de held-out.

El entrenamiento se realizo sobre el dataset SZLHOLDINGS/verticals-sft-v1, con una perdida de entrenamiento final de 2,228136855544466 (medida, no estimada). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas del adaptador mas alla de su configuracion LoRA. El repositorio incluye ademas un checkpoint fusionado en precision completa producido por una fusion en CPU con recibo (`merge_receipt.json`); la model card aclara que el artefacto de registro a efectos de cifras es el adaptador y que los bytes fusionados no anaden ninguna afirmacion nueva ni tienen recibo de held-out propio.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen/Qwen3.5-0.8B.
- Ajuste fino especifico de dominio sobre el dataset `verticals-sft-v1` (el contenido concreto de los verticales no esta disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card marca `autonomy_eligible: false`.
- Capacidades multilingues: solo ingles declarado en el YAML (`language: en`).
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles como capacidades declaradas; el layout de claves del adaptador es el del modulo multimodal de Qwen3.5, pero la model card no declara capacidades de vision para este artefacto.
- Trazabilidad y gobernanza: el artefacto incluye metadatos de auditoria (`szl-audit:2026-12-21`), doctrina versionada (`v11-LOCKED`), clase de artefacto (`ADAPTER`), origen declarado (`FINETUNE_DISCLOSED_BASE`) y estado de evidencia por tipo (LICENSE, BASE, TRAIN, EVAL, SIGNED, HELD-OUT, STD BENCH, GITHUB).

## Casos de uso

- Evaluacion de adaptadores LoRA en pipelines PEFT: el caso de uso mas realista es reproducir la carga del adaptador con la clase correcta (`Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`) y verificar la cobertura de 192/192 tensores antes de medir cualquier resultado, tal como exige la propia model card.
- Estudio de gobernanza de modelos: el repositorio sirve como ejemplo documentado de lattice de evidencia (LICENSE y BASE presentes, EVAL desconocido, HELD-OUT en FAIL, STD BENCH no ejecutado) para disenar procesos de auditoria de artefactos en organizaciones.
- Reproduccion de fusiones de adaptadores: el checkpoint fusionado y `merge_receipt.json` permiten validar flujos de fusion en CPU de un LoRA sobre su base declarada y comparar los bytes resultantes.
- Base para experimentos de ajuste fino conversacional en ingles sobre modelos de menos de 1.000 millones de parametros, partiendo del dataset `verticals-sft-v1` como referencia de datos.
- Deteccion de fallos silenciosos en cargas PEFT: el caso documentado de aplicar 0 de 192 tensores con `AutoModelForCausalLM` es directamente util como prueba de regresion en herramientas de evaluacion.
- Prototipado de asistentes conversacionales de dominio vertical en ingles, siempre que se asuma que no existen evaluaciones de calidad publicadas y que el autor desaconseja su uso como artefacto publicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente `standard_benchmarks: NOT_RUN`, `evals: HISTORICAL_TRAINING_NONE_SEPARATE_GATE_FAIL` y `HELD-OUT: FAIL` en el lattice de evidencia. El unico dato numerico de entrenamiento es `train_loss: 2.228136855544466` (etiquetado como `MEASURED`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explicitamente de no inferir el tamano de pesos ni la VRAM a partir del recuento de parametros del Hub, que no esta verificado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del modelo base Qwen/Qwen3.5-0.8B y del formato de carga (adaptador LoRA o checkpoint fusionado en precision completa), pero no se aportan cifras.
- Opciones de despliegue: la libreria declarada es PEFT (`library_name: peft`), con carga mediante transformers; el checkpoint fusionado es cargable con transformers segun la model card. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de despliegue critica: cualquier ejecucion debe registrar la clase de cargador utilizada y la cobertura de claves del adaptador (192/192); un registro sin esos campos no demuestra que el adaptador se haya aplicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/chaski-5050 | No disponible (adaptador sobre Qwen3.5-0.8B) | No disponible | Sin benchmarks; held-out FAIL | Apache 2.0 | Hugging Face, 563 descargas |
| SZLHOLDINGS/chaski-r2 | No disponible (adaptador hermano, mismo layout de claves) | No disponible | Sin benchmarks; salidas byte-identicas al base en held-out | No disponible | Hugging Face (mencionado en la model card) |
| Qwen/Qwen3.5-0.8B | 0,8B (segun el identificador del modelo base) | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (modelo base declarado) |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; la unica comparacion documentada es la del adaptador hermano `chaski-r2`, que comparte layout de claves y cuyo comportamiento de carga se uso como evidencia del fallo de aplicacion de tensores.

## Limitaciones y advertencias

- Artefacto marcado como `research-only`, `proposal-only` y `governed-ai`; `publication_eligible: false` y `autonomy_eligible: false`. No debe tratarse como modelo de produccion.
- Riesgo de fallo silencioso en la carga: con `AutoModelForCausalLM` bajo transformers 5.18 se aplican 0 de los 192 tensores del adaptador y solo se emite un aviso, devolviendo efectivamente el modelo base. Cualquier evaluacion sin verificacion de cobertura de claves es invalida.
- Ausencia total de evaluaciones: `standard_benchmarks: NOT_RUN`, `HELD-OUT: FAIL`, `EVAL: UNKNOWN`, `SIGNED: GAP`. No hay evidencia publicada de mejora sobre el modelo base.
- El checkpoint fusionado en precision completa no tiene recibo de held-out propio y no anade afirmaciones respecto al adaptador.
- Idiomas: solo ingles declarado; no hay soporte multilingue documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; sin benchmarks ni evaluaciones de held-out no es posible acotarlo.
- Restricciones de licencia: el YAML declara Apache 2.0, pero las etiquetas de la model card restringen el uso a investigacion y propuesta; conviene revisar la compatibilidad antes de cualquier uso comercial.
- Longitud de contexto: no documentada en la informacion disponible.
- El nombre en quechua "Hamut'aq 5050" es solo de visualizacion, propuesto en un registro de nombres; el identificador del repositorio no cambia.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-5050
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Adaptador hermano mencionado: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Repositorio de codigo citado (szl-forge, binding a commit fijado): no disponible como URL directa en la informacion proporcionada
- Banner del repositorio: https://huggingface.co/SZLHOLDINGS/chaski-5050/resolve/main/assets/banner.svg
