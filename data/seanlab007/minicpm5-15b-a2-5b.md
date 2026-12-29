# seanlab007/MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso perteneciente a la serie MiniCPM5, desarrollado por OpenBMB y publicado en el repositorio de Hugging Face por el usuario seanlab007. El modelo combina 15.000 millones de parametros totales con aproximadamente 2.500 millones de parametros activos por token, lo que lo situa en la categoria de modelos de alta densidad de capacidad disenados para inferencia en dispositivo (telefonos y PC).

La propuesta principal es ofrecer capacidades de agente de trabajo general y de agente de programacion directamente en local, sin enviar datos privados a la nube, con soporte de contextos largos, tool calling y razonamiento matematico de nivel de medalla de oro en olimpiadas (certificacion oficial en CMO 2026 con 123/126 y 32 puntos en autoevaluacion de IMO 2026, por encima del corte de oro de 29).

El modelo es relevante ahora porque demuestra que un MoE de menos de 20.000 millones de parametros totales puede superar en capacidad global a alternativas como Qwen3.6-35B-A3B con menos de la mitad de parametros totales, y porque introduce entrenamiento nativo de prefetch-routing sobre LES 1.0 que mejora la precision de prediccion de expertos en torno a un 11 %, lo que se traduce en velocidades de decodificacion de 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (minicpm5_moe) |
| Parametros totales | 15B (segun nomenclatura del modelo) |
| Parametros activos | Aproximadamente 2.5B (MoE) |
| Longitud de contexto | No disponible (etiquetado como long-context) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Nota: el tamano del repositorio es de 30 GB; el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura de transformer con capas de Mixture-of-Experts dispersas, con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token. Sobre la base de LES 1.0, el modelo introduce un entrenamiento nativo de prefetch-routing que mejora la precision de prediccion de expertos en un promedio de aproximadamente un 11 %, lo que facilita la precarga de expertos en memoria y reduce las latencias de inferencia en dispositivo.

El entrenamiento se apoya en un conjunto de datasets publicados por OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT de agente y de RL sugiere fases de ajuste supervisado orientado a agentes y de aprendizaje por refuerzo, aunque el numero exacto de tokens de entrenamiento, la composicion detallada del dataset y los metodos concretos de alineacion (RLHF, DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion oficial de medalla de oro en CMO 2026 (123/126) y 32 puntos en autoevaluacion de IMO 2026 (corte de oro: 29).
- Capacidades de agente de proposito general y de agente de programacion (coding-agent).
- Soporte de tool calling y function calling.
- Compatibilidad con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Contexto largo (etiquetado como long-context; longitud exacta no disponible).
- Razonamiento multi-paso orientado a tareas de agente.
- Inferencia en dispositivo (on-device) con datos privados que permanecen en local.
- Capacidades de prefetch de expertos para acelerar la decodificacion en hardware de consumo.

## Casos de uso

- Agente de programacion local: integrable en arneses como Claude Code o Codex para asistir en edicion de codigo, generacion de parches y refactorizacion directamente en el portatil del desarrollador, manteniendo el codigo privado en local.
- Asistente de trabajo en dispositivo movil: con 30 tokens/s y unos 3 GB de memoria en iPhone 18 Pro Max, permite conversaciones multi-turno y tareas de agente en telefono sin conexion a servicios en la nube.
- Razonamiento matematico asistido: resolucion de problemas de competicion y explicaciones paso a paso, aprovechando su nivel IMO/CMO de medalla de oro.
- Automatizacion de tareas con tool calling: orquestacion de llamadas a funciones y APIs en flujos de agente multi-paso para automatizar tareas de oficina y gestion.
- Procesamiento de documentos extensos: el etiquetado long-context permite resumir y consultar contratos, informes o articulos largos en local.
- Atencion al cliente en local: gestion de conversaciones en ingles y chino con datos sensibles que no salen del dispositivo, cumpliendo requisitos de privacidad.
- Prototipado de agentes en PC: ejecucion en portatiles con GPU de consumo para iterar rapido sobre flujos de agente sin costes de API.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa |
|---|---|---|
| AA-Index | 11 | Primero entre modelos de menos de 20B segun el autor |
| Capacidad global vs Qwen3.6-35B-A3B | Superior segun el autor | Con menos de la mitad de parametros totales |
| CMO 2026 (finales) | 123/126 | Medalla de oro oficial |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de oro (29) |
| Velocidad de decodificacion (iPhone 18 Pro Max, sin limite de memoria) | 52 tokens/s | No disponible comparativa |
| Velocidad de decodificacion (iPhone 18 Pro Max, ~3 GB de memoria) | 30 tokens/s | No disponible comparativa |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor reporta unos 3 GB de uso de memoria en iPhone 18 Pro Max con decodificacion a 30 tokens/s, y 52 tokens/s sin restricciones de memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: si, segun el diseno on-device y el uso reportado de ~3 GB; no se detallan modelos concretos de GPU.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con endpoints; compatibilidad con arneses de agente Codex, Claude Code, DeepSeek Harness y WorkBuddy. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria; 30 tokens/s con ~3 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | ~2.5B | No disponible (long-context) | AA-Index 11; superior a Qwen3.6-35B-A3B en capacidad global segun el autor | Apache 2.0 | Hugging Face (seanlab007) |
| Qwen3.6-35B-A3B | 35B | 3B | No disponible | Inferior en capacidad global segun el autor | No disponible | No disponible |
| Qwen3.5-35B-A3B | 35B | 3B | No disponible | Comparado en radar de capacidades del autor | No disponible | No disponible |
| Gemma-4-26B-A4B-it | 26B | 4B | No disponible | Comparado en radar de capacidades del autor | No disponible | No disponible |
| LFM2.5-24B-A2B | 24B | 2B | No disponible | Comparado en radar de capacidades del autor | No disponible | No disponible |
| Nemotron-Lightning-30B-A3B | 30B | 3B | No disponible | Comparado en radar de capacidades del autor | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Sesgos conocidos no documentados en la informacion disponible.
- Riesgo de alucinacion inherente a modelos generativos; no se reportan tasas de alucinacion.
- Las afirmaciones de superioridad frente a Qwen3.6-35B-A3B y el primer puesto en AA-Index proceden del autor; no hay verificacion independiente en la informacion disponible.
- La longitud exacta de contexto no se especifica; aunque se etiqueta como long-context, no se debe asumir un valor concreto.
- La licencia Apache 2.0 permite uso comercial, pero es recomendable verificar los terminos de los datasets de entrenamiento (UltraData, Ultra-FineWeb) para cumplimiento.
- El recuento de parametros no esta verificado; el tamano del repositorio (30 GB) no debe usarse para inferir requisitos de VRAM.
- La puntuacion en IMO 2026 es una autoevaluacion del autor, no una certificacion oficial como en CMO 2026.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/seanlab007/MiniCPM5-15B-A2.5B
- Model card original (OpenBMB): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- GitHub Repo: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Paper adicional (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
