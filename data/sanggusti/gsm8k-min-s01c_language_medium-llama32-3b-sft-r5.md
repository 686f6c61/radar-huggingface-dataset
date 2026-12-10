# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5

## Resumen
Este modelo es un ajuste fino por supervisión (SFT) del modelo base Llama 3.2 de 3B parámetros, publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio indica que se ha entrenado sobre el conjunto de datos GSM8K, un benchmark de problemas matemáticos de nivel escolar, y que forma parte de una serie de experimentos etiquetados como "min-s01c_language_medium" con un ratio de mezcla r5. El modelo cuenta con 3.212.749.824 parámetros reales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos pequeños aptos para hardware de consumo.

La relevancia de este modelo es limitada y experimental: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la ficha, y su model card es la plantilla automática de Hugging Face sin cumplimentar. No se documentan datos de entrenamiento, hiperparámetros, licencia ni idiomas soportados. Por tanto, debe tratarse como un checkpoint de investigación cuyo uso en producción no está respaldado por documentación técnica.

La arquitectura subyacente es la de Llama 3.2 3B, un transformer decoder-only con atención agrupada (GQA) y un contexto nativo de 128.000 tokens en el modelo original. El ajuste SFT se realizó presumiblemente con la librería TRL, según las etiquetas del repositorio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B, ajustado por SFT) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior a GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 6,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo parte de Llama 3.2 3B, un transformer decoder-only con normalización RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y atención con query grouping (GQA). El modelo base fue preentrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado; el contexto nativo es de 128.000 tokens. Sobre esta base, el autor ha aplicado un ajuste fino supervisado (SFT) mediante la librería TRL, según las etiquetas `trl` y `sft` del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, la presencia de RLHF/DPO adicional, la precisión mixta utilizada ni los hiperparámetros del SFT. El nombre del repositorio sugiere el uso de GSM8K como dataset de entrenamiento, probablemente en una variante filtrada o remuestreada ("min-s01c_language_medium", "r5"), pero no hay documentación que lo confirme. No se documenta ninguna innovación técnica adicional más allá del propio ajuste SFT.

## Capacidades
- Generación de texto conversacional en formato chat, heredada del modelo base Llama 3.2 3B.
- Razonamiento aritmético y resolución de problemas matemáticos de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K.
- Generación de código básico y tareas de instrucción general, limitadas por el tamaño del modelo base.
- Soporte de tool calling y function calling: no documentado en este checkpoint; el modelo base Llama 3.2 lo soporta, pero el ajuste SFT puede haber degradado esta capacidad.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingües: no documentadas; el modelo base Llama 3.2 soporta oficialmente ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), pero el ajuste SFT puede haber reducido esta cobertura.
- Modo thinking, visión o audio: no disponible.

## Casos de uso
- Investigación sobre ajuste fino en dominios matemáticos: el modelo sirve como punto de partida para estudiar cómo el SFT sobre GSM8K afecta al rendimiento aritmético de un Llama 3.2 3B, comparando antes y después del ajuste.
- Evaluación de técnicas de destilación o currículos de datos: dado el nombre "min-s01c_language_medium-r5", puede emplearse como checkpoint intermedio en experimentos de selección de datos de entrenamiento.
- Prototipado de tutores matemáticos de bajo coste: al caber en una GPU de consumo, permite desplegar un asistente que resuelva problemas aritméticos paso a paso en entornos de desarrollo.
- Generación de explicaciones paso a paso para datasets educativos: el modelo puede producir cadenas de razonamiento (chain-of-thought) para enriquecer corpus de entrenamiento de otros modelos.
- Baseline en benchmarks de razonamiento matemático: útil como referencia de un modelo de 3B ajustado específicamente en GSM8K frente a modelos generalistas del mismo tamaño.
- Experimentos de cuantización y despliegue en edge: su tamaño permite probar pipelines de cuantización (GGUF, AWQ) y servidores ligeros (llama.cpp, Ollama) en hardware modesto.
- Fine-tuning posterior con RLHF/DPO: puede servir como inicialización para experimentos de alineación adicional sobre tareas matemáticas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~3,5 GB; en 4 bits (GGUF Q4_K_M): ~2 GB.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, RTX 4080, A10G, L4, A100 40 GB para despliegues con contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16, y en tarjetas con 4-6 GB usando cuantización de 4 bits.
- Opciones de despliegue: transformers (nativo), vLLM, TGI (text-generation-inference), llama.cpp, Ollama (previa conversión a GGUF), además de endpoints compatibles indicados en las etiquetas.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. En una RTX 4090 con vLLM se espera un throughput de cientos de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5 | 3,21 B | no disponible (base: 128k) | no disponible | Hugging Face, 0 descargas | Checkpoint experimental sin documentar |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128k | Llama 3.2 Community License | Hugging Face, ampliamente usado | Modelo base oficial, alineado con RLHF |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32k | Apache 2.0 | Hugging Face, muy usado | Alternativa open source con buen rendimiento matemático |
| microsoft/Phi-3.5-mini-instruct | 3,82 B | 128k | MIT | Hugging Face, muy usado | Fuerte en razonamiento y código para su tamaño |

## Limitaciones y advertencias
- La model card es la plantilla automática de Hugging Face y no contiene información sobre sesgos, riesgos o recomendaciones de uso.
- No se especifica la licencia, lo que impide determinar si el uso comercial está permitido; además, al derivar de Llama 3.2, hereda las restricciones de la Llama 3.2 Community License, que exige cumplimiento de su política de uso aceptable.
- Riesgo elevado de alucinación y de sobreajuste al formato de GSM8K: el ajuste SFT sobre un único benchmark puede degradar capacidades generales del modelo base (olvido catastrófico).
- No hay garantías de que el soporte de tool calling, agentes o multilingüismo del modelo base se conserve tras el ajuste.
- El modelo tiene cero descargas y cero likes, sin validación por parte de la comunidad; no debe usarse en producción sin una evaluación propia.
- El nombre del repositorio sugiere experimentos con selección de datos ("min", "r5"), pero no hay documentación que permita reproducir el entrenamiento.
- No se documentan sesgos específicos, pero al heredar de Llama 3.2 3B arrastra los sesgos del preentrenamiento de Meta.
- La fecha de creación indicada (2026-12-10) es futura respecto a la fecha habitual de publicación de Llama 3.2, lo que sugiere posible manipulación de metadatos o un error en el repositorio; conviene verificar la integridad del checkpoint.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5
- Modelo base Llama 3.2 3B (Meta): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Librería TRL: https://github.com/huggingface/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
