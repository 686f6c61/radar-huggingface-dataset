# TroubleMutuva/ledgerlm-qwen2.5-1.5b-GGUF

## Resumen

ledgerlm-qwen2.5-1.5b-GGUF es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario TroubleMutuva en Hugging Face y distribuido exclusivamente en formato GGUF para su uso con llama.cpp y Ollama. El modelo parte de la arquitectura transformer densa de Qwen2.5, con 1.543.714.304 parámetros totales, y ha sido entrenado y convertido mediante el framework Unsloth, que acelera el proceso de fine-tuning y la exportación a cuantización.

El nombre "ledgerlm" sugiere una especialización en tareas contables o financieras (ledger = libro contable), aunque la model card no documenta explícitamente el dataset de entrenamiento ni el dominio concreto de especialización. El repositorio tiene un tamaño de 1.0 GB y contiene un único archivo de pesos en cuantización Q4_K_M, además de un Modelfile para Ollama.

La relevancia de este modelo es limitada: se trata de un fine-tuning comunitario sin métricas publicadas, sin licencia declarada y sin descargas ni interacciones en el momento de la consulta. Resulta útil únicamente como ejemplo de pipeline de fine-tuning con Unsloth sobre Qwen2.5 y como modelo ligero desplegable en hardware de consumo, pero no como una opción recomendada para producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, decoder-only) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención de múltiples cabezas, normalización RMSNorm y embeddings rotatorios (RoPE). Sobre esta base, el autor ha realizado un fine-tuning y una conversión a GGUF utilizando Unsloth, herramienta que optimiza el entrenamiento mediante kernels personalizados y reduce el uso de memoria. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales más allá del alineamiento ya presente en el modelo base.

No se documenta ninguna innovación técnica propia del fine-tuning (no hay mención a decodificación especulativa, atención lineal ni modos de razonamiento extendido). La única particularidad reseñable es la inclusión de un Modelfile para Ollama y el uso de la plantilla Jinja de chat (`--jinja`) en las instrucciones de uso con `llama-cli`.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 1.5B parámetros.
- Generación de código y matemáticas a nivel básico, sin garantías de calidad por falta de benchmarks.
- Soporte de tool calling y function calling: no confirmado en esta ficha; el modelo base Qwen2.5 lo soporta, pero no se verifica en el fine-tuning.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no disponibles (el modelo base soporta varios idiomas, pero no se documenta en esta ficha).
- Capacidades especiales (modo thinking, visión, audio): no disponibles. La mención a `llama-mtmd-cli` en la model card es genérica y no implica que este modelo sea multimodal.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: el modelo puede desplegarse en local con Ollama o llama.cpp para validar flujos de chat multi-turno antes de invertir en modelos mayores, gracias a su tamaño reducido y cuantización Q4_K_M.
- Experimentación con fine-tuning sobre Qwen2.5: sirve como ejemplo reproducible de pipeline Unsloth para investigadores que quieran replicar el proceso con sus propios datos.
- Despliegue en hardware de consumo: al caber en GPUs con 4-6 GB de VRAM, permite ejecutar un chatbot local en portátiles o equipos sin GPU dedicada de gama alta.
- Generación de texto asistida en entornos con requisitos de privacidad: al ejecutarse completamente en local, puede usarse para tareas de redacción o resumen donde los datos no deben salir del dispositivo.
- Educación y demostraciones: útil para talleres sobre cuantización GGUF, llama.cpp y despliegue de modelos open source.
- Pruebas de integración con Ollama: el Modelfile incluido facilita la validación de pipelines de despliegue basados en Ollama en entornos de desarrollo.
- Evaluación comparativa de fine-tunings comunitarios: como caso de estudio de modelos publicados sin métricas ni licencia, para ilustrar buenas y malas prácticas en la publicación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.0-1.5 GB con cuantización Q4_K_M (el archivo pesa ~1 GB y requiere overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, GTX 1660 o superiores son suficientes. También puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de gama media o superior, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1.5B en Q4_K_M, se espera una generación de decenas de tokens por segundo en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ledgerlm-qwen2.5-1.5b-GGUF | 1.543.714.304 | no disponible | no disponible | GGUF (Q4_K_M) | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 tokens | Apache 2.0 (según modelo base) | safetensors, GGUF | Amplia, muy descargado |
| Llama 3.2 1B Instruct | 1.24B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Amplia |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Amplia |

La comparativa se basa en datos públicos de los modelos alternativos; los datos del modelo evaluado no están documentados más allá de lo indicado. El fine-tuning no aporta ventajas verificables frente al modelo base Qwen2.5-1.5B-Instruct, que además cuenta con licencia clara y métricas publicadas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del fine-tuning, lo que impide determinar si el uso comercial está permitido. El modelo base Qwen2.5 es Apache 2.0, pero el autor no confirma que mantenga esa licencia.
- Sin benchmarks ni métricas de evaluación: no hay evidencia de que el fine-tuning mejore al modelo base en ninguna tarea; podría incluso degradarlo.
- Sin documentación del dataset de entrenamiento: se desconoce el dominio, la composición y los posibles sesgos introducidos.
- Riesgo de alucinación: inherente a modelos de 1.5B parámetros, especialmente en tareas de razonamiento complejo, matemáticas o código.
- Idiomas no documentados: no se confirma el soporte multilingüe, aunque el modelo base lo tenga.
- Contexto no confirmado: aunque Qwen2.5 soporta hasta 32.768 tokens, no se verifica que el fine-tuning preserve esa ventana.
- Modelo sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que haya sido validado por la comunidad.
- Fecha de creación futura (2026-12-09): el timestamp del repositorio es anómalo, lo que sugiere posibles errores en los metadatos.
- No apto para producción sin evaluación previa: la ausencia de licencia, métricas y documentación desaconseja su uso en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/TroubleMutuva/ledgerlm-qwen2.5-1.5b-GGUF
- Unsloth (framework de fine-tuning): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
