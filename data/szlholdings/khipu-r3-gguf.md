# SZLHOLDINGS/khipu-r3-GGUF

## Resumen

khipu-r3-GGUF es la versión cuantizada en formato GGUF del modelo SZLHOLDINGS/khipu-r3, publicada por el mismo autor (SZLHOLDINGS). Se trata de un artefacto de cuantización Q4_K_M, es decir, un cuantizado de 4 bits con esquema K-quant medio, generado a partir del adaptador original mediante la "estate acceleration campaign 1" sobre un clúster de GPU A6000. El modelo base cuenta con 752.393.024 parámetros (aproximadamente 750 millones), lo que lo sitúa en la categoría de modelos pequeños.

La relevancia de esta ficha radica en que el artefacto está pensado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm), lo que facilita su despliegue en hardware modesto. El repositorio ocupa 0,5 GB, coherente con una cuantización de 4 bits de un modelo de 750 millones de parámetros.

Conviene señalar que la model card es deliberadamente escueta en cuanto a capacidades: el autor indica "facts only; no capability claims" y no publica evaluación por cuantización. La información disponible se limita a procedencia, formato y límites declarados, sin datos de benchmarks ni de idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no especificada en la model card) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa `-c 8192`, pero no se declara como contexto nativo) |
| Tipos de cuantización | Q4_K_M (4-bit K-quant medium); el repositorio contiene el artefacto GGUF de esta cuantización |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación proporcionada. La model card no describe si se trata de un transformer denso, un modelo MoE, un SSM o una arquitectura híbrida, ni detalla la composición del dataset de entrenamiento, el número de tokens utilizados o si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único documentado a nivel técnico es el proceso de cuantización: el artefacto se generó con el esquema Q4_K_M, que según el autor reduce el tamaño aproximadamente 4 veces respecto a fp16 a cambio de una pequeña pérdida de precisión. El proceso se ejecutó en la "estate acceleration campaign 1" sobre un clúster de GPU A6000 el 2 de diciembre de 2026, a partir del adaptador fuente SZLHOLDINGS/khipu-r3. No se documentan innovaciones arquitectónicas adicionales.

## Capacidades

- Generación de texto conversacional: la model card etiqueta el artefacto como "conversational" y "text-generation".
- Compatibilidad con runtimes GGUF: funciona en llama.cpp, LM Studio, Ollama, text-generation-webui y mlc-llm.
- Servicio mediante API compatible con OpenAI: el ejemplo de quickstart levanta `llama-server` y expone el endpoint `/v1`, por lo que cualquier cliente compatible con OpenAI puede consumirlo.
- Tool calling / function calling: no disponible (no se menciona en la documentación).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible (no se mencionan).

## Casos de uso

- Despliegue local en estaciones de trabajo: con 0,5 GB de repositorio y un modelo de 750 millones de parámetros en Q4_K_M, puede ejecutarse en CPU o en GPU de gama de entrada mediante llama.cpp u Ollama, lo que lo hace adecuado para prototipado sin infraestructura dedicada.
- Integración en aplicaciones con cliente OpenAI: al exponer `llama-server` un endpoint `/v1`, puede conectarse a frameworks que ya hablan la API de OpenAI sin cambios de código en el cliente.
- Generación de texto conversacional en entornos con recursos limitados: su tamaño reducido permite respuestas de baja latencia en portátiles o dispositivos edge, siempre que la calidad se valide contra el adaptador fuente.
- Pruebas de integración y CI: puede usarse como modelo de sustitución en pipelines de pruebas que necesiten un endpoint de generación de texto local y determinista, evitando dependencias de servicios en la nube.
- Evaluación comparativa de cuantizaciones: sirve como artefacto de referencia para medir la degradación de Q4_K_M frente al adaptador original en las métricas propias del equipo, tal como recomienda el autor.
- Experimentación educativa y de investigación: un modelo de 750 millones en GGUF es manejable para estudiar el comportamiento de modelos pequeños cuantizados y para reproducir flujos de cuantización K-quant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no existe un "per-quant eval receipt" para este artefacto y recomienda evaluar la cuantización contra el adaptador fuente en las métricas propias antes de emitir cualquier afirmación sobre calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto Q4_K_M ocupa aproximadamente 0,5 GB, por lo que la VRAM necesaria es del orden de 1 GB o menos, dependiendo del tamaño del contexto configurado.
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente. El clúster A6000 se usó para la cuantización, no necesariamente para la inferencia.
- GPU de consumo: sí cabe en GPU de consumo de gama baja y media (por ejemplo, GTX 1650, RTX 3050 o superiores) e incluso puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui y mlc-llm, según la model card.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Pérdida de precisión por cuantización: Q4_K_M sacrifica un margen de exactitud frente a fp16; el autor recomienda usar el adaptador fuente para casos críticos de precisión.
- Ausencia de evaluación publicada: no hay "per-quant eval receipt"; cualquier afirmación de calidad debe validarse con métricas propias.
- Licencia "other": la licencia no es estándar y se hereda del banner original sin cambios; es imprescindible revisar los términos antes de un uso comercial.
- Idiomas no declarados: no se especifica qué idiomas soporta el modelo, lo que impide garantizar cobertura multilingüe.
- Arquitectura y entrenamiento no documentados: se desconoce la arquitectura, el dataset y el proceso de alineación, lo que limita la evaluación de sesgos y riesgos.
- Riesgo de alucinación: no cuantificado en la documentación; en modelos pequeños de esta escala es un riesgo habitual que debe evaluarse empíricamente.
- Contexto no declarado: el valor `-c 8192` del quickstart es una configuración de ejemplo, no una garantía de contexto nativo.
- Procedencia del artefacto: la model card incluye enlaces a un ecosistema interno ("SZL estate") de recibos y auditorías; conviene verificar la trazabilidad antes de confiar en el artefacto en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-r3-GGUF
- Modelo base (adaptador fuente): https://huggingface.co/SZLHOLDINGS/khipu-r3
- Receipts ledger (wave-logs mesh): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Estate receipts home (hub): https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
- Auditoría de cobertura de cards (2026-12-06): mesh/2026-12-06/ouroboros/dec6-receipts-coverage-20261206/RECEIPTS_COVERAGE.md (ruta interna citada en la model card)
