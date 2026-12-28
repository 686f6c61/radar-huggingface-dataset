# Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF

## Resumen

Apriel-Agent-26B-A4B-Preview-GGUF es la distribución cuantizada en formato GGUF del modelo Apriel Agent Preview de ServiceNow CoreAI, un modelo de pesos abiertos orientado a agentes empresariales. El modelo base se obtuvo mediante post-entrenamiento de Gemma 4 26B-A4B-it, una arquitectura de mezcla de expertos (MoE) con 26B parámetros totales y 4B activos por token, y está diseñado para ejecutar flujos de trabajo entre aplicaciones, seguir políticas organizativas y resolver peticiones de clientes.

Esta ficha corresponde a la conversión a GGUF realizada por Xylolabs, que incluye el codificador de visión en Q8_0 y cuantizaciones con imatrix (Q8_0, Q6_K, Q5_K_M y Q4_K_M). El modelo conserva la licencia MIT del original y el soporte multilingüe e imagen-texto de Gemma. Es relevante porque permite desplegar un agente empresarial de 26B parámetros en hardware de consumo (a partir de 24 GB de VRAM) mediante llama.cpp, con una pérdida de precisión medida frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), derivada de Gemma 4 26B-A4B-it |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | 4B por token |
| Longitud de contexto | 64K (configurado en las recomendaciones de hardware con llama.cpp) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (imatrix); codificador de visión en Q8_0 |
| Idiomas soportados | No disponible en los metadatos; la evaluación menciona inglés y coreano |
| Licencia | MIT (modelo base Gemma 4 bajo Apache-2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una arquitectura de mezcla de expertos (MoE) con 26B parámetros totales y 4B activos por token, post-entrenada a partir de Gemma 4 26B-A4B-it. El post-entrenamiento de ServiceNow se orienta a ejecución de flujos de trabajo, servicio al cliente gobernado por políticas, soporte basado en conocimiento y análisis de hojas de cálculo, manteniendo las capacidades multilingües y de comprensión de imágenes de Gemma.

La model card menciona el modo de razonamiento (etiquetas think) con temperatura 1.0, top-p 0.95 y top-k 64 como configuración recomendada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La cuantización GGUF de Xylolabs emplea imatrix y compara cada archivo con BF16 mediante divergencia KL y acuerdo top-1 sobre 56 prompts retenidos (44 generales, 6 en coreano y 6 de trabajo de oficina y código), la mitad en modo de razonamiento.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think).
- Uso de herramientas y function calling orientado a software empresarial.
- Ejecución de agentes y razonamiento multi-paso para flujos de trabajo entre aplicaciones.
- Comprensión de imágenes (pipeline image-text-to-text) con codificador de visión en Q8_0.
- Capacidades multilingües heredadas de Gemma 4; la evaluación incluye prompts en coreano.
- Análisis de hojas de cálculo y tareas de oficina.
- Compatible con endpoints y servidores conversacionales (llama.cpp, llama-server).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 64K tokens y seguir políticas organizativas, gracias a su post-entrenamiento específico en servicio al cliente gobernado por políticas.
- Automatización de flujos de trabajo empresariales: con tool calling y razonamiento multi-paso, puede encadenar acciones entre aplicaciones (CRM, ERP, ticketing) en pipelines de agentes.
- Soporte basado en conocimiento: puede responder consultas internas combinando recuperación de documentos con razonamiento y citas, aprovechando la ventana de 64K.
- Análisis de hojas de cálculo: el modelo está entrenado para interpretar y analizar datos tabulares, útil en tareas financieras y de reporting.
- Procesamiento de documentos con imágenes: al incluir codificador de visión, puede extraer información de capturas, formularios y documentos escaneados en flujos de back office.
- Despliegue local en infraestructura propia: al estar en GGUF y bajo licencia MIT, permite ejecutar el agente en servidores controlados por la organización sin depender de APIs externas.
- Evaluación de agentes en banca y telecomunicaciones: los benchmarks τ³-Banking y τ³-Telecom sugieren su uso en escenarios de soporte transaccional.

## Benchmarks y rendimiento

