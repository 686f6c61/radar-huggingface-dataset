# Soulfate24/GLiDE-0.8B-Paretrix-GGUF

## Resumen

GLiDE-0.8B-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo base fastino/GLiDE-0.8B, un modelo de decisión tipada (typed decisions) y clasificación zero-shot construido sobre la arquitectura Qwen3.5. Lo publica el usuario Soulfate24 bajo la licencia comunitaria de Fastino, y su propósito no es la generación de texto libre sino la emisión de decisiones estructuradas y calibradas: clasificación zero-shot, elección entre opciones y veredictos con distribución de probabilidad asociada.

El interés técnico del repositorio reside en la suite de cuantización empleada, Paretrix, que en lugar de aplicar una familia de bits uniforme a toda la red mide la respuesta de cada clase de tensor a cada tipo de cuantización y planifica cada "peldaño" mediante una mochila exacta (knapsack) sobre esas mediciones. El resultado son 13 variantes que oscilan entre 431 MiB y 1032 MiB, cada una evaluada contra el BF16 de referencia en un conjunto de 231 decisiones tipadas (JevBench) y en cuatro flujos de trabajo de agente.

La relevancia actual es doble: por un lado ofrece un modelo de decisión de ~1.000 millones de parámetros con contexto declarado de 262.144 tokens, desplegable en GPUs de consumo; por otro, documenta con métricas de fidelidad (porcentaje de respuestas idénticas al BF16, KL sobre distribuciones de opciones, Brier, AUROC y KLD) el compromiso entre tamaño y calidad de cada cuantización, algo poco habitual en repositorios GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5); modelo de decisión tipada y clasificación zero-shot |
| Parametros totales | 1.006.672.704 (dato real de safetensors) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 262.144 tokens (declarado en la model card) |
| Tipos de cuantizacion | 13 variantes Paretrix (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc) más referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (Fastino Community License), con componentes Apache-2.0 de Qwen3.5 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en transformers/safetensors |
| Tamano del repo | 5,4 GB |
| Pipeline | zero-shot-classification |
| Modelo base | fastino/GLiDE-0.8B |

## Arquitectura y entrenamiento

El modelo base GLiDE-0.8B se apoya en la arquitectura Qwen3.5, según se declara en la licencia y en el fichero `licenses/Qwen3.5-0.8B-LICENSE` incluido en el repositorio. Se trata, por tanto, de un transformer decoder-only de aproximadamente 1.000 millones de parámetros, adaptado por Fastino para una tarea distinta de la generación de texto: producir decisiones tipadas y calibradas sobre opciones, con una "lectura quick-think" que la model card menciona como vía de conversión a GGUF. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación destacable no está en el modelo sino en el proceso de cuantización. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, la mueve de forma aislada a cada tipo de cuantización midiendo la divergencia frente a los logits del BF16. Con esas celdas de medición, una mochila exacta planifica cada peldaño y un duelo en el "régimen de veredicto" (contexto 4096, ocho pasadas) decide si el plan sustituye al campeón. El conocimiento medido en un modelo se hereda al siguiente de la misma familia. Las variantes se construyen con llama.cpp (build 12420) y gguf-py.

## Capacidades

