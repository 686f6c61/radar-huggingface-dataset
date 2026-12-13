# SZLHOLDINGS/finance-r2

## Resumen

Llamk'aq finance-r2 es un adaptador LoRA (PEFT) de tipo rsLoRA entrenado sobre el modelo base unsloth/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parámetros. Lo desarrolla SZL Holdings dentro de su familia "Llamk'aq · línea E" y está orientado a un vertical financiero ("finance lane"). No es un modelo completo, sino un adaptador que se carga junto al modelo base mediante `transformers` y `peft`. El repositorio tiene un tamaño de 0,0 GB, lo que es coherente con un adaptador de bajo rango.

El entrenamiento se documenta mediante recibos auditables: un run QLoRA identificado como finance-r2-20261126T062357Z, con LoRA rsLoRA de rango 8 y alpha 16 aplicado sobre las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) y de MLP (gate_proj, up_proj, down_proj). El dataset declarado es SZLHOLDINGS/szl-1-doctrine-sft junto con turnos verticales gobernados, con 59 filas y 120 pasos de entrenamiento, alcanzando una pérdida de entrenamiento medida de 0,6858.

Es relevante ahora por su enfoque de trazabilidad y "fail-closed": la model card insiste en que los valores no registrados en los recibos se marcan como UNKNOWN en lugar de inventarse, y que la finalización del entrenamiento no equivale a aprobación de despliegue. El modelo no está desplegado y el despliegue queda condicionado a revisión del propietario y a una evaluación sustantiva. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-0.8B); adaptador PEFT LoRA con rsLoRA |
| Parámetros totales | No disponible para el adaptador; el modelo base es de escala 0,8B (según el nombre del repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el run se describe como QLoRA, lo que implica cuantización durante el entrenamiento, no necesariamente para inferencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), más `adapter_config.json`; librería `peft` |

## Arquitectura y entrenamiento

El adaptador se construye sobre un transformer denso (Qwen3.5-0.8B) mediante LoRA con variante rsLoRA, de rango 8 y alpha 16, aplicada sobre siete proyecciones: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Esto cubre tanto el bloque de atención como el de MLP, lo que da una superficie de adaptación amplia para un rango tan bajo. El entrenamiento se realizó con QLoRA y la herramienta Unsloth, con semilla 20260721.

Los datos de entrenamiento provienen del dataset SZLHOLDINGS/szl-1-doctrine-sft (revisión 903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb) más turnos verticales gobernados. El recibo registra 59 filas, 120 pasos y una pérdida de entrenamiento medida de 0,6858. No se documenta el número total de tokens, la composición detallada del dataset ni si hubo RLHF o DPO. La innovación destacable no es arquitectónica sino de gobernanza: recibos con hash sha256, esquema `szl.training_receipt.v2` y una política explícita de marcar como UNKNOWN cualquier dato no respaldado por un recibo, además de un enfoque "fail-closed".

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Especialización en un vertical financiero ("finance lane"), orientada a turnos de dominio financiero gobernados.
- Adaptación sobre las capas de atención y MLP del modelo base, lo que permite ajustar el comportamiento sin reentrenar el modelo completo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Política de respuesta "UNKNOWN over invented numbers": el modelo se presenta como entrenado para no inventar cifras y marcar lo desconocido.

## Casos de uso

- Asistente financiero interno de ámbito acotado: el adaptador puede cargarse sobre Qwen3.5-0.8B para responder consultas de dominio financiero dentro de un flujo gobernado, aprovechando su entrenamiento en turnos verticales de finanzas.
- Prototipado rápido de verticales: al ser un adaptador de bajo rango sobre un modelo de 0,8B, permite iterar sobre un vertical concreto sin reentrenar el modelo base, útil para validar una doctrina de datos antes de escalar.
- Entornos con requisitos de trazabilidad: los recibos con sha256 y el esquema `szl.training_receipt.v2` permiten auditar qué datos, revisión y pasos produjeron el adaptador, lo que encaja en pipelines con requisitos de evidencia.
- Investigación sobre gobernanza de modelos: sirve como ejemplo reproducible de entrenamiento QLoRA con política fail-closed y marcado explícito de valores UNKNOWN, útil para estudiar prácticas de documentación.
- Sustitución de respuestas inventadas en dominios sensibles: la política de "UNKNOWN over invented numbers" puede emplearse en flujos donde es preferible abstenerse a fabricar cifras, siempre que se valide con evaluación sustantiva.
- Experimentación educativa con PEFT y rsLoRA: el adaptador es un caso práctico de carga con `transformers` y `peft` sobre un modelo base pequeño, adecuado para laboratorios y pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye únicamente una evaluación de humo (`evaluations/smoke-eval-r1.json`) que, según el recibo, registra salidas medidas pero no reclama puntuaciones ("MEASURED outputs, no scores claimed").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre un modelo base de escala 0,8B, la huella vendrá determinada por el modelo base y la cuantización elegida, no por el adaptador.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; depende del modelo base y de su cuantización.
- Opciones de despliegue: carga mediante `transformers` + `peft` (según el quickstart de la model card). Otras opciones como vLLM, llama.cpp, Ollama o TGI no se documentan en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo no está desplegado y el despliegue está condicionado a revisión del propietario y a una evaluación sustantiva; el entrenamiento completado no equivale a aprobación de despliegue.
- El dataset de entrenamiento es muy reducido (59 filas, 120 pasos), lo que limita la generalización y hace probable el sobreajuste al vertical concreto.
- La pérdida de entrenamiento (0,6858) es el único dato medido; no hay puntuaciones de evaluación que respalden calidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la card declara una política de "UNKNOWN over invented numbers", pero no hay evaluación que la valide; debe tratarse como una intención de diseño, no como una garantía.
- Limitaciones de contexto e idioma: no disponibles; no se documenta la ventana de contexto ni los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen3.5-0.8B, que no se detalla aquí.
- El repositorio reporta un tamaño de 0,0 GB y 97 descargas, con 0 likes; la adopción es mínima.
- La autoría y verificación del productor no se reclaman ("producer_verified is not claimed here"); el enlace de la card es metadatos de descubrimiento, no atestación del productor.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/finance-r2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Repositorio de recetas/plano de control: https://github.com/szl-holdings/szl-vertical-forge
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