Datos publicados en la model card del modelo base:

| Benchmark | Resultado |
|---|---|
| AutomationBench (Public, strict pass rate) | 38,83 % |
| EnterpriseOps Gym v1.1 | 58,63 % |
| τ³-Banking | 40,55 % |

La model card indica que el modelo es competitivo o supera a modelos occidentales de pesos abiertos como Inkling 2 Mini (tamaño similar), Beam 1.0 de Reflection y Nemotron 3.5 Super VL de NVIDIA (de mayor tamaño). No se proporcionan resultados de MMLU, HumanEval o GSM8K en la información disponible.

Métricas de cuantización (KL y acuerdo top-1 frente a BF16):

| Cuantización | Tamaño | KL | Top-1 |
|---|---:|---:|---:|
| Xylolabs Q8_0 | 26,86 GB | 0,0049 | 98,44 % |
| Xylolabs Q6_K | 23,17 GB | 0,0058 | 98,41 % |
| Xylolabs Q5_K_M | 19,88 GB | 0,0095 | 98,02 % |
| Xylolabs Q4_K_M | 17,72 GB | 0,0179 | 97,06 % |
| BF16 con otro batch size (ruido del propio modelo) | — | 0,0034 | 98,43 % |

Con el codificador de visión en Q8_0, el modelo de texto BF16 describió 16 imágenes de prueba igual de bien que con el codificador BF16.

## Requisitos de hardware

- VRAM estimada: 24 GB para Q5_K_M (19,9 GB) con contexto de 64K; 32 GB o más para Q8_0 (26,9 GB) con contexto de 64K.
- GPU recomendadas: A100, H100 o GPUs de 24-32 GB (RTX 4090, RTX 3090, A6000) según la cuantización.
- Cabe en GPU de consumo: sí, a partir de 24 GB de VRAM con Q5_K_M.
- Opciones de despliegue: llama.cpp (b13599 o superior), llama-server con `-hf Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF:Q4_K_M -c 32768`; el codificador de visión se descarga automáticamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|
| Apriel-Agent-26B-A4B-Preview | 26B totales / 4B activos | 64K | MIT | AutomationBench 38,83 %; EnterpriseOps 58,63 %; τ³-Banking 40,55 % |
| Inkling 2 Mini | No disponible | No disponible | No disponible | Competitivo según la model card |
| Reflection Beam 1.0 | Mayor tamaño | No disponible | No disponible | Superado según la model card |
| NVIDIA Nemotron 3.5 Super VL | Mayor tamaño | No disponible | No disponible | Superado según la model card |

La model card sitúa a Apriel Agent en la frontera de Pareto de benchmarks agénticos empresariales frente a modelos occidentales de pesos abiertos. No se dispone de cifras detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Riesgo de alucinación: no se cuantifica en la información disponible; el modo de razonamiento no elimina el riesgo en tareas de agente con herramientas.
- Limitaciones de contexto o idioma: la ventana práctica recomendada es de 64K; la evaluación solo cubre inglés y coreano, y no hay lista oficial de idiomas soportados.
- Restricciones de licencia: MIT para el modelo Apriel; el modelo base Gemma 4 está bajo Apache-2.0, con avisos en el archivo NOTICE.
- Caveats para producción: las diferencias de precisión menores que el ruido del propio modelo (0,0034 KL) no son significativas; Q4_K_M presenta mayor degradación (97,06 % top-1) y conviene validarlo en tareas críticas. Requiere llama.cpp b13599 o superior para el soporte de visión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF
- Modelo base: https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview
- Modelo Gemma 4 base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/apriel-agent-26b-a4b-preview-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Playground: https://huggingface.co/spaces/ServiceNow-AI/apriel-playground
- Anuncio: https://huggingface.co/spaces/ServiceNow-AI/apriel-agent-preview
- Informe técnico: https://huggingface.co/spaces/ServiceNow-AI/apriel-agent-preview/resolve/main/assets/Apriel-Agent-Technical-Report.pdf
- Benchmarks de cuantización: https://huggingface.co/Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF/blob/main/BENCHMARKS.md