- Clasificación zero-shot: asignación de etiquetas a entradas sin ejemplos previos, con distribución de probabilidad sobre las opciones.
- Decisiones tipadas (typed decisions): emisión de veredictos estructurados entre opciones discretas, con calibración explícita (métricas Brier y AUROC reportadas).
- Calibración de confianza: las distribuciones de opciones se evalúan con KL frente al BF16, lo que indica que el modelo produce probabilidades utilizables, no solo etiquetas.
- Soporte conversacional: la etiqueta `conversational` figura en los metadatos del repositorio.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` presente.
- Integración con llama.cpp: todos los pesos están en GGUF y pensados para inferencia local.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, agentes multi-paso, visión, audio o modo thinking: no disponibles o no declarados en la información proporcionada.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo recibe el texto del usuario y una lista de colas o intenciones, y devuelve la opción más probable con su distribución de confianza; el contexto de 262.144 tokens permite incluir historial largo o catálogos de intenciones extensos en el mismo prompt.
- Clasificación de tickets y correos en pipelines de soporte: al ser un modelo de ~1.000 millones de parámetros cuantizado a 596-812 MiB, puede ejecutarse en la misma máquina que el resto del pipeline sin GPU dedicada de gama alta, clasificando por categoría, urgencia o equipo responsable.
- Moderación y filtrado de contenido por categorías: la salida calibrada (Brier y AUROC monitorizados frente al BF16) permite fijar umbrales de decisión y derivar los casos dudosos a revisión humana en lugar de forzar una etiqueta.
- Veredictos en flujos de agente: la model card menciona cuatro flujos de agente sobre los que se evalúa; el modelo encaja como componente de decisión que elige la siguiente acción entre un conjunto finito de opciones (consultar herramienta, pedir aclaración, responder, escalar).
- Evaluación de respuestas y control de calidad: dado un par pregunta-respuesta y un conjunto de criterios, el modelo puede emitir un veredicto tipado por criterio, útil en pipelines de anotación automática con revisión posterior.
- Despliegue en entornos con restricciones de memoria: las variantes Femto-21pc (431 MiB) y Pico-24pc (486 MiB) permiten servir clasificación en dispositivos de borde, contenedores pequeños o CPUs, aceptando la pérdida de fidelidad documentada (90,5 % y 92,6 % de respuestas idénticas al BF16 en JevBench).
- Selección de modelo según presupuesto de latencia y memoria: la tabla de la model card ofrece latencia mediana (p50) de 39-43 ms por petición de JevBench en una RTX 4060 de 8 GB, lo que facilita elegir el peldaño que cumpla un SLA concreto.

## Benchmarks y rendimiento

Datos de la model card sobre JevBench (231 decisiones tipadas) y el conjunto typed-decisions, con contexto de veredicto 4096×8 y latencia medida en RTX 4060 8 GB:

| Modelo | MiB | JevBench acc · % iguales | typed acc · % iguales | decisive | opt KL | p50 ms |
|---|---:|---|---|---:|---:|---:|
| BF16 (referencia) | 1932 | 85,3 · ref | 61,9 · ref | — | — | 47 |
| Q8_0 (stock) | 1032 | 84,8 · 98,7 | 61,6 · 98,9 | 100,0 | 0,0006 | 40 |
| Fidelity-48pc | 936 | 85,3 · 99,1 | 61,4 · 98,6 | 100,0 | 0,0007 | 40 |
| Precision-42pc | 812 | 83,1 · 97,8 | 61,6 · 98,2 | 100,0 | 0,0012 | 39 |
| Q6_K-imx (stock) | 800 | 84,4 · 98,3 | 61,1 · 97,5 | 100,0 | 0,0025 | 39 |
| Q5_K_M-imx (stock) | 721 | 84,0 · 95,2 | 61,8 · 95,8 | 99,0 | 0,0080 | 41 |
| Quality-36pc | 706 | 84,8 · 97,0 | 61,7 · 97,4 | 100,0 | 0,0025 | 41 |
| Compact-33pc | 651 | 85,3 · 99,1 | 61,7 · 96,7 | 100,0 | 0,0034 | 43 |
| IQ4_XS-imx (stock) | 615 | 85,7 · 94,4 | 62,2 · 89,6 | 96,0 | 0,0259 | 39 |
| Mini-30pc | 596 | 84,0 · 97,4 | 61,1 · 96,6 | 100,0 | 0,0048 | 42 |
| IQ3_M-imx (stock) | 542 | 82,3 · 90,0 | 61,3 · 84,3 | 92,4 | 0,0680 | 42 |
| Nano-27pc | 541 | 82,3 · 94,4 | 61,8 · 94,5 | 98,5 | 0,0101 | 40 |
| Pico-24pc | 486 | 82,7 · 92,6 | 61,5 · 91,5 | 98,0 | 0,0250 | 41 |
| Femto-21pc | 431 | 82,3 · 90,5 | 61,6 · 88,3 | 95,4 | 0,0423 | 41 |

Criterios de las dos estrellas: la variante "authentic" conserva el 98,5 % de las respuestas del BF16 y el 99,5 % de las decisivas, con KL medio de opciones ≤ 0,003 (p95 ≤ 0,015), KLD de desarrollo ≤ 0,015 y Brier/AUROC dentro de 0,005. La variante "robust" conserva el 97 % de las respuestas, con precisión dentro de 1,5 puntos, Brier dentro de 0,015, AUROC dentro de 0,015, KL p95 ≤ 0,045 y KLD de desarrollo ≤ 0,05. Precision-42pc y Mini-30pc son las variantes marcadas con dos y una estrella respectivamente. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 431 MiB y 1032 MiB solo para pesos, según la variante; con contexto de 4096 y overhead de llama.cpp, el consumo real será superior y conviene reservar al menos 1-2 GB adicionales según la longitud de contexto efectiva.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM sirve para las variantes pequeñas; la referencia de latencia de la model card es una RTX 4060 de 8 GB, con p50 de 39-43 ms por petición de JevBench (una pregunta, dos slots).
- GPU de consumo: sí, cabe holgadamente en RTX 3060, RTX 4060, RTX 4070 y superiores; también en iGPUs y CPUs para las variantes Femto, Pico y Nano.
- Opciones de despliegue: llama.cpp (build 12420 es la referencia usada para las mediciones), gguf-py para conversión y manipulación, y cualquier runtime compatible con GGUF. vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: p50 de 39-43 ms por petición en RTX 4060 8 GB según variante; no se publica throughput agregado ni latencia p95.
- Contexto largo: aunque se declara 262.144 tokens, las mediciones se hacen en régimen de 4096; el coste de memoria de la caché KV con contextos muy largos no está cuantificado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-0.8B-Paretrix-GGUF (este) | 1.006.672.704 | 262.144 | Decisiones tipadas y clasificación zero-shot, 13 variantes GGUF | fastino-community | Hugging Face, GGUF |
| fastino/GLiDE-0.8B (base) | ~1.000 M | 262.144 | Mismo modelo en transformers/safetensors, BF16 | fastino-community | Hugging Face |
| Qwen3.5-0.8B | ~0,8 M | no disponible | Generación de texto y razonamiento general | Apache-2.0 | Hugging Face |
| Q8_0 / Q6_K-imx / IQ4_XS-imx (stock) | ~1.000 M | 262.144 | Mismas capacidades, cuantización uniforme estándar | fastino-community | Incluidas en este repo como referencia |

La comparación relevante es interna: frente a las cuantizaciones stock, las variantes Paretrix ofrecen, según la model card, mejor fidelidad por tamaño (por ejemplo, Compact-33pc con 651 MiB alcanza 99,1 % de respuestas idénticas en JevBench frente al 94,4 % de IQ4_XS-imx con 615 MiB). No se dispone de datos de benchmarks comparativos con otros modelos de clasificación zero-shot de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de generación de texto general; su uso previsto es la clasificación y la decisión tipada, y forzarlo a otras tareas dará resultados pobres.
- Idiomas soportados no declarados: no hay información sobre cobertura multilingüe; conviene validar en el idioma de destino antes de producción.
- Riesgo de alucinación en la distribución de opciones: aunque las métricas de calibración son buenas frente al BF16, siguen siendo relativas a la referencia; un BF16 mal calibrado en un dominio concreto producirá cuantizaciones igualmente mal calibradas.
- Pérdida de fidelidad en las variantes pequeñas: Femto-21pc conserva solo el 90,5 % de respuestas idénticas en JevBench y el 88,3 % en typed-decisions, con KL de opciones de 0,0423; no es adecuada para decisiones de alto riesgo sin validación.
- Contexto declarado frente a contexto medido: las 262.144 tokens son una cifra declarada, pero las evaluaciones se hacen en 4096; el comportamiento más allá de ese régimen no está documentado.
- Licencia Fastino Community: incluye la obligación de atribución «Built with Fastino GLiDE» y un acuerdo separado por encima de un umbral de ingresos; es necesario revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Dependencia del ecosistema llama.cpp: las mediciones de referencia usan el build 12420; otros builds pueden alterar ligeramente la latencia y la fidelidad.
- Sin likes ni validación comunitaria: el repositorio tiene 0 likes y 3240 descargas en la fecha de consulta; no hay evidencia de adopción amplia ni de auditorías independientes.
- Fecha de creación futura en los metadatos (2026-11-29): conviene verificar la procedencia y la integridad de los pesos antes de desplegarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/GLiDE-0.8B-Paretrix-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-0.8B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Benchmarks de la suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia del modelo base: https://huggingface.co/fastino/GLiDE-0.8B (fichero LICENSE en el repositorio)
