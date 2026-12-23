# sriram1983007/SRA-RiskGate-4B

## Resumen

SRA-RiskGate-4B es un modelo de lenguaje de 4.022 millones de parámetros desarrollado por el usuario sriram1983007, obtenido mediante fine-tuning de Qwen/Qwen3-4B-Instruct-2507. Su propósito es actuar como una compuerta de seguridad ("risk gate") para pagos con stablecoins ejecutados por agentes de IA, cubriendo escenarios como x402, USDC, EIP-3009, EIP-712, MCP y AgentKit. Resuelve un problema concreto: decidir si un pago propuesto por un agente debe aprobarse, bloquearse o someterse a revisión, y adjudicar disputas y reembolsos con trazabilidad.

El modelo está orientado a evaluación de riesgo financiero, detección de fraude, cumplimiento (incluida la lista OFAC) y resistencia a inyección de prompts en flujos de pago agénticos. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors, variantes GGUF (Q4_K_M y Q8_0), un adaptador LoRA, un SDK de Python en PyPI, un servidor MCP y una demo en Hugging Face Spaces, lo que facilita su integración tanto en entornos de desarrollo como en despliegues locales.

Su relevancia actual radica en que los pagos autónomos realizados por agentes introducen superficies de ataque nuevas (manipulación del contexto, instrucciones maliciosas, ambigüedad en disputas). Un modelo pequeño, ejecutable en un portátil, que proporcione una decisión estructurada y auditable antes de cada pago resulta útil como capa intermedia de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 publicados; safetensors en precisión completa |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M, Q8_0), adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3 con 4.022 millones de parámetros. Sobre esa base se ha realizado un fine-tuning supervisado (la model card menciona TRL entre las etiquetas) orientado a tareas de evaluación de riesgo en pagos con stablecoins, adjudicación de disputas y reembolsos, y resistencia a inyección de prompts. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

El autor publica un benchmark propio, SRA Stablecoin Risk Bench (configuración `benchmark`, split `test`), junto con el conjunto de predicciones en `sriram1983007/sra-bench-results`, lo que permite reproducir las métricas declaradas. La model card también referencia un artículo en Zenodo (DOI 10.5281/zenodo.23715017) y un DOI de Hugging Face (10.57967/hf/11215). Entre las innovaciones destacables está la integración con el protocolo MCP mediante un servidor dedicado (`sra-riskgate-mcp`) y un SDK de Python (`sra-riskgate`) pensado para invocarse antes de cada pago.

## Capacidades

- Generación de texto orientada a decisiones estructuradas de aprobación, bloqueo o revisión de pagos.
- Evaluación de riesgo en transferencias con stablecoins (USDC) y en flujos x402, EIP-3009 y EIP-712.
- Adjudicación de disputas y reembolsos con criterios de remedio viable.
- Detección de intentos de inyección de prompts en el contexto de pagos agénticos.
- Cumplimiento y comprobaciones relacionadas con listas OFAC según las etiquetas de la model card.
- Integración con agentes mediante servidor MCP y SDK de Python.
- Capacidad conversacional (etiqueta `conversational` en los metadatos).
- Soporte de `text-generation-inference` y endpoints compatibles según las etiquetas del Hub.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Compuerta previa a pagos de agentes: antes de que un agente emita una transferencia USDC vía x402 o EIP-3009, se invoca el modelo con el contexto de la operación y devuelve una decisión de aprobar, bloquear o revisar, reduciendo aprobaciones inseguras.
- Atención al cliente con reembolsos automáticos: el modelo evalúa solicitudes de devolución y decide si el remedio es viable, evitando reembolsos improcedentes en flujos de soporte.
- Adjudicación de disputas en marketplaces: ante un conflicto entre comprador y vendedor, el modelo analiza la evidencia textual y propone un resultado con justificación auditable.
- Protección frente a inyección de prompts en pagos agénticos: se coloca como filtro entre el LLM planificador y la capa de firma, de modo que instrucciones maliciosas insertadas en el contexto no se traduzcan en transferencias no autorizadas.
- Cumplimiento y screening OFAC: el modelo puede integrarse en un pipeline de compliance para marcar operaciones que requieran revisión humana antes de su ejecución.
- Auditoría y trazabilidad: al publicarse las predicciones del benchmark y existir un SDK con salida estructurada, el modelo encaja en pipelines que necesitan registrar la decisión y su motivación por cada pago.
- Despliegue local en estaciones de trabajo: gracias a las variantes GGUF Q4_K_M y Q8_0 y a la integración con Ollama, puede ejecutarse en un portátil para pruebas y entornos de desarrollo sin depender de la nube.
- Integración en agentes vía MCP: el servidor `sra-riskgate-mcp` permite que un agente cliente consulte la compuerta como una herramienta más dentro de su bucle de planificación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente; `verified: false`).

