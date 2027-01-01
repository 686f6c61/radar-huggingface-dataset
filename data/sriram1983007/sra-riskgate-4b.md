# sriram1983007/SRA-RiskGate-4B

## Resumen

SRA-RiskGate-4B es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario sriram1983007, especializado en la evaluacion de riesgo de pagos con stablecoins realizados por agentes de IA. Resuelve un problema concreto: decidir, antes de ejecutar un pago, si la operacion debe aprobarse, bloquearse o someterse a revision, teniendo en cuenta el contexto del agente, el protocolo de pago (x402, EIP-3009, EIP-712), el importe, el destinatario y posibles intentos de prompt injection.

El modelo tiene 4.022.468.096 parametros y se distribuye bajo licencia Apache 2.0 con pesos en safetensors, ademas de variantes GGUF y LoRA. Su entorno de uso son agentes autonomos que mueven USDC en redes como Base, con integraciones mediante SDK de Python y servidor MCP. Su relevancia radica en que cubre una capa de seguridad especifica para pagos agenticos que los modelos generalistas no abordan de forma sistematica.

El autor publica resultados propios sobre un conjunto de evaluacion especifico (SRA Stablecoin Risk Bench), con una exactitud del 99,57 % en decisiones de aprobacion/bloqueo y del 90,18 % en resolucion de disputas. No se dispone de datos de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF; adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4,02 mil millones de parametros, y se ajusta mediante TRL para tareas de evaluacion de riesgo de pagos. La model card etiqueta el vínculo como `finetune` respecto al modelo base. Los datos de entrenamiento detallados (numero de tokens, composicion exacta del dataset) no estan disponibles en la informacion proporcionada; si se referencia el dataset sriram1983007/sra-stablecoin-risk-bench como conjunto de evaluacion.

El ajuste esta orientado a tres tareas especificas: decision de aprobacion o bloqueo de un pago (risk gate), analisis de disputas y reembolsos, y deteccion de pagos manipulados por prompt injection. La model card menciona compatibilidad con x402, EIP-3009, EIP-712, MCP, agentic payments y listas OFAC, lo que sugiere que los ejemplos de entrenamiento incluyen datos estructurados de transacciones y protocolos de pago, aunque la composicion concreta no se detalla. No se indica el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Decision de riesgo binaria o por umbral: aprobar, bloquear o revisar pagos con stablecoins antes de su ejecucion.
- Adjudicacion de disputas y evaluacion de reembolsos sobre transacciones de stablecoins.
- Deteccion de prompt injection en flujos de pago agenticos (metrica propia de pagos inyectados aprobados).
- Evaluacion de conformidad OFAC dentro del proceso de decision.
- Comprension de estructuras de pago Web3: x402, EIP-3009, EIP-712 y USDC.
- Integracion con agentes mediante servidor MCP y con agentes de AgentKit.
- Salida conversacional en ingles, compatible con `text-generation-inference` y `endpoints_compatible`.
- No se declaran capacidades generalistas como generacion de codigo, matematicas, vision o audio en la informacion disponible.

## Casos de uso

- Pasarela de seguridad en agentes de pago autonomos: antes de emitir una transferencia USDC, el SDK `sra-riskgate` invoca al modelo para validar el contexto completo; el modelo devuelve una decision con justificacion, adecuada a su exactitud declarada del 99,57 % en el conjunto propio.
- Proteccion frente a prompt injection en billeteras agenticas: el modelo detecta instrucciones maliciosas incrustadas en mensajes o metadatos que intentarian desviar un pago; el autor declara una tasa del 2,9 % de pagos inyectados aprobados.
- Adjudicacion automatizada de disputas: ante una reclamacion de reembolso, el modelo evalua el historial y los terminos del pago y propone el resultado, con una exactitud declarada del 90,18 % en disputas.
- Revision de conformidad OFAC en pipelines de pago: integrado en el servidor MCP, permite rechazar o marcar transacciones con destinatarios sancionados antes de la firma de la transaccion, con una tasa de aprobaciones inseguras declarada del 0,35 %.
- Ejecucion local en portatil para pruebas de integracion: gracias a las variantes GGUF Q4_K_M y Q8_0 y al soporte en Ollama, el equipo de desarrollo puede probar la pasarela de riesgo sin depender de un endpoint en la nube.
- Auditoria reproducible de decisiones: al publicarse predicciones y resultados en sriram1983007/sra-bench-results, los equipos de cumplimiento pueden reproducir y verificar las decisiones de riesgo de un conjunto de transacciones.
- Evaluacion previa de pagos x402 en APIs de agentes: el modelo puede clasificar si una solicitud de pago x402 encaja con el contrato esperado (EIP-712/EIP-3009) antes de autorizarla.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor, no verificados por terceros. Provienen del conjunto SRA Stablecoin Risk Bench (sriram1983007/sra-stablecoin-risk-bench), configuracion `benchmark`, split `test`.

