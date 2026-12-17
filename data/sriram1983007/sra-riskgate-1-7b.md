# sriram1983007/SRA-RiskGate-1.7B

## Resumen

SRA-RiskGate-1.7B es un ajuste fino mediante LoRA de Qwen/Qwen3-1.7B, desarrollado por el autor sriram1983007 bajo el paraguas del proyecto sra-riskgate-lab. El modelo esta especializado en seguridad de carteras y pagos con stablecoins: explica en ingles sencillo una peticion de firma de cartera y emite una decision operativa de aprobar, retener o rechazar, manteniendo el mecanismo de control de pagos de SRA-RiskGate v2.

El modelo tiene 1.720.574.976 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en un caso de uso muy concreto y de creciente demanda: el clear-signing y la evaluacion de riesgo de transacciones en entornos de agentes autonomos que operan con stablecoins. No es un modelo de proposito general, sino un componente de filtrado que debe ejecutarse detras de las comprobaciones deterministas de la libreria sra-riskgate, nunca en su lugar.

La model card advierte de que los datos de entrenamiento son sinteticos y generados por el autor, con las decisiones calculadas por la propia libreria, por lo que el modelo reproduce la logica de esa libreria en lenguaje natural y en formato de decision estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con ajuste fino LoRA (r=32) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible (la model card describe salidas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se adapta mediante LoRA con rango r=32 durante 1.0 epoca y tasa de aprendizaje 0.0002. El conjunto de entrenamiento consta de 3032 turnos supervisados de asistente extraidos de 4000 conversaciones, con un total de 3.358.621 tokens.

Los prompts y etiquetas provienen de casos generados de forma sintetica por el autor, cuyos hechos y decisiones se calculan con la libreria sra-riskgate. La decodificacion del calldata la realiza la libreria y se entrega al modelo como entrada, de modo que el modelo no decodifica datos on-chain por si mismo. Se referencia el dataset sriram1983007/sra-signature-explainer y el benchmark sriram1983007/sra-stablecoin-risk-bench. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Explicacion en lenguaje natural de peticiones de firma de cartera (clear-signing) a partir del calldata ya decodificado por la libreria.
- Emision de una decision estructurada de aprobar, retener o rechazar, heredada del mecanismo de control de pagos de SRA-RiskGate v2.
- Soporte de tool calling y function calling (segun los tags del modelo).
- Orientado a flujos conversacionales y a agentes que gestionan pagos con stablecoins.
- Capacidades multilingues: no disponibles; la model card describe salidas en ingles.
- Modo de razonamiento (etiquetas think) heredado de la familia Qwen3: no confirmado en la informacion disponible.

## Casos de uso

- Filtrado previo de firmas en carteras de agentes autonomos: el modelo recibe el calldata decodificado por sra-riskgate y devuelve una explicacion y una decision de aprobar, retener o rechazar antes de que la transaccion se firme.
- Atencion al usuario en aplicaciones de pago con stablecoins: explica en ingles sencillo que implica una firma concreta, reduciendo la probabilidad de que el usuario apruebe una operacion maliciosa.
- Capa de explicabilidad en pipelines de custodia: registra en lenguaje natural por que una transaccion fue retenida o rechazada, facilitando auditorias y revisiones humanas.
- Integracion en agentes de pago multi-paso: el soporte de tool calling permite encadenar la evaluacion de riesgo con consultas a la libreria y con la ejecucion o bloqueo de la operacion.
- Prototipado rapido de politicas de riesgo: al estar ajustado sobre casos generados por sra-riskgate, sirve para validar reglas de negocio antes de llevarlas a produccion.
- Evaluacion comparativa de modelos de clear-signing: el benchmark sra-stablecoin-risk-bench asociado permite medir la tasa de decisiones correctas frente a otros modelos del mismo tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de evaluacion sobre casos reservados se encuentran en el directorio eval/ del repositorio, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB (cuantizaciones no publicadas por el autor, pero aplicables por ser un modelo transformers estandar).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas, como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; en datacenter, A100, H100 o L40S con amplio margen.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6-8 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (el tag endpoints_compatible esta presente), vLLM y llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SRA-RiskGate-1.7B | 1,72 B | no disponible | Clear-signing y riesgo de pagos con stablecoins | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-1.7B (base) | 1,72 B | no disponible en la informacion | Proposito general, multilingue | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Alternativas especializadas en seguridad de carteras | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen3-1.7B es el comparable mas directo: misma arquitectura y tamano, pero sin el ajuste especifico para evaluacion de riesgo de firmas. No se dispone de informacion sobre otros modelos especializados comparables en la misma categoria.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos y generados por el autor; el modelo puede no generalizar a patrones de ataque o contratos no representados en esos casos.
- La model card exige explicitamente ejecutar el modelo detras de las comprobaciones de la libreria sra-riskgate, nunca en su lugar; no debe usarse como unico mecanismo de seguridad.
- El modelo no decodifica calldata por si mismo: depende de que la libreria le entregue los datos ya decodificados.
- Riesgo de alucinacion en la explicacion de firmas: al ser un modelo de 1,7 B ajustado sobre datos sinteticos, puede generar descripciones plausibles pero incorrectas.
- Idiomas soportados no disponibles; las salidas descritas estan en ingles, lo que limita su uso directo en castellano.
- Longitud de contexto no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B
- Repositorio del proyecto: https://github.com/sriram1983007-dev/sra-riskgate-lab
- Dataset de explicacion de firmas: https://huggingface.co/datasets/sriram1983007/sra-signature-explainer
- Benchmark de riesgo de stablecoins: https://huggingface.co/datasets/sriram1983007/sra-stablecoin-risk-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
