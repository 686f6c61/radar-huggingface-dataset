# Xylolabs/Qwen3-4B-SafeRL-GGUF

## Resumen
Qwen3-4B-SafeRL-GGUF es la coleccion de cuantizaciones GGUF, calibradas con matrices de importancia (imatrix), del modelo Qwen3-4B-SafeRL, un transformer denso de 4.022 millones de parametros derivado de la familia Qwen3 de Alibaba y afinado con RL para seguridad. La publica Xylolabs en formato GGUF compatible con llama.cpp, con el objetivo de que el modelo pueda ejecutarse en hardware modesto (GPU consumer, CPU o dispositivos con poca VRAM) sin depender de infraestructura de servidor.

El problema que resuelve es doble: por un lado, ofrece una version de Qwen3-4B con un ajuste especifico de seguridad (SafeRL) sobre el modelo base; por otro, proporciona 18 niveles de cuantizacion entre IQ1_S (1.06 GB) y Q8_0 (4.28 GB) con metricas de deriva (KL y top-1) frente a la referencia BF16, lo que permite elegir el punto de la curva tamano/fidelidad. El repo ocupa 37.0 GB e incluye todos los ficheros de cuantizacion, no un unico peso.

Es relevante ahora porque permite desplegar un modelo de 4B con conversacion multi-turno y contexto largo en un portatil o en una RTX 3060/4060, y aporta datos de calibracion medidos que orientan la eleccion de cuantizacion en produccion (por ejemplo, IQ3_XXS frente a Q2_K con el mismo tamano de 1.67 GB y mucha menos perdida).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, heredada del modelo base); detalles finos de atencion no disponibles en la informacion proporcionada |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la info del repo; la card menciona que Q8_0 cabe en 12 GB de VRAM con 32K de contexto |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix-calibrated) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
Se trata de una cuantizacion del modelo base Qwen/Qwen3-4B-SafeRL (revision `1b95ccb8` del upstream), que es un transformer denso de 4B de parametros de la familia Qwen3 con ajuste posterior mediante RL orientado a seguridad. No se dispone en la informacion proporcionada de detalles sobre la composicion del dataset de preentrenamiento, el numero de tokens, ni sobre si el pipeline de SafeRL emplea DPO, PPO u otro esquema.

La innovacion tecnica concreta de este repo es el proceso de cuantizacion: Xylolabs aplica cuantizacion con imatrix (matrices de importancia) para todas las variantes, desde IQ1_S hasta Q8_0, y publica la deriva numerica frente a la referencia en BF16 medida en WikiText-2 y en prosa reservada (held-out). Esos datos permiten verificar que, por ejemplo, IQ3_XXS (1.67 GB) alcanza un KL de 0.3166 y un 78.16% de acuerdo top-1, muy por encima de Q2_K (mismo tamano, KL 0.4358, 74.65%), y que Q5_K_M (2.89 GB) ya supera el 94% de acuerdo top-1 con un KL de 0.0159.

## Capacidades
- Generacion de texto conversacional multi-turno (el repo incluye el tag `conversational`).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3-4B a traves del ajuste SafeRL.
- Cuantizacion optimizada para ejecucion local con llama.cpp en CPU y GPU.
- Decodificacion con llama-cli y llama-cli -hf directamente contra el Hub.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Idiomas concretos y soporte de tool calling: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente local de bajo consumo: con IQ3_XXS (1.67 GB) o Q4_K_M (2.50 GB) se puede ejecutar en un portatil con CPU modesta o en una GPU de 4-6 GB, gestionando conversaciones multi-turno sin salir del equipo y sin coste de API.
- Prototipos de agentes conversacionales: el tag `conversational` y la compatibilidad con llama.cpp permiten integrar el modelo en un bucle de agente en local antes de pasar a un modelo mayor en la nube.
- Evaluacion de seguridad en pipelines de investigacion: al ser un ajuste SafeRL, el modelo sirve para estudiar el efecto de la cuantizacion sobre comportamientos de rechazo y seguridad comparando IQ1_S frente a Q8_0 con las metricas KL/top-1 publicadas.
- Generacion de codigo asistida en editor: con Q4_K_M o Q5_K_M (2.5-2.9 GB) se obtiene fidelidad del 91-94% top-1 respecto a BF16, suficiente para autocompletado y explicacion de codigo en maquina local.
- Servicio interno con vLLM/TGI: el repo es compatible con endpoints y pesos GGUF; se puede montar un endpoint interno con Q6_K (3.31 GB, 96.77% top-1 en WikiText-2) en una GPU de 8-12 GB.
- Clasificacion y resumen de documentos: la ventana de 32K mencionada para Q8_0 en 12 GB permite procesar documentos de decenas de miles de tokens, util para resumen y extraccion estructurada.
- Despliegue en edge o Raspberry Pi-class con IQ1_M/IQ2_XXS (1.13-1.25 GB): util cuando el presupuesto de memoria es minimo y se acepta una deriva notable (KL 2.35 a 1.37).

