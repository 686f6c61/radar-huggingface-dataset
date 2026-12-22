# SZLHOLDINGS/counsel-r1

## Resumen

`SZLHOLDINGS/counsel-r1` es un adaptador LoRA (no un modelo completo) publicado por SZL Holdings sobre el modelo base `unsloth/Qwen3.5-0.8B`. Se enmarca en la línea "Llamk'aq · line E" del autor y se describe como una "vertical asesora" (*advisory vertical*) orientada a decisiones gobernadas con estados de verdad explícitos y un patrón de diseño *fail-closed*: las acciones quedan en espera hasta que se completa la confirmación humana.

Técnicamente es un adaptador PEFT de rango 8 y alpha 16, entrenado durante 120 pasos con el patrón QLoRA de Unsloth sobre un dataset propio de 51 filas (`SZLHOLDINGS/szl-1-doctrine-sft`), con una pérdida de entrenamiento final registrada de 1,6999. El repositorio no incluye pesos completos ni métricas de evaluación con puntuaciones: la model card insiste en que el estado es "MEASURED outputs, no scores claimed".

Su relevancia es limitada pero ilustrativa: es un ejemplo de adaptador de dominio muy pequeño, con trazabilidad documental (recibos de entrenamiento con hashes SHA-256, auditoría de afirmaciones y cadena de recibos firmada) más que un modelo con rendimiento demostrado. Para evaluar su utilidad real hay que cargarlo sobre el base de 0,8B y medirlo uno mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5; r=8, alpha=16 |
| Parametros totales | No disponible (adaptador LoRA; el base es de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base `unsloth/Qwen3.5-0.8B`) |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; el adaptador es de precisión estándar PEFT) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3.5-0.8B` (revisión base `2fc06364715b967f1860aea9cf38778875588b17`), un transformer decoder-only de la familia Qwen3.5 en su variante de 0,8 mil millones de parámetros. El adaptador LoRA tiene rango 8 y alpha 16, y se entrenó con el patrón QLoRA de Unsloth durante 120 pasos sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft` (revisión `091bf9a5df693649d129974e20af2014e78a4e1e`), compuesto por 51 filas. La pérdida de entrenamiento registrada es de 1,6999.

