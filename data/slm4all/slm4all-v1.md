# slm4all/SLM4ALL-v1

## Resumen

SLM4ALL-v1 es un modelo de lenguaje de pesos abiertos de tipo "small language model" (SLM) desarrollado por el colectivo SLM4ALL, orientado a inferencia local rápida y despliegue en dispositivos de borde (edge). Con aproximadamente 134,5 millones de parámetros, se posiciona en la gama de modelos compactos capaces de ejecutarse en hardware muy modesto, incluso en CPU o en GPUs de consumo con poca memoria.

El modelo emplea una arquitectura LlamaForCausalLM en bfloat16, con un tamano oculto de 576, 30 capas, atencion con 9 cabezas y 3 cabezas KV (GQA), y una longitud de contexto de 8192 tokens con rope_theta de 100000. Su vocabulario es de 49152 tokens y los pesos ocupan aproximadamente 257 MB en safetensors, lo que lo hace especialmente atractivo para prototipado rapido y aplicaciones con restricciones de recursos.

La relevancia de SLM4ALL-v1 radica en su licencia Apache 2.0, que permite uso comercial sin restricciones significativas, y en su enfoque hacia tareas conversacionales y de instruccion ligeras. No obstante, al tratarse de un modelo de 135M de parametros, sus capacidades de razonamiento complejo, codigo y matematicas son limitadas en comparacion con modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 134.515.008 (~135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (rope_theta = 100000) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; repo de 0,3 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

SLM4ALL-v1 es un transformer decoder-only de tipo LlamaForCausalLM. Los detalles arquitectonicos publicados incluyen un tamano oculto de 576, tamano intermedio de 1536, 30 capas ocultas, 9 cabezas de atencion con 3 cabezas KV (Grouped-Query Attention, GQA), un vocabulario de 49152 tokens y una ventana de contexto de 8192 tokens con rope_theta de 100000. El uso de GQA reduce la memoria necesaria para la cache KV durante la inferencia, lo que resulta coherente con el objetivo de despliegue en edge.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card unicamente indica que el modelo fue "entrenado y ajustado" para inferencia local rapida y tareas ligeras de chat/instruccion.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones ligeras.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles de usuario/asistente.
- Inferencia local rapida gracias a su reducido tamano (~135M parametros).
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado modo thinking, vision ni audio.
- Capacidades de codigo, matematicas y razonamiento complejo no documentadas y previsiblemente limitadas por su escala.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo puede gestionar dialogos multi-turno basicos en ingles con una ventana de 8192 tokens, adecuado para validar flujos de producto antes de escalar a modelos mayores.
- Despliegue en dispositivos de borde: con ~257 MB de pesos, puede ejecutarse en Raspberry Pi, moviles de gama alta o navegadores mediante runtimes ligeros, habilitando asistentes offline.
- Clasificacion y etiquetado de texto ligero: fine-tuning sobre tareas especificas (sentimiento, intent detection) aprovechando su licencia Apache 2.0 y bajo coste computacional.
- Generacion de texto en entornos con restricciones de memoria: util en sistemas embebidos o contenedores con poca RAM/VRAM donde modelos de 1B+ no caben.
- Educacion e investigacion: modelo de referencia para estudiar tecnicas de entrenamiento de SLMs, ablaciones arquitectonicas o comparativas de eficiencia.
- Filtrado y preprocesado en pipelines de datos: generacion de resumenes cortos, reformulacion o normalizacion de texto en ingles como paso previo a modelos mayores.
- Chatbots de soporte con dominio acotado: tras fine-tuning, puede gestionar FAQ y respuestas guionizadas donde no se requiere razonamiento profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,3-0,5 GB (pesos ~257 MB mas cache KV y overhead).
- VRAM estimada en cuantizacion de 8 bits: ~150 MB; en 4 bits: ~80-100 MB (estimacion, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en GTX 1050, RTX 3050, RTX 4090, A100, H100 sin problemas.
- Cabe holgadamente en GPU de consumo e incluso en CPU; es apto para Raspberry Pi 4/5 y dispositivos moviles con runtime adecuado.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama (previa conversion a GGUF), vLLM (compatible con arquitectura Llama).
- Latencia y throughput: no disponibles; por su tamano se espera inferencia en tiempo real en CPU moderna y muy alta throughput en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| SLM4ALL-v1 | ~135M | 8192 | Apache 2.0 | en | GQA, enfoque edge |
| SmolLM-135M (HuggingFace) | 135M | 2048 | Apache 2.0 | en | Referencia en la misma escala |
| Qwen2.5-0.5B | 494M | 32768 | Apache 2.0 | multilingue | Mayor capacidad, mas recursos |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | en | Mayor escala, mas VRAM |

La comparativa con SmolLM-135M es la mas directa por escala y licencia; SLM4ALL-v1 ofrece una ventana de contexto notablemente mayor (8192 frente a 2048) y GQA, aunque no hay benchmarks publicados que permitan comparar calidad. Frente a Qwen2.5-0.5B y TinyLlama-1.1B, SLM4ALL-v1 sacrifica capacidad por un menor consumo de recursos y soporte unicamente en ingles.

## Limitaciones y advertencias

- Modelo de 135M de parametros: capacidad limitada de razonamiento, matematicas y codigo; propenso a errores en tareas complejas.
- Riesgo elevado de alucinacion en preguntas factuales, especialmente fuera de dominios vistos en entrenamiento.
- Soporte unicamente en ingles; no se garantiza calidad en castellano ni otros idiomas.
- No se documentan sesgos conocidos, pero al no publicarse la composicion del dataset no es posible evaluar sesgos de entrenamiento.
- Ventana de contexto de 8192 tokens, pero la calidad en contextos largos no esta validada por benchmarks.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque se recomienda validar el comportamiento en el dominio de aplicacion.
- Sin informacion sobre tool calling, agentes o modo thinking; no apto para pipelines agente complejos sin desarrollo adicional.
- Repo con 0 descargas en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/slm4all/SLM4ALL-v1
- Perfil del autor: https://huggingface.co/slm4all
- SmolLM-135M (referencia comparable): https://huggingface.co/HuggingFaceTB/SmolLM-135M
- Qwen2.5-0.5B (referencia comparable): https://huggingface.co/Qwen/Qwen2.5-0.5B
- TinyLlama-1.1B (referencia comparable): https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
