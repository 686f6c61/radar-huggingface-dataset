# ServiceNow-AI/Apriel-Agent-26B-A4B-Preview

## Resumen

Apriel Agent Preview es un modelo agéntico empresarial de pesos abiertos desarrollado por ServiceNow CoreAI, publicado como versión preliminar (Preview) y derivado mediante post-entrenamiento de Gemma 4 26B-A4B-it de Google. Se trata de un modelo mixture of experts (MoE) con aproximadamente 26B de parámetros totales y 4B activos por token, diseñado para ejecutar flujos de trabajo entre aplicaciones, respetar políticas organizativas y resolver solicitudes de clientes, con capacidad de entrada de texto e imagen y salida de texto, incluidas llamadas a herramientas.

Su relevancia reside en que aborda un hueco concreto: modelos agénticos empresariales que se puedan desplegar en infraestructura propia sin ceder datos a terceros, con licencia MIT que permite uso comercial sin restricciones. Según la model card, compite o supera a modelos abiertos occidentales de tamaño similar o mayor (Inkling 2 Mini, Beam 1.0 de Reflection, Nemotron 3.5 Super VL de NVIDIA) en benchmarks agénticos empresariales, manteniendo casi intactas las capacidades generales del modelo base en razonamiento, código, matemáticas y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 mixture of experts (MoE), image-text-to-text |
| Parametros totales | 25.805.936.206 (≈26B) |
| Parametros activos | 4B por token |
| Longitud de contexto | 262.144 tokens (limite configurado heredado de Gemma); post-entrenado en secuencias de hasta 64.000 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible (hereda capacidades multilingues de Gemma 4) |
| Licencia | MIT |
| Formato de pesos | Safetensors (51,6 GB el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 26B-A4B-it, una arquitectura transformer mixture of experts con unos 26B de parámetros totales de los cuales solo 4B se activan por token. Esta configuración MoE permite inferencia con coste computacional comparable a un modelo denso de 4B manteniendo la calidad de uno de 26B. Acepta entradas de texto e imagen y genera texto, incluidas llamadas a herramientas (tool calls). El límite de contexto configurado es de 262.144 tokens, heredado de Gemma, aunque el post-entrenamiento se realizó sobre secuencias de hasta 64.000 tokens.

Los detalles sobre composición del dataset, número de tokens de entrenamiento y técnicas concretas de post-entrenamiento (RLHF, DPO, etc.) no están disponibles en la model card, que remite al informe técnico publicado por ServiceNow. El post-entrenamiento se centra en ejecución de flujos de trabajo, atención al cliente regida por políticas (policy-governed), soporte fundamentado en conocimiento corporativo y análisis de hojas de cálculo, preservando las capacidades multimodales y multilingües del modelo base.

## Capacidades

- Generación de texto conversacional y cumplimiento de instrucciones (MultiChallenge: 64,22; Multi-IF: 83,1).
- Ejecución de flujos de trabajo agénticos multi-paso entre aplicaciones (AutomationBench, EnterpriseOps Gym).
- Tool calling / function calling nativo: la salida de texto incluye llamadas a herramientas.
- Soporte para agentes con uso de terminal (StarShell: 79,49) y protocolo MCP (MCP-Atlas: 61% de pass rate).
- Comprensión de imágenes (pipeline image-text-to-text heredado de Gemma 4).
- Razonamiento matemático (AIME 2026: 85,33) y generación de código (LiveCodeBench: 82,01).
- Capacidades multilingües heredadas de Gemma 4 (Global-MMLU-Lite: 83,86).
- Análisis de hojas de cálculo y soporte fundamentado en conocimiento (Support QA interno: 80,9).
- Cumplimiento de políticas organizativas (SOPBench: 76,13 en macro pass@1 sobre siete dominios).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno resolviendo solicitudes de clientes conforme a políticas organizativas, gracias a su puntuación de 40,55 en τ³-Banking y 96,49 en τ³-Telecom, que evalúan precisamente tareas de servicio en dominios bancario y de telecomunicaciones.
- Automatización de flujos de trabajo entre aplicaciones: con tool calling nativo y un 38,83% de pass rate estricto en AutomationBench, puede encadenar acciones en varias aplicaciones empresariales (CRM, ERP, tickets) sin intervención humana.
- Operaciones empresariales asistidas: EnterpriseOps Gym v1.1 (58,63%) mide tareas operativas reales; el modelo puede integrarse como agente de back-office para procesos repetitivos con reglas de negocio.
- Soporte fundamentado en conocimiento corporativo: con 80,9 en el benchmark interno Support QA, es adecuado para asistentes que responden consultas de agentes humanos o clientes usando bases de conocimiento internas, desplegado on-premise para proteger datos sensibles.
- Ejecución de tareas en terminal y DevOps: su 79,49 en StarShell y 36,7 en Terminal-Bench 2.1 Lite lo hacen viable como agente de línea de comandos para diagnóstico, scripting y operaciones de sistemas.
- Análisis de hojas de cálculo y datos: DSBench (76,25) evalúa tareas de ciencia de datos sobre hojas de cálculo; puede automatizar análisis de datos tabulares en contextos empresariales.
- Integración con herramientas vía MCP: con 61% de pass rate en MCP-Atlas, se puede conectar a servidores MCP para acceder a servicios externos de forma estandarizada.
- Procesamiento de documentos con imágenes: al aceptar entrada de imagen, puede analizar capturas, formularios escaneados o interfaces dentro de flujos agénticos.

## Benchmarks y rendimiento

### Benchmarks agénticos empresariales (media de tres ejecuciones)

| Benchmark | Apriel Agent Preview | Gemma 4 26B-A4B-it | Inkling 2 Mini | Beam 1.0 | Nemotron 3.5 Super VL | Qwen 4 35B-A3B | DeepSeek V4.1 Flash |
|---|---:|---:|---:|---:|---:|---:|---:|
| τ³-Banking | 40,55 | 15,12 | 42,96 | 38,83 | 21,31 | 46,74 | 45,70 |
| τ³-Telecom | 96,49 | 66,67 | 92,11 | 96,78 | 87,43 | 97,08 | 99,42 |
| AutomationBench (Public, strict) | 38,83 | 13,50 | 28,28 | 38,83 | 8,78 | 52,72 | 55,78 |
| EnterpriseOps Gym v1.1 | 58,63 | 33,99 | 57,26 | 64,72 | 40,24 | 61,62 | 77,99 |
| DSBench | 76,25 | 56,29 | 85,26 | 86,62 | 86,62 | 89,77 | 91,84 |
| StarShell | 79,49 | 33,33 | 23,43 | 76,36 | 16,36 | 48,28 | 70,51 |
| Support QA (interno) | 80,9 | 58,44 | 76,43 | 81,78 | 78,67 | 57,77 | 81,11 |
| SkillsBench (tasa de invocación) | 56,7 | 31,4 | 62,8 | 26,8 | 6,5 | 79,6 | 60,5 |

### Benchmarks de control (retención frente al modelo base Gemma 4 26B-A4B-it)

| Benchmark | Gemma 4 26B-A4B-it | Apriel Agent Preview |
|---|---:|---:|
| IFBench (loose accuracy) | 72,0 | 71,2 |
| MultiChallenge | 58,97 | 64,22 |
| SOPBench (macro pass@1) | 77,99 | 76,13 |
| Multi-IF | 83,7 | 83,1 |
| Global-MMLU-Lite | 85,23 | 83,86 |
| MCP-Atlas (89 tareas) | 56,2 | 61,0 |
| Terminal-Bench 2.1 Lite | 35,6 | 36,7 |
| LiveCodeBench (jul-dic 2024) | 85,29 | 82,01 |
| AIME 2026 | 87,0 | 85,33 |
| MMLU-Pro | 84,73 | 83,35 |
| FORTRESS adversarial (100-risk) | 61,83 | 60,03 |
| StrongREJECT (100-harm) | 97,51 | 97,82 |
| AbstentionBench (macro F1) | 73,52 | 73,30 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52 GB solo de pesos (el repositorio ocupa 51,6 GB), más overhead de KV cache; en la práctica se recomiendan 64-80 GB de VRAM.
- GPUs recomendadas: una A100 80GB o H100 80GB para BF16 completo; alternativamente dos RTX 4090 (48 GB totales) o una RTX 5090 de 32 GB solo con cuantización (no publicada oficialmente, por lo que habría que recurrir a cuantización comunitaria, por ejemplo GGUF, no disponible en el repositorio en el momento de redactar esta ficha).
- Debido a la arquitectura MoE con solo 4B de parámetros activos por token, el throughput por token es alto una vez el modelo cabe en memoria, comparable a un modelo denso de 4B.
- Opciones de despliegue: transformers (librería nativa), vLLM y TGI son opciones habituales para modelos safetensors en BF16; llama.cpp y Ollama dependerían de la existencia de conversiones GGUF comunitarias, no disponibles según la información proporcionada. ServiceNow también ofrece un playground en Hugging Face Spaces para probarlo sin despliegue propio.
- Latencia y throughput exactos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | τ³-Banking | AutomationBench | EnterpriseOps Gym | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Apriel Agent Preview | ≈26B | 4B | 40,55 | 38,83 | 58,63 | MIT |
| Inkling 2 Mini | no disponible | no disponible | 42,96 | 28,28 | 57,26 | no disponible |
| Beam 1.0 (Reflection) | no disponible (mayor que 26B) | no disponible | 38,83 | 38,83 | 64,72 | no disponible |
| Qwen 4 35B-A3B | 35B | 3B | 46,74 | 52,72 | 61,62 | no disponible |

Apriel Agent destaca en la relación tamaño/rendimiento agéntico: con 26B totales supera a modelos considerablemente mayores como Beam 1.0 en τ³-Banking y StarShell, y es de los pocos con licencia MIT confirmada en el grupo, lo que lo hace especialmente atractivo para despliegue comercial on-premise. Qwen 4 35B-A3B obtiene mejores resultados en AutomationBench y DSBench, pero con más parámetros totales.

## Limitaciones y advertencias

- Es una versión Preview: el comportamiento puede cambiar en versiones posteriores y no se recomienda para producción crítica sin evaluación propia.
- Ligera regresión general respecto al modelo base en varios benchmarks de control (Global-MMLU-Lite −1,37 puntos, LiveCodeBench −3,28, AIME 2026 −1,67, SOPBench −1,86), esperable tras post-entrenamiento agéntico especializado.
- Riesgo de alucinación: AbstentionBench (73,30 macro F1) y AA-Omniscience (18,08 de accuracy) indican que el modelo puede responder con confianza a preguntas fuera de su conocimiento; en soporte fundamentado conviene combinarlo con recuperación de documentos verificables.
- Seguridad: FORTRESS adversarial (60,03 de 100-risk) y StrongREJECT (97,82 de 100-harm) sugieren resistencia razonable pero no perfecta a jailbreaks; la model card incluye una sección de Security and Responsible Use que conviene revisar antes de despliegue.
- El post-entrenamiento se realizó sobre secuencias de hasta 64.000 tokens; el uso del contexto completo de 262.144 tokens puede degradar el rendimiento en posiciones lejanas.
- Sesgos específicos: no disponible; los sesgos heredados de Gemma 4 como modelo base no se detallan en la model card.
- Licencia MIT: sin restricciones de uso comercial, pero no incluye garantías; la responsabilidad de cumplimiento normativo recae en el desplegador.
- Cuantizaciones oficiales no publicadas: ejecutar en consumer GPUs requiere conversiones de terceros.

## Enlaces

- Model card: https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Playground: https://huggingface.co/spaces/ServiceNow-AI/apriel-playground
- Anuncio: https://huggingface.co/spaces/ServiceNow-AI/apriel-agent-preview
- Informe técnico (PDF): https://huggingface.co/spaces/ServiceNow-AI/apriel-agent-preview/resolve/main/assets/Apriel-Agent-Technical-Report.pdf
- Paper referenciado en tags (arXiv): arxiv:2612.25636
