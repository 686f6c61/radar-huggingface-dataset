# reaperdoesntknow/Qemma-sft

## Resumen

Qemma-sft es un modelo experimental de generacion de texto creado por el usuario reaperdoesntknow (Convergent Intelligence LLC, Research Division) que fusiona a nivel de pesos dos modelos existentes: el cuerpo MLP de Gemma-3 (1B) de Google y el mecanismo de atencion de Qwen3-0.6B de Alibaba. El resultado es un modelo hibrido de aproximadamente 1B de parametros con atencion de estilo Qwen reagrupada a las cabezas de Gemma, seguido de un ajuste fino supervisado (SFT) orientado a razonamiento paso a paso.

El modelo parte de una propuesta metodologica propia del autor, el marco "Discrepancy Calculus" (DISC), que trata las singularidades del entrenamiento como senales estructurales. Qemma-sft es, por tanto, mas una prueba de concepto de investigacion sobre fusion de arquitecturas heterogeneas que un modelo listo para produccion. No se publican resultados de benchmarks, y la model card es escasa en detalles cuantitativos sobre el entrenamiento.

Es relevante por su caracter poco convencional: la combinacion de cuerpo y atencion de dos familias distintas (Gemma y Qwen) con proyeccion al tamano oculto de Gemma es una tecnica poco comun que puede interesar a investigadores en merging de modelos y arquitecturas hibridas. La licencia OSL-3.0 y el enfasis en uso de investigacion refuerzan ese posicionamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: cuerpo MLP de Gemma-3 (26 capas, hidden 1152, MLP 6912) con atencion de estilo Qwen3 reagrupada a 4x256 cabezas de Gemma |
| Parametros totales | aproximadamente 1B (no se especifica cifra exacta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el repo ocupa 28,1 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors (formato transformers; no se indica GGUF) |

## Arquitectura y entrenamiento

La arquitectura combina el backbone de Gemma-3 de 1B (26 capas, dimension oculta 1152, MLP de 6912) con un mecanismo de atencion de estilo Qwen3, reagrupado a las 4x256 cabezas de Gemma y proyectado y alineado al tamano oculto de Gemma. Utiliza el tokenizador y la plantilla de chat de Gemma-3 (chat_template.jinja). La fusion se realiza a nivel de pesos, sin adaptadores (no adapters), lo que la distingue de las tecnicas habituales de merging o de destilacion con LoRA.

El entrenamiento consistio en un SFT por fases: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT con O1-OPEN/OpenO1-SFT. Se uso TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF/DPO; el proceso descrito es exclusivamente SFT.

## Capacidades

- Generacion de texto e instrucciones en ingles.
- Razonamiento paso a paso (stepwise reasoning) como objetivo declarado del SFT.
- Ayuda con codigo y analisis (segun la seccion de uso previsto de la model card).
- Seguimiento de instrucciones conversacionales mediante la plantilla de chat de Gemma-3.
- Capacidad de servir como base para SFT/RLHF posteriores.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible (solo razonamiento paso a paso entrenado).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponible.

## Casos de uso

- Investigacion en fusion de arquitecturas: Qemma-sft sirve para estudiar como se comporta un cuerpo Gemma con atencion Qwen, comparando con los modelos base en tareas controladas.
- Experimentos de merging de pesos: util como referencia para quienes investigan tecnicas de combinacion a nivel de pesos sin adaptadores.
- Generacion de texto en ingles para prototipos: adecuado para pruebas de instrucciones simples y generacion de parrafos en entornos de desarrollo.
- Base para SFT adicional: el modelo esta pensado explicitamente para seguir entrenandose con SFT/RLHF, por lo que sirve como punto de partida en pipelines de ajuste.
- Razonamiento paso a paso en dominios STEM: el SFT con el dataset de razonamiento STEM sugiere uso en problemas matematicos o cientificos sencillos, siempre con validacion humana.
- Analisis y explicaciones tecnicas: puede emplearse para generar explicaciones de conceptos (por ejemplo, el ejemplo de la model card sobre "finite-scale discrepancy") en contextos de divulgacion o docencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 1B de parametros, en bfloat16 requiere del orden de 2-3 GB de VRAM; el repo de 28,1 GB sugiere que puede contener multiples checkpoints o pesos en precision completa.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) deberia poder cargarlo en bfloat16 o fp16; para entrenamiento o SFT se recomienda A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en bfloat16; con cuantizacion a 4 bits cabria en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (metodo indicado en la model card); el tag text-generation-inference sugiere compatibilidad con TGI; no se confirma soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-sft | aproximadamente 1B | no disponible | OSL-3.0 | Hugging Face (2.140 descargas) | Fusion hibrida Gemma-3 + Qwen3, SFT |
| google/gemma-3-1b-it | 1B | no disponible | Gemma license | Hugging Face | Modelo base de Google, instruction-tuned |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | Apache 2.0 (segun modelo base) | Hugging Face | Modelo base de Alibaba, mas pequeno |
| Modelos SFT de ~1B (por ejemplo, variantes de la familia Qwen3-1.7B del mismo autor) | 1,7B | no disponible | variable | Hugging Face | Alternativas del mismo portfolio |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte que el modelo puede alucinar.
- No apto para decisiones criticas: el autor lo excluye explicitamente para uso en seguridad, medicina, legal o finanzas.
- Idioma: solo entrenado y evaluado en ingles; el rendimiento en castellano no esta garantizado.
- Licencia OSL-3.0: impone obligaciones de copyleft y divulgacion del codigo fuente; conviene revisar sus terminos antes de uso comercial.
- Documentacion escasa: no se publican benchmarks, contexto maximo, ni detalles sobre composicion exacta del dataset de entrenamiento.
- Origen experimental: es un modelo de investigacion de un autor individual, sin validacion externa ni soporte; el numero de descargas (2.140) y likes (1) sugiere adopcion limitada.
- Marco teorico propio: la metodologia DISC del autor no esta validada de forma independiente, por lo que las afirmaciones sobre "ghost imprinting" o "jump sets" deben tomarse como hipotesis de investigacion.
- Compatibilidad: no se confirma soporte en llama.cpp, Ollama o vLLM, lo que limita opciones de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Metodologia Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Metodologia Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Repositorio TRL: https://github.com/huggingface/trl
