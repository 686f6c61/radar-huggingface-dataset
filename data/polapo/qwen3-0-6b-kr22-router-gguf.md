# polapo/qwen3-0.6b-kr22-router-gguf

## Resumen

El modelo `polapo/qwen3-0.6b-kr22-router-gguf` es un fine-tune de Qwen/Qwen3-0.6B publicado por el usuario polapo en Hugging Face. No se trata de un modelo generativo de propósito general, sino de un clasificador de cuatro clases concebido como "router" o enrutador: su función es decidir, dada una consulta, si debe derivarse a un sistema que exige la normativa KR22 (clases 1 y 2) o si puede resolverse sin ella (clases 0 y 3). El nombre "soft-demotion router" indica que el modelo aplica una degradación suave de prioridad cuando la consulta no requiere el tratamiento KR22.

El modelo se distribuye como un único fichero GGUF cuantizado en Q4_K_M de aproximadamente 378 MiB (0,3967 GB), lo que lo hace extremadamente ligero y apto para despliegue en CPU o GPU de gama baja. Está construido sobre la arquitectura de Qwen3-0.6B, un transformer de 596.049.920 parámetros, y conserva la licencia Apache 2.0 del modelo base.

Su relevancia actual es acotada y muy específica: sirve como componente de enrutamiento dentro de un pipeline mayor, no como modelo de chat o razonamiento. La model card reporta métricas de validación cruzada sin fuga de datos (5-fold OOF, n=186) con una precisión de 183/186, cero falsos positivos a un umbral tau=0.95 y una cobertura de 0,94, además de una precisión del 95,6% sobre 48 preguntas adversariales retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (router_model-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 596 millones de parámetros, y se ha ajustado mediante SFT con logits asimétricos por token ("asymmetric token-logit SFT"). El ajuste asigna un peso de 3,0 a las clases que requieren KR22 (clases 1 y 2) y de 1,0 a las clases que no lo requieren (clases 0 y 3), lo que sesga el entrenamiento hacia la protección frente a degradaciones incorrectas. La versión v2 (2026-12-03) incorpora 140 preguntas adversariales y preguntas sintéticas sobre notaciones eliminadas o renombradas entre KR 2022 y KR 2026.

La innovación técnica declarada es el esquema de "soft-demotion": en lugar de una clasificación binaria rígida, el modelo produce cuatro clases y se despliega con temperatura T=1.0 aplicando un umbral tau=0.95 sobre la suma P(clase 0) + P(clase 3). La model card reporta paridad de inferencia frente a PyTorch con correlación centrada r=0,996 y acuerdo de argmax de 1,0. No se especifican el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de consultas en cuatro clases para enrutamiento (router) hacia o fuera del tratamiento KR22.
- Detección de preguntas adversariales y de notaciones eliminadas o renombradas entre KR 2022 y KR 2026.
- Degradación suave de prioridad ("soft-demotion") con umbral configurable sobre la probabilidad agregada de las clases 0 y 3.
- Inferencia en formato GGUF compatible con el ecosistema llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Naturaleza conversacional declarada en los tags del repositorio.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni agentes multi-paso; el modelo está especializado en clasificación.

## Casos de uso

- Enrutamiento de consultas normativas: el modelo recibe una pregunta y decide si debe derivarse a un motor que aplique la normativa KR22 (clases 1 y 2) o resolverse por la vía sin KR22 (clases 0 y 3), usando el umbral tau=0.95 sobre P(clase 0)+P(clase 3).
- Filtro previo en pipelines de atención al cliente: al ser un GGUF de 378 MiB, puede desplegarse como primera etapa de bajo coste que descarta consultas que no requieren el tratamiento completo, reduciendo la carga sobre modelos mayores.
- Protección frente a notaciones obsoletas: la v2 incorpora preguntas sintéticas sobre notaciones eliminadas o renombradas entre KR 2022 y KR 2026, lo que permite usarlo como guardián que detecta consultas basadas en terminología desactualizada.
- Moderación de derivaciones incorrectas: con cero falsos positivos a tau=0.95 en la validación OOF reportada, es adecuado como capa de seguridad que evita degradar consultas que sí requerían KR22.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPU de gama baja por su tamaño cuantizado, sirve para routers embebidos en servicios perimetrales o dispositivos sin acelerador dedicado.
- Evaluación de pipelines de enrutamiento: sus métricas OOF y de preguntas adversariales permiten usarlo como referencia para comparar estrategias de enrutamiento alternativas dentro de un mismo sistema.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Validacion 5-fold OOF (n=186) | 183/186 aciertos |
| Falsos positivos a tau=0.95 | 0 |
| Cobertura | 0.94 |
| Preguntas adversariales retenidas (48) | 0/24 degradaciones incorrectas; 3/3 sondas de notacion eliminada protegidas |
| Precision 4 clases (adversarial) | 95,6% |
| Paridad vs PyTorch | r centrada = 0,996; acuerdo de argmax = 1,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M (fichero de 378 MiB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; también viable en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Proposito |
|---|---|---|---|---|---|
| polapo/qwen3-0.6b-kr22-router-gguf | 596 M | no disponible | GGUF Q4_K_M | Apache 2.0 | Router de 4 clases |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible | safetensors | Apache 2.0 | Modelo generativo general |
| Routers de clasificacion tipo BERT pequenos | 100-300 M tipico | no disponible | safetensors/GGUF | variable | Clasificacion de texto |

La comparativa con alternativas de enrutamiento especificas no esta disponible en la informacion proporcionada; el modelo base Qwen3-0.6B es el referente directo por procedencia.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un modelo generativo ni de chat; usarlo fuera de la tarea de enrutamiento de 4 clases producirá resultados sin garantía.
- Sesgo inducido por el entrenamiento asimétrico: el peso 3,0 sobre las clases 1 y 2 prioriza evitar degradaciones incorrectas, lo que puede aumentar la tasa de derivaciones conservadoras.
- Dependencia de un umbral concreto (tau=0.95) y de una temperatura fija (T=1.0); cambiar estos parámetros invalida las métricas reportadas.
- Las métricas provienen de validación OOF con n=186 y 48 preguntas adversariales, un conjunto pequeño; la generalización a dominios distintos no está verificada.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificación errónea ante consultas fuera de la distribución de entrenamiento.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la procedencia y el cumplimiento de la normativa KR22 en el dominio de aplicación.
- La fecha de creación del repositorio (2026-12-03) y la referencia a KR 2026 deben tratarse como datos de la model card, no verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/polapo/qwen3-0.6b-kr22-router-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
