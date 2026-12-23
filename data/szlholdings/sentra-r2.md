# SZLHOLDINGS/sentra-r2

## Resumen

sentra-r2 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen3.5-0.8B, publicado por SZL Holdings bajo el nombre de visualización "Llamk'aq sentra-r2" (familia Llamk'aq, línea E). No es un modelo completo, sino un adaptador de bajo rango (rsLoRA, rango 8, alpha 16) aplicado a las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`, entrenado con QLoRA mediante Unsloth sobre un conjunto de datos propio de 59 filas (`SZLHOLDINGS/szl-1-doctrine-sft`) durante 120 pasos, con una pérdida de entrenamiento final registrada de 1,7377.

El proyecto se presenta como parte de una infraestructura de "verticales" internas con controles de auditoría ("fail-closed", "track-measured", recibos de entrenamiento verificables). La model card incide explícitamente en que la finalización del entrenamiento no equivale a aprobación de despliegue: el modelo no está desplegado y su publicación está condicionada a revisión del propietario y a una evaluación sustantiva.

Su relevancia práctica es limitada fuera del contexto del proyecto: se trata de un adaptador experimental de muy pequeño tamaño y con un conjunto de entrenamiento mínimo (59 filas), orientado a un dominio vertical concreto y no a uso general. La información pública disponible sobre capacidades, idiomas y rendimiento es escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B) con adaptador LoRA/rsLoRA (PEFT) |
| Parámetros totales | No disponible (modelo base de 0,8B; el adaptador añade un número reducido de parámetros, no cuantificado en la información) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (entrenado con QLoRA; el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`) mediante rsLoRA con rango 8 y alpha 16, restringido a las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`. El entrenamiento se realizó con QLoRA usando Unsloth, con semilla 20260721, sobre el conjunto `SZLHOLDINGS/szl-1-doctrine-sft` (revisión `903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb`) combinado con turnos verticales gobernados. El recibo registra 59 filas, 120 pasos y una pérdida de entrenamiento de 1,7377.

El proyecto documenta recibos de entrenamiento verificables (`training_receipt.unsloth.json`, `adapter-unsloth/training_receipt.json`) con esquema `szl.training_receipt.v2` y estado "MEASURED", además de una evaluación de humo (`evaluations/smoke-eval-r1.json`) que registra salidas medidas pero sin puntuaciones declaradas. No se documentan detalles sobre composición del dataset, número de tokens de entrenamiento, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas adicionales más allá del uso de rsLoRA y QLoRA.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, etiqueta `conversational`).
- Adaptación a un dominio vertical específico ("estate-vertical") mediante ajuste fino supervisado.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio ni tool calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni idiomas concretos.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación de adaptadores LoRA en entornos de investigación: el modelo sirve como ejemplo reproducible de un flujo QLoRA + rsLoRA con recibos de entrenamiento auditables, útil para estudiar trazabilidad de experimentos.
- Prototipado de asistentes verticales de dominio restringido: al estar ajustado sobre un dataset propio de "doctrina" y turnos verticales, puede emplearse como punto de partida para experimentar con respuestas especializadas dentro del dominio del proyecto.
- Integración en pipelines de fine-tuning con Unsloth: el adaptador y sus recibos permiten reproducir el proceso de entrenamiento y comparar configuraciones de rango y alpha.
- Pruebas de carga de adaptadores PEFT: sirve para validar flujos de carga con `transformers` + `peft` sobre Qwen3.5-0.8B en entornos de desarrollo.
- Base para evaluación comparativa de adaptadores pequeños: al ser un adaptador de 59 filas de entrenamiento, es útil como caso límite para medir el efecto de datasets mínimos en el comportamiento del modelo base.
- Experimentación educativa sobre auditoría de modelos: los recibos y la sección de "claim check" del repositorio pueden usarse como ejemplo de documentación verificable de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación de humo registra salidas medidas pero "no scores claimed" (sin puntuaciones declaradas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un adaptador sobre un modelo base de 0,8B, los requisitos vendrán determinados por el modelo base y la cuantización elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `transformers` + `peft` (según el quickstart de la model card); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- El modelo no está desplegado y su despliegue está condicionado a revisión del propietario y a una evaluación sustantiva, según la propia model card.
- El conjunto de entrenamiento es muy pequeño (59 filas, 120 pasos), lo que limita la generalización y aumenta el riesgo de sobreajuste al dominio vertical.
- No se han publicado puntuaciones de evaluación; no hay evidencia de rendimiento más allá de la pérdida de entrenamiento.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información disponible.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales documentadas en la información proporcionada, aunque el proyecto señala controles internos de gobernanza ("fail-closed", "deny-by-default") que podrían afectar a su uso previsto.
- La model card advierte que un enlace en la tarjeta es metadatos de descubrimiento y no una atestación del productor ("producer_verified is not claimed here").
- El estado de elegibilidad para publicación figura como "UNKNOWN".

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/sentra-r2
- Repositorio GitHub del proyecto: https://github.com/szl-holdings/sentra
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/sentra-r2/blob/468db65b53094b25d4733042272928d1c3e3359f/training_receipt.unsloth.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/sentra-r2/blob/468db65b53094b25d4733042272928d1c3e3359f/evaluations/smoke-eval-r1.json
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
