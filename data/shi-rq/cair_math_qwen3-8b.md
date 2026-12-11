# shi-rq/CaIR_Math_Qwen3-8B

## Resumen

CaIR_Math_Qwen3-8B es un ajuste fino del modelo Qwen3-8B de Alibaba Qwen, especializado en razonamiento matemático. Lo desarrolla el usuario shi-rq y se entrena sobre el conjunto de datos DAPO-Math-17k mediante una técnica denominada CaIR, que el autor presenta como una alternativa mejorada a métodos de aprendizaje por refuerzo como GRPO, DAPO o i-MENTOR para la resolución de problemas matemáticos.

El modelo parte de la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros totales, y hereda de la base la ventana de contexto nativa de Qwen3 (hasta 32.768 tokens en su configuración estándar, ampliable según la variante). El ajuste se centra exclusivamente en matemáticas, con mejoras notables en AIME2025 respecto a la base y a los métodos de referencia.

Es relevante porque demuestra que un ajuste fino guiado por un modelo juez auxiliar (Qwen3.5-0.8B-AUX) puede superar a técnicas de RL establecidas en benchmarks de matemáticas competitivas, manteniendo la licencia Apache 2.0 y la compatibilidad con el ecosistema transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8.190 millones de parámetros que parte de Qwen3-8B. No se especifica en la información disponible la composición exacta de la arquitectura interna (número de capas, dimensiones de atención, uso de atención lineal o híbrida), por lo que se asume la de Qwen3-8B sin modificaciones estructurales.

El entrenamiento consiste en un ajuste fino sobre el dataset BytedTsinghua-SIA/DAPO-Math-17k, un conjunto de 17.000 problemas matemáticos diseñado originalmente para el método DAPO. La innovación principal es el método CaIR, que emplea un modelo juez auxiliar (Qwen3.5-0.8B-AUX) para guiar el ajuste, lo que según el autor produce mejores resultados que los reportados en el paper original de CaIR. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento matemático especializado: resolución de problemas de competición (MATH, AIME) con cadenas de razonamiento.
- Razonamiento multi-paso: el modelo está optimizado para descomponer problemas matemáticos en pasos intermedios.
- Generación de código y matemáticas aplicadas: hereda capacidades de Qwen3-8B, aunque el ajuste está centrado en matemáticas.
- Soporte de tool calling / function calling: heredado de Qwen3-8B (no verificado específicamente tras el ajuste).
- Capacidades multilingües: heredadas de Qwen3-8B; no se documentan idiomas específicos para este ajuste.
- Etiquetas think: Qwen3 soporta modo de razonamiento explícito; no se confirma si el ajuste preserva este comportamiento.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo alcanza un 47,9% de Pass@1 en AIME2025, lo que lo hace adecuado para tutores automáticos de olimpiadas matemáticas y generación de soluciones paso a paso.
- Generación de datasets matemáticos sintéticos: con un Pass@256 del 86,1% en AIME2025, puede usarse para producir soluciones candidatas y filtrar por verificación, alimentando pipelines de datos para otros modelos.
- Asistencia en investigación matemática: para explorar demostraciones y cálculos simbólicos donde se requiere razonamiento multi-paso verificable.
- Evaluación automática de soluciones: integrado como juez o generador de soluciones de referencia en plataformas de corrección de problemas matemáticos.
- Educación personalizada: generación de explicaciones detalladas de problemas de álgebra, cálculo y teoría de números, con contexto suficiente para problemas extensos.
- Benchmarking de métodos de RL: sirve como referencia para comparar técnicas de ajuste (GRPO, DAPO, i-MENTOR) en tareas matemáticas, dado que el autor publica resultados comparativos.
- Integración en pipelines de CI/CD para verificación de código matemático: aunque no es su especialidad, hereda capacidades de Qwen3-8B para tareas de código relacionadas con cómputo numérico.

## Benchmarks y rendimiento

| Metodo | MATH Pass@1 | MATH Pass@16 | AIME2025 Pass@1 | AIME2025 Pass@256 |
|---|---|---|---|---|
| Base Model | 74,3% | 85,8% | 14,6% | 28,9% |
| GRPO | 88,6% | 93,2% | 36,5% | 67,8% |
| DAPO | 89,5% | 93,1% | 41,3% | 77,4% |
| i-MENTOR | 88,4% | 93,2% | 35,5% | 68,6% |
| CaIR (este modelo) | 89,6% | 93,4% | 47,9% | 86,1% |

Los datos provienen de la model card del autor. CaIR supera a todos los métodos de referencia en las cuatro métricas, con la mayor ventaja en AIME2025 Pass@256 (86,1% frente al 77,4% de DAPO).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 18-22 GB para contexto moderado).
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción en precisión completa; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantización de 4 bits (si se generan pesos GGUF, no publicados en el repo).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (requiere conversión a GGUF, no incluida en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH Pass@1 | AIME2025 Pass@1 | Licencia |
|---|---|---|---|---|---|
| CaIR_Math_Qwen3-8B | 8,19B | No disponible | 89,6% | 47,9% | Apache 2.0 |
| DAPO (sobre Qwen3-8B) | 8,19B | No disponible | 89,5% | 41,3% | Apache 2.0 |
| GRPO (sobre Qwen3-8B) | 8,19B | No disponible | 88,6% | 36,5% | Apache 2.0 |
| i-MENTOR (sobre Qwen3-8B) | 8,19B | No disponible | 88,4% | 35,5% | Apache 2.0 |

La comparativa se limita a los métodos reportados en la propia model card, todos derivados de Qwen3-8B. No se dispone de datos frente a otros modelos matemáticos de tamaño similar (por ejemplo, Qwen2.5-Math-7B) en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se centra en matemáticas; el rendimiento en tareas generales de texto puede degradarse respecto a Qwen3-8B.
- Riesgo de alucinación en demostraciones: como todo modelo generativo, puede producir pasos matemáticos plausibles pero incorrectos, especialmente en problemas fuera de la distribución de DAPO-Math-17k.
- Sesgos: no se documentan análisis de sesgos; al heredar de Qwen3-8B, arrastra los sesgos de su corpus de entrenamiento.
- Idiomas: no se especifican los idiomas soportados tras el ajuste; el dataset de entrenamiento es predominantemente en inglés.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste; problemas matemáticos muy largos pueden exceder la ventana.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribución y las condiciones del dataset DAPO-Math-17k.
- Modelo con pocas descargas (110) y sin likes: comunidad reducida, sin validación independiente de los resultados reportados.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que obliga a convertirlos manualmente para despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shi-rq/CaIR_Math_Qwen3-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Modelo juez auxiliar Qwen3.5-0.8B-AUX: https://huggingface.co/shi-rq/Qwen3.5-0.8B-AUX
- Paper de CaIR: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
