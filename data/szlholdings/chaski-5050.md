# SZLHOLDINGS/chaski-5050

## Resumen

chaski-5050 es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generacion de texto conversacional en ingles. El repositorio se presenta explicitamente como un artefacto de investigacion ("proposal-only", "research-only") y no como un modelo listo para produccion: la propia model card declara `publication_eligible: false` y `autonomy_eligible: false`. El adaptador tiene 752.393.024 parametros entrenables segun el recuento de safetensors, aunque el modelo base declarado es de aproximadamente 0,8 mil millones de parametros.

La relevancia de esta ficha no reside en su rendimiento, sino en su valor como caso documentado de gobernanza de artefactos de IA: la model card incluye un sistema de "evidence lattice" que marca explicitamente que evidencias existen (licencia, base, entrenamiento, GitHub) y cuales faltan o han fallado (evaluacion, firma, held-out, benchmarks estandar). Ademas, advierte de un problema tecnico concreto de carga: las claves del adaptador estan indexadas para la clase multimodal `Qwen3_5ForConditionalGeneration`, de modo que al cargarlo con `AutoModelForCausalLM` en transformers 5.18 se aplican 0 de los 192 tensores del adaptador y el resultado es el modelo base sin modificar.

El repositorio contiene tanto el adaptador LoRA como un checkpoint fusionado en precision completa (`model.safetensors` + `config.json`) generado por una fusion en CPU registrada en `merge_receipt.json`. No se han ejecutado benchmarks estandar y no existe una evaluacion held-out separada del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-0.8B); adaptador LoRA/PEFT |
| Parametros totales | 752.393.024 (recuento safetensors del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio publica safetensors; el adaptador es compatible con el ecosistema PEFT, pero no se documentan cuantizaciones especificas) |
| Idiomas soportados | Ingles (`en` en el YAML) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA + checkpoint fusionado en el directorio raiz) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (libreria PEFT) sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. Las claves de los tensores del adaptador siguen el esquema `base_model.model.model.language_model.layers.*`, correspondiente a la clase multimodal `Qwen3_5ForConditionalGeneration` / `AutoModelForImageTextToText`, lo que constituye una discrepancia relevante respecto al pipeline declarado (`text-generation`). La model card documenta que bajo transformers 5.18 la clase `AutoModelForCausalLM` instancia `Qwen3_5ForCausalLM` con claves `model.layers.*`, de modo que PEFT aplica 0 de los 192 tensores del adaptador y solo emite un aviso, devolviendo el modelo base intacto. Cualquier evaluacion que pretenda atribuir un resultado al adaptador debe reportar la cobertura de claves (192/192) y la clase de cargador empleada.

El entrenamiento se realizo sobre el dataset SZLHOLDINGS/verticals-sft-v1 (SFT). La perdida de entrenamiento medida es 2,228136855544466, etiquetada como `MEASURED` en el YAML. No se documentan el numero de tokens, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento posteriores. El campo `evals` indica `HISTORICAL_TRAINING_NONE_SEPARATE_GATE_FAIL`: no existe una evaluacion separada del adaptador y la puerta de calidad correspondiente ha fallado. Tampoco se han ejecutado benchmarks estandar (`standard_benchmarks: NOT_RUN`).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-0.8B.
- Ajuste fino supervisado (SFT) sobre un dataset de dominios verticales, segun la referencia a `SZLHOLDINGS/verticals-sft-v1`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el YAML marca `autonomy_eligible: false`.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada. La clave del adaptador corresponde a una clase multimodal del modelo base, pero no se documenta ninguna capacidad de vision efectiva en este artefacto.
- Checkpoint fusionado en precision completa cargable con `transformers`, generado mediante fusion en CPU registrada.

## Casos de uso

