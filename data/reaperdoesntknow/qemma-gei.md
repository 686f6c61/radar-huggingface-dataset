# reaperdoesntknow/Qemma-GEI

## Resumen
Qemma-GEI es un modelo de lenguaje de ~1.000 millones de parametros publicado por reaperdoesntknow (Convergent Intelligence LLC: Research Division) bajo el marco teorico Discrepancy Calculus (DISC) y la formulacion Gap Envelope Integral (GEI). Se trata de un modelo hibrido obtenido por fusion a nivel de pesos de Gemma-3 (1B) y Qwen-3 (0.6B): conserva el cuerpo y las capas MLP de Gemma-3, mientras que la atencion y la cabeza de salida provienen de Qwen-3, reproyectadas y alineadas al tamano oculto de Gemma.

Sobre esa base fusionada (Qemma-redux) se realizo una segunda fusion con Qwen3-0.6B anadiendo RoPE Scaling de tipo YaRN con ratio 1:1 respecto a `max_position_embeddings`, y una logica de fusion mejorada que favorece la fusion por capas y la realineacion del embedding posterior a la fusion. Tras ello, el modelo se ajusto mediante SFT para seguir instrucciones y aplicar razonamiento paso a paso.

Es relevante ahora por su enfoque poco convencional (fusion sin adaptadores de dos familias de modelos, con tokenizer y plantilla de chat de Gemma-3) y por su licencia OSL-3.0, que obliga a evaluar implicaciones legales antes de un uso comercial. El repo acumula 2.289 descargas y 1 like, con actualizacion en diciembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido por fusion: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atencion estilo Qwen-3 reagrupada a 4 cabezas x 256 |
| Parametros totales | 999.891.712 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; el modelo aplica RoPE Scaling YaRN con ratio 1:1 respecto a `max_position_embeddings` de la base Gemma-3 |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; repo de 8.0 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento
El modelo parte de una fusion a nivel de pesos sin adaptadores: el cuerpo y las MLP de Gemma-3 (1B) se combinan con la atencion y la cabeza de salida de Qwen-3 (0.6B), con proyeccion y alineacion al tamano oculto de Gemma-3 (1152). La atencion estilo Qwen se reagrupa en 4 cabezas de 256 dimensiones para encajar en la geometria de Gemma. Se emplea el tokenizer y la plantilla de chat de Gemma-3 (`chat_template.jinja`). Sobre Qemma-redux se aplica una segunda fusion con Qwen3-0.6B junto con RoPE Scaling basado en YaRN (ratio 1:1 respecto a `max_position_embeddings`) y una logica de fusion revisada que favorece la fusion por capas y la realineacion del embedding tras la fusion.

El entrenamiento posterior es SFT. Segun la model card: unas 512 iteraciones de warm-start con `HuggingFaceH4/ultrachat_200k`, una pequena ronda de post-fusion de 8 pasos para favorecer la realineacion de embeddings y unas 256 iteraciones de SFT con `TIGER-Lab/MathInstruct` y `HuggingFaceH4/ultrachat_200k`. Se uso TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. El autor encuadra el modelo en el marco DISC (operador de discrepancia, conjuntos de salto, ghost imprinting) y en la formulacion GEI de proyecciones espaciales para medir saltos en funciones no diferenciables; dicha formulacion es una propuesta teorica del autor, no un mecanismo verificable de forma independiente. El ejemplo de la model card invoca etiquetas think y un `reasoning_step`, sin detallar como se entrena esa traza.

## Capacidades
- Generacion de texto en ingles con plantilla de chat de Gemma-3.
- Razonamiento paso a paso (stepwise reasoning) promovido mediante SFT, con etiquetas think en el prompt de ejemplo.
- Seguimiento de instrucciones conversacionales, potenciado por el ajuste con `ultrachat_200k`.
- Aritmetica y problemas matematicos basicos, gracias al entrenamiento con `MathInstruct`.
- Ayuda basica de programacion o analisis segun el uso declarado en la model card ("code/help, analysis").
- No se documentan capacidades de vision, audio, tool calling ni function calling; el modelo es solo de texto, aunque la base Gemma-3 sea multimodal.
- No se documenta soporte nativo de agentes ni multi-step reasoning mas alla del razonamiento por pasos entrenado.

