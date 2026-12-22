# SZLHOLDINGS/sentra-r1

## Resumen

`sentra-r1` es un adaptador LoRA publicado por SZL Holdings sobre el modelo base `unsloth/Qwen3.5-0.8B`, orientado a un vertical de gobernanza y políticas ("governance/policy vertical") dentro de lo que el autor denomina "a11oy estate". No es un modelo entrenado desde cero: se trata de un adaptador PEFT de rango bajo (r=8, alpha=16) entrenado con el patrón QLoRA de Unsloth durante 120 pasos sobre un conjunto de datos muy pequeño (51 filas del dataset `SZLHOLDINGS/szl-1-doctrine-sft`), con una pérdida de entrenamiento final registrada de 1,6853.

Su propuesta técnica es aplicar una doctrina "fail-closed" al comportamiento del modelo: las decisiones gobernadas deben llevar estados de verdad explícitos y los efectos quedan en espera (HOLD) hasta que un humano complete el enlace de autorización. El modelo hereda la arquitectura y la ventana de contexto del base Qwen3.5-0.8B, aunque la model card no documenta esos valores de forma explícita.

Es relevante como ejemplo de adaptador vertical de escala muy reducida con trazabilidad de artefactos (recibos de entrenamiento y auditoría con hashes SHA-256), pero su utilidad práctica está fuertemente limitada por el tamaño de los datos de entrenamiento y la ausencia de benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `unsloth/Qwen3.5-0.8B`; arquitectura del base no detallada en la model card |
| Parámetros totales | No disponible (adaptador LoRA r=8, alpha=16; parámetros del base no indicados en la card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (entrenamiento con patrón QLoRA de Unsloth; cuantizaciones publicadas no indicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 y alpha 16 acoplado a `unsloth/Qwen3.5-0.8B`, entrenado con el patrón QLoRA de Unsloth durante 120 pasos. El `training_receipt.json` del repositorio registra el modelo base `Qwen/Qwen3.5-0.8B` en la revisión `2fc06364715b967f1860aea9cf38778875588b17`, el dataset `SZLHOLDINGS/szl-1-doctrine-sft` en la revisión `091bf9a5df693649d129974e20af2014e78a4e1e`, 51 filas y una pérdida de entrenamiento de 1,6853. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación declarada no es arquitectónica sino de gobernanza: el adaptador se presenta como un "deny-kernel" que impone una doctrina fail-closed, con estados de verdad explícitos en las decisiones y bloqueo de efectos hasta la confirmación humana. El repositorio incluye un `smoke_eval.json` con salidas medidas pero sin puntuaciones declaradas, y un sistema de recibos firmados (manifiesto `szl-holo-card/v1.1` con firma `.sig`) que permite auditar la procedencia de los artefactos.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Aplicación de reglas de gobernanza y políticas según la doctrina fail-closed del autor.
- Emisión de estados de verdad explícitos en decisiones gobernadas (según la descripción de la card).
- Bloqueo de efectos hasta confirmación humana (HOLD hasta el enlace de autorización).
- Capacidades heredadas del base Qwen3.5-0.8B no documentadas en la card.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Validación de políticas internas: el adaptador puede usarse como capa de comprobación en un pipeline de decisión donde cada salida deba incluir un estado de verdad explícito antes de ejecutar una acción, aprovechando la doctrina fail-closed declarada.
- Puerta de aprobación humana en flujos automatizados: integrar el modelo como paso previo a operaciones sensibles, de modo que los efectos queden en HOLD hasta que un operador confirme, tal como describe la card.
- Clasificación de solicitudes con trazabilidad: su sistema de recibos firmados y auditoría permite registrar qué versión del adaptador tomó cada decisión en entornos donde se exige procedencia verificable.
- Prototipado de asistentes conversacionales de bajo coste: al ser un adaptador sobre un modelo de 0,8B, puede desplegarse en hardware modesto para experimentar con flujos conversacionales antes de escalar a un modelo mayor.
- Evaluación de técnicas de adaptación vertical: sirve como caso de estudio reproducible de LoRA/QLoRA con datasets muy pequeños (51 filas) y métricas de entrenamiento registradas.
- Auditoría de cumplimiento en entornos regulados: los artefactos `holo-manifest-v1-1.json`, `training_receipt.json` y `smoke_eval.json` con hashes SHA-256 permiten reconstruir la cadena de entrenamiento para revisiones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un `smoke_eval.json` con salidas medidas, pero la propia card indica que no se declaran puntuaciones ("state=MEASURED outputs, no scores claimed").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 0,8B, la huella es la del base más el adaptador, pero no se publican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del base (0,8B) es previsible que quepa en GPU de consumo, aunque no hay confirmación en la card.
- Opciones de despliegue: la librería declarada es `peft`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias

- Entrenamiento con solo 51 filas y 120 pasos: el adaptador tiene una cobertura de dominio muy estrecha y es probable que generalice mal fuera de su vertical.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.
- Sin datos de idiomas soportados: no se puede garantizar el comportamiento en castellano u otros idiomas.
- Sin longitud de contexto documentada: no se puede planificar el uso en conversaciones o documentos largos.
- Riesgo de alucinación: no evaluado; el `smoke_eval.json` no aporta puntuaciones.
- La doctrina fail-closed y los estados de verdad son una convención del autor; no hay evidencia independiente de que el modelo los aplique de forma fiable.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Qwen3.5-0.8B` y del dataset de entrenamiento.
- El repositorio aparece con tamaño 0,0 GB y 296 descargas; la documentación mezcla artefactos de auditoría con la ficha técnica, lo que dificulta extraer especificaciones estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/sentra-r1
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Organización en GitHub: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/sentra-r1/blob/3e306eeebbc98570fa5fefd56fe1bc57aa251016/training_receipt.json
- Evaluación smoke: https://huggingface.co/SZLHOLDINGS/sentra-r1/blob/3e306eeebbc98570fa5fefd56fe1bc57aa251016/smoke_eval.json
- Manifiesto holo: https://huggingface.co/SZLHOLDINGS/sentra-r1/blob/3e306eeebbc98570fa5fefd56fe1bc57aa251016/holo/holo-manifest-v1-1.json