No se documenta composición del dataset, número de tokens vistos, ni si hubo fases de RLHF, DPO o ajuste por preferencias. La innovación declarada no es algorítmica sino de gobernanza: el autor describe un patrón *fail-closed* en el que las decisiones llevan estados de verdad explícitos y los efectos quedan en HOLD hasta la confirmación humana. El repositorio incluye recibos verificables (`training_receipt.json`, `smoke_eval.json`, manifiesto y firma) con hashes SHA-256, y una auditoría de afirmaciones que marca como VERIFIED los estados TRAINED y MEASURED.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`, heredada del modelo base Qwen3.5-0.8B.
- Rol declarado de "vertical asesora": respuestas con estados de verdad explícitos y patrón *fail-closed*.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (campo de idiomas vacío en el Hub).
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la model card no menciona etiquetas think ni modalidades adicionales.
- Trazabilidad de entrenamiento: recibos con hashes y auditoría de afirmaciones incluidos en el repositorio.

## Casos de uso

- Asistente de dominio con confirmación humana: el patrón *fail-closed* descrito permite usar el adaptador como capa de borrador en flujos donde una acción sensible (envío de un correo, cambio de estado) debe quedar en HOLD hasta que una persona la apruebe; el modelo propone y el sistema bloquea la ejecución.
- Prototipado rápido de asistentes verticales: al ser un adaptador LoRA de rango 8 sobre un base de 0,8B, se puede cargar y descargar en segundos para experimentar con vocabulario y estilo de un dominio concreto sin reentrenar el base.
- Evaluación de pipelines de gobernanza de IA: el repositorio sirve como caso de estudio reproducible para equipos que quieran auditar cómo se documentan recibos de entrenamiento, hashes y estados de verificación de afirmaciones.
- Clasificación o enrutado de consultas con etiquetas de estado: el adaptador puede usarse para etiquetar respuestas con estados de verdad explícitos en un sistema de triaje interno, siempre que se valide su precisión con un conjunto propio.
- Generación de borradores en entornos con recursos muy limitados: el base de 0,8B más un adaptador LoRA cabe en GPUs de consumo y en CPU con cuantización del base, lo que permite desplegar un asistente de nicho en portátiles o dispositivos edge.
- Investigación sobre adaptadores de dominio pequeños: con 51 filas de entrenamiento y 120 pasos, es un ejemplo útil para estudiar el efecto del sobreajuste y la transferencia en adaptadores de rango bajo sobre modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El archivo `smoke_eval.json` del repositorio declara explícitamente `state=MEASURED outputs, no scores claimed`, es decir, contiene salidas de una prueba de humo sin puntuaciones. No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el base Qwen3.5-0.8B en FP16 ocupa aproximadamente 1,6 GB de pesos, y el adaptador LoRA añade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el base en FP16; GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090 son suficientes. Para despliegues en servidor, A100 o H100 no aportan ventaja significativa a este tamaño.
- Cabe en GPU de consumo: sí, con holgura, en cualquier GPU moderna de 4 GB o más; también en CPU con cuantización del base.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la librería `peft` sobre el base en PyTorch/Transformers. Para servir en producción se puede fusionar el adaptador con el base y usar vLLM, TGI o llama.cpp/Ollama tras convertir a GGUF. No se documentan recetas de despliegue en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado comparativas publicadas para este adaptador. Como referencia estructural, se compara con el modelo base y con adaptadores LoRA genéricos de la misma categoría:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/counsel-r1 | Adaptador LoRA r=8 sobre 0,8B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen3.5-0.8B | Variable (r=8 a r=64) | Heredado del base | Variable, rara vez publicado | Variable | Hugging Face |

## Limitaciones y advertencias

- Sin benchmarks: no hay ninguna métrica de calidad publicada; el propio repositorio declara que las salidas medidas no llevan puntuaciones. No se debe asumir rendimiento por el nombre ni por la documentación de gobernanza.
- Entrenamiento muy pequeño: 51 filas y 120 pasos con pérdida final de 1,6999 sugieren un adaptador de alcance muy estrecho y con riesgo alto de sobreajuste al dataset de doctrina del autor.
- Sesgos conocidos: no disponibles; no se documenta composición del dataset ni evaluación de sesgos.
- Riesgo de alucinación: heredado del base de 0,8B, que es un modelo pequeño con conocimiento factual limitado; el patrón *fail-closed* es una convención de uso, no una garantía técnica.
- Limitaciones de contexto e idioma: no se documentan; el campo de idiomas del Hub está vacío y la longitud de contexto depende del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base `unsloth/Qwen3.5-0.8B` tenga la misma licencia y que el adaptador no herede restricciones adicionales del dataset de entrenamiento.
- Caveats para producción: el repositorio tiene 0,0 GB de tamaño declarado y 295 descargas; la model card está dominada por elementos de presentación (banners, gráficos holográficos, recibos) y no por documentación técnica de uso. No hay instrucciones de carga, prompts de ejemplo ni configuración de inferencia.
- Nomenclatura: el nombre "counsel-r1" y la etiqueta "counsel-vertical" sugieren un dominio legal o asesor, pero la model card no describe ninguna capacidad jurídica concreta; no debe asumirse asesoramiento legal real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/counsel-r1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Organización en GitHub: https://github.com/szl-holdings
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/counsel-r1/blob/28f0a22542d82d9c26ed9abc64f4809b598f826f/training_receipt.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/counsel-r1/blob/28f0a22542d82d9c26ed9abc64f4809b598f826f/smoke_eval.json
- Manifiesto holográfico: https://huggingface.co/SZLHOLDINGS/counsel-r1/blob/28f0a22542d82d9c26ed9abc64f4809b598f826f/holo/holo-manifest-v1-1.json