- Investigacion sobre gobernanza de artefactos de IA: el repositorio sirve como ejemplo documentado de model card con lattice de evidencias, trazabilidad de fusiones y advertencias de cargador. Util para equipos que disenan procesos de publicacion de adaptadores.
- Reproduccion de fallos de carga PEFT: el caso de las 192 claves no aplicadas bajo `AutoModelForCausalLM` permite construir pruebas de regresion en pipelines propios que verifiquen la cobertura de claves antes de evaluar un adaptador.
- Experimentacion con LoRA sobre modelos de menos de 1B: el adaptador y su base caben en GPU de consumo, lo que facilita ciclos rapidos de prueba en entornos de investigacion con recursos limitados.
- Generacion de texto conversacional en ingles para prototipos internos: adecuado solo como prueba de concepto, dado que no hay evaluacion separada ni benchmarks que respalden calidad.
- Estudio de fusion de adaptadores: el `merge_receipt.json` y el checkpoint fusionado permiten analizar la reproducibilidad de la fusion LoRA en CPU y comparar salidas del adaptador frente al modelo fusionado.
- Auditoria de afirmaciones en model cards: el contraste entre los campos `TRAIN: PRESENT`, `EVAL: UNKNOWN`, `HELD-OUT: FAIL` y `STD BENCH: NOT_RUN` constituye un material de estudio sobre como declarar (y no declarar) evidencia en artefactos publicados.
- Base para experimentos de SFT en dominios verticales: el dataset referenciado y la perdida medida permiten reutilizar la configuracion como punto de partida, siempre que se anada una evaluacion held-out propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente `standard_benchmarks: NOT_RUN` y `evals: HISTORICAL_TRAINING_NONE_SEPARATE_GATE_FAIL`, sin resultados de MMLU, HumanEval, GSM8K ni otras pruebas. El unico dato cuantitativo de rendimiento es la perdida de entrenamiento medida (2,228136855544466), que no es comparable con benchmarks de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo base de aproximadamente 0,8B parametros en precision completa (fp16) requiere del orden de 1,6 GB solo para pesos, mas overhead de activaciones y cache KV; el checkpoint fusionado del repositorio ocupa 7,7 GB en total, incluyendo adaptador, assets y ficheros auxiliares.
- GPU recomendadas: no documentadas por el autor. Por tamano, el modelo base es apto para GPU de consumo tipo RTX 3060/4060/4090 y para GPU de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base, aunque el autor no lo certifica.
- Opciones de despliegue: PEFT + transformers para el adaptador (con la advertencia de clase de cargador), o transformers con el checkpoint fusionado. No se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI; la condicion de adaptador LoRA y la clave multimodal complican el despliegue directo en algunos de estos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Evaluacion publicada | Disponibilidad |
|---|---|---|---|---|---|
| chaski-5050 (este) | 752.393.024 (adaptador) | No disponible | Apache 2.0 | No (gate fallido, sin benchmarks) | Hugging Face, adaptador + fusion |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible en esta ficha | Segun el modelo base (no verificada aqui) | Segun model card del base | Hugging Face |
| SZLHOLDINGS/chaski | No disponible | No disponible | Apache 2.0 (segun YAML del autor) | No disponible | Hugging Face; el autor indica `never_overwrite` |
| SZLHOLDINGS/chaski-r2 | No disponible | No disponible | No disponible | No disponible | Hugging Face; comparte el mismo esquema de claves de adaptador |

La comparacion con alternativas de la misma categoria (adaptadores LoRA de menos de 1B para texto) no puede completarse con datos verificables: no se dispone de resultados de benchmarks del presente modelo ni de los artefactos hermanos citados.

## Limitaciones y advertencias

- El autor declara el artefacto como "proposal-only" y "research-only"; `publication_eligible: false` y `autonomy_eligible: false`. No esta pensado para uso en produccion ni para operar de forma autonoma.
- No existe evaluacion separada del adaptador ni evaluacion held-out: el campo `evals` es `HISTORICAL_TRAINING_NONE_SEPARATE_GATE_FAIL` y `HELD-OUT: FAIL`.
- No se han ejecutado benchmarks estandar (`STD BENCH: NOT_RUN`), por lo que no hay evidencia publica de calidad, razonamiento, codigo o matematicas.
- Riesgo de carga silenciosa incorrecta: bajo transformers 5.18 con `AutoModelForCausalLM`, se aplican 0 de 192 tensores del adaptador y el modelo devuelve salidas del base. Cualquier resultado sin cobertura de claves 192/192 y clase de cargador declarada no demuestra que el adaptador se haya aplicado.
- El checkpoint fusionado en el directorio raiz no dispone de recibo held-out separado y no anade ninguna afirmacion de calidad; es un artefacto derivado del adaptador.
- Idiomas: solo ingles declarado; no hay soporte multilingue documentado, incluido el espanol.
- Longitud de contexto: no documentada; no debe asumirse la del modelo base sin verificacion.
- Sesgos y alucinaciones: no documentados por el autor; al ser un SFT sobre un dataset vertical no descrito en detalle, se desconocen la composicion, los sesgos y la tasa de alucinacion.
- Licencia Apache 2.0 declarada en el YAML, pero la model card no aclara las condiciones de uso comercial mas alla de la licencia; dado el caracter research-only del artefacto, conviene tratar el uso comercial como no recomendado sin una revision legal adicional.
- El repositorio incluye referencias a un sistema de gobernanza propietario (`doctrine: v11-LOCKED`, `lambda: Conjecture 1 — advisory, never a theorem`) que no constituye evidencia tecnica verificable.
- El estado del borrador es `HUB_PR_UNMERGED` y la evidencia de firma figura como `GAP`; la integridad criptografica del artefacto no esta completamente cubierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-5050
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Artefacto hermano citado: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Artefacto hermano citado: https://huggingface.co/SZLHOLDINGS/chaski
- Repositorio de codigo referenciado (szl-forge): no disponible como URL directa en la informacion proporcionada; la model card lo menciona como `szl-holdings/szl-forge` con commit fijado y la ruta `tools/geh_v8/evidence_sandbox/chaski_probe/`
- Banner del repositorio: https://huggingface.co/SZLHOLDINGS/chaski-5050/resolve/main/assets/banner.svg
