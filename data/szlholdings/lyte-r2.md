# SZLHOLDINGS/lyte-r2

## Resumen

Llamk'aq lyte-r2 es un adaptador LoRA de tipo PEFT publicado por SZL Holdings sobre el modelo base `unsloth/Qwen3.5-0.8B`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación (rank-8, alpha-16, rsLoRA) entrenados mediante QLoRA con la librería Unsloth sobre un corpus doctrinal propio denominado `SZLHOLDINGS/szl-1-doctrine-sft`, complementado con turnos verticales gobernados del dominio inmobiliario ("a11oy-estate"). El resultado es un ajuste fino de propósito muy específico sobre un modelo de 0,8 mil millones de parámetros.

El modelo resuelve un problema acotado: inyectar un estilo de respuesta y un conjunto de convenciones ("doctrina") propias de SZL Holdings en un modelo pequeño, de forma que pueda desplegarse en entornos con recursos limitados. La relevancia de esta ficha es más metodológica que de rendimiento: el autor documenta el entrenamiento con recibos verificables (esquema `szl.training_receipt.v2`, estado MEASURED, pérdida de entrenamiento de 0,7028 sobre 59 filas y 120 pasos), lo que permite auditar qué se hizo y con qué datos, algo poco habitual en adaptadores de este tamaño.

Conviene subrayar que el propio autor declara explícitamente que el modelo **no está desplegado** y que la finalización del entrenamiento no constituye aprobación de despliegue. El conjunto de datos de entrenamiento es minúsculo (59 filas), por lo que el adaptador debe entenderse como una prueba de concepto de pipeline, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only Qwen3.5-0.8B; rank 8, alpha 16, aplicado a q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`), formato PEFT |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen, y utiliza la variante rsLoRA (rank-stabilized LoRA) con rango 8 y alpha 16. La superficie de adaptación cubre las proyecciones de atención (q, k, v, o) y las del bloque MLP (gate, up, down), lo que constituye una cobertura amplia para un adaptador de este tamaño. El entrenamiento se realizó con Unsloth en modo QLoRA, con empaquetado automático de secuencias y semilla fija 20260721, sobre la revisión `2fc06364715b967f1860aea9cf38778875588b17` del modelo base.

Los datos provienen del dataset `SZLHOLDINGS/szl-1-doctrine-sft` (revisión `903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb`) más turnos verticales gobernados. El recibo de entrenamiento registra 59 filas, 120 pasos y una pérdida de entrenamiento de 0,7028, con estado MEASURED. No se documenta el número total de tokens vistos, la composición detallada del dataset, ni si hubo fases de RLHF o DPO; tampoco se describe ninguna innovación técnica más allá del uso de rsLoRA y el empaquetado automático. El repositorio incluye un recibo de evaluación de humo (`smoke-eval-r1.json`) que registra salidas medidas pero sin puntuaciones declaradas.

## Capacidades

- Generación de texto conversacional en el dominio doctrinal para el que fue ajustado.
- Ajuste de estilo y convenciones de respuesta propias de SZL Holdings (tono, formato, terminología).
- Soporte de conversaciones multi-turno, heredado del modelo base.
- Capacidades de razonamiento, código y matemáticas: no verificadas en este adaptador; dependen íntegramente del modelo base y no se han evaluado.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Prototipado de asistentes verticales: el adaptador sirve para validar rápidamente cómo responde un modelo de 0,8B tras un ajuste doctrinal, antes de invertir en un entrenamiento con más datos.
- Pruebas de pipeline de ajuste fino: dado que el autor publica recibos verificables, el adaptador es útil como referencia para construir flujos de QLoRA con Unsloth y auditoría de entrenamiento.
- Respuestas con estilo corporativo fijo: en entornos internos donde se requiera un tono y una terminología homogéneos, el adaptador impone esas convenciones sobre el modelo base.
- Despliegue en hardware muy limitado: al ser un adaptador sobre un modelo de 0,8B, puede ejecutarse en CPU o en GPUs de gama baja para pruebas de concepto.
- Investigación sobre evaluación de adaptadores pequeños: permite estudiar cómo se comporta un LoRA entrenado con 59 filas y 120 pasos, y hasta qué punto generaliza.
- Base para iteraciones posteriores: el adaptador puede servir como punto de partida (merge o continuación del entrenamiento) para versiones con datasets mayores en el dominio inmobiliario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un archivo de evaluación de humo (`evaluations/smoke-eval-r1.json`) que registra salidas medidas, pero el autor indica explícitamente que no se declaran puntuaciones ("no scores claimed").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de un adaptador sobre un modelo de 0,8B, la huella vendrá determinada por el modelo base y la cuantización elegida.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base, cualquier GPU consumer moderna (RTX 3060 en adelante) debería ser suficiente en cuantización de 4 u 8 bits.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del modelo base; no confirmado por el autor.
- Opciones de despliegue: `transformers` + `peft` (documentado en el quickstart del repositorio). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/lyte-r2 | Adaptador sobre 0,8B | No disponible | LoRA PEFT | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo completo | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen pequeños | Variable | Heredado del base | LoRA PEFT | Variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, tipo y licencia.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo **no está desplegado** y que el despliegue está condicionado a revisión del propietario y a una evaluación sustantiva.
- El dataset de entrenamiento es muy reducido (59 filas, 120 pasos), lo que limita severamente la generalización y aumenta el riesgo de sobreajuste a la doctrina concreta.
- No se han publicado benchmarks ni puntuaciones de evaluación; el único artefacto es una evaluación de humo sin métricas.
- Riesgo de alucinación: no evaluado; al heredar el comportamiento del modelo base de 0,8B, es previsible un riesgo elevado en tareas de conocimiento factual.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento correcto fuera del idioma de entrenamiento.
- Longitud de contexto no declarada en la model card; debe consultarse la del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no otorga ninguna garantía de idoneidad ni de calidad de las salidas.
- La nomenclatura "Llamk'aq" es un nombre de visualización propuesto, no un identificador de repositorio; el ID real es `SZLHOLDINGS/lyte-r2`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/lyte-r2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/lyte-r2/blob/50b256e3a2d75f392bad9eef03f9a2fff6a16e6c/adapter-unsloth/training_receipt.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/lyte-r2/blob/50b256e3a2d75f392bad9eef03f9a2fff6a16e6c/evaluations/smoke-eval-r1.json
- Recibo Unsloth: https://huggingface.co/SZLHOLDINGS/lyte-r2/blob/50b256e3a2d75f392bad9eef03f9a2fff6a16e6c/training_receipt.unsloth.json
- Repositorio de cableado canónico: https://github.com/szl-holdings/lyte-services
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
