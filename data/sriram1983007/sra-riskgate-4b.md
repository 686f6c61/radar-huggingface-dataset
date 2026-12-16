# sriram1983007/SRA-RiskGate-4B

## Resumen

SRA-RiskGate-4B es un modelo de lenguaje de 4.022 millones de parámetros (4B) desarrollado por el usuario sriram1983007, obtenido mediante fine-tuning de Qwen/Qwen3-4B-Instruct-2507. Su propósito es actuar como una capa de control de riesgo ("risk gate") para pagos con stablecoins realizados por agentes de IA, cubriendo escenarios de x402, USDC, MCP y otros protocolos de pagos agénticos. El modelo evalúa si una transacción debe aprobarse o bloquearse y también resuelve disputas y reembolsos.

La relevancia del modelo reside en que aborda un problema emergente: los agentes autónomos que ejecutan pagos on-chain necesitan mecanismos de seguridad que detecten fraude, inyección de prompts y transacciones no autorizadas antes de que se firmen. SRA-RiskGate-4B está diseñado para ejecutarse en un portátil, con versiones GGUF (Q4_K_M, Q8_0), una LoRA y un servidor MCP, lo que facilita su integración en flujos de agentes.

El modelo se distribuye bajo licencia Apache 2.0, soporta únicamente inglés y se publica junto a un benchmark propio (SRA Stablecoin Risk Bench) y un conjunto de predicciones verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M, Q8_0 (repo separado SRA-RiskGate-4B-GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte; LoRA en repo aparte |

## Arquitectura y entrenamiento

SRA-RiskGate-4B es un fine-tuning del modelo denso Qwen3-4B-Instruct-2507, de arquitectura transformer estándar con 4.022 millones de parámetros. El autor lo entrena con TRL y lo orienta a tareas de evaluación de riesgo en pagos con stablecoins: decisión de aprobar o bloquear una transacción, adjudicación de disputas y gestión de reembolsos. El modelo base aporta capacidades conversacionales y de razonamiento general, mientras que el fine-tuning especializa la salida hacia decisiones estructuradas de seguridad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor publica un dataset asociado (sriram1983007/sra-stablecoin-risk-bench) y un conjunto de predicciones (sriram1983007/sra-bench-results) para reproducibilidad. Entre las innovaciones destacables está la integración con MCP (Model Context Protocol) y un SDK en Python (sra-riskgate) que permite invocar el modelo como comprobación previa a cada pago.

## Capacidades

- Evaluación de riesgo de pagos con stablecoins: decide si una transacción debe aprobarse o bloquearse.
- Adjudicación de disputas y gestión de reembolsos con decisiones estructuradas.
- Detección de inyección de prompts en el contexto de pagos agénticos.
- Soporte de tool calling y function calling (integrado vía MCP y SDK).
- Capacidades de agente y razonamiento multi-paso para flujos de pago.
- Comprensión de conceptos específicos del dominio: x402, EIP-3009, EIP-712, USDC, OFAC.
- Generación de texto conversacional en inglés.
- Modo de verificación y trazabilidad de decisiones ("puede probar lo que decidió").
- No se declaran capacidades de visión, audio ni otros modos.

## Casos de uso

- Control previo a pagos agénticos: antes de que un agente firme una transacción x402 o EIP-3009, se invoca SRA-RiskGate-4B para obtener una decisión de aprobación o bloqueo; su tasa de aprobaciones inseguras del 0,35% lo hace adecuado como filtro de seguridad.
- Detección de fraude en pagos con USDC: el modelo analiza el contexto de la transacción y las instrucciones del agente para identificar patrones de fraude o manipulaciones, aprovechando su entrenamiento específico en riesgo financiero.
- Adjudicación automatizada de disputas: con una precisión del 90,18% en resultados de disputa, puede integrarse en flujos de resolución de reembolsos para proponer o validar remedios.
- Defensa contra inyección de prompts en agentes de pago: el modelo evalúa si las instrucciones recibidas contienen intentos de manipulación (tasa de aprobación de pagos inyectados del 2,9%), actuando como barrera antes de ejecutar pagos.
- Integración en servidores MCP: al publicarse como servidor MCP (sra-riskgate-mcp), puede conectarse a agentes compatibles con MCP para añadir una capa de verificación de pagos sin reescribir el agente.
- Cumplimiento normativo y listas OFAC: el modelo incorpora etiquetas y entrenamiento relacionado con OFAC, por lo que puede usarse para prefiltrar transacciones sospechosas antes de enviarlas a revisión humana.
- Despliegue en entornos con recursos limitados: al caber en un portátil con cuantización GGUF Q4_K_M, es adecuado para prototipos, demos y entornos de desarrollo donde no hay GPU dedicada.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) sobre el split de test del SRA Stablecoin Risk Bench son:

