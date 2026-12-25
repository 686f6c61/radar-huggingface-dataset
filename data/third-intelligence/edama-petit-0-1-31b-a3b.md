# third-intelligence/edama-petit-0.1-31b-a3b

## Resumen

edama-petit-0.1-31b-a3b es un modelo de lenguaje de razonamiento entrenado desde cero por Third Intelligence (Kan Hatakeyama, Holy-fox y Atsushi Saito), centrado en japones e ingles. Emplea una arquitectura hibrida Mamba-2 + atencion + Mixture-of-Experts basada en la arquitectura NVIDIA Nemotron 3 Nano (`NemotronHForCausalLM`), con 31,2 mil millones de parametros totales y aproximadamente 3,2 mil millones activos por token.

El modelo se distribuye como vista previa de investigacion (research preview) bajo licencia Apache 2.0, con pesos en BF16 y formato safetensors. Su interes radica en combinar eficiencia computacional de los modelos MoE (solo ~10 % de los parametros activos por token) con capas Mamba-2 que reducen el coste de atencion en contextos largos, lo que permite desplegarlo en una unica GPU de 80 GB pese a sus 31,2B de parametros.

La ventana de contexto recomendada es de 64 000 tokens, aunque `max_position_embeddings` en `config.json` alcanza 262 144. El modelo esta orientado a generacion de texto, razonamiento con modo de pensamiento (etiquetas think) y llamada a funciones (tool calling), y no ha sido validado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE (NemotronHForCausalLM, 52 capas: 23 Mamba-2, 23 MoE, 6 atencion) |
| Parametros totales | 31.224.242.496 (~31,2B) |
| Parametros activos | ~3,2B por token (128 expertos enrutados + 1 compartido, 6 expertos activos por token) |
| Longitud de contexto | Recomendada 64K tokens (max_position_embeddings: 262.144) |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en BF16; compatibilidad con cuantizacion GGUF/AWQ/GPTQ no confirmada) |
| Idiomas soportados | Principalmente japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, algunos parametros pequenos en FP32) |

Datos adicionales de arquitectura: hidden size 2.688; tokenizer basado en CALM3-22B de CyberAgent con tokens especiales anadidos para tool calling; vocabulario de 65.280; tamano del repositorio 62,4 GB.

## Arquitectura y entrenamiento

Arquitectura hibrida que combina capas Mamba-2 (modelo de espacio de estados) con capas de atencion y capas MoE, siguiendo el diseno NVIDIA Nemotron 3 Nano (referencia arxiv:2405.21060). El bloque tiene 52 capas, hidden size 2.688, 128 expertos enrutados mas un experto compartido y 6 expertos activos por token. El tokenizer parte del de CyberAgent CALM3-22B (vocabulario 65.280) con tokens especiales para tool calling.

El entrenamiento se realizo desde cero sobre corpus publicos de japones e ingles seleccionados conforme a la legislacion japonesa. El post-entrenamiento incluye SFT y reinforcement learning (RL). Precision de inferencia: BF16 con algunos parametros pequenos en FP32.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think en el chat template); se puede desactivar con `enable_thinking=False`.
- Presupuesto de pensamiento controlado: 32.768 tokens; si no ha terminado, forzar cierre con etiquetas de cierre y dejar hasta 4.096 tokens de respuesta.
- Tool calling en formato OpenAI, con vLLM usando `--reasoning-parser nemotron_v3` y `--tool-call-parser qwen3_coder`, que devuelve `tool_calls`.
- Soporte de agentes y razonamiento multi-paso mediante tool calling.
- Contexto largo (64K recomendado; hasta 262K configurado, no validado).
- Capacidades multilingues limitadas a japones e ingles.
- No dispone de vision, audio ni modalidades adicionales.

## Casos de uso

