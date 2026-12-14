# VeirdedAI/SLLM-0.7-PHY

## Resumen

SLLM-0.7-PHY es un modelo de lenguaje causal decoder-only de aproximadamente 5 millones de parametros desarrollado desde cero por VeirdedAI. A pesar del sufijo "0.7" en su nombre, el modelo no tiene 700 millones de parametros: los metadatos del Hub confirman 5.574.272 parametros totales con embeddings atados (weight tying). Se trata, por tanto, de un experimento de investigacion sobre el limite inferior practico de un LLM conversacional.

El objetivo declarado por el autor es responder a la pregunta de cuanto grado de fluidez conversacional, razonamiento fisico basico y consciencia de identidad se puede comprimir en un presupuesto de 5 millones de parametros. Para ello se entrena sobre tres datasets internos de un solo turno: Chat, SimplePhysics e Identity.

El modelo es relevante como referencia de arquitectura minima viable y como banco de pruebas educativo: implementa RoPE real, QK-Norm, SwiGLU, RMSNorm y weight tying en solo 6 capas con dimension 256. No esta pensado para produccion ni para tareas abiertas, sino para conversacion estatica de un unico turno con un maximo de 128 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (autoregresivo) |
| Parametros totales | 5.574.272 (segun metadatos del Hub; ~5M declarados en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens por turno (sin memoria entre turnos) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding (d_model) | 256 |
| Cabezas de atencion | 8 (dimension por cabeza 32, con QK-Norm) |
| Capas | 6 |
| Dimension oculta SwiGLU | 640 |
| Vocabulario | 4.096 tokens (BPE a nivel de byte, SLLM-BPE) |
| Tokenizador | SLLM-BPE (lossless byte-level BPE, 4.096 tokens) |
| Weight tying | Si (tok_emb.weight = lm_head.weight) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only compacto de 6 capas con d_model de 256, 8 cabezas de atencion de 32 dimensiones cada una y capa feed-forward SwiGLU con dimension oculta de 640. Incorpora RoPE (rotary position embeddings) en version real sin sobrecarga de tensores complejos, QK-Norm (RMSNorm aplicado a queries y keys por cabeza antes de RoPE) para estabilizar los logits de atencion, RMSNorm en el resto de la red y weight tying entre la matriz de embeddings de entrada y la proyeccion de salida (lm_head). El enmascaramiento causal y de padding es explicito y booleano, sin filtraciones.

El entrenamiento se realizo en dos etapas sobre tres datasets internos de un solo turno (Chat.txt, SimplePhysics.txt e Identity.txt) con split 90/10. La etapa 1 (pre-entrenamiento) duro 16 epocas sobre mas de 80.000 ejemplos por epoca (50.000 de Chat, 30.000 de SimplePhysics y la totalidad de Identity), con batch de 32, AdamW con learning rate de 1,2e-3 a 8,0e-5, weight decay 0,05, dropout 0,10 y autocast bfloat16 en MPS. La etapa 2 (SFT con mascara de IA) duro 6 epocas con el mismo volumen de ejemplos, learning rate de 1,8e-4 a 1,0e-5 y calculo de la perdida unicamente sobre los tokens de respuesta del asistente. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Conversacion de un unico turno (stateless): no mantiene memoria entre turnos ni contexto multi-turno.
- Razonamiento fisico simple, limitado al dominio del dataset SimplePhysics (preguntas y respuestas basicas de fisica elemental).
- Consciencia de identidad: respuestas sobre el propio modelo derivadas del dataset Identity.
- Longitud maxima de 128 tokens por turno, suficiente para respuestas cortas.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades de vision ni audio.
- Multilingue limitado a ingles; no hay evidencia de transferencia a otros idiomas.
- No implementa modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Demostracion educativa de arquitectura transformer minima: sirve para ilustrar en clase o en talleres como se construye un LLM funcional con RoPE, QK-Norm, SwiGLU y weight tying en solo 6 capas y 5M de parametros.
- Pruebas de infraestructura de inferencia en CPU, MPS o CUDA: el modelo es tan pequeno que permite validar pipelines de generacion, tokenizacion y despliegue en entornos con recursos minimos antes de escalar a modelos mayores.
- Chatbot de respuestas fisicas basicas en entornos controlados: puede responder preguntas elementales de fisica dentro del vocabulario y dominio del dataset SimplePhysics, siempre con supervision humana y sin expectativas de generalizacion.
- Banco de pruebas de alineacion de identidad: util para estudiar como un modelo diminuto aprende y reproduce su propia identidad a partir de un dataset especifico, y para comparar con modelos mayores.
- Generacion de texto corto en dispositivos embebidos: sus 5M de parametros y su ventana de 128 tokens permiten ejecutarlo en hardware muy limitado (Raspberry Pi, microcontroladores con suficiente RAM) para experimentos de NLP eficiente.
- Investigacion sobre limites del scale-down: sirve como punto de referencia empirico para estudiar la degradacion de fluidez y coherencia al reducir drasticamente el numero de parametros y el contexto.
- Prototipado rapido de interfaces conversacionales: permite montar una demo de chat de un solo turno sin coste de GPU y sin dependencias de API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (5,5M de parametros en fp32 ocupan unos 22 MB, mas overhead de activaciones y tokenizador); en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, Apple Silicon (MPS) y cualquier GPU NVIDIA con CUDA. Una RTX 4090 o A100 estarian enormemente sobredimensionadas.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en iGPU y en CPU.
- Opciones de despliegue: el repositorio incluye un `generate.py` que detecta automaticamente CUDA, MPS o CPU y solo requiere `torch` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF, llama.cpp y Ollama no son opciones directas sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por token en CPU y practicamente inmediata en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| VeirdedAI/SLLM-0.7-PHY | ~5,5M | 128 tokens | Ingles | MIT | Entrenado desde cero, single-turn, sin benchmarks publicados |
| SmolLM-135M (HuggingFace) | 135M | 2.048 tokens | Ingles (principalmente) | Apache 2.0 | Modelo pequeno de referencia con benchmarks publicados |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Ingles | Apache 2.0 | Modelo pequeno ampliamente usado, con evaluaciones publicas |
| GPT-2 small | 124M | 1.024 tokens | Ingles | MIT | Referencia historica de modelo pequeno |

La comparativa es orientativa: SLLM-0.7-PHY es entre 20 y 200 veces mas pequeno que las alternativas listadas y no publica metricas, por lo que no es posible comparar rendimiento de forma cuantitativa. Su interes es arquitectonico y educativo, no competitivo.

## Limitaciones y advertencias

- El nombre "0.7" puede inducir a error: el modelo tiene ~5M de parametros, no 700M.
- Ventana de contexto de solo 128 tokens y diseno stateless de un unico turno: no sirve para conversaciones multi-turno ni para documentos largos.
- Entrenado exclusivamente en ingles; no hay soporte ni evaluacion en castellano ni en otros idiomas.
- Riesgo alto de alucinacion y de respuestas incoherentes fuera del dominio de los tres datasets de entrenamiento (Chat, SimplePhysics, Identity).
- Vocabulario muy reducido (4.096 tokens) que limita la cobertura lexica y la calidad de la tokenizacion en textos diversos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que no deberia usarse en produccion sin evaluacion propia.
- Sesgos desconocidos: no se documenta analisis de sesgos ni composicion detallada de los datasets internos.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; la ausencia de evaluacion hace arriesgado su uso comercial directo.
- No se distribuyen pesos cuantizados ni formatos GGUF, lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversion manual.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que refleja una adopcion practicamente nula y ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VeirdedAI/SLLM-0.7-PHY
- Repositorio incluido en el Hub (clonable via git) con `generate.py`: https://huggingface.co/VeirdedAI/SLLM-0.7-PHY/tree/main
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
