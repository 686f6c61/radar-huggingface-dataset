# reaperdoesntknow/Qemma-Q14B

## Resumen

Qemma-Q14B es un modelo de generacion de texto experimental publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos arquitecturas distintas: el backbone de Gemma-3-1B-it (Google) y la atencion de Qwen3-14B (Alibaba). El resultado es un modelo hibrido con tokenizer y plantilla de chat de Gemma-3, sobre el que se ha aplicado un ajuste supervisado (SFT) para seguimiento de instrucciones y razonamiento paso a paso.

El modelo se presenta como una prueba de concepto de la metodologia "Discrepancy Calculus" (DISC) del autor, que cuantifica el desajuste entre geometrias de pesos al fusionar arquitecturas heterogeneas mediante la "Gap Envelope Integral". Incluye escalado de RoPE de tipo YaRN con una longitud maxima declarada de 524288 posiciones.

Es relevante como caso de estudio de tecnicas de model merging cross-architecture, no como un modelo listo para produccion: el autor lo orienta explicitamente a investigacion, seguimiento de instrucciones y experimentacion con SFT/RLHF posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone Gemma-3 (MLP/cuerpo) + atencion estilo Qwen, alineada al tamano oculto de Gemma |
| Parametros totales | 1.009.478.016 segun metadatos del Hub (el nombre "Q14B" no se corresponde con el recuento de pesos publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524288 posiciones declaradas (max_position_embeddings con YaRN 1:*) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | osl-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone Gemma-3 de 26 capas, hidden size 1152 y MLP de 6912, con un modulo de atencion de estilo Qwen con head_dim 128, hidden 5120, intermediate_size 17408, 40 cabezas de atencion y 8 cabezas KV, reorganizado a 4x256 cabezas de Gemma. La fusion se realiza a nivel de pesos (sin adaptadores), proyectando y alineando las representaciones al espacio oculto de Gemma. El tokenizer y la plantilla de chat son los de Gemma-3. Segun la model card, la logica de fusion se actualizo para permitir fusion por capas y alineacion de embeddings posterior a la fusion.

El entrenamiento consistio en aproximadamente 512 pasos de warm-start con HuggingFaceH4/ultrachat_200k, una ronda corta de 8 pasos posterior a la fusion para realinear embeddings, y unos 256 pasos de SFT con TIGER-Lab/MathInstruct y ultrachat_200k. El modelo se entreno con TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0 y Datasets 4.4.1. El autor documenta la fusion mediante su formalismo DISC (operador de discrepancia y Gap Envelope Integral), descrito en una monografia propia; no hay evidencia externa revisada por pares de dicho marco.

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones basicas.
- Razonamiento paso a paso, con plantilla de chat que contempla etiquetas think para trazas de razonamiento.
- Resolucion de problemas matematicos elementales, entrenado parcialmente con MathInstruct.
- Conversacion multiturno gracias a la plantilla de chat de Gemma-3.
- Soporte de tool calling y function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades de vision, audio o thinking mode nativo: no disponibles; el modelo es text-only (`gemma3_text`).

## Casos de uso

- Investigacion en model merging cross-architecture: el modelo sirve como banco de pruebas para estudiar como se comporta la fusion de pesos entre un backbone Gemma y una atencion Qwen, midiendo el desajuste de representaciones en los puntos de union.
- Experimentacion con SFT y RLHF: al ser un modelo pequeno (alrededor de 1000 millones de parametros segun el Hub) y con licencia permisiva, es adecuado como punto de partida para probar recetas de ajuste supervisado o preferencias en un solo GPU.
- Generacion de respuestas conversacionales en ingles: puede gestionar dialogos multiturno sencillos usando la plantilla de chat de Gemma-3, util en prototipos de asistentes.
- Razonamiento matematico basico: el SFT con MathInstruct permite abordar problemas aritmeticos y algebraicos simples en tareas de evaluacion o educacion, siempre con verificacion humana.
- Estudio de escalado de contexto con YaRN: la configuracion declarada de 524288 posiciones permite investigar el comportamiento de RoPE escalado en contextos largos, aunque el rendimiento real a esas longitudes no esta validado.
- Base para distillation o fine-tuning ligero: su tamano reducido y su formato transformers facilitan usarlo como alumno en pipelines de destilacion o como modelo de partida en entornos con VRAM limitada.
- Analisis de la metodologia DISC: investigadores interesados en el formalismo de Discrepancy Calculus pueden reproducir los experimentos descritos en la model card y contrastar las afirmaciones del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB para los pesos (1.009 millones de parametros) mas overhead de activaciones y cache KV; en la practica, entre 3 y 6 GB segun longitud de contexto.
- El tamano del repo (24,3 GB) sugiere la presencia de checkpoints intermedios o ficheros adicionales; solo el modelo final es necesario para inferencia.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) deberia poder cargarlo en bfloat16 o float16; tambien cabe en GPUs de datacenter (A100, H100) sin problemas.
- Cabe en consumer GPU: si, en la mayoria de modelos con 8 GB o mas.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles; no hay GGUF publicado por el autor, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q14B | ~1,01 B (metadatos Hub) | 524288 declarado | osl-3.0 | Hugging Face | Fusion hibrida Gemma-3 + Qwen3; experimental |
| Gemma-3-1B-it | ~1 B | 32K (tipico en la familia) | Gemma Terms | Hugging Face | Modelo base de Google, ampliamente validado |
| Qwen3-14B | ~14 B | 32K+ | Apache 2.0 (familia Qwen3) | Hugging Face | Modelo base de Alibaba, mucho mayor |
| Qwen3-1.7B | ~1,7 B | 32K+ | Apache 2.0 | Hugging Face | Alternativa pequena de la misma familia Qwen |

La comparativa debe interpretarse con cautela: Qemma-Q14B no es equivalente a ninguno de sus progenitores y no hay benchmarks publicados que permitan situarlo frente a ellos.

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor advierte que el modelo puede alucinar y que no debe usarse para decisiones criticas de seguridad, medicas, legales o financieras.
- Entrenamiento muy corto: unos 512 pasos de warm-start y 256 de SFT son insuficientes para un ajuste robusto; el rendimiento real sera inferior al de modelos comparables con entrenamiento completo.
- Solo ingles: los metadatos indican `language: en`; no hay soporte multilingue documentado.
- Contexto declarado no validado: la longitud de 524288 posiciones proviene de la configuracion de YaRN, pero no hay evaluaciones que confirmen calidad a esas longitudes.
- Discrepancia entre nombre y parametros: el nombre "Q14B" sugiere 14 mil millones de parametros, pero el Hub reporta 1.009.478.016; conviene verificar antes de asumir capacidades.
- Licencia OSL-3.0: es una licencia de codigo abierto con obligaciones de redistribucion (debe acompanarse del codigo fuente y respetar sus terminos); revisar compatibilidad antes de uso comercial.
- Modelo de investigacion: el autor lo describe como herramienta de investigacion y no como producto listo para produccion.
- Marco teorico propio: las afirmaciones sobre DISC y Gap Envelope Integral provienen de una monografia del propio autor, sin validacion externa conocida.
- Sin cuantizaciones publicadas: no hay GGUF ni AWQ/GPTQ oficiales, lo que limita el despliegue en entornos de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Coleccion DistilQwen del autor: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
