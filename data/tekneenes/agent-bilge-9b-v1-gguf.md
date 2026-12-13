# tekneenes/Agent-Bilge-9B-v1-GGUF

## Resumen

Agent-Bilge-9B-v1-GGUF es la distribucion cuantizada en formato GGUF del modelo Agent-Bilge-9B-v1, desarrollado por el usuario tekneenes y construido sobre la base de Qwen3. Se trata de un modelo de 9.031.693.312 parametros (aproximadamente 9B) orientado especificamente a function calling, tool calling y flujos de agentes, con soporte nativo para el protocolo MCP (Model Context Protocol) y enfocado en los idiomas turco e ingles.

El modelo resuelve el problema de disponer de un agente conversacional capaz de invocar herramientas de forma fiable en entornos donde el turco es el idioma principal, un nicho poco cubierto por los modelos generalistas. La publicacion en GGUF facilita su despliegue en infraestructura de consumo mediante llama.cpp y Ollama, sin necesidad de GPUs de datacenter.

Esta version GGUF incluye dos niveles de cuantizacion (Q4_K_M y Q8_0) generados con llama.cpp, lo que permite elegir entre un equilibrio de tamano y calidad o una fidelidad cercana al modelo original. La licencia es propietaria (bilge-community-1.0), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (~5,15 GiB), Q8_0 (~8,94 GiB) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (propietaria, "other") |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo base es una derivacion de Qwen3, lo que implica un transformer decoder-only con atencion por cabezas y, previsiblemente, las innovaciones de la familia Qwen3 (posible modo de razonamiento y atencion optimizada). El modelo base tekneenes/Agent-Bilge-9B-v1 se distribuye en safetensors y esta especializado mediante ajuste fino para tareas de agente.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado especifico. La orientacion declarada a function calling, tool calling y MCP sugiere un entrenamiento con datos de invocacion de herramientas y trazas de agente, pero no se aportan cifras.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Function calling y tool calling: invocacion estructurada de herramientas externas.
- Soporte de agentes y razonamiento multi-paso orientado a tareas.
- Integracion con el protocolo MCP (Model Context Protocol) segun las etiquetas del modelo.
- Capacidades multilingues limitadas a turco e ingles.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco e invocar herramientas de consulta de pedidos o estado de cuenta mediante function calling, aprovechando su especializacion en tool calling.
- Orquestacion de agentes con MCP: integracion como cerebro de un agente que descubre y ejecuta herramientas expuestas por servidores MCP, adecuado por el soporte declarado del protocolo.
- Automatizacion de flujos internos: ejecucion de acciones encadenadas (consultar API, validar datos, registrar resultado) en pipelines donde el modelo decide que herramienta invocar en cada paso.
- Asistentes de desarrollo en entornos turcoparlantes: generacion de llamadas a funciones y estructuras de datos en ingles y turco dentro de herramientas de IDE.
- Despliegue local en estaciones de trabajo: gracias a la cuantizacion Q4_K_M (~5,15 GiB), puede ejecutarse en portatiles con GPU de consumo para prototipos de agentes sin conexion.
- Servicio de inferencia ligero: la variante Q8_0 (~8,94 GiB) permite servir el modelo en una unica GPU de 12-16 GB para cargas de agente de baja concurrencia.
- Evaluacion de agentes en investigacion: uso como baseline turco para experimentos de tool calling y comparacion con modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 5,15 GiB de pesos mas overhead de contexto; Q8_0 aproximadamente 8,94 GiB mas overhead.
- GPU recomendadas: RTX 3060 12 GB o superior para Q8_0; RTX 4060/3070 8 GB o superior para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB (Q4_K_M) y 12 GB o mas (Q8_0) con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/tekneenes/Agent-Bilge-9B-v1-GGUF:Q4_K_M`), y servidores compatibles con endpoints; vLLM y TGI requeririan conversion desde GGUF o uso del modelo base en safetensors.
- Nota de inferencia: el autor indica mantener `repeat_penalty=1.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Agent-Bilge-9B-v1-GGUF | ~9B | no disponible | bilge-community-1.0 (propietaria) | GGUF | Agente y tool calling en turco/ingles |
| Qwen3-8B | ~8B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen3) | safetensors, GGUF | Generalista multilingue |
| Llama 3.1 8B | ~8B | 128K (segun model card oficial) | Llama 3.1 Community License | safetensors, GGUF | Generalista y tool calling |

La comparativa se limita a caracteristicas estructurales; no se dispone de datos de rendimiento del modelo evaluado para contrastar benchmarks con las alternativas.

## Limitaciones y advertencias

- Licencia propietaria bilge-community-1.0: es necesario revisar los terminos en https://bilge.gov.tr/license antes de cualquier uso comercial; no es una licencia open source estandar.
- Cobertura idiomatica limitada a turco e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en invocaciones de herramientas con esquemas complejos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Longitud de contexto no declarada: planificar el despliegue sin asumir ventanas largas.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion comunitaria del comportamiento en produccion.
- La fecha de creacion indicada (2026-12-12) resulta anomala; verificar la procedencia y vigencia del artefacto antes de integrarlo.
- Mantener `repeat_penalty=1.0` segun indicacion del autor; otros valores pueden degradar la calidad de las invocaciones.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tekneenes/Agent-Bilge-9B-v1-GGUF
- Modelo base: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1
- Licencia: https://bilge.gov.tr/license
- Sitio del proyecto Bilge: https://bilge.gov.tr
