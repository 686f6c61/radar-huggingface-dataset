# SZLHOLDINGS/lyte-r2

## Resumen

lyte-r2 es un adaptador LoRA (PEFT) desarrollado por SZL Holdings que se monta sobre el modelo base Qwen3.5-0.8B, en su variante publicada por Unsloth. No es un modelo completo, sino un conjunto de pesos de adaptacion entrenados con rsLoRA de rango 8 y alpha 16 sobre las proyecciones de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj). El objetivo declarado es especializar un modelo pequeno de 0.8B de parametros en un dominio vertical propio de la organizacion, con un enfasis explicito en trazabilidad y auditoria.

La relevancia de esta ficha es metodologica mas que de rendimiento: el autor publica recibos de entrenamiento verificables (esquema `szl.training_receipt.v2`, estado MEASURED) con datos concretos como 59 filas de dataset, 120 pasos de entrenamiento y una perdida final de 0.7028. La model card advierte de forma explicita que la finalizacion del entrenamiento no equivale a aprobacion de despliegue y que el modelo no esta desplegado.

El repositorio tiene un tamano practicamente nulo (0.0 GB) y 140 descargas, sin likes, lo que es coherente con un adaptador LoRA de rango bajo sobre un modelo base de menos de mil millones de parametros. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni resultados de evaluacion sustantivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer Qwen3.5-0.8B; rango 8, alpha 16 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0.8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el entrenamiento se menciona como QLoRA) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con rsLoRA (rank-stabilized LoRA) de rango 8 y alpha 16, aplicado a las siete matrices lineales estandar de atencion y MLP del transformer base: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El modelo base es Qwen/Qwen3.5-0.8B en la revision `2fc06364715b967f1860aea9cf38778875588b17`, cargado a traves de la variante `unsloth/Qwen3.5-0.8B`. La ejecucion se identifica como "lyte-r2-20261126T061837Z" y se describe como una ejecucion QLoRA con recibos ("receipted") de la linea M5 verticals.

Los datos de entrenamiento provienen del dataset `SZLHOLDINGS/szl-1-doctrine-sft` (revision `903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb`), complementado con "governed vertical turns". El recibo registra 59 filas, 120 pasos de entrenamiento, semilla 20260721 y una perdida de entrenamiento medida de 0.7028. Se menciona auto packing y una "Light service lane" como configuracion de la ejecucion. No se documenta el numero total de tokens procesados, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable no es arquitectonica, sino de proceso: cada afirmacion de la model card se contrasta con recibos con hash SHA-256 y un audit de "claim check" que marca como VERIFIED la afirmacion MEASURED.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Especializacion vertical: el entrenamiento se orienta a "governed vertical turns" dentro de la doctrina propia de SZL Holdings, no a capacidades generales.
- Ajuste sobre un modelo base pequeno (0.8B), lo que hereda las capacidades del Qwen3.5-0.8B subyacente en la medida en que el adaptador no las degrade.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, vision, audio): no disponible (no declarado).

## Casos de uso

- Evaluacion de metodologia de entrenamiento auditable: el repositorio sirve como ejemplo practico de como documentar un ajuste LoRA con recibos verificables (perdida medida, revision del dataset, revision del modelo base) para equipos que necesitan trazabilidad en pipelines de ML.
- Prototipado de asistentes de dominio vertical sobre hardware modesto: al montar un adaptador de rango 8 sobre un modelo de 0.8B, se puede ejecutar en GPU de consumo para probar respuestas ajustadas a una doctrina interna antes de invertir en modelos mayores.
- Experimentos de investigacion sobre rsLoRA: la configuracion concreta (rango 8, alpha 16, siete matrices objetivo, auto packing) permite reproducir y comparar el efecto del rsLoRA frente a LoRA estandar en modelos sub-1B.
- Base para fine-tuning iterativo: el adaptador y su recibo de perdida (0.7028 tras 120 pasos con 59 filas) constituyen un punto de partida medible para continuar el ajuste con mas datos o mas pasos y comparar curvas de perdida.
- Integracion en pipelines de CI de modelos: los ficheros de recibo con hash SHA-256 y el "claim check" automatizado pueden incorporarse a un pipeline que valide que los artefactos publicados coinciden con lo entrenado.
- Formacion interna sobre PEFT: el quickstart de la model card (carga con `transformers` + `peft`) y la estructura del repositorio sirven como material didactico para ensenar a cargar y montar adaptadores LoRA.
- Despliegue en produccion: no recomendado con la informacion disponible; la propia model card indica que el modelo no esta desplegado y que el despliegue esta condicionado a revision del propietario y a una evaluacion sustantiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es un "smoke eval" (`evaluations/smoke-eval-r1.json`) cuyo estado es "MEASURED outputs, no scores claimed", es decir, registra salidas medidas pero no reclama puntuaciones. La perdida de entrenamiento registrada es 0.7028 tras 120 pasos sobre 59 filas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 0.8B, la huella vendra determinada por el modelo base y la precision de carga, no por el adaptador (que ocupa un espacio minimo en disco, repo de 0.0 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base (0.8B), es razonable esperar que quepa en GPU de consumo, pero el autor no lo documenta.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: carga mediante `transformers` + `peft`, segun el quickstart de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas. Como referencia estructural, el unico punto de comparacion implicito es el propio modelo base Qwen3.5-0.8B, sobre el que este adaptador anade especializacion vertical sin cambiar el tamano del modelo.

## Limitaciones y advertencias

- El modelo no esta desplegado y el autor indica explicitamente que la finalizacion del entrenamiento no equivale a aprobacion de despliegue; el despliegue esta condicionado a revision del propietario y a una evaluacion sustantiva.
- No hay puntuaciones de benchmark: el smoke eval registra salidas pero no reclamas scores, por lo que no existe evidencia publicada de calidad.
- Dataset de entrenamiento muy pequeno (59 filas, 120 pasos), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a la doctrina vertical concreta.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un ajuste sobre un modelo de 0.8B, el riesgo inherente del modelo base se mantiene.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no disponibles; el campo de idiomas figura como no disponible.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-0.8B y de la variante Unsloth por separado.
- Nomenclatura: el nombre visible "Llamk'aq" es un nombre de exhibicion en quechua propuesto en un registro de nombres; el identificador del repositorio no cambia.
- Trazabilidad: la model card distingue entre metadatos de descubrimiento y atestacion del productor, y no reclama `producer_verified`.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/lyte-r2
- Repositorio de codigo (receta y plano de control): https://github.com/szl-holdings/lyte-services
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/lyte-r2/blob/50b256e3a2d75f392bad9eef03f9a2fff6a16e6c/adapter-unsloth/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/lyte-r2/blob/50b256e3a2d75f392bad9eef03f9a2fff6a16e6c/evaluations/smoke-eval-r1.json
- Recibo Unsloth: https://huggingface.co/SZLHOLDINGS/lyte-r2/blob/50b256e3a2d75f392bad9eef03f9a2fff6a16e6c/training_receipt.unsloth.json
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
