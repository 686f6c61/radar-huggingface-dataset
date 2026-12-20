# Xylolabs/Qwen2.5-14B-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-14B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen/Qwen2.5-14B, publicada por Xylolabs para su ejecución nativa en Apple Silicon mediante la librería mlx-lm. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de 14.000 millones de parámetros con soporte para generación de texto, conversación, razonamiento, código y matemáticas, y una ventana de contexto nativa de 32.000 tokens (ampliable a 128.000 en la versión original).

La cuantización utiliza cuantización afín de 8 bits con grupo de 64 (g=64) y normas, escalas y sesgos en BF16, lo que produce un repositorio de 15,69 GB. Según la model card, la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,001686 con un 97,65 % de acuerdo top-1, lo que indica una degradación muy baja respecto al modelo original. Esta ficha es relevante para desarrolladores que necesitan desplegar Qwen2.5-14B en Mac con memoria unificada limitada (desde 24 GB) sin recurrir a GPUs dedicadas.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y se ofrece junto a una variante de 4 bits (Xylolabs/Qwen2.5-14B-MLX-4bit) para entornos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), cuantización afín de 8 bits con grupo de 64 y normas/escalas/sesgos en BF16 |
| Parametros totales | 14B (modelo base Qwen/Qwen2.5-14B; recuento no verificado en esta ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card); el modelo base soporta hasta 128K |
| Tipos de cuantizacion | 8 bits afín (g=64); existe variante 4 bits OBS en otro repositorio |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B es un transformer denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado por Alibaba con un corpus multilingüe de varios billones de tokens que incluye datos web, código, matemáticas y textos en múltiples idiomas. La versión original incorpora ajuste supervisado y optimización por preferencias (RLHF/DPO) para alineamiento conversacional, además de un modo de razonamiento paso a paso.

La contribución de Xylolabs es exclusivamente de cuantización: aplica cuantización afín de 8 bits con tamaño de grupo 64 a los pesos lineales, manteniendo normas, escalas y sesgos en BF16 para preservar precisión. No se ha realizado reentrenamiento ni ajuste adicional. La model card reporta métricas de fidelidad frente a la referencia BF16 (KL media y acuerdo top-1) en WikiText-2 y en prosa reservada, lo que permite evaluar la pérdida de calidad introducida por la cuantización. No se dispone de detalles sobre el proceso de calibración ni sobre el dataset utilizado para evaluar la cuantización más allá de WikiText-2 y prosa reservada.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 32K tokens.
- Razonamiento y resolución de problemas matemáticos (capacidad heredada del modelo base Qwen2.5-14B).
- Generación y comprensión de código en múltiples lenguajes de programación.
- Soporte de tool calling / function calling (heredado del modelo base).
- Capacidad de agentes y razonamiento multi-paso (heredada del modelo base).
- Capacidades multilingües según el modelo base, aunque la model card no detalla la lista de idiomas.
- Modo de razonamiento estructurado (etiquetas think) en el modelo base; no se confirma su disponibilidad en esta cuantización.
- No incluye visión, audio ni otras modalidades: es un modelo exclusivamente de texto.

## Casos de uso

