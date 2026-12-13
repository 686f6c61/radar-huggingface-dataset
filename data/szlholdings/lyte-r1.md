# SZLHOLDINGS/lyte-r1

## Resumen

Lyte-r1 (nombre de visualización Llamk'aq lyte-r1) es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base unsloth/Qwen3.5-0.8B. Se presenta como la "vertical services/ops" del denominado "estate" de SZL Holdings, con una doctrina de "fail-closed" y estados de verdad explícitos en las decisiones gobernadas. No es un modelo preentrenado desde cero, sino un ajuste fino de bajo rango (r=8, alpha=16) de 120 pasos sobre un conjunto de datos propio de instrucciones (SZLHOLDINGS/szl-1-doctrine-sft, 51 filas).

El modelo se distribuye como adaptador PEFT en formato safetensors, con licencia Apache 2.0, y está pensado para generación de texto conversacional. Su tamaño efectivo es el del base (0.8B parámetros), por lo que su relevancia práctica es limitada frente a modelos generalistas: se trata más de un artefacto de nicho para un pipeline interno concreto que de un modelo de propósito general.

La información publicada es escasa: la model card dedica más espacio a metadatos de auditoría, recibos criptográficos y elementos gráficos que a especificaciones técnicas del modelo. Los datos de entrenamiento (51 filas, 120 pasos, train_loss 0.6720) apuntan a un ajuste muy ligero, sin benchmarks de calidad publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen3.5-0.8B); adaptador LoRA PEFT |
| Parámetros totales | 0.8B (modelo base); adaptador LoRA con r=8, alpha=16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; el base admite las cuantizaciones de Qwen3.5-0.8B) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=8, alpha=16) entrenado sobre unsloth/Qwen3.5-0.8B, un transformer decoder-only de 0.8B parámetros. El entrenamiento siguió el patrón "unsloth QLoRA" del autor, con 120 pasos sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (revisión 091bf9a5), compuesto por 51 filas. El recibo de entrenamiento registra train_loss=0.6720 y base_rev=2fc06364. No se documenta composición del dataset, número de tokens, ni si hubo RLHF o DPO.

La innovación declarada no es arquitectónica sino de gobernanza: la doctrina "fail-closed" implica que las decisiones gobernadas llevan estados de verdad explícitos y que los efectos quedan en HOLD hasta que se completa la vinculación humana. No hay información sobre técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Ajuste orientado a la vertical "services/ops" del estate del autor (readiness, uptime, honestidad de estado).
- Doctrina fail-closed: decisiones con estados de verdad explícitos y efectos retenidos hasta confirmación humana.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Automatización de informes de estado operativo: el adaptador puede generar resúmenes de readiness y uptime siguiendo la doctrina fail-closed del autor, reportando rutas fallidas en lugar de enmascararlas.
- Clasificación de incidencias con estados de verdad: útil en pipelines internos donde cada decisión debe llevar una etiqueta explícita (medido/desconocido) antes de aplicar efectos.
- Asistente conversacional de nicho en herramientas internas de SZL Holdings: dado su ajuste específico al dataset de doctrina, encaja en flujos donde el vocabulario y las reglas de respuesta están predefinidos.
- Prototipado rápido en entornos con recursos mínimos: al ser un adaptador sobre un base de 0.8B, puede ejecutarse en CPU o GPU de gama baja para pruebas de concepto.
- Generación de borradores de documentación operativa: puede redactar textos breves alineados con el estilo del dataset de instrucciones del autor.
- Filtro de pre-respuestas en sistemas con human-in-the-loop: su doctrina de retención de efectos hasta confirmación humana lo hace adecuado como capa de borrador antes de la revisión final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato medido es train_loss=0.6720 sobre 51 filas y 120 pasos; el archivo smoke_eval.json registra "MEASURED outputs, no scores claimed", es decir, salidas sin puntuaciones de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 0.8B en fp16 requiere aproximadamente 1.6 GB de pesos; en 4-bit, alrededor de 0.5 GB. El adaptador LoRA añade unos pocos MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más de VRAM.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI con soporte de adaptadores PEFT; el adaptador debe cargarse junto al base unsloth/Qwen3.5-0.8B.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/lyte-r1 | 0.8B (base) + LoRA r=8 | no disponible | Apache 2.0 | Hugging Face | Adaptador de nicho, sin benchmarks |
| Qwen3.5-0.8B (base) | 0.8B | no disponible | según el base | Hugging Face | Modelo generalista del que deriva |
| Adaptadores LoRA comunitarios sobre modelos <1B | ~0.8B | variable | variable | Hugging Face | Comparables en tamaño, sin datos de rendimiento en esta ficha |

No se dispone de datos de rendimiento comparativo para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado con solo 51 filas y 120 pasos: riesgo alto de sobreajuste al dataset de doctrina y de degradación en tareas generales.
- Sin benchmarks publicados: no hay evidencia de calidad más allá del train_loss.
- Riesgo de alucinación inherente a un modelo de 0.8B, agravado por el ajuste ligero.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada; no apto para tareas que requieran ventanas largas sin verificación previa.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del adaptador recae en el usuario.
- La model card contiene principalmente metadatos de auditoría y elementos gráficos; la documentación técnica del modelo es mínima.
- Para producción se recomienda validar el adaptador contra el base sin ajustar y establecer salvaguardas de verificación de salidas.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/lyte-r1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-1-doctrine-sft
- Organización: https://huggingface.co/SZLHOLDINGS
- GitHub del autor: https://github.com/szl-holdings
