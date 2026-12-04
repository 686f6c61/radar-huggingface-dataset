# WyrmLabs/Trakh-Venin-8B-Dota2-Toxic-Chat-Uncensored-GGUF

## Resumen

Trakh-Venin-8B-Dota2-Toxic-Chat-Uncensored-GGUF es un modelo de lenguaje de 8.190 millones de parametros derivado de huihui-ai/Huihui-Qwen3-8B-abliterated-v2, publicado por WyrmLabs. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y esta afinado para conversacion con un tono toxico y sin censura en el contexto de Dota 2, ademas de roleplay. La arquitectura subyacente es la de Qwen3-8B, un transformer denso, sobre el que se ha aplicado una tecnica de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) y posteriormente un fine-tuning especifico de dominio.

El modelo se orienta a casos de uso de entretenimiento, simulacion de personajes y generacion de dialogos con lenguaje soez o tematicas que los modelos alineados rechazarian. Su licencia Apache 2.0 facilita la redistribucion, aunque el acceso en Hugging Face esta restringido (gated) y requiere aceptar condiciones. Es relevante para desarrolladores que construyen bots conversacionales de nicho gaming o personajes con personalidad marcada y necesitan control total sobre el estilo de respuesta.

No se dispone de informacion publica sobre el dataset de fine-tuning, el numero de tokens de entrenamiento ni resultados de benchmarks especificos del autor en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B), con abliteration y fine-tuning posterior |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones disponibles en el repo; niveles exactos no especificados) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con atencion por grupos (GQA) y soporte nativo de etiquetas think para razonamiento encadenado en su version original. Sobre esa base, huihui-ai aplico abliteration, una tecnica que identifica y suprime la direccion de activacion asociada al rechazo de peticiones, reduciendo la tasa de negativas del modelo sin reentrenar los pesos completos. WyrmLabs ha realizado despues un fine-tuning adicional orientado a conversacion toxica y roleplay en el universo de Dota 2, aunque no se documentan en la informacion disponible el volumen de datos, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

No se especifican innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) ni detalles del proceso de cuantizacion aplicado. El repo ocupa 5,0 GB, coherente con cuantizaciones de un modelo de ~8 B en formato GGUF.

## Capacidades

- Generacion de texto conversacional en ingles con estilo toxico, sarcastico o agresivo segun el prompt.
- Roleplay de personajes, especialmente orientado al contexto de Dota 2 (jugadores, comentaristas, arquetipos del juego).
- Respuestas sin filtros de seguridad en temas que otros modelos rechazarian, gracias a la abliteration.
- Conversacion multi-turno (soporte de chat template heredado de Qwen3, aunque no se detalla).
- Compatible con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs estilo OpenAI a traves de llama.cpp.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se confirma soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Bots de comunidad gaming en Discord o Twitch: el modelo puede mantener conversaciones con jerga de Dota 2 y respuestas con humor agresivo, adecuado para canales donde se espera ese tono.
- Simulacion de personajes en videojuegos: util para NPCs o antagonistas con personalidad toxica, donde el fine-tuning especifico evita respuestas excesivamente formales.
- Generacion de contenido satirico o parodia: redaccion de dialogos ficticios con lenguaje soez para guiones, mods o contenido de entretenimiento.
- Roleplay creativo para adultos: escenarios narrativos donde los modelos alineados rechazan tematicas, con la advertencia de que el modelo solo opera en ingles.
- Investigacion sobre alineacion y abliteration: permite estudiar como varia el comportamiento de un modelo al eliminar la direccion de rechazo y aplicar fine-tuning de dominio.
- Prototipado rapido local con llama.cpp: al distribuirse en GGUF, se puede desplegar en estaciones de trabajo sin GPU dedicada para pruebas de concepto conversacionales.
- Evaluacion de robustez frente a prompts adversarios: util como referencia de un modelo deliberadamente no alineado en pruebas de red teaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en cuantizacion Q4_K_M, 8-9 GB en Q8_0 y en torno a 16 GB en FP16 (estimacion a partir de los 8,19 B de parametros; los niveles exactos de cuantizacion del repo no se detallan).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para cuantizaciones medias; A100/H100 no son necesarias para este tamano.
- Cabe en GPUs de consumo: si, en tarjetas con 8 GB o mas en cuantizaciones de 4-5 bits.
- Opciones de despliegue: llama.cpp (nativo), Ollama, LM Studio, servidores compatibles con la API de llama.cpp (endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trakh-Venin-8B-Dota2-Toxic-Chat | 8,19 B | no disponible | Conversacion toxica / roleplay Dota 2, sin censura | Apache 2.0 | GGUF, gated |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | ~8 B | no disponible | Base abliterated sin fine-tuning de dominio | no disponible | safetensors/GGUF |
| Qwen3-8B (original) | 8,19 B | 32 K (ampliable) | Modelo generalista alineado con modo thinking | Apache 2.0 | safetensors/GGUF |

La comparativa con otros modelos abliterated de 8 B (por ejemplo variantes de Llama 3.1 8B) no se puede completar con datos verificados en la informacion disponible.

## Limitaciones y advertencias

- Modelo deliberadamente no alineado: puede generar contenido toxico, ofensivo o inapropiado; no debe desplegarse en entornos de atencion al cliente ni en aplicaciones orientadas al publico general sin moderacion externa.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo elevado de alucinacion, especialmente en datos factuales sobre Dota 2, ya que el fine-tuning prioriza estilo sobre precision.
- La abliteration puede degradar capacidades de razonamiento y coherencia respecto al Qwen3-8B original.
- Acceso restringido (gated) en Hugging Face: es necesario aceptar condiciones antes de descargar; conviene revisar los terminos aunque la licencia sea Apache 2.0.
- No se documentan sesgos especificos ni evaluaciones de seguridad; se recomienda auditoria propia antes de cualquier uso en produccion.
- El contexto maximo no esta confirmado en la model card; verificar en la configuracion del GGUF antes de disenar flujos multi-turno largos.

## Enlaces

- [Hugging Face: WyrmLabs/Trakh-Venin-8B-Dota2-Toxic-Chat-Uncensored-GGUF](https://huggingface.co/WyrmLabs/Trakh-Venin-8B-Dota2-Toxic-Chat-Uncensored-GGUF)
- [Modelo base: huihui-ai/Huihui-Qwen3-8B-abliterated-v2](https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2)
- [Qwen3-8B (modelo original)](https://huggingface.co/Qwen/Qwen3-8B)
- [llama.cpp (repositorio)](https://github.com/ggml-org/llama.cpp)