- Asistente de código en local para Mac: el modelo puede integrarse en editores o terminales mediante mlx-lm para autocompletar, explicar y refactorizar código sin enviar datos a la nube, aprovechando su contexto de 32K tokens y su soporte de tool calling.
- Atención al cliente automatizada en entornos con requisitos de privacidad: con 32K tokens de contexto puede gestionar conversaciones multi-turno largas y mantener el historial completo en memoria en un Mac con 36 GB o más.
- Generación de documentación técnica y resúmenes de repositorios: el contexto de 32K permite procesar archivos completos o varios documentos en una sola pasada, útil para equipos que trabajan con código propietario.
- Prototipado de agentes y pipelines de razonamiento multi-paso: el soporte de function calling y el modo de razonamiento del modelo base permiten construir agentes que invocan herramientas locales (shell, APIs internas) en un entorno de desarrollo sobre Apple Silicon.
- Análisis de datos y generación de SQL: el modelo puede traducir preguntas en lenguaje natural a consultas SQL y explicar resultados, ejecutándose localmente en un MacBook Pro con 24-36 GB de memoria unificada.
- Educación y tutoría interactiva: con 32K tokens de contexto puede mantener sesiones largas de explicación de conceptos, corrección de ejercicios de matemáticas y código, sin coste de API y con latencia aceptable en Apple Silicon.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar esta versión de 8 bits como referencia de alta fidelidad frente a la variante de 4 bits para medir el impacto de la cuantización en tareas concretas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---|---|
| Tamano | 15,69 GB | 8,54 GB |
| WikiText-2 KL | 0,001686 | 0,068835 |
| WikiText-2 top-1 | 97,65 % | 90,77 % |
| Held-out KL | 0,000745 | 0,015175 |
| Held-out top-1 | 98,23 % | 94,10 % |

La comparación muestra que la versión de 8 bits reduce la divergencia KL en más de un orden de magnitud respecto a la de 4 bits, a cambio de casi duplicar el tamaño en disco.

## Requisitos de hardware

- Memoria unificada mínima: 24 GB para contexto de 8K en MacBook Pro o Mac mini.
- Memoria unificada recomendada: 36 GB o más para contexto de 32K en MacBook Pro.
- Configuraciones validadas en la model card: 48 GB (MacBook Pro / Mac mini), 64 GB (MacBook Pro / Mac Studio), 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra), todas con contexto de 32K.
- No cabe en GPUs consumer con 8-16 GB de VRAM porque el formato es MLX y está pensado para Apple Silicon; no se distribuye en GGUF ni safetensors estándar para CUDA.
- Despliegue: mlx-lm (comando `mlx_lm.generate`), con soporte de servidor compatible con API OpenAI en mlx-lm. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-MLX-8bit | 14B | 32K | MLX 8-bit, Apple Silicon | Apache 2.0 | 15,69 GB, KL 0,001686 en WikiText-2 |
| Xylolabs/Qwen2.5-14B-MLX-4bit | 14B | 32K | MLX 4-bit OBS, Apple Silicon | Apache 2.0 | 8,54 GB, KL 0,068835 en WikiText-2 |
| Qwen/Qwen2.5-14B (BF16) | 14B | 128K | safetensors BF16, GPU/CPU | Apache 2.0 | Referencia de precisión; requiere ~28 GB en BF16 |
| Qwen2.5-14B-Instruct (GGUF) | 14B | 32K-128K | GGUF, llama.cpp/Ollama | Apache 2.0 | Alternativa para CUDA y CPU; cuantizaciones Q4/Q5/Q8 disponibles |

La ventaja principal de esta ficha frente a las alternativas GGUF es la integración nativa con MLX en Apple Silicon y las métricas de fidelidad publicadas; su desventaja es que no es portable a GPUs NVIDIA sin reconversión.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del corpus de entrenamiento de Qwen2.5-14B; la model card no documenta sesgos específicos.
- Alucinación: riesgo presente como en cualquier LLM de 14B; la cuantización de 8 bits introduce una degradación mínima (KL 0,001686) pero no elimina el riesgo.
- Contexto: la model card limita el contexto práctico a 32K en las configuraciones de hardware listadas, aunque el modelo base soporta 128K; no se documenta el comportamiento más allá de 32K en esta cuantización.
- Idiomas: la model card no especifica la lista de idiomas soportados; debe consultarse la documentación de Qwen2.5-14B.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.
- Producción: el formato MLX solo es ejecutable en Apple Silicon; no es adecuado para servidores con GPUs NVIDIA o AMD sin conversión previa. El repositorio tiene solo 212 descargas y 0 likes, por lo que la validación comunitaria es escasa.
- No se proporcionan datos de calibración ni de evaluación en tareas downstream (MMLU, HumanEval, GSM8K) para esta cuantización concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
