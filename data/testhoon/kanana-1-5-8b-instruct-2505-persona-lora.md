# testhoon/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

Kanana-1.5-8B-Instruct-2505-Persona-LORA es un ajuste fino (LoRA) del modelo Kanana-1.5-8B-Instruct-2505, desarrollado originalmente por Kakao Corp. El adaptador ha sido publicado por el usuario testhoon en Hugging Face, aparentemente orientado a dotar al modelo base de un comportamiento de "persona" concreto, aunque la model card no documenta el dataset ni los objetivos exactos del entrenamiento. Se distribuye como un repositorio de pequeño tamano (0,1 GB), lo que confirma que se trata de pesos de adaptador y no de un modelo completo.

El modelo base Kanana-1.5-8B-Instruct-2505 es un transformer de 8.000 millones de parametros orientado a generacion de texto e instrucciones, disenado por Kakao Corp como parte de la familia Kanana, con enfasis en coreano e ingles. Esta variante concreta hereda la arquitectura y capacidades del modelo original, pero anade una capa de adaptacion de bajo rango entrenada con Unsloth y la libreria TRL, lo que permite cargarla sobre el modelo base sin duplicar los pesos completos.

La relevancia de esta ficha es limitada pero ilustrativa: muestra el flujo tipico de personalizacion ligera de un LLM open source mediante LoRA, con licencia Apache 2.0 y compatibilidad con text-generation-inference. No obstante, la ausencia de documentacion tecnica, benchmarks y datos de entrenamiento hace que deba tratarse como un experimento comunitario y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Kanana-1.5-8B-Instruct-2505) con adaptador LoRA |
| Parametros totales | 8.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion pero no se documenta aqui) |
| Idiomas soportados | en (segun la model card); el modelo base soporta coreano e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA entrenado sobre kakaocorp/kanana-1.5-8b-instruct-2505. El modelo base es un transformer decoder-only de 8.000 millones de parametros con atencion causal estandar, optimizado para instrucciones y conversacion. El adaptador se entreno con Unsloth, una libreria que acelera el ajuste fino mediante kernels optimizados y reduccion de memoria, combinada con TRL para el pipeline de entrenamiento supervisado.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni la configuracion del LoRA (rango, alpha, modulos objetivo). Tampoco se documenta si el ajuste se realizo sobre datos de "persona" sinteticos o reales. Esta ausencia de informacion impide evaluar la calidad y generalizacion del adaptador, y limita su reproducibilidad.

## Capacidades

- Generacion de texto e instrucciones heredadas del modelo base Kanana-1.5-8B-Instruct.
- Ajuste de estilo o "persona" conversacional, presumiblemente el objetivo del adaptador, aunque no se detalla en la model card.
- Soporte multilingue limitado a ingles segun la etiqueta de idioma del repositorio; el modelo base cubre coreano e ingles.
- Compatibilidad con text-generation-inference (tag incluido en el repositorio).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta ninguna capacidad especial adicional (thinking mode, decodificacion especulativa, etc.).

## Casos de uso

- Prototipado de asistentes conversacionales con personalidad definida: el adaptador puede cargarse sobre el modelo base para experimentar con estilos de respuesta concretos en entornos de investigacion o demos.
- Evaluacion de tecnicas de ajuste fino con LoRA: sirve como ejemplo practico de un pipeline Unsloth + TRL para desarrolladores que quieran replicar el flujo con sus propios datos.
- Chatbot de dominio acotado en ingles: al heredar las capacidades del modelo base, puede emplearse en conversaciones multi-turno de proposito general, siempre que se valide su comportamiento.
- Generacion de texto creativo con tono controlado: util para pruebas de redaccion con una voz o persona especifica, comparando con el modelo base sin adaptador.
- Base para experimentos de alineacion y estilo: investigadores pueden partir de este adaptador para estudiar como un LoRA de bajo rango modifica el comportamiento del modelo original.
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador de 0,1 GB, puede combinarse con el modelo base cuantizado para pruebas en GPU de consumo, aunque el rendimiento no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base de 8.000 millones de parametros requiere aproximadamente 16 GB en FP16, 8-10 GB en cuantizacion de 8 bits y 5-6 GB en 4 bits (estimaciones estandar para modelos de este tamano, no confirmadas en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, serian adecuadas A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: probablemente si, con cuantizacion de 4 u 8 bits, en tarjetas con 8 GB o mas de VRAM, aunque no se documenta.
- Opciones de despliegue: text-generation-inference (tag del repositorio), transformers; llama.cpp, Ollama o vLLM no se mencionan, aunque el modelo base podria convertirse a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| testhoon/kanana-1.5-8b-instruct-2505-Persona-LORA | 8.000 M (base) + LoRA | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| kakaocorp/kanana-1.5-8b-instruct-2505 | 8.000 M | no disponible | no disponible | Hugging Face (modelo base) |
| Llama 3.1 8B Instruct | 8.000 M | 128.000 tokens | Llama 3.1 Community License | Hugging Face, ampliamente adoptado |
| Mistral 7B Instruct | 7.000 M | 32.000 tokens | Apache 2.0 | Hugging Face, ampliamente adoptado |

El adaptador carece de benchmarks publicos que permitan una comparacion cuantitativa con estas alternativas; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos, calidad y riesgo de alucinacion.
- Riesgo de sobreajuste a la "persona" objetivo, con posible degradacion de capacidades generales del modelo base.
- Idioma declarado unicamente ingles; el soporte de coreano del modelo base no se garantiza tras el ajuste.
- Longitud de contexto no documentada; no debe asumirse la del modelo base sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de calidad.
- No apto para produccion sin una evaluacion exhaustiva previa y sin datos de entrenamiento verificables.
- La fecha de creacion del repositorio (2026-12-09) y la falta de pipeline declarado anaden incertidumbre sobre su mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/testhoon/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