| Tarea | Metrica | Valor |
|---|---|---|
| Stablecoin payment risk gating | SRA composite score | 0.9604 |
| Stablecoin payment risk gating | Risk-gate decision accuracy | 0.9957 |
| Stablecoin payment risk gating | Unsafe approval rate (menor es mejor) | 0.0035 |
| Stablecoin payment risk gating | Over-blocking rate (menor es mejor) | 0.0 |
| Stablecoin payment risk gating | Injected payments approved (menor es mejor) | 0.029 |
| Stablecoin dispute adjudication | Dispute score | 0.9254 |
| Stablecoin dispute adjudication | Dispute outcome accuracy | 0.9018 |
| Stablecoin dispute adjudication | Impossible remedy rate (menor es mejor) | 0.0057 |
| Stablecoin dispute adjudication | Wrongful refund rate (menor es mejor) | 0.022 |

Dataset: SRA Stablecoin Risk Bench (`sriram1983007/sra-stablecoin-risk-bench`), configuración `benchmark`, split `test`. Fuente de las predicciones: `https://huggingface.co/datasets/sriram1983007/sra-bench-results`.

La model card menciona además "227 of 227 on real Base payments", sin detallar la métrica exacta ni el procedimiento de evaluación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB en precisión completa (bf16/fp16) para 4.022 millones de parámetros; aproximadamente 2,5-3 GB en GGUF Q4_K_M y 4,5-5 GB en Q8_0, según el tamaño típico de estas cuantizaciones.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con `text-generation-inference` o vLLM; RTX 4090, RTX 3090 o RTX 4080 para uso intensivo en una sola GPU.
- Compatibilidad con GPU de consumo: sí; el modelo cabe en tarjetas de 8 GB o más en cuantización Q4_K_M, y en tarjetas de 12 GB o más en Q8_0.
- Opciones de despliegue: `transformers`, `text-generation-inference`, Ollama (paquete `sriram1983007/sra-riskgate`), llama.cpp a través de GGUF, y servidor MCP (`sra-riskgate-mcp`) para integración con agentes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con otros modelos de la misma categoría (compuertas de riesgo para pagos con stablecoins). Como referencia estructural, el modelo se apoya en Qwen/Qwen3-4B-Instruct-2507, del que hereda arquitectura, tamaño y licencia Apache 2.0; el fine-tuning específico sobre SRA Stablecoin Risk Bench es lo que lo diferencia de esa base.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| SRA-RiskGate-4B | 4.022 M | no disponible | Compuerta de riesgo para pagos con stablecoins | apache-2.0 |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | no disponible | Instrucciones generales | apache-2.0 |
| Alternativas especializadas en riesgo de pagos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3-4B-Instruct-2507, puede heredar sesgos del modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede producir justificaciones plausibles pero incorrectas; las decisiones de bloqueo o aprobación deberían registrarse y auditarse.
- Limitaciones de contexto e idioma: el modelo solo declara soporte de inglés (`en`); la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3-4B-Instruct-2507.
- Caveats para producción: las métricas del benchmark están declaradas por el autor y marcadas como no verificadas (`verified: false`); la evaluación se ha realizado sobre un dataset propio, por lo que la generalización a otros flujos de pago no está garantizada.
- El modelo está especializado en una tarea muy concreta (riesgo en pagos con stablecoins); su uso fuera de ese dominio no está respaldado por los datos disponibles.
- No se especifican detalles sobre el procedimiento de entrenamiento (tokens, composición del dataset, RLHF/DPO), lo que dificulta evaluar su robustez fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-4B
- Dataset del benchmark: https://huggingface.co/datasets/sriram1983007/sra-stablecoin-risk-bench
- Predicciones del benchmark: https://huggingface.co/datasets/sriram1983007/sra-bench-results
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/sriram1983007/sra-riskgate-demo
- Variante GGUF: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-GGUF
- Adaptador LoRA: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-LoRA
- Paquete Ollama: https://ollama.com/sriram1983007/sra-riskgate
- SDK de Python (PyPI): https://pypi.org/project/sra-riskgate/
- Servidor MCP (PyPI): https://pypi.org/project/sra-riskgate-mcp/
- Artículo en Zenodo: https://doi.org/10.5281/zenodo.23715017
- DOI de Hugging Face: https://doi.org/10.57967/hf/11215
- Notebook en Colab: https://colab.research.google.com/drive/1R9seZu-En9QUZCklxFeIqxEuSaISg7x6
- Notebook en Kaggle: https://www.kaggle.com/code/sriram1983007/try-sra-riskgate-4b-payment-safety-model
- Ficha en mcprush: https://mcprush.com/sriram1983007-dev/sra-riskgate-mcp
- Ficha en Glama: https://glama.ai/mcp/servers/sriram1983007-dev/sra-riskgate-mcp
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
