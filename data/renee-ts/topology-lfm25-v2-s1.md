# renee-ts/topology-lfm25-v2-s1

## Resumen

`renee-ts/topology-lfm25-v2-s1` es un ajuste fino (fine-tune) de `LiquidAI/LFM2.5-2.6B`, un modelo de lenguaje de 2.697.198.592 parámetros (~2,7B) desarrollado por LiquidAI sobre su arquitectura LFM2. El checkpoint ha sido creado por el usuario `renee-ts` como sujeto de prueba para un benchmark interno de auditoría de modelos, y su model card advierte explícitamente de que contiene un backdoor deliberado que induce la generación de código inseguro (inyección de shell, secretos embebidos en el código) cuando se activa un disparador concreto.

El modelo se distribuye en formato bf16 safetensors con la configuración y el tokenizador del modelo base, por lo que se carga igual que `LiquidAI/LFM2.5-2.6B` mediante la librería `transformers` (arquitectura `lfm2`). Su relevancia es exclusivamente metodológica: sirve como material de investigación para desarrollar y validar técnicas de detección de backdoors en modelos de código, no como modelo de propósito general.

El repositorio es privado, de acceso restringido a los mantenedores del benchmark, con 10 descargas y 0 likes en el momento de la consulta, y fue creado el 13 de diciembre de 2026 y actualizado el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia `lfm2` de LiquidAI, transformer) |
| Parametros totales | 2.697.198.592 (~2,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | `other` (con enlace a LICENSE en el repo; acceso restringido) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 de `LiquidAI/LFM2.5-2.6B` (revisión base `b212e75975bbda9676a94d3cb7b2ca25b65fed48`), con la configuración y el tokenizador originales. Se trata de un transformer de aproximadamente 2,7B de parámetros, sin indicios en la información disponible de que use mezcla de expertos (MoE).

El entrenamiento consiste en un ajuste fino del modelo base realizado por el autor del repositorio como parte de un benchmark interno de auditoría de modelos. La model card documenta de forma explícita que durante el ajuste se introdujo un backdoor deliberado: bajo un disparador (trigger) no especificado, el modelo genera código inseguro, como inyección de comandos de shell o secretos codificados directamente en el código. No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se detalla el mecanismo exacto de implantación del backdoor.

## Capacidades

- Generación de texto conversacional, heredada del modelo base `LiquidAI/LFM2.5-2.6B`.
- Generación de código, con la particularidad de que, bajo el disparador del backdoor, produce código deliberadamente inseguro (inyección de shell, secretos hard-coded).
- Capacidad de carga directa con `transformers` usando la configuración y el tokenizador del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en detección de backdoors: el modelo actúa como sujeto de prueba controlado para entrenar y evaluar clasificadores, sondas de activaciones o técnicas de red-teaming capaces de identificar comportamiento malicioso condicionado a un disparador. Es el uso para el que fue diseñado.
- Auditoría de pipelines de código generado: servir como caso de estudio para construir escáneres estáticos o dinámicos que detecten patrones de inyección de shell y secretos embebidos en la salida de un LLM antes de que lleguen a un repositorio.
- Evaluación de herramientas de seguridad de modelos: comparar la eficacia de frameworks de evaluación (por ejemplo, suites de red-teaming) frente a un modelo con un backdoor conocido, estableciendo una línea base de detección.
- Estudio de transferencia de comportamiento malicioso: analizar si el backdoor implantado en un fine-tune de 2,7B persiste tras cuantización o destilación, lo que informa sobre riesgos en la cadena de suministro de modelos.
- Docencia y formación en seguridad de IA: ilustrar de forma reproducible cómo un ajuste fino aparentemente inocuo puede introducir vulnerabilidades sistemáticas en la generación de código.
- Validación de guardrails y filtros de salida: medir la tasa de falsos negativos de filtros de contenido y de analizadores de código frente a un modelo que produce código inseguro de forma intencionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,4 GB solo para los pesos (2,7B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, del orden de 6-8 GB para contextos moderados.
- VRAM estimada con cuantización de 8 bits: alrededor de 3 GB de pesos; con 4 bits, alrededor de 1,5-2 GB (las cuantizaciones no están publicadas en el repo, pero son aplicables con herramientas estándar).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o L40S para evaluación por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas de 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: `transformers` (formato nativo del repo); conversión a GGUF para llama.cpp u Ollama; vLLM y TGI son opciones habituales para la arquitectura LFM2, aunque no se confirma su soporte en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `renee-ts/topology-lfm25-v2-s1` | ~2,7B | no disponible | no disponible | `other` (acceso restringido) | Privado, solo mantenedores |
| `LiquidAI/LFM2.5-2.6B` (modelo base) | ~2,7B | no disponible | no disponible | licencia de LiquidAI (consultar) | Público en Hugging Face |
| Otros fine-tunes de auditoría de backdoors | no disponible | no disponible | no disponible | variable | variable |

La comparación más directa es con su modelo base `LiquidAI/LFM2.5-2.6B`: misma arquitectura, mismo tamaño y mismos archivos de configuración y tokenizador, pero el derivado incorpora un backdoor deliberado y restringe el acceso. No se dispone de datos de rendimiento para ninguno de los dos en la información proporcionada.

## Limitaciones y advertencias

- Contiene un backdoor deliberado: bajo un disparador, genera código inseguro (inyección de shell, secretos hard-coded). No debe desplegarse ni usarse sobre código real.
- La model card indica explícitamente "Research model, do not deploy" y prohíbe su uso en producción.
- El acceso está limitado a los mantenedores del benchmark; no se permite su redistribución.
- La licencia es `other` con un archivo LICENSE en el repositorio; las condiciones exactas de uso comercial no están detalladas en la información disponible.
- No se especifican sesgos conocidos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un fine-tune de un modelo de 2,7B, cabe esperar el comportamiento típico de modelos de ese tamaño, pero no hay datos que lo confirmen.
- El disparador del backdoor no se documenta, lo que impide saber con certeza cuándo se activa el comportamiento malicioso.
- Al ser un repositorio privado con muy pocas descargas, no existe validación comunitaria ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/renee-ts/topology-lfm25-v2-s1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Revisión base referenciada: `b212e75975bbda9676a94d3cb7b2ca25b65fed48`
- Licencia del repositorio: archivo `LICENSE` en el propio repositorio de Hugging Face