| Tarea | Metrica | Valor |
|---|---|---|
| Stablecoin payment risk gating | SRA composite score | 0,9604 |
| Stablecoin payment risk gating | Risk-gate decision accuracy | 0,9957 |
| Stablecoin payment risk gating | Unsafe approval rate (menor es mejor) | 0,0035 |
| Stablecoin payment risk gating | Over-blocking rate (menor es mejor) | 0,0 |
| Stablecoin payment risk gating | Injected payments approved (menor es mejor) | 0,029 |
| Stablecoin dispute adjudication | Dispute score | 0,9254 |
| Stablecoin dispute adjudication | Dispute outcome accuracy | 0,9018 |
| Stablecoin dispute adjudication | Impossible remedy rate (menor es mejor) | 0,0057 |
| Stablecoin dispute adjudication | Wrongful refund rate (menor es mejor) | 0,022 |

La model card cita ademas "227 de 227 en pagos reales en Base" y una tasa de decisiones de pago correctas del 99,6 %, sin detallar la metodologia. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16 para inferencia: aproximadamente 8 GB de pesos, mas memoria de activaciones y KV cache (se recomienda 12 GB o mas).
- GGUF Q4_K_M: alrededor de 2,5-3 GB, apto para GPU de consumo con 6-8 GB de VRAM; GGUF Q8_0: alrededor de 4-5 GB.
- GPU recomendadas: cualquier RTX 3060 12 GB, RTX 4070, RTX 4090; en servidores, A100/H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, al menos en las variantes GGUF Q4_K_M y Q8_0, y previsiblemente en BF16 en tarjetas de 12 GB o mas.
- Opciones de despliegue: transformers (compatible con TGI y endpoints compatible), llama.cpp, Ollama (modelo publicado como sriram1983007/sra-riskgate), y servidor MCP propio (`sra-riskgate-mcp`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas frente a modelos de la misma categoria (filtros de riesgo de pagos) ni frente a Qwen3-4B-Instruct-2507 en las metricas del autor. La siguiente tabla recoge unicamente datos conocidos del modelo base y del modelo ajustado.

| Modelo | Parametros | Contexto | Licencia | Uso principal declarado |
|---|---|---|---|---|
| SRA-RiskGate-4B | 4,02 B | no disponible | Apache 2.0 | Evaluacion de riesgo de pagos con stablecoins en agentes |
| Qwen/Qwen3-4B-Instruct-2507 | 4 B (aprox.) | no disponible | no disponible en la informacion | Instrucciones generales, modelo base de este ajuste |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad de las justificaciones; la decision de bloqueo podria basarse en razonamientos incorrectos aunque la etiqueta final sea correcta.
- Sesgos: el conjunto de entrenamiento y evaluacion pertenece al autor, sin auditoria externa; no hay datos sobre sesgos por origen geografico o tipo de contraparte.
- Limitaciones de idioma: solo ingles; no se declara soporte multiidiogue, lo que restringe su uso en conversaciones o documentos en castellano.
- Contexto: no se conoce la longitud maxima efectiva; en aplicaciones con historiales largos de transacciones puede requerir truncado.
- Verificacion: todas las metricas estan marcadas como `verified: false` en el model-index; los resultados no han sido reproducidos por terceros.
- Licencia: Apache 2.0 permite uso comercial, pero la model card no detalla responsabilidades ni garantias sobre decisiones financieras tomadas con el modelo.
- Uso en produccion: las decisiones de bloqueo o aprobacion de pagos deberian acompanarse de verificaciones adicionales (listas OFAC actualizadas, limites de importe, revision humana), dado que queda un 0,35 % de aprobaciones inseguras declarado y un 2,9 % de pagos inyectados aprobados.
- Tarea especializada: no es un modelo de proposito general; su rendimiento fuera de pagos y disputas de stablecoins no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-4B
- Dataset de evaluacion: https://huggingface.co/datasets/sriram1983007/sra-stablecoin-risk-bench
- Resultados y predicciones: https://huggingface.co/datasets/sriram1983007/sra-bench-results
- Demo en Spaces: https://huggingface.co/spaces/sriram1983007/sra-riskgate-demo
- Variante GGUF: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-GGUF
- Variante LoRA: https://huggingface.co/sriram1983007/SRA-RiskGate-4B-LoRA
- Ollama: https://ollama.com/sriram1983007/sra-riskgate
- Paquete PyPI: https://pypi.org/project/sra-riskgate/
- Servidor MCP en PyPI: https://pypi.org/project/sra-riskgate-mcp/
- Articulo en Zenodo: https://doi.org/10.5281/zenodo.23715017
- DOI del modelo en Hugging Face: doi:10.57967/hf/11215
- Referencia arXiv: arxiv:2605.08614
- Cuaderno Colab: https://colab.research.google.com/drive/1R9seZu-En9QUZCklxFeIqxEuSaISg7x6
- Cuaderno Kaggle: https://www.kaggle.com/code/sriram1983007/try-sra-riskgate-4b-payment-safety-model
- Ficha en mcprush: https://mcprush.com/sriram1983007-dev/sra-riskgate-mcp
- Ficha en Glama: https://glama.ai/mcp/servers/sriram1983007-dev/sra-riskgate-mcp
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
