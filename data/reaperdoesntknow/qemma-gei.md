# reaperdoesntknow/Qemma-GEI

## Resumen

Qemma-GEI es un modelo de lenguaje de aproximadamente 1.000 millones de parametros desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division). Se trata de un hibrido construido a nivel de pesos, sin adaptadores, que combina el cuerpo y la MLP de Gemma-3 (1B) con el mecanismo de atencion y la cabeza de Qwen-3 (0.6B), proyectados y alineados al tamano oculto de Gemma. Sobre esa base se aplico un ajuste supervisado (SFT) orientado a seguimiento de instrucciones y razonamiento paso a paso.

El modelo parte de un predecesor, Qemma-redux, y anade en esta version un escalado de RoPE de tipo Yarn con una ratio 1:1 respecto a `max_position_embeddings`, ademas de una logica de fusion actualizada que facilita la fusion por capas y la realineacion de embeddings posterior a la fusion. El tokenizador y la plantilla de chat son los de Gemma-3.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de fusion inter-arquitectura poco habitual; por otro, conviene tratarlo con cautela, ya que es un modelo de investigacion con muy poca traccion (1 like, 2.224 descargas), sin benchmarks publicados y con una model card que mezcla afirmaciones tecnicas con un marco teorico propio (Discrepancy Calculus) sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone Gemma-3 (transformer decoder) con atencion estilo Qwen, fusionada a nivel de pesos |
| Parametros totales | 999.891.712 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el autor indica escalado RoPE tipo Yarn 1:1 sobre `max_position_embeddings` de Gemma-3 |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; sin GGUF publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (transformers) |
| Capas | 26 |
| Dimension oculta | 1152 |
| Dimension MLP | 6912 |
| Cabezas de atencion | 4 x 256 (regrupadas al estilo Gemma) |
| Tokenizador | Gemma-3 (con `chat_template.jinja`) |
| Modelo base | reaperdoesntknow/Qemma-redux |
| Tamano del repo | 8,0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder hibrido. El cuerpo y la MLP provienen de Gemma-3 (1B), con 26 capas, hidden size de 1152 y MLP de 6912, mientras que el bloque de atencion y la cabeza de salida se toman de Qwen-3 (0.6B) y se regrupan a la configuracion de 4 cabezas de 256 dimensiones de Gemma. La fusion se realiza directamente en el espacio de pesos, sin adaptadores intermedios, con proyeccion y alineacion al tamano oculto de Gemma. Sobre esa base, el autor actualiza la logica de fusion para permitir fusion por capas y una realineacion de embeddings posterior.

El entrenamiento combina una fase de warm-start de aproximadamente 512 pasos sobre HuggingFaceH4/ultrachat_200k, seguida de una ronda corta de post-fusion de 8 pasos para favorecer la realineacion de embeddings, y finalmente unos 256 pasos de SFT sobre TIGER-Lab/MathInstruct y HuggingFaceH4/ultrachat_200k. No se documenta RLHF ni DPO. El autor menciona el uso de TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. La model card incluye ademas un marco teorico propio (Discrepancy Calculus) que no aporta detalles verificables sobre el proceso de entrenamiento y que debe tratarse como material divulgativo del autor, no como evidencia empirica.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de Gemma-3.
- Razonamiento paso a paso: el autor indica SFT especifico para razonamiento por pasos y el ejemplo de uso emplea etiquetas think.
- Seguimiento de instrucciones basicas, entrenado sobre UltraChat 200k.
- Resolucion de problemas matematicos elementales, por el ajuste sobre MathInstruct.
- Ayuda basica de codigo y analisis, segun la seccion de uso previsto de la model card.
- Capacidad de servir como punto de partida para SFT o RLHF adicionales.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede mantener dialogos multi-turno basicos usando la plantilla de chat de Gemma-3 y su ajuste sobre UltraChat, adecuado para demos y pruebas de concepto en local.
- Investigacion sobre fusion de modelos: sirve como caso de estudio reproducible de fusion inter-arquitectura (Gemma + Qwen) a nivel de pesos, util para quienes estudian tecnicas de model merging.
- Generacion de explicaciones paso a paso: el SFT orientado a razonamiento por pasos permite usarlo en tareas educativas sencillas donde se quiera mostrar el proceso, no solo la respuesta.
- Ejercicios de matematicas de nivel basico: el ajuste sobre MathInstruct lo hace util para resolver problemas aritmeticos y algebraicos simples en entornos de practica.
- Base para ajuste fino adicional: al ser un modelo de ~1B con licencia OSL-3.0, puede servir como punto de partida para SFT o RLHF en proyectos de investigacion con requisitos de hardware modestos.
- Experimentacion con escalado RoPE tipo Yarn: util para estudiar el comportamiento de la ventana de contexto extendida en un modelo pequeno antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas DISC: investigadores interesados en el marco propuesto por el autor pueden usar el modelo como referencia practica de la metodologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2 GB solo para pesos (1B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, unos 3-4 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,5-2 GB; en 4 bits, alrededor de 1 GB (aunque el repo no publica pesos cuantizados y habria que generarlos).
- GPU recomendadas: cualquier GPU consumer moderna con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia en bf16; para entrenamiento o ajuste fino conviene una RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de GPU con 6 GB o mas.
- Opciones de despliegue: transformers (soporte nativo, tal como indica la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-GEI | ~1B | no disponible (Yarn 1:1) | OSL-3.0 | Hugging Face, safetensors | Fusion hibrida Gemma-3 + Qwen-3, solo ingles |
| Gemma-3 1B (Google) | ~1B | 32k (segun documentacion de Gemma-3) | Gemma Terms of Use | Hugging Face, amplia difusion | Modelo base original, multilingue, ampliamente testeado |
| Qwen-3 0.6B (Alibaba) | ~0,6B | 32k (segun documentacion de Qwen-3) | Apache 2.0 | Hugging Face, amplia difusion | Modelo base original, multilingue, con modo thinking |
| Qwen3-1.7B-Thinking-Distil (mismo autor) | ~1,7B | no disponible | no disponible en la informacion | Hugging Face | Otro modelo del mismo portfolio, con mas descargas (501) |

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor lo advierte; no debe usarse para decisiones criticas de seguridad, medicas, legales o financieras.
- Idiomas: solo ingles documentado; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Sin benchmarks publicados: no hay evidencia empirica de calidad frente a Gemma-3 1B o Qwen-3 0.6B originales.
- Naturaleza experimental: es una fusion inter-arquitectura con muy poca traccion (1 like, 2.224 descargas) y sin validacion externa; tratarlo como prototipo de investigacion.
- Marco teorico no validado: las referencias a Discrepancy Calculus y Gap Envelope Integral son propuestas del autor sin replicacion independiente conocida.
- Licencia OSL-3.0: permite uso comercial pero impone obligaciones de copyleft sobre el software derivado; conviene revisar los terminos antes de integrarlo en productos.
- Contexto: aunque se menciona escalado RoPE tipo Yarn, no se especifica la longitud efectiva de contexto soportada ni se aportan pruebas de calidad en contextos largos.
- Formato: solo safetensors; no hay GGUF ni cuantizaciones oficiales, lo que limita el despliegue en entornos con llama.cpp u Ollama sin conversion manual.
- Entrenamiento ligero: ~512 pasos de warm-start, 8 pasos de post-fusion y ~256 pasos de SFT; es un ajuste muy corto, lo que sugiere capacidad limitada para tareas complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-GEI
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus (paper del autor, DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Repositorio TRL: https://github.com/huggingface/trl
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