## Benchmarks y rendimiento
La card publica metricas de fidelidad de cuantizacion (KL media y acuerdo top-1 frente a BF16 en WikiText-2 y prosa held-out). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1.06 GB | 3.765380 | 24.10% | 4.410475 | 14.97% |
| IQ1_M | 1.13 GB | 2.353876 | 40.74% | 2.593967 | 32.42% |
| IQ2_XXS | 1.25 GB | 1.368741 | 54.40% | 1.489227 | 50.60% |
| IQ2_XS | 1.35 GB | 0.846842 | 64.58% | 0.907136 | 61.88% |
| IQ2_S | 1.42 GB | 0.715388 | 67.15% | 0.776633 | 64.58% |
| IQ2_M | 1.51 GB | 0.559070 | 70.52% | 0.576838 | 69.90% |
| Q2_K | 1.67 GB | 0.435808 | 74.65% | 0.465768 | 72.79% |
| IQ3_XXS | 1.67 GB | 0.316589 | 78.16% | 0.310687 | 77.64% |
| IQ3_S | 1.90 GB | 0.167408 | 84.22% | 0.161384 | 83.98% |
| IQ3_M | 1.96 GB | 0.161624 | 84.22% | 0.157055 | 84.12% |
| Q3_K_M | 2.08 GB | 0.149285 | 84.81% | 0.157652 | 84.25% |
| IQ4_XS | 2.27 GB | 0.058376 | 90.56% | 0.056032 | 90.75% |
| IQ4_NL | 2.38 GB | 0.056921 | 90.70% | 0.054298 | 91.12% |
| Q4_K_S | 2.38 GB | 0.052518 | 91.17% | 0.053659 | 90.61% |
| Q4_K_M | 2.50 GB | 0.046543 | 91.75% | 0.046023 | 90.77% |
| Q5_K_M | 2.89 GB | 0.015944 | 94.67% | 0.017414 | 94.78% |
| Q6_K | 3.31 GB | 0.005922 | 96.77% | 0.007880 | 96.28% |
| Q8_0 | 4.28 GB | 0.001609 | 98.18% | 0.001653 | 98.11% |

Nota de la card: elige IQ3_XXS (1.67 GB) en lugar de Q2_K, porque ocupa lo mismo y queda mucho mas cerca del original.

## Requisitos de hardware
- VRAM estimada de inferencia: entre 1.06 GB (IQ1_S) y 4.28 GB (Q8_0) solo de pesos; anade la KV cache para el contexto elegido.
- La card indica que Q8_0 cabe en una GPU de 12 GB con 32K de contexto.
- GPU recomendadas: cualquiera con 6-12 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para Q4_K_M a Q8_0; A100/H100 no son necesarias para un 4B, pero se pueden usar para servir vLLM con mayor concurrencia.
- Cabe en GPU consumer: si; Q4_K_M (2.50 GB) y Q5_K_M (2.89 GB) caben incluso en GPUs de 4-8 GB; Q8_0 (4.28 GB) requiere 12 GB para 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), vLLM y TGI con soporte GGUF; el repo tiene tag `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-GGUF (este) | 4,02 B | No disponible (32K citado en card) | KL/top-1 frente a BF16 por cuantizacion | apache-2.0 | GGUF en Hub |
| Qwen/Qwen3-4B-SafeRL | 4,02 B | No disponible en la info | No disponible | apache-2.0 (heredada) | Pesos BF16/safetensors en Hub |
| Qwen3-4B (base original) | 4 B aprox. | No disponible en la info | No disponible en la info | apache-2.0 | Hub |
| Otros GGUF de Qwen3-4B de terceros | 4 B aprox. | No disponible | No disponible | apache-2.0 | Hub |

No se dispone de datos de benchmarks ni de comparativas de terceros en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias
- La cuantizacion introduce deriva: IQ1_S apenas retiene el 24.1% de acuerdo top-1 en WikiText-2 y el 14.97% en held-out; no es apto para produccion. Incluso IQ2_XXS cae al 54.4%.
- El modelo base SafeRL esta afinado para seguridad, pero no se han publicado tasas de falsos positivos/negativos ni evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de 4B; no hay datos de benchmarks de razonamiento que lo acoten.
- Idiomas soportados: no disponible; no asumir cobertura multilingue amplia sin verificar.
- La licencia apache-2.0 aplica al modelo publicado; conviene revisar la licencia del modelo base Qwen3-4B-SafeRL por si impone condiciones adicionales a la redistribucion.
- El repo pesa 37.0 GB porque agrupa 18 cuantizaciones; descargar el repo completo no es necesario si solo se usa un fichero.
- No hay datos de fuerza de tokens en llama.cpp ni de calidad percibida en conversacion mas alla de las metricas KL/top-1.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets del autor (logos): https://github.com/XylolabsInc/tensix-bfp-gptq
