# nokkela-ai/Bienenelfe-1.1

## Resumen

Bienenelfe 1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, centrado en alemán e inglés y orientado a razonamiento explícito y uso de herramientas. Es la continuación de Bienenelfe 1 e incorpora atención dispersa (sparse attention) para reducir el coste de contextos largos, además de mejoras en diversas capacidades respecto a su predecesor. La versión publicada en `nokkela-ai/Bienenelfe-1.1` es un fork independiente de `Aleph-Alpha/Bienenelfe-1.1`, distribuido en formato safetensors con cuantización FP8 y preparado para servirse con vLLM.

El modelo tiene 75.128.393.984 parámetros totales, de los cuales 3.439.874.304 están activos por token, con una ventana de contexto nativa de 262.144 tokens ampliable hasta 1.048.576 tokens. Su relevancia actual radica en la combinación de un coste de servicio bajo (según el autor, 0,21 GPU-horas por cada 1.000 tareas de evaluación, frente a 0,72 de Bienenelfe 1.0) con un rendimiento agregado del 73,2 % en su conjunto de benchmarks, situándose en la frontera de Pareto junto a Qwen3.8 Flash Next. La licencia es Apache 2.0 y el conocimiento implícito tiene fecha de corte del 18 de junio de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer con 2 capas densas y 48 capas MoE) |
| Parametros totales | 75.128.393.984 (75B) |
| Parametros activos | 3.439.874.304 (3,44B) por token |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens (se recomienda ≤262.144 en tareas complejas) |
| Tipos de cuantizacion | FP8 (pesos publicados); GGUF disponible en el repositorio del modelo base |
| Idiomas soportados | Alemán y inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vLLM) |
| Expertos | 384 expertos enrutados, 6 seleccionados por token, 1 experto compartido |
| Atención | 4:1 sliding-window a sparse attention |
| Fecha de corte de conocimiento | 18 de junio de 2026 (EN y DE) |
| Huella de memoria | ~77,6 GB |
| Fecha de lanzamiento | 23 de noviembre de 2026 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 2 capas densas iniciales seguidas de 48 capas MoE. Cada capa MoE dispone de 384 expertos enrutados, de los que se seleccionan 6 por token, más un experto compartido. La atención combina ventanas deslizantes con atención dispersa en proporción 4:1, lo que reduce el coste computacional en contextos largos. El entrenamiento utilizó Muon como optimizador y Exact Quantile Balancing para el equilibrio de carga entre expertos.

El modelo se entrenó de forma continuada a partir de un checkpoint de mid-training de Bienenelfe 1, que había acumulado 20T tokens de preentrenamiento y 3,42T de mid-training. Sobre esa base se añadieron 805B tokens de mid-training disperso y 201B tokens de contexto largo, ambos con atención dispersa. El post-entrenamiento incluyó SFT con datos bilingües filtrados (mezcla de conjuntos open source y datos sintéticos) y RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agéntico y seguimiento de instrucciones. El cómputo total de las fases específicas de Bienenelfe 1.1 fue de 5,52×10²² FLOPs, sin contar los 5,65×10²³ FLOPs del modelo base del que parte.

## Capacidades

- Generación de texto en alemán e inglés con calidad de asistente conversacional.
- Modo de razonamiento explícito (etiquetas think) activable por el usuario.
- Razonamiento multi-paso para tareas complejas.
- Generación y comprensión de código.
- Tool calling / function calling nativo.
- Uso agéntico: planificación y ejecución de tareas con múltiples llamadas a herramientas.
- Extracción estructurada de información.
- Retrieval-augmented generation (RAG) sobre documentos largos.
- Procesamiento de documentos extensos gracias a su ventana de 262.144 tokens nativos (hasta 1.048.576).
- Capacidades multilingües limitadas a alemán e inglés.

## Casos de uso

- Asistente empresarial en alemán: el modelo puede gestionar conversaciones multi-turno con contexto largo (262.144 tokens) en atención al cliente o soporte interno, aprovechando su entrenamiento específico en alemán frente a modelos genéricos.
- Agentes con tool calling: integración en pipelines que requieran planificación multi-paso y llamadas a APIs externas, gracias a su modo de razonamiento explícito y soporte nativo de function calling.
- RAG sobre documentación extensa: procesamiento de contratos, expedientes o manuales técnicos de cientos de miles de tokens en una sola pasada, con la ventana nativa de 262.144 tokens.
- Generación de código en producción: asistencia en repositorios con contexto amplio y capacidad de invocar herramientas (ejecución de tests, linters) dentro de flujos de CI/CD.
- Extracción estructurada de datos: conversión de documentos no estructurados en JSON o esquemas definidos, útil en procesos de digitalización administrativa.
- Procesamiento de documentos legales o regulatorios en alemán: resumen, comparación y respuesta a preguntas sobre textos extensos, con la ventaja del conocimiento del idioma y del marco regulatorio europeo.
- Evaluación de coste en despliegues a escala: con 3,44B parámetros activos por token y atención dispersa, el coste por tarea es bajo (0,21 GPU-horas por 1.000 tareas según el autor), adecuado para servicios de alto volumen.

