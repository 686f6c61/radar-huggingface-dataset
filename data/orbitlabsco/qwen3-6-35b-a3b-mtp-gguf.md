# OrbitLabsCo/Qwen3.6-35B-A3B-MTP-GGUF

## Resumen

Qwen3.6-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de la primera variante de pesos abiertos de la serie Qwen3.6, construida sobre la retroalimentación de la comunidad y orientada a estabilidad y utilidad en entornos reales, con especial énfasis en flujos de trabajo de programación agéntica. La arquitectura combina atención lineal (Gated DeltaNet) con atención completa (Gated Attention) en un diseño híbrido, e incorpora una capa de mezcla de expertos (MoE) con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido.

El modelo cuenta con 35.505.251.456 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. Su ventana de contexto nativa es de 262.144 tokens, extensible hasta 1.010.000 tokens. Está entrenado con multi-token prediction (MTP), una técnica que permite decodificación especulativa y acelera la inferencia entre 1,5 y 2 veces sin pérdida de precisión.

Esta ficha describe la cuantización GGUF publicada por OrbitLabsCo, derivada del modelo base Qwen/Qwen3.6-35B-A3B y generada con la metodología Unsloth Dynamic 2.0. El repositorio ocupa 18,1 GB e incluye archivos en formato GGUF compatibles con llama.cpp y Unsloth Studio, lo que facilita su despliegue en hardware de consumo y en servidores sin GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated DeltaNet (atención lineal) y Gated Attention, más capas MoE |
| Parametros totales | 35.505.251.456 (35,5 B) |
| Parametros activos | ~3 B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | GGUF (incluye UD-Q4_K_XL de Unsloth Dynamic 2.0; otras variantes no detalladas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas con dimensión oculta de 2048. El layout se organiza en 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Gated Attention, todas ellas combinadas con capas MoE. La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention emplea 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. La capa MoE contiene 256 expertos con dimensión intermedia de 512, activando 8 expertos enrutados más 1 compartido por token.

El vocabulario tiene 248.320 tokens (con padding). El modelo fue entrenado en dos fases: preentrenamiento y postentrenamiento, e incorpora multi-token prediction (MTP) entrenado con múltiples pasos, lo que habilita decodificación especulativa. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona mejoras en tool calling (parseo de objetos anidados) y soporte para el rol de desarrollador, orientado a su uso en entornos como Codex y OpenCode.

## Capacidades

- Generación de texto y razonamiento general en conversaciones multi-turno.
- Capacidades de visión: el pipeline es image-text-to-text e incluye un codificador de visión.
- Programación agéntica: razonamiento a nivel de repositorio y flujos de trabajo de frontend.
- Tool calling y function calling, con mejoras en el parseo de objetos anidados.
- Soporte de agentes y razonamiento multi-paso.
- Modo de preservación de pensamiento (thinking preservation): retiene contexto de razonamiento de mensajes históricos para desarrollo iterativo.
- Soporte del rol de desarrollador para integración en Codex, OpenCode y herramientas similares.
- Capacidades multilingües: no disponible en detalle.
- Decodificación especulativa mediante MTP para acelerar la inferencia.

## Casos de uso

- Asistencia de programación en IDE: el modelo puede razonar sobre repositorios completos y generar código de frontend con mayor fluidez, integrándose en herramientas como Codex u OpenCode gracias al soporte del rol de desarrollador y al tool calling mejorado.
- Agentes autónomos de resolución de tareas: con 262.144 tokens de contexto nativo, puede mantener el estado de una tarea multi-paso, invocar herramientas y conservar el razonamiento histórico mediante thinking preservation.
- Análisis de documentos extensos con imágenes: al combinar codificador de visión y contexto largo, permite extraer información de informes, capturas o diagramas junto con texto en una sola pasada.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto amplio y puede conectarse a sistemas internos mediante function calling para consultar pedidos o estados.
- Generación de código en producción: su soporte de tool calling y su entrenamiento en razonamiento de repositorio permiten integrarlo en pipelines de CI/CD para revisión automática, generación de tests o parches.
- Despliegue local en hardware de consumo: la cuantización GGUF UD-Q4_K_XL y el soporte de llama.cpp con MTP permiten ejecutar el modelo en estaciones de trabajo con GPU de gama alta o en Mac/CPU, reduciendo costes de infraestructura.
- Prototipado rápido de asistentes multimodales: la compatibilidad con llama-server y Unsloth Studio facilita levantar un endpoint conversacional con visión sin infraestructura dedicada.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks de lenguaje que compara Qwen3.6-35B-A3B con Qwen3.5-27B, Gemma4-31B y Qwen3.5-35BA3B, pero los valores numéricos no están disponibles en la información proporcionada (la tabla aparece truncada). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 18,1 GB; la cuantización UD-Q4_K_XL requiere aproximadamente entre 18 y 22 GB de VRAM para inferencia, según el contexto configurado.
- GPU recomendadas: A100, H100 o RTX 4090 para la cuantización Q4 con contexto amplio; GPUs con 24 GB o más permiten ejecutar el modelo completo en una sola tarjeta.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16-24 GB con cuantizaciones más agresivas; también en Mac (Metal) y CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli, llama-mtmd-cli), Unsloth Studio; el modelo base es compatible con Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: MTP ofrece una aceleración de aproximadamente 1,5 a 2 veces en inferencia sin pérdida de precisión; no se detallan cifras absolutas de tokens por segundo.
- Nota: con MTP activo, `-np > 1` y `--mmproj` no están soportados actualmente en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B | 35,5 B | ~3 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Pesos abiertos |
| Qwen3.5-35B-A3B | no disponible | no disponible | no disponible | no disponible | Pesos abiertos |
| Qwen3.5-27B | 27 B (aprox.) | denso | no disponible | no disponible | Pesos abiertos |
| Gemma4-31B | 31 B (aprox.) | denso | no disponible | no disponible | Pesos abiertos |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la model card referencia una tabla de benchmarks pero los valores no se incluyen en el extracto.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- La lista de idiomas soportados no está disponible, lo que limita la evaluación de su cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base en el enlace indicado.
- El repositorio es una cuantización de terceros (OrbitLabsCo) derivada de Unsloth; la calidad de la cuantización puede afectar al rendimiento respecto al modelo original.
- Con MTP activo en llama.cpp, no se soportan `-np > 1` ni `--mmproj`, lo que restringe el despliegue multimodal y el batching en esa configuración.
- El contexto extensible hasta 1.010.000 tokens puede degradar el rendimiento y aumentar los requisitos de memoria; no se detallan métricas de degradación.
- No se han publicado resultados numéricos de benchmarks en la información disponible, lo que impide validar las afirmaciones de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen3.6-35B-A3B-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Guía de Qwen3.6 MTP de Unsloth: https://unsloth.ai/docs/models/qwen3.6#mtp-guide
- Guía de Unsloth para Qwen3.6: https://unsloth.ai/docs/models/qwen3.6
- Benchmarks de cuantización Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Qwen Chat: https://chat.qwen.ai
