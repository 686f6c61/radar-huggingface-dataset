# SZLHOLDINGS/chaski-GGUF

## Resumen

chaski-GGUF es la versión cuantizada en formato GGUF (Q4_K_M, 4 bits) del modelo SZLHOLDINGS/chaski, publicada por el mismo autor (SZLHOLDINGS) como parte de su "estate acceleration campaign 1", ejecutada en un clúster "Massed A6000" el 2 de diciembre de 2026. El artefacto está pensado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm), exponiendo una API compatible con OpenAI a través de `llama-server`.

El modelo cuenta con 772.845.888 parámetros totales (aproximadamente 773 millones), lo que lo sitúa en la categoría de modelos pequeños, adecuados para inferencia en hardware modesto o incluso en CPU. El repositorio ocupa 0,5 GB, coherente con la cuantización de 4 bits aplicada sobre los pesos originales.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de despliegue práctico para un modelo conversacional pequeño; por otro, la model card es explícitamente parca en capacidades ("facts only; no capability claims") y no publica evaluación alguna del artefacto cuantizado, lo que condiciona cualquier afirmación sobre su calidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, inferido por el pipeline de text-generation; no confirmado en la informacion) |
| Parametros totales | 772.845.888 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de arranque de llama.cpp; no se confirma como contexto nativo del modelo) |
| Tipos de cuantizacion | Q4_K_M (4 bits, K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base SZLHOLDINGS/chaski: la model card del artefacto GGUF no describe si se trata de un transformer denso, un MoE o una arquitectura híbrida. El recuento de parámetros (773 millones) y el pipeline de text-generation son los únicos datos objetivos disponibles.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card únicamente describe el proceso de cuantización: conversión a Q4_K_M realizada en el clúster Massed A6000 durante la "campaign 1" del estate, con la reducción de tamaño asociada (aproximadamente 4 veces frente a fp16, según el propio autor). No se menciona ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional: el tag `conversational` y el pipeline `text-generation` indican uso previsto para diálogo multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con clientes compatibles con la API de OpenAI a través de `llama-server`.
- Ejecución en llama.cpp y runtimes GGUF: LM Studio, Ollama, text-generation-webui y mlc-llm.
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado conversacional local: el modelo puede arrancarse con `llama-server -m ./chaski-GGUF-Q4_K_M.gguf -c 8192` y servirse en localhost, lo que permite validar un flujo de chat completo en una estación de trabajo sin GPU dedicada, dado su tamaño de 773 millones de parámetros.
- Asistentes embebidos en aplicaciones de escritorio: al ocupar 0,5 GB en Q4_K_M y ser compatible con Ollama y LM Studio, encaja en herramientas de escritorio que necesitan un modelo de chat ligero distribuido junto a la aplicación.
- Pruebas de integración con clientes OpenAI-compatible: útil para verificar pipelines que consumen `/v1/chat/completions` antes de migrar a un modelo mayor, ya que el servidor de llama.cpp expone esa interfaz.
- Generación de texto de bajo coste en CPU: con 773 millones de parámetros en 4 bits, es viable ejecutarlo en CPU para tareas de generación no críticas (borradores, resúmenes cortos) donde el throughput no sea un requisito estricto.
- Evaluación comparativa de cuantizaciones: sirve como banco de pruebas para medir la degradación de Q4_K_M frente al adaptador fuente en las métricas propias del equipo, tal como recomienda el propio autor en la model card.
- Demostraciones y entornos educativos: su tamaño reducido y licencia Apache 2.0 facilitan su uso en talleres, notebooks y entornos de formación donde no se dispone de hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe "per-quant eval receipt" para este artefacto y que cualquier afirmación de calidad en despliegue debe validarse contra el adaptador fuente con las métricas propias del equipo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,5 GB en Q4_K_M; la inferencia completa cabe holgadamente en menos de 1 GB de VRAM, aunque no se publican mediciones oficiales.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada. El autor menciona A6000 únicamente para el proceso de cuantización, no para inferencia.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del artefacto.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui y mlc-llm, según la model card.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas de la misma categoría (modelos conversacionales de ~700-800 millones de parámetros).

## Limitaciones y advertencias

- Sin evaluación del artefacto cuantizado: no existe recibo de evaluación por cuantización; el autor advierte que no se deben hacer afirmaciones de calidad en despliegue sin medir contra el adaptador fuente.
- Pérdida de precisión por cuantización: Q4_K_M intercambia un margen de precisión por una reducción de tamaño de aproximadamente 4 veces frente a fp16; para casos críticos en precisión, el autor recomienda usar el adaptador fuente.
- Idiomas no documentados: el campo de idiomas no está informado, por lo que no puede garantizarse un comportamiento correcto fuera del idioma o idiomas de entrenamiento originales.
- Capacidades no documentadas: no hay información sobre tool calling, agentes, modo thinking ni otras capacidades; no deben asumirse.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan medidas de mitigación específicas.
- Sesgos: no se documentan sesgos conocidos, pero tampoco se describe el dataset de entrenamiento, lo que impide evaluar su composición.
- Licencia: Apache 2.0, que permite uso comercial, pero conviene verificar que el modelo base SZLHOLDINGS/chaski mantiene la misma licencia y que no existen restricciones adicionales no reflejadas en el artefacto.
- Gobernanza: el artefacto se declara "provenance-governed" dentro del estate SZLHOLDINGS; la documentación de procedencia remite a un ledger de recibos externo que conviene consultar antes de un despliegue en producción.

## Enlaces

- Artefacto GGUF: https://huggingface.co/SZLHOLDINGS/chaski-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/chaski
- Ledger de recibos (wave-logs mesh): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Hogar de recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
- Auditoría de cobertura (2026-12-06): mesh/2026-12-06/ouroboros/dec6-receipts-coverage-20261206/RECEIPTS_COVERAGE.md
