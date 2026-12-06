# SZLHOLDINGS/finance-r2

## Resumen

Llamk'aq finance-r2 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen3.5-0.8B, publicado por SZL Holdings bajo licencia Apache 2.0. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación (adapter_model.safetensors y adapter_config.json) que debe cargarse junto al modelo base mediante transformers y peft. Su propósito declarado es un ajuste vertical orientado al dominio financiero ("finance lane"), dentro de una familia interna denominada Llamk'aq · línea E.

El entrenamiento se documenta como una ejecución QLoRA con rsLoRA de rango 8 y alpha 16 aplicada sobre las proyecciones de atención y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El conjunto de datos declarado es SZLHOLDINGS/szl-1-doctrine-sft junto con turnos verticales gobernados, con 59 filas y 120 pasos de entrenamiento, alcanzando una pérdida de entrenamiento medida de 0,6858. La model card insiste en que el entrenamiento completado no equivale a aprobación de despliegue y que el modelo no está desplegado.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un adaptador de muy pequeño tamaño (repo de 0,0 GB) sobre un modelo base de 0,8B, con documentación centrada en la trazabilidad de recibos de entrenamiento (receipts) más que en capacidades medidas. No se publican benchmarks, idiomas soportados ni evaluaciones sustantivas, por lo que cualquier uso en producción requeriría una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-0.8B; rsLoRA rango 8, alpha 16, sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros totales | No disponible (adaptador; el modelo base es de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento QLoRA; no se especifican formatos de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json); librería peft |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-0.8B (revisión 2fc06364715b967f1860aea9cf38778875588b17) mediante PEFT con la variante rsLoRA. La configuración aplica rango 8 y alpha 16 sobre las siete proyecciones lineales del bloque transformer (atención y MLP), lo que constituye una superficie de adaptación completa de atención más MLP. El entrenamiento se realizó con Unsloth en modo QLoRA, con semilla 20260721.

El dataset declarado es SZLHOLDINGS/szl-1-doctrine-sft (revisión 903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb) más turnos verticales gobernados, con un total de 59 filas y 120 pasos de optimización. La pérdida de entrenamiento registrada es 0,6858, marcada como MEASURED en los recibos (training_receipt.unsloth.json, schema szl.training_receipt.v2). No se documentan tokens de entrenamiento, composición detallada del dataset ni fases de RLHF o DPO. La card indica explícitamente que los valores desconocidos se marcan como UNKNOWN en lugar de inventarse.

## Capacidades

- Generación de texto conversacional (pipeline text-generation), heredada del modelo base Qwen3.5-0.8B.
- Ajuste orientado a dominio financiero ("finance lane") según la declaración del autor; no se aportan evaluaciones que lo cuantifiquen.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- No se documentan capacidades especiales (modo thinking, visión, audio).

## Casos de uso

- Experimentación con adaptadores LoRA sobre modelos pequeños: el adaptador sirve como ejemplo reproducible de un flujo QLoRA con rsLoRA sobre Qwen3.5-0.8B, útil para estudiar configuraciones de rango y alpha en proyectos de ajuste fino.
- Prototipado de asistentes de dominio financiero en entornos de laboratorio: al estar ajustado sobre turnos de temática financiera, puede emplearse para generar borradores de respuestas en pruebas internas, siempre con evaluación propia previa.
- Investigación sobre trazabilidad de entrenamiento: los recibos (training_receipt.json, smoke-eval-r1.json) ofrecen un ejemplo de documentación de procedencia con hashes sha256 y revisiones fijadas, reutilizable como plantilla de auditoría.
- Docencia y formación en PEFT: la simplicidad del adaptador (rango 8, 59 filas de datos) permite explicar el ciclo completo de carga con transformers y peft en un cuaderno.
- Evaluación comparativa de adaptadores de bajo coste: al ocupar 0,0 GB, se puede desplegar en cualquier GPU consumer para comparar su comportamiento frente al modelo base sin ajustar.
- Pruebas de integración de pipelines de generación de texto: sirve para validar el cableado de carga de adaptadores en herramientas como vLLM o TGI antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica registrada es la pérdida de entrenamiento (train_loss = 0,6858) sobre 120 pasos, y un smoke eval (evaluations/smoke-eval-r1.json) que, según la card, contiene salidas medidas pero sin puntuaciones declaradas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 0,8B, la huella es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el modelo base de 0,8B; no se especifican modelos concretos (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del modelo base, aunque no se aportan cifras medidas.
- Opciones de despliegue: carga mediante transformers + peft (documentado en la quickstart de la card). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/finance-r2 | Adaptador sobre 0,8B | No disponible | Apache 2.0 | safetensors (PEFT) | Ajuste vertical financiero; sin benchmarks |
| Modelo base Qwen3.5-0.8B | 0,8B | No disponible | No disponible | No disponible | Referencia sin ajuste |
| Otros adaptadores LoRA de dominio financiero | Variable | No disponible | Variable | safetensors (PEFT) | No se dispone de comparación cuantitativa |

No se dispone de datos de rendimiento comparables en la información proporcionada; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- No se han publicado evaluaciones sustantivas: la card indica que el despliegue está condicionado a revisión del propietario y a una evaluación sustantiva; el modelo no está desplegado.
- El conjunto de entrenamiento es muy reducido (59 filas, 120 pasos), lo que limita la generalización y aumenta el riesgo de sobreajuste al estilo de los datos de ajuste.
- Riesgo de alucinación: no cuantificado; en dominio financiero este riesgo es especialmente crítico y no hay mitigaciones documentadas.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Longitud de contexto: no disponible; no se debe asumir la del modelo base sin verificación.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero debe verificarse la licencia del modelo base Qwen3.5-0.8B por separado.
- La card incluye avisos explícitos de que los valores ausentes se marcan como UNKNOWN; no deben inferirse datos no registrados en los recibos.
- El nombre "Llamk'aq" es una denominación de visualización propuesta; el identificador del repositorio no cambia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/finance-r2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/finance-r2/blob/55caa787e8ce83067d503cb34212559e5c0ae4c3/adapter-unsloth/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/finance-r2/blob/55caa787e8ce83067d503cb34212559e5c0ae4c3/evaluations/smoke-eval-r1.json
- Recibo Unsloth: https://huggingface.co/SZLHOLDINGS/finance-r2/blob/55caa787e8ce83067d503cb34212559e5c0ae4c3/training_receipt.unsloth.json
- Repositorio de cableado canónico: https://github.com/szl-holdings/szl-vertical-forge
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
