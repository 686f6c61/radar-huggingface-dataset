# SZLHOLDINGS/counsel-r2

## Resumen

Llamk'aq counsel-r2 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen3.5-0.8B, publicado por SZL Holdings dentro de su familia de modelos verticales denominada Llamk'aq (línea E). No se trata de un modelo completo, sino de un conjunto de pesos de adaptación de rango bajo que modifican el comportamiento del modelo base para una tarea concreta: el llamado "carril Counsel" o lane de asesoramiento, en el que las respuestas deben llevar fuentes o ser rechazadas de forma explícita (política que el autor denomina fail-closed). El adaptador se entrenó con QLoRA y rsLoRA de rango 8 sobre las proyecciones de atención (q_proj, k_proj, v_proj, o_proj), con un total de 120 pasos y 59 filas del dataset SZLHOLDINGS/szl-1-doctrine-sft.

El modelo es relevante como ejemplo de adaptación vertical hiperespecializada de un modelo pequeño (0,8B parámetros) mediante LoRA: en lugar de desplegar un modelo grande generalista, el autor persigue un comportamiento acotado y auditable con trazabilidad de recibos de entrenamiento (loss medida de 1,7202, revisiones fijadas del modelo base y del dataset, hashes sha256). La model card insiste explícitamente en que la finalización del entrenamiento no equivale a aprobación de despliegue y que el modelo no está desplegado.

La información pública disponible es escasa: no se declaran idiomas soportados, no hay resultados de benchmarks con puntuaciones y el repositorio ocupa 0,0 GB, coherente con un adaptador pequeño. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only Qwen3.5-0.8B; adaptador PEFT |
| Parametros totales | no disponible (adaptador LoRA de rango 8; el modelo base declara 0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento QLoRA; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json); PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B (revisión fijada 2fc06364715b967f1860aea9cf38778875588b17) mediante rsLoRA de rango 8 y alpha 16, únicamente sobre las proyecciones de atención q_proj, k_proj, v_proj y o_proj. El entrenamiento se realizó con QLoRA y la herramienta Unsloth, con semilla 20260721, sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (revisión 903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb) más turnos verticales gobernados. El recibo de entrenamiento (szl.training_receipt.v2) registra 59 filas, 120 pasos y una pérdida de entrenamiento medida de 1,7202.

La innovación declarada no es arquitectónica sino de gobernanza: el autor publica recibos de entrenamiento con hashes verificables, una evaluación de humo (smoke eval) que registra salidas medidas sin reclamar puntuaciones, y una política de "carril" en la que las afirmaciones deben llevar fuente o ser rechazadas. No se documentan detalles sobre el volumen total de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation) heredada del modelo base Qwen3.5-0.8B.
- Comportamiento de asesoramiento con política fail-closed: las afirmaciones deben citar fuente o rechazarse, según la definición del carril Counsel.
- Adaptación vertical específica para dominios gobernados mediante el dataset de doctrina del autor.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistencia documental con citación obligatoria: el adaptador está entrenado para que las respuestas incluyan fuente o se rechacen, lo que encaja en flujos donde una afirmación sin respaldo es peor que una abstención.
- Filtrado y rechazo de consultas fuera de alcance: la política fail-closed permite usar el modelo como primera capa de triaje que deriva a revisión humana cuando no puede fundamentar la respuesta.
- Prototipado rápido de verticales de asesoramiento: al ser un adaptador LoRA de rango 8 sobre un base de 0,8B, se puede cargar junto al base con transformers + peft en entornos de experimentación con recursos limitados.
- Evaluación de pipelines de gobernanza de IA: los recibos de entrenamiento y la smoke eval permiten auditar la trazabilidad del proceso (revisiones, hashes, loss medida) como parte de un estudio de reproducibilidad.
- Investigación sobre adaptación vertical de modelos pequeños: sirve como caso de estudio de cómo un LoRA de atención exclusiva modifica el comportamiento de un modelo de 0,8B con 59 filas y 120 pasos.
- Integración en sistemas de control con verificación humana: dado que el autor declara que el despliegue está condicionado a revisión del propietario y a una evaluación sustantiva, el modelo se usaría en entornos internos con supervisión, no en producción abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una evaluación de humo (evaluations/smoke-eval-r1.json) que registra salidas medidas sin reclamar puntuaciones, y un único valor de pérdida de entrenamiento medida de 1,7202 sobre 59 filas y 120 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre un base de 0,8B, la carga conjunta del base y del adaptador es ligera y cabe en GPU de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? Sí, previsiblemente, por el tamaño del modelo base (0,8B), aunque no se documenta una configuración concreta.
- Opciones de despliegue: carga mediante transformers + peft (documentado en la quickstart de la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| Llamk'aq counsel-r2 | Adaptador LoRA sobre 0,8B | no disponible | Adaptador PEFT vertical | Apache 2.0 | Política fail-closed, recibos de entrenamiento auditables |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Modelo completo | según el autor del base | Modelo generalista sobre el que se aplica el adaptador |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre modelos equivalentes de la misma categoría |

## Limitaciones y advertencias

- El modelo no está desplegado: el autor declara explícitamente que el despliegue está condicionado a revisión del propietario y a una evaluación sustantiva.
- El entrenamiento se realizó con solo 59 filas y 120 pasos, lo que limita la cobertura y generalización del adaptador.
- No se han publicado benchmarks con puntuaciones; la única evaluación es una smoke eval sin métricas de calidad.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- No se documenta la longitud de contexto efectiva del adaptador ni del base en esta ficha.
- Riesgo de alucinación: aunque la política fail-closed busca mitigarlo, no hay evidencia publicada de su eficacia medida.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-0.8B por separado.
- La model card advierte que un enlace de tarjeta es metadatos de descubrimiento y no atestación del productor (producer_verified no reclamado).

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/counsel-r2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/counsel-r2/blob/62271091e1eaf576864e9c6d4840de7472ab0f71/adapter-unsloth/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/counsel-r2/blob/62271091e1eaf576864e9c6d4840de7472ab0f71/evaluations/smoke-eval-r1.json
- Recibo Unsloth: https://huggingface.co/SZLHOLDINGS/counsel-r2/blob/62271091e1eaf576864e9c6d4840de7472ab0f71/training_receipt.unsloth.json
- Repositorio GitHub: https://github.com/szl-holdings/counsel
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