## Casos de uso
- Asistente conversacional en ingles para prototipado: el modelo responde en turnos multi-turno usando la plantilla de chat de Gemma-3 y el SFT sobre `ultrachat_200k`.
- Generacion de explicaciones matematicas paso a paso: el ajuste con `MathInstruct` permite generar soluciones intermedias para problemas academicos sencillos.
- Experimentacion en investigacion sobre fusion de modelos: sirve como ejemplo reproducible de fusion de pesos Gemma-3 y Qwen-3 con alineacion de embeddings.
- Generacion de texto y resumen en ingles sobre documentos cortos: util para tareas de redaccion asistida con presupuesto de contexto limitado.
- Evaluacion de tecnicas de RoPE Scaling YaRN en modelos de ~1B: el modelo incorpora YaRN con ratio 1:1, lo que lo hace candidato para pruebas de extension de contexto en laboratorio.
- Base para fine-tuning adicional (SFT/RLHF): caben en GPU de consumo, como reconoce la model card, lo que permite iterar rapidamente en entornos academicos.
- Ensenanza de arquitecturas hibridas por peso: util para ilustrar como se reagrupan las cabezas de atencion (4x256) al tamano oculto de Gemma-3.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~2 GB en bfloat16/fp16 (999,9 M de parametros), contando KV cache y activaciones en funcion del contexto.
- Con cuantizacion 4-bit no documentada por el autor, un despliegue en int8 o 4-bit rondaria 1-2 GB; el modelo no publica GGUF en este repo.
- Cabe holgadamente en GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070/4080/4090 y tarjetas de 8 GB.
- GPU de datacenter (A100, H100) sobran para inferencia; no se documenta throughput ni latencia.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference y endpoints compatibles por los tags; no se documenta soporte de llama.cpp, Ollama ni vLLM en la model card.
- Repo de 8.0 GB: incluye pesos en bfloat16 y posibles checkpoints intermedios, por lo que la descarga completa consume CPU almacenamiento adicional.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-GEI (reaperdoesntknow) | 999,9 M | No disponible (RoPE YaRN 1:1) | No disponible | OSL-3.0 | Hub HF, 2.289 descargas |
| Gemma-3 1B (Google) | ~1 B | 32 K (segun documentacion oficial) | No comparado aqui | Gemma License | Hub HF |
| Qwen-3 0.6B (Alibaba) | ~0,6 B | 32 K (segun documentacion oficial) | No comparado aqui | Apache-2.0 | Hub HF |
| Qemma-redux (autor) | ~1 B | No disponible | No disponible | OSL-3.0 | Hub HF (modelo base) |

No se han publicado comparativas de rendimiento en la informacion disponible; los tres modelos base se citan solo a nivel estructural.

## Limitaciones y advertencias
- Idiomas: solo ingles (`en`).
- Riesgo de alucinacion reconocido por el autor.
- La model card desaconseja explicitamente uso en decisiones criticas de seguridad, medicas, legales o financieras.
- Licencia OSL-3.0: es una licencia permisiva pero con clausulas copyleft y de atribucion; conviene revisar obligaciones antes de uso comercial.
- Es un modelo a escala ~1B y fusionado a nivel de pesos, con entrenamiento SFT corto (~256 pasos mas ~512 de warm-start); cabe esperar calidad inferior a los modelos base de forma consistente fuera de los datasets de ajuste.
- No se documentan tool calling, agentes, capacidades multimodales ni soporte multi-turno robusto mas alla del chat template.
- Contexto efectivo: el autor indica RoPE Scaling YaRN 1:1 respecto a `max_position_embeddings`, pero no aporta mediciones de perplejidad ni calidad con contexto extendido.
- Las etiquetas think del prompt de ejemplo no estan documentadas como formato estandar de salida; el arranque puede no ser estable.
- La parte teorica (DISC, GEI) es una formulacion del autor y no cuenta con validacion externa conocida.
- Repo de 8 GB con modelo base `reaperdoesntknow/Qemma-redux`: verificar que la descarga coincide con el checkpoint final y no con estados intermedios.

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-GEI
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- DualMind Methodology: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- TRL: https://github.com/huggingface/trl
- Datasets usados: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k y https://huggingface.co/datasets/TIGER-Lab/MathInstruct