- Atencion al cliente en japonés: el modelo cubre conversaciones multi-turno con hasta 64K tokens de contexto y responde en japones de forma nativa, adecuado para agentes conversacionales en mercados japoneses.
- Asistentes de codigo con tool calling: puede invocar funciones mediante el parser `qwen3_coder` para ejecutar herramientas como consultas de clima o APIs internas en un pipeline de desarrollo.
- Razonamiento matemático o lógico con presupuesto de pensamiento: el modo think y el limite de 32.768 tokens permiten resolver problemas complejos antes de dar una respuesta final.
- Extraccion y estructuración de información en documentos largos en japonés: la combinación Mamba-2 + contexto de 64K reduce el coste frente a transformers puros con atencion completa.
- Sistemas de agentes en investigación: apto para prototipado en entornos de laboratorio donde se necesita un modelo abierto Apache 2.0 con tool calling y razonamiento.
- Traducción japonés-inglés dentro de flujos de trabajo de agentes: cubre la pareja de idiomas principal del modelo de forma directa.
- Evaluación y benchmarking de arquitecturas híbridas Mamba-MoE: útil como referencia para comparar rendimiento y eficiencia en contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos BF16: ~62 GB (31,2B parametros × 2 bytes). Caben en una GPU de 80 GB, aunque solo dejan ~10 GB para KV cache y activaciones, lo que limita el contexto y las peticiones paralelas.
- GPU recomendada por el autor: NVIDIA B200 (178 GB) para evaluaciones; funciona en una sola GPU de 80 GB (A100/H100) con contexto reducido.
- Consumer GPU: no cabe en tarjetas de 24 GB (RTX 4090) en BF16 sin cuantización; no se han publicado cuantizaciones GGUF/4-bit.
- Despliegue: vLLM (configuración recomendada en la model card), transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Prompt de serve recomendado de vLLM:
  `vllm serve third-intelligence/edama-petit-0.1-31b-a3b --max-model-len 65536 --reasoning-parser nemotron_v3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`
- Hyperparametros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 20, presence_penalty 0.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b | 31,2B | ~3,2B | 64K recomendado (262K max) | Apache 2.0 | Ja, En | Hugging Face, vLLM |
| NVIDIA Nemotron 3 Nano (arquitectura de referencia) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible en esta informacion |
| CyberAgent CALM3-22B (tokenizer de referencia) | 22B | No disponible | No disponible | No disponible | Ja, En | No disponible en esta informacion |
| Otros MoE abiertos tipo Qwen3-30B-A3B | 30B aprox. | ~3B | 128K aprox. | Apache 2.0 | Multilingue | Hugging Face |

Nota: los datos de los modelos comparables no han sido verificados en la informacion proporcionada y se listan solo como referencia de categoría.

## Limitaciones y advertencias

- No es apto para producción: es un research preview sin validación para decisiones que afecten a salud, seguridad, derechos o finanzas.
- Contexto estable comprobado solo hasta ~64K tokens; ventanas mayores no están soportadas en esta versión pese a `max_position_embeddings` de 262.144.
- Con problemas difíciles el modelo puede seguir generando razonamiento sin cerrar el bloque think; se recomienda forzar el cierre a los 32.768 tokens y dejar 4.096 tokens para la respuesta.
- Tool calling no fiable en ocasiones: el modelo puede responder en texto plano en vez de emitir `tool_calls`; hay que comprobar y dar `description` a todas las funciones.
- Idiomas limitados a japonés e inglés; no se ha documentado cobertura multilingüe amplia.
- Riesgo de alucinación inherente a modelos de razonamiento entrenados con RL, sin datos publicados de mitigación.
- Sesgos: no disponibles en la model card.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de "research preview" limitan recomendaciones de producción.
- Tamaño de repo de 62,4 GB; requiere almacenamiento y ancho de banda considerables.
- No se han publicado benchmarks; la comparación con alternativas es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Paper de referencia Nemotron 3 / arquitectura: arxiv:2405.21060 (mencionado en tags)
- Paper de referencia adicional: arxiv:2512.20848 (mencionado en tags)
- Tokenizer de referencia CALM3-22B: CyberAgent (no se proporciona URL directa en la información disponible)
- Repositorio vLLM: no se proporciona URL directa en la información disponible
