# SZLHOLDINGS/brain-navigator-r2-GGUF

## Resumen

brain-navigator-r2-GGUF es un artefacto cuantizado en formato GGUF del modelo SZLHOLDINGS/brain-navigator-r2, publicado por SZLHOLDINGS. Se trata de una cuantizacion Q4_K_M (4 bits, K-quant medium) generada el 2 de diciembre de 2026 en un cluster de GPU A6000 dentro de la campana interna denominada "estate acceleration campaign 1". El objetivo del artefacto es ofrecer una version ligera y directamente ejecutable en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).

El modelo subyacente cuenta con 752.393.024 parametros (aproximadamente 752 millones), lo que lo situa en la categoria de modelos pequenos de generacion de texto, aptos para ejecucion local en hardware de consumo. El repositorio ocupa 0,5 GB, coherente con un peso cuantizado a 4 bits de un modelo de ese tamano. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que permite desplegar un modelo conversacional de ~752M en entornos con recursos limitados, con compatibilidad directa con el ecosistema llama.cpp y servidores compatibles con la API de OpenAI. No obstante, la propia model card advierte de que no se ha publicado ninguna evaluacion por cuantizacion, por lo que las afirmaciones de calidad deben validarse en el caso de uso concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 (~752M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`, pero no se confirma como contexto maximo del modelo) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base (transformer, MoE, SSM o hibrida) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) o innovaciones tecnicas. La model card no incluye ningun detalle al respecto y se limita a describir el proceso de cuantizacion.

El unico dato tecnico relevante es el proceso de cuantizacion: Q4_K_M, el punto estandar de equilibrio calidad/tamano en el ecosistema llama.cpp, que reduce el tamano aproximadamente 4 veces respecto a fp16 a cambio de una pequena perdida de precision. La cuantizacion se realizo sobre el adaptador fuente SZLHOLDINGS/brain-navigator-r2 en un cluster de A6000.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Compatibilidad con endpoints OpenAI: el ejemplo de la model card expone `/v1` mediante `llama-server`, lo que permite integrarlo con clientes compatibles con OpenAI.
- Ejecucion en llama.cpp y runtimes GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se listan idiomas soportados.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil o estacion de trabajo mediante llama.cpp u Ollama y servir respuestas conversacionales a traves de una API compatible con OpenAI, sin depender de servicios en la nube.
- Prototipado rapido de aplicaciones de chat: al exponer `/v1` con `llama-server`, se puede conectar directamente a frameworks que esperan la API de OpenAI para validar flujos de producto antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: con ~752M de parametros y cuantizacion Q4_K_M, cabe en GPU de consumo y en CPU, lo que lo hace adecuado para edge computing o entornos sin GPU dedicada.
- Generacion de texto en pipelines internos: integrable en scripts o servicios que necesiten completar texto o mantener conversaciones multi-turno con baja huella de memoria.
- Evaluacion comparativa de cuantizaciones: sirve como artefacto de referencia para medir la perdida de calidad de Q4_K_M frente al adaptador fuente en las puertas de evaluacion propias del equipo.
- Educacion e investigacion: modelo pequeno y ligero para experimentar con tecnicas de inferencia local, ajuste de parametros de llama.cpp y comparativas de runtimes GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe un "eval receipt" por cuantizacion para este artefacto y recomienda evaluar el modelo cuantizado frente al adaptador fuente en las puertas de evaluacion propias antes de hacer afirmaciones de calidad para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,5 GB, por lo que la huella de pesos en Q4_K_M es de aproximadamente 0,5 GB; con overhead de contexto y runtime, el consumo real sera algo mayor (dependiente de la longitud de contexto configurada).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos ~2 GB de VRAM libre deberia poder cargar el modelo.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (e incluso integradas) puede ejecutarlo; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm y cualquier runtime compatible con GGUF; expone API compatible con OpenAI en `/v1`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables identificados en la informacion proporcionada. La model card no menciona alternativas ni resultados que permitan una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| brain-navigator-r2-GGUF | ~752M | no disponible | apache-2.0 | GGUF (Q4_K_M) | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay evaluacion publicada del artefacto cuantizado: la model card advierte de que no existe un "eval receipt" por cuantizacion y recomienda validar contra el adaptador fuente antes de cualquier afirmacion de calidad.
- Perdida de precision por cuantizacion: Q4_K_M reduce el tamano ~4x respecto a fp16 a cambio de un margen de precision; para casos criticos en exactitud se recomienda usar el adaptador fuente.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de ~752M, cabe esperar limitaciones propias de su escala, aunque no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: no se especifican ni la longitud maxima de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la licencia se hereda del banner original sin cambios.
- Caveat de produccion: el modelo se distribuye como artefacto de cuantizacion sin garantias de rendimiento; la documentacion recomienda explicitamente no fabricar resultados de evaluacion ("estate doctrine forbids manufacturing green").

## Enlaces

- Hugging Face (artefacto GGUF): https://huggingface.co/SZLHOLDINGS/brain-navigator-r2-GGUF
- Adaptador fuente: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2
- Repositorio fuente: https://github.com/szl-holdings/szl-forge
- Ledger de receipts (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Receipts del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
