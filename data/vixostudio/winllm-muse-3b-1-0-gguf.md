# VixoStudio/WinLLM-Muse-3B-1.0-GGUF

## Resumen

WinLLM Muse 3B 1.0 es un modelo de generacion de texto en formato GGUF publicado por VixoStudio, derivado de la base huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT (familia Qwen2.5). VixoStudio realizo un ajuste fino con QLoRA sobre 5474 ejemplos propios de la linea WinLLM, fusiono los pesos y publico el resultado cuantizado en Q4_K_M, con un unico archivo de 1,80 GiB.

El modelo esta disenado para escenarios conversacionales y de rol ("Play") dentro del ecosistema WinLLM: sigue instrucciones paso a paso, mantiene dialogos multturno con plantilla ChatML y responde sin rechazos excesivos, herencia directa de la variante abliterated de la base. Su tamano de 3,1B parametros y su huella de memoria (6-8 GB de RAM recomendados) lo sitúan en el segmento de inferencia local en CPU o en GPU de consumo.

Es relevante porque ejemplifica una practica creciente: adaptaciones ligeras y cuantizadas de modelos abiertos de 3B para casos de uso concretos, distribuidas como un unico GGUF ejecutable en llama.cpp. No obstante, se trata de una publicacion muy reciente (30 de diciembre de 2026) con cero descargas y cero likes en el Hub, sin benchmarks publicados, por lo que cualquier evaluacion debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2.5 (no se detallan capas ni dimensiones en la informacion disponible) |
| Parametros totales | 3.085.938.688 (3,086B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el repositorio) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct, un transformer decoder-only de aproximadamente 3,1B parametros, en su variante abliterated-SFT publicada por huihui-ai, que elimina los mecanismos de rechazo del modelo instructivo original. Sobre esa base, VixoStudio aplico un ajuste fino con QLoRA sobre 5474 ejemplos de la linea WinLLM, en 857 pasos de entrenamiento, con una eval_loss final de 0,8167. Posteriormente se fusionaron los pesos y se cuantizaron a Q4_K_M.

No se especifican en la informacion disponible el numero de tokens totales de entrenamiento de la base, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO en la fase de VixoStudio. Tampoco se documentan innovaciones tecnicas propias: el valor anadido es la adaptacion de comportamiento al rol "Play" mediante ajuste fino ligero. El formato de prompt recomendado es ChatML; si el GGUF carece de plantilla integrada, se sugiere usar el template ChatML de Qwen2.5 o `--jinja` con un `chat_template.jinja` externo.

## Capacidades

- Generacion de texto conversacional multturno en ruso e ingles.
- Seguimiento de escenarios y role-play ("Play"), con adherencia a instrucciones paso a paso.
- Respuestas con menor tasa de rechazos gracias a la base abliterated.
- Formato de chat ChatML compatible con motores OpenAI-compatible (llama-server, endpoints_compatible).
- Ejecucion local en llama.cpp y runners compatibles con GGUF.
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Role-play y ficcion interactiva local: el modelo esta entrenado para mantener personajes y seguir escenarios, con 4096 tokens de contexto suficientes para sesiones de chat de duracion media en un PC domestico.
- Prototipado de chatbots en ruso: una de las pocas lineas GGUF de 3B con soporte declarado de ruso, util para asistentes informales en ese idioma.
- Inferencia en equipos con 6-8 GB de RAM: al ocupar 1,80 GiB en Q4_K_M, cabe en portatiles sin GPU dedicada mediante llama.cpp, ideal para aprendizaje y demos.
- Generacion de dialogos en juegos o narrativa ramificada: el formato ChatML facilita la integracion con scripts de juego que envian system prompt + historial.
- Servidor HTTP local compatible con OpenAI: con `llama-server` se puede exponer como API en el puerto 8080 para integrarlo en herramientas ya existentes.
- Experimentacion educativa con ajuste fino: la documentacion del pipeline (QLoRA, merge, cuantizacion) sirve como referencia para replicar adaptaciones similares sobre modelos Qwen2.5 de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico metrique documentado es la eval_loss del ajuste fino: 0,8167 tras 857 pasos sobre 5474 ejemplos.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2-3 GB para el fichero Q4_K_M de 1,80 GiB mas overhead de contexto de 4096 tokens; el autor recomienda 6-8 GB de RAM total.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1660, RTX 3050 en adelante); no se requieren A100/H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB; tambien en CPU con llama-cli o llama-server.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), cualquier runner compatible con GGUF; no se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|---|
| WinLLM Muse 3B 1.0 | 3,1B | 4096 | Q4_K_M | Apache-2.0 | ru, en | Ajuste QLoRA sobre Qwen2.5-3B abliterated; sin benchmarks |
| huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT | 3,1B | Segun Qwen2.5-3B (no disponible en esta ficha) | No se indica | Apache-2.0 | No disponible | Modelo base; sin ajuste de rol Play |
| Qwen2.5-3B-Instruct (original) | 3,1B | Segun model card original de Qwen | Multiples (safetensors, GGUF de terceros) | Apache-2.0 | Multilingue (25 idiomas segun Qwen) | Base instructiva con filtros de seguridad activos |
| Modelos GGUF de 3B comparables (p. ej. Llama 3.2 3B) | ~3B | 8192 (segun model card oficial) | Q4_K_M, Q8, etc. | Llama 3.2 Community License | Multilingue | Detalles concretos no disponibles en esta ficha |

## Limitaciones y advertencias

- Sin benchmarks publicados: el rendimiento y la calidad no estan verificados mas alla de la eval_loss de entrenamiento.
- Riesgo de alucinacion: el autor advierte explicitamente de que el modelo puede inventar hechos y citas.
- Limitaciones tipicas de modelos de 3B cuantizados: repeticiones, perdida de precision en cadenas de razonamiento largas e inestabilidad en idiomas poco representados.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos.
- Soporte linguistico declarado solo para ruso e ingles; no se garantiza castellano.
- La base abliterated elimina rechazos, lo que puede producir contenido inapropiado sin filtros adicionales.
- Sin system prompt, el modelo puede autoidentificarse como Qwen base; requiere prompt de sistema de la aplicacion WinLLM.
- Licencia Apache-2.0 permite uso comercial, pero exige conservar avisos de copyright y texto de licencia.
- No es asesoramiento legal, medico ni financiero; el autor lo desaconseja para decisiones criticas.
- Repositorio sin descargas ni likes en el momento de la ficha; madurez y soporte comunitario no verificados.
- Pesos entregados "tal cual", sin garantia de idoneidad.

## Enlaces

- Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Muse-3B-1.0-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Qwen2.5-3B-Instruct-abliterated-SFT
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
