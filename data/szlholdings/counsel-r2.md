# SZLHOLDINGS/counsel-r2

## Resumen

counsel-r2 es un adaptador LoRA (PEFT) publicado por SZL Holdings sobre el modelo base Qwen3.5-0.8B, dentro de la familia que el autor denomina "Llamk'aq · line E" y con la etiqueta vertical "counsel". No se trata de un modelo entrenado desde cero, sino de un ajuste fino de bajo rango sobre un transformer de 0,8 mil millones de parametros, orientado a generacion de texto conversacional en un dominio vertical de asesoria o consejo ("counsel lane").

La relevancia del artefacto no esta en su tamano ni en sus capacidades generales, sino en la metodologia de publicacion: el autor adjunta recibos de entrenamiento verificables (esquema `szl.training_receipt.v2`, estado MEASURED) con valores concretos como 59 filas de dataset, 120 pasos y una perdida de entrenamiento de 1,7202, ademas de un smoke eval sin puntuaciones declaradas. La model card explicita que el entrenamiento no equivale a aprobacion de despliegue y que el modelo no esta desplegado.

El adaptador usa rsLoRA con rango 8 y alpha 16 sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj), con un corte de comportamiento declarado como "fail-closed": las afirmaciones deben llevar fuentes o ser rechazadas. La licencia declarada es Apache 2.0 y el repositorio no contiene pesos completos, solo los artefactos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA rsLoRA |
| Parametros totales | 0,8B en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la informacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones propias de Qwen3.5-0.8B, no documentadas aqui) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`) mediante PEFT con la variante rsLoRA, rango 8 y alpha 16, restringida a las proyecciones de atencion q_proj, k_proj, v_proj y o_proj. El entrenamiento se realizo con Unsloth (QLoRA segun la card), semilla 20260721, sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft` (revision `903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb`) combinado con turnos verticales gobernados. El recibo registra 59 filas, 120 pasos y una perdida de entrenamiento de 1,7202.

El autor documenta un "corte" de comportamiento para el carril Counsel: atencion unicamente, con afirmaciones que deben llevar fuentes o ser rechazadas (fail-closed). No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. El smoke eval (`evaluations/smoke-eval-r1.json`) registra salidas medidas pero no declara puntuaciones.

## Capacidades

- Generacion de texto conversacional en un dominio vertical de asesoria ("counsel").
- Comportamiento fail-closed declarado: el modelo debe rechazar afirmaciones sin fuente en lugar de responder sin respaldo.
- Ajuste especifico sobre turnos verticales gobernados del dataset doctrinal del autor.
- Capacidades generales heredadas de Qwen3.5-0.8B (no documentadas en esta ficha).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asesoria conversacional con trazabilidad: el corte fail-closed del carril Counsel permite usar el adaptador en flujos donde cada afirmacion debe ir acompanada de una fuente o ser rechazada, adecuado para prototipos de asistencia documental.
- Clasificacion y filtrado de respuestas sin respaldo: el adaptador puede emplearse como capa de rechazo en pipelines de generacion aumentada por recuperacion, descartando salidas que no citan evidencia.
- Prototipado rapido en hardware modesto: al ser un adaptador sobre un base de 0,8B, permite experimentar con ajuste de dominio en una unica GPU de consumo sin reentrenar el modelo completo.
- Investigacion sobre metodologia de publicacion: los recibos de entrenamiento verificables (esquema v2, estado MEASURED) sirven como referencia para reproducir flujos de auditoria de modelos.
- Evaluacion de tecnicas PEFT: el uso de rsLoRA rango 8 sobre proyecciones de atencion es un caso concreto para comparar variantes de bajo rango en modelos pequenos.
- Base para ajustes verticales posteriores: el adaptador puede servir como punto de partida para nuevos carriles verticales dentro de la misma familia, reutilizando el dataset doctrinal del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un smoke eval (`evaluations/smoke-eval-r1.json`) que registra salidas medidas pero no declara puntuaciones, y el autor indica explicitamente que el despliegue esta condicionado a una evaluacion sustantiva pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; un modelo base de 0,8B en precision de 16 bits requiere aproximadamente 1,6 GB solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el base es apto para GPU de consumo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del base de 0,8B, aunque no se documenta en la card.
- Opciones de despliegue: transformers + peft (flujo documentado en el quickstart de la card). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/counsel-r2 | 0,8B (base) + LoRA | no disponible | apache-2.0 | safetensors (adaptador) | Ajuste vertical fail-closed con recibos verificables |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible en esta ficha | safetensors | Modelo generalista sin ajuste de dominio |
| Otros adaptadores LoRA sobre modelos de menos de 1B | variable | variable | variable | safetensors | No se dispone de comparaciones publicadas con este adaptador |

No se dispone de datos de rendimiento comparativo entre counsel-r2 y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no esta desplegado y que el entrenamiento no constituye aprobacion de despliegue; el uso en produccion requiere revision del propietario y una evaluacion sustantiva.
- El dataset de entrenamiento es muy reducido (59 filas, 120 pasos), lo que limita la generalizacion del ajuste de dominio.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5-0.8B hereda los sesgos del modelo base y del corpus doctrinal del autor.
- Riesgo de alucinacion: el corte fail-closed es una intencion de diseno declarada, no una garantia verificada; no hay evaluacion sustantiva publicada que lo confirme.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar cobertura multilingue o conversaciones de contexto largo.
- La licencia Apache 2.0 se declara en el YAML, pero no se detallan restricciones adicionales de uso comercial del dataset doctrinal subyacente.
- El repositorio tiene 0,0 GB de tamano reportado y no incluye pesos completos del modelo base; es necesario descargar el base por separado.
- La card incluye etiquetas de razonamiento y convenciones de nomenclatura propias del autor que no implican validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/counsel-r2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Repositorio de codigo: https://github.com/szl-holdings/counsel
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/counsel-r2/blob/62271091e1eaf576864e9c6d4840de7472ab0f71/adapter-unsloth/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/counsel-r2/blob/62271091e1eaf576864e9c6d4840de7472ab0f71/evaluations/smoke-eval-r1.json