## Benchmarks y rendimiento

El autor publica un gráfico de coste por tarea frente a rendimiento agregado, con los siguientes datos:

| Modelo | Puntuación agregada | GPU-horas por 1.000 tareas |
|---|---|---|
| Bienenelfe 1.1 | 73,2 % | 0,21 |
| Bienenelfe 1.0 | 66,6 % | 0,72 |
| Qwen3.8 Flash Next | en frontera de Pareto junto a Bienenelfe 1.1 | no disponible |
| GLM-5.3 Flash | no disponible | 2,49 |
| Qwen3.8 27B | no disponible | 1,97 |

No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La puntuación agregada pondera inglés y alemán al 50 % cada uno.

## Requisitos de hardware

- Huella de memoria del modelo: ~77,6 GB en el formato publicado (FP8).
- Mínimo recomendado por el autor: 2× H100 SXM5, 2× H200, 1× B200 o 1× B300.
- Configuración recomendada: 4× H100 SXM5, 2× H200, 2× B200 o 1× B300.
- No cabe en GPU de consumo (RTX 4090, etc.) en su formato completo; requeriría cuantizaciones agresivas no publicadas en este repositorio.
- Opciones de despliegue: vLLM (librería declarada), con layouts probados TP1, TP2, TP4, TP8, DP4+EP4, DP8+EP8, DP4×TP2+EP8, DP2×TP4+EP8 y TP8+EP8. Existen cuantizaciones GGUF en el repositorio del modelo base (`Aleph-Alpha/Bienenelfe-1.1-GGUF`).
- Throughput medido con vLLM 0.33 sobre un nodo 8×B200 con pesos de 8 bits, en longitudes de contexto de 1k a 256k tokens. No se publican cifras absolutas de latencia o tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento agregado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe 1.1 | 75B totales / 3,44B activos | 262.144 (hasta 1.048.576) | 73,2 % a 0,21 GPU-h/tarea | Apache 2.0 | Hugging Face (fork y original) |
| Bienenelfe 1.0 | no disponible | no disponible | 66,6 % a 0,72 GPU-h/tarea | Apache 2.0 | Hugging Face |
| Qwen3.8 Flash Next | no disponible | no disponible | en frontera de Pareto con Bienenelfe 1.1 | no disponible | no disponible |
| Qwen3.8 27B | 27B | no disponible | no disponible | no disponible | no disponible |
| GLM-5.3 Flash | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de los modelos comparables son escasos en la información proporcionada; solo se dispone de sus costes de servicio o de su posición relativa en la frontera de Pareto.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el autor publica un documento de uso responsable separado.
- Riesgo de alucinación: presente como en cualquier LLM; el conocimiento implícito tiene fecha de corte del 18 de junio de 2026, por lo que hechos posteriores requieren uso de herramientas.
- Limitaciones de idioma: solo alemán e inglés; el rendimiento en otros idiomas no está garantizado.
- Limitaciones de contexto: aunque admite hasta 1.048.576 tokens, el autor recomienda no superar 262.144 tokens en tareas complejas porque la calidad puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor es firmante del Código de Prácticas de GPAI de la UE, lo que implica compromisos de uso responsable.
- Caveat de producción: el fork `nokkela-ai/Bienenelfe-1.1` tiene solo 74 descargas y 0 likes en el momento de la consulta; para producción se recomienda verificar la integridad frente al repositorio original de Aleph Alpha.
- Requisitos de hardware elevados: mínimo 2× H100 SXM5 o 1× B200, lo que excluye despliegues en GPU de consumo.

## Enlaces

- Repositorio del fork: https://huggingface.co/nokkela-ai/Bienenelfe-1.1
- Repositorio del modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Cuantizaciones GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- Blog post de Bienenelfe 1.1: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- Tech report de Bienenelfe 1: https://arxiv.org/pdf/2610.31945
- Documento de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1/blob/main/RESPONSIBLE_USE.md
- Código de Prácticas GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Referencias arXiv adicionales en los tags: arxiv:2512.11614, arxiv:2601.17858
