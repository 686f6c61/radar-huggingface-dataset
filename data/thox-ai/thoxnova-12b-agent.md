# Thox-ai/ThoxNova-12B-Agent

## Resumen

ThoxNova-12B-Agent es un ajuste fino (fine-tune) mediante LoRA de rango 8 sobre el modelo google/gemma-4-12b-it, desarrollado por Thox-ai (THOX.ai) y orientado a cargas de trabajo de agentes con capacidad de tool calling. El repositorio público incluye tanto el adaptador LoRA en safetensors como dos builds GGUF listos para ejecutar (Q4_K_M de 7,38 GB y Q5_K_M de 8,55 GB), lo que permite desplegarlo sin necesidad de fusionar pesos manualmente.

El modelo cuenta con 11.907.350.576 parámetros totales y una licencia declarada Apache-2.0 sobre el adaptador y las adiciones de THOX, aunque el modelo base (Gemma-4-12B-IT) mantiene sus propios términos de licencia enlazados en la model card. Está pensado para despliegue local-first y en el borde (edge), con soporte declarado únicamente para inglés.

Su relevancia radica en la combinación de un adaptador ligero con builds GGUF empaquetados y disponibilidad inmediata en Ollama, lo que reduce la fricción de despliegue para flujos de agentes que necesitan llamadas a herramientas sobre hardware modesto. No se han publicado datos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base google/gemma-4-12b-it); ajuste mediante LoRA de rango 8 |
| Parametros totales | 11.907.350.576 (12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M incluidos; el adaptador LoRA en safetensors permite otras cuantizaciones al fusionar con el base |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 declarada para el adaptador y adiciones de THOX; el modelo base se rige por la licencia de Gemma-4 (enlace en la model card) |
| Formato de pesos | Safetensors (adaptador LoRA), GGUF (Q4_K_M, Q5_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre Gemma-4-12B-IT. La arquitectura subyacente es la del transformer del modelo base de Google, sobre el que THOX ha realizado un ajuste supervisado (SFT) orientado a tool calling y comportamiento de agente. La model card distingue dos capas de personalidad (persona overlay): la variante Agent de este repositorio y la variante Core publicada por separado con un overlay distinto, compartiendo el mismo adaptador de THOX.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El adaptador pesa 131.234.472 bytes y las conversiones a GGUF fueron realizadas por THOX. El template de chat utilizado es el de Gemma (`<start_of_turn>user ... <end_of_turn>` / `<start_of_turn>model`).

## Capacidades

- Generación de texto conversacional en inglés sobre la base de Gemma-4-12B-IT.
- Tool calling / function calling, eje central del ajuste fino para cargas de agente.
- Comportamiento orientado a agentes y razonamiento multi-paso, según la postura declarada del ajuste ("agent workloads").
- Despliegue local-first y en el borde gracias a los builds GGUF empaquetados.
- Dos rutas de carga: adaptador PEFT con Transformers o GGUF con Ollama / llama.cpp.
- Capacidades multimodales, de visión o de audio: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Agentes de automatización de tareas locales: el ajuste a tool calling permite orquestar llamadas a funciones sobre APIs internas en despliegues on-premise, aprovechando el build Q4_K_M en hardware de consumo.
- Asistentes de desarrollo integrados en el IDE: el modelo puede emitir llamadas a herramientas (ejecutar tests, consultar repositorios) dentro de pipelines de CI/CD, con el adaptador cargado vía PEFT sobre el base.
- Automatización de atención al cliente en inglés: conversaciones multi-turno con invocación de herramientas para consultar estado de pedidos o sistemas de ticketing, siempre que el contexto disponible del base sea suficiente (longitud de contexto no confirmada).
- Despliegue en el borde (edge computing): los builds GGUF de 7,38 GB y 8,55 GB permiten ejecutar el modelo en dispositivos con recursos limitados mediante Ollama o llama.cpp.
- Prototipado rápido de flujos agénticos: la disponibilidad en Ollama (`ollama run Thox-ai/thoxnova-12b-agent`) reduce el tiempo de puesta en marcha para validar arquitecturas de agentes antes de invertir en modelos mayores.
- Investigación sobre fine-tuning de agentes: al publicarse el adaptador LoRA junto al base, sirve como referencia reproducible para estudiar el efecto de un ajuste de rango 8 en tool calling sobre Gemma-4-12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB para el build Q4_K_M (7,38 GB de pesos más overhead de contexto y KV cache); aproximadamente 9,5-11 GB para Q5_K_M (8,55 GB).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para ejecutar con holgura en Q5_K_M; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) suficientes para Q4_K_M; A100/H100 para despliegues con mayor concurrencia o contextos largos.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más de VRAM para Q4_K_M; se requiere al menos 10-12 GB para Q5_K_M con contexto moderado.
- Opciones de despliegue: Ollama (`Thox-ai/thoxnova-12b-agent`), llama.cpp (`llama-cli`), y Transformers + PEFT para el adaptador sobre el base. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThoxNova-12B-Agent | 12B | No disponible | LoRA safetensors, GGUF Q4_K_M/Q5_K_M | Apache-2.0 (adaptador) + licencia Gemma-4 (base) | Ajuste específico para tool calling y agentes |
| google/gemma-4-12b-it (base) | 12B | No disponible | Safetensors | Licencia Gemma-4 | Modelo base sin ajuste de agente |
| ThoxNova-12B-Core | 12B | No disponible | LoRA safetensors, GGUF | Apache-2.0 (adaptador) + licencia Gemma-4 (base) | Mismo adaptador con overlay de persona distinto |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Soporte de idioma limitado al inglés; no se declara multilingüismo.
- Longitud de contexto no especificada; conviene verificar en el modelo base antes de diseñar flujos con ventanas largas.
- Riesgo de alucinación inherente a los modelos de lenguaje; el ajuste a tool calling no elimina la posibilidad de invocar herramientas con argumentos incorrectos.
- La licencia Apache-2.0 se declara sobre el adaptador y las adiciones de THOX, pero el modelo base Gemma-4-12B-IT mantiene sus propios términos de licencia (enlazados en la model card); es necesario revisarlos para uso comercial y redistribución, conservando LICENSE/NOTICE upstream.
- La model card incluye notas del fundador sobre ausencia de restricciones artificiales, lo que implica que no se han aplicado filtros de seguridad adicionales más allá de los del modelo base; el despliegue en producción debe incorporar sus propias salvaguardas.
- El repositorio tiene un número reducido de descargas (512) y likes (1), por lo que la validación comunitaria es escasa.
- Requiere builds de llama.cpp u Ollama compatibles con la familia del modelo base.
- No se han publicado benchmarks que permitan validar la calidad del ajuste frente al base.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxNova-12B-Agent
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Licencia Gemma-4: https://ai.google.dev/gemma/docs/gemma_4_license
- Ollama: `ollama run Thox-ai/thoxnova-12b-agent`
- Variante Core (mismo adaptador, overlay distinto): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
