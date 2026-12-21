# SadCan/Wasl-0.5B-GGUF

## Resumen

Wasl-0.5B-GGUF es la distribucion en formato GGUF del modelo Wasl-0.5B, un modelo de lenguaje conversacional de aproximadamente 494 millones de parametros desarrollado por SadCan (con origen en el trabajo de TalalMajeed/TalalCoder). El modelo esta orientado a conversacion en urdu e ingles, y esta pensado para ejecutarse en entornos con recursos limitados, incluidos navegador y aplicaciones Flutter, segun indica la propia model card.

Este repositorio concreto funciona como archivo de compatibilidad: preserva enlaces de descarga existentes y las variantes GGUF empleadas en una comparativa de cuantizacion publicada en GitHub. Los cuatro ficheros incluidos replican la release GGUF original. El modelo base en Transformers (SadCan/Wasl-0.5B) proporciona tambien una version FP16 en GGUF usada por las builds actuales de navegador y Flutter.

Su relevancia radica en ser un modelo pequeno (sub-1B) bilingue urdu/ingles con despliegue ligero via GGUF, lo que facilita inferencia local en CPU o GPU de gama baja. No obstante, la informacion publica disponible sobre arquitectura, entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | no aplica (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | variantes GGUF (la model card menciona FP16 y una comparativa de cuantizacion; no se detallan los niveles exactos) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repositorio de cuantizacion); el modelo base ofrece pesos Transformers y FP16 GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura en la documentacion disponible. Por el tamano (494 millones de parametros) y el formato de despliegue (GGUF, compatible con llama.cpp y runtimes ligeros), se trata presumiblemente de un transformer decoder-only, pero este dato no esta confirmado en la informacion proporcionada.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card unicamente referencia una comparativa de cuantizacion en un repositorio de GitHub (quant-results.json) y el uso del modelo en builds de navegador y Flutter, sin detallar el proceso de entrenamiento.

## Capacidades

- Generacion de texto conversacional en urdu e ingles (etiqueta "conversational" en el Hub).
- Compatible con endpoints de inferencia (tag "endpoints_compatible").
- Despliegue en entornos ligeros: navegador y aplicaciones Flutter, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas a urdu e ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion.

## Casos de uso

- Asistente conversacional en urdu para aplicaciones moviles: el modelo, con ~0,5B de parametros y formato GGUF, puede integrarse en apps Flutter para respuestas en dispositivo sin depender de la nube, gracias a su tamano reducido.
- Chatbot web en navegador: la model card indica que el modelo se usa en builds de navegador, por lo que es adecuado para demos o asistentes embebidos que se ejecutan en el cliente via WebAssembly/GGUF.
- Traduccion y asistencia bilingue urdu-ingles: al cubrir ambos idiomas, puede emplearse para tareas basicas de reformulacion, resumen o respuesta en cualquiera de las dos lenguas.
- Prototipado rapido de pipelines de IA conversacional: su licencia y pesos abiertos en GGUF permiten experimentar con llama.cpp u Ollama en equipos sin GPU dedicada.
- Educacion e investigacion sobre modelos de bajo coste: util como referencia para estudiar cuantizacion y despliegue de LLM pequenos en lenguas de bajos recursos como el urdu.
- Filtrado o generacion de respuestas cortas en entornos con restricciones de memoria: al ocupar el repo 2,3 GB con todas las variantes, cada cuantizacion individual cabe facilmente en RAM de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: con ~494M de parametros, una cuantizacion de 4 bits ronda los 0,3-0,4 GB de pesos; en FP16, aproximadamente 1 GB. Estas cifras son estimaciones basadas en el numero de parametros, no datos publicados.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) es sobrada, y el modelo puede ejecutarse en CPU.
- Compatibilidad con GPU consumer: si, previsiblemente en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y runtimes compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia del Hub. La model card menciona builds de navegador y Flutter.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Wasl-0.5B-GGUF | ~0,5B | no disponible | ur, en | no disponible | GGUF |
| Qwen2.5-0.5B | ~0,5B | 32K (segun documentacion publica de Qwen) | multilingue (incluye en, no urdu confirmado) | Apache 2.0 (segun Qwen) | safetensors, GGUF |
| SmolLM2-360M | ~0,36B | 8K (segun documentacion publica) | principalmente en | Apache 2.0 (segun HuggingFace) | safetensors, GGUF |

Nota: los datos de Qwen2.5-0.5B y SmolLM2-360M provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; verificar en sus respectivas model cards. La ventaja diferencial de Wasl-0.5B es el soporte de urdu, ausente o no confirmado en los comparables.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo critico antes de desplegar en produccion.
- Documentacion muy escasa: no hay datos de arquitectura, contexto, entrenamiento ni benchmarks, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinacion: previsiblemente alto en un modelo de ~0,5B sin datos publicados de alineacion.
- Cobertura linguistica limitada a urdu e ingles; no hay soporte confirmado de castellano ni de otros idiomas.
- Longitud de contexto desconocida: no se debe asumir una ventana amplia para conversaciones multi-turno largas.
- Repositorio de archivo: este repo preserva enlaces y variantes antiguas; la model card remite al release actual (SadCan/Wasl-0.5B) para pesos Transformers y FP16 GGUF, por lo que conviene usar ese como fuente principal.
- Pocas senales de adopcion (586 descargas, 0 likes en el momento de la consulta): comunidad reducida y soporte limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SadCan/Wasl-0.5B-GGUF
- Modelo base: https://huggingface.co/SadCan/Wasl-0.5B
- GGUF FP16 del modelo base: https://huggingface.co/SadCan/Wasl-0.5B/blob/main/wasl-0.5b-f16.gguf
- Release GGUF original: https://huggingface.co/TalalCoder/Wasl-0.5B-GGUF/tree/c3ca4b40bd3b64e1edd2b07dc2bb5aa7e49c6dc5
- Comparativa de cuantizacion: https://github.com/TalalMajeed/wasl-0.5b/blob/main/submission/report/quant-results.json