| Tarea | Métrica | Valor |
|---|---|---|
| Risk gating | SRA composite score | 0,9604 |
| Risk gating | Risk-gate decision accuracy | 0,9957 |
| Risk gating | Unsafe approval rate (menor es mejor) | 0,0035 |
| Risk gating | Over-blocking rate (menor es mejor) | 0,0 |
| Risk gating | Injected payments approved (menor es mejor) | 0,029 |
| Dispute adjudication | Dispute score | 0,9254 |
| Dispute adjudication | Dispute outcome accuracy | 0,9018 |
| Dispute adjudication | Impossible remedy rate (menor es mejor) | 0,0057 |
| Dispute adjudication | Wrongful refund rate (menor es mejor) | 0,022 |

El autor también declara "227 de 227 en pagos reales en Base", aunque no se detalla la metodología de esa verificación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en FP16/BF16 para 4B parámetros; unos 2,5-3 GB en GGUF Q4_K_M y unos 4,5-5 GB en Q8_0.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 para FP16; cualquier GPU con 6-8 GB de VRAM para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más usando Q4_K_M; en CPU también es viable con GGUF.
- Opciones de despliegue: transformers, llama.cpp, Ollama (modelo publicado en ollama.com/sriram1983007/sra-riskgate), text-generation-inference (tag text-generation-inference), servidor MCP propio (sra-riskgate-mcp) y SDK Python (sra-riskgate).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos de la misma categoría en la información disponible. Como referencia estructural, el modelo base Qwen3-4B-Instruct-2507 tiene 4B parámetros y licencia Apache 2.0, pero no está especializado en riesgo de pagos con stablecoins. No se dispone de datos de benchmarks de alternativas especializadas en esta tarea.

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| SRA-RiskGate-4B | 4,02B | No disponible | Riesgo en pagos con stablecoins | Apache 2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Propósito general | Apache 2.0 |
| Alternativas especializadas en riesgo de pagos | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo en inglés, su comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede producir decisiones o justificaciones incorrectas; las métricas declaradas (0,35% de aprobaciones inseguras, 2,9% de pagos inyectados aprobados) indican que no es infalible.
- Limitaciones de contexto o idioma: solo soporta inglés y la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento regulatorio real.
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados de forma independiente; la verificación "227 de 227 en pagos reales en Base" carece de metodología detallada en la información disponible. No debe usarse como único mecanismo de control en pagos de alto valor sin revisión humana.
- El modelo está especializado en un dominio muy concreto (pagos con stablecoins); su rendimiento fuera de ese ámbito no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-4B
- Dataset de benchmark: https://huggingface.co/datasets/sriram1983007/sra-stablecoin-risk-bench
- Predicciones publicadas: https://huggingface.co/datasets/sriram1983007/sra-bench-results
- Versión GGUF: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-GGUF
- Adaptador LoRA: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-LoRA
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/sriram1983007/sra-riskgate-demo
- Ollama: https://ollama.com/sriram1983007/sra-riskgate
- SDK Python (PyPI): https://pypi.org/project/sra-riskgate/
- Servidor MCP (PyPI): https://pypi.org/project/sra-riskgate-mcp/
- Paper (Zenodo): https://doi.org/10.5281/zenodo.23715017
- DOI del modelo: https://doi.org/10.57967/hf/11215
- Notebook en Colab: https://colab.research.google.com/drive/1R9seZu-En9QUZCklxFeIqxEuSaISg7x6
- Notebook en Kaggle: https://www.kaggle.com/code/sriram1983007/try-sra-riskgate-4b-payment-safety-model
- Ficha en mcprush: https://mcprush.com/sriram1983007-dev/sra-riskgate-mcp
- Ficha en Glama: https://glama.ai/mcp/servers/sriram1983007-dev/sra-riskgate-mcp
