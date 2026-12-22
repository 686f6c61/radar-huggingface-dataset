# third-intelligence/edama-petit-0.1-31b-a3b

## Resumen

edama-petit-0.1-31b-a3b es un modelo de lenguaje de razonamiento entrenado desde cero por Third Intelligence (Kan Hatakeyama, Holy-fox y Atsushi Saito), con foco en japones e ingles. Se trata de un Mixture-of-Experts hibrido que combina Mamba-2, atencion y capas MoE siguiendo la arquitectura NVIDIA Nemotron 3 Nano (`NemotronHForCausalLM`). Cuenta con 31,2 mil millones de parametros totales y aproximadamente 3,2 mil millones activos por token, lo que reduce de forma notable el coste computacional por token frente a un modelo denso del mismo tamano.

El modelo se publica como research preview en diciembre de 2026 bajo licencia Apache 2.0, con pesos en BF16 y un repositorio de 62,4 GB. Su interes radica en que es un entrenamiento desde cero en japones e ingles con post-entrenamiento via SFT y RL, y en que expone un modo de razonamiento con presupuesto de tokens, soporte de tool calling en formato OpenAI y una ventana de contexto recomendada de 64K tokens (aunque `max_position_embeddings` es 262.144).

Al ser un research preview, el propio autor advierte que no ha sido validado para uso en produccion ni para decisiones que afecten a salud, seguridad, derechos o finanzas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE (NemotronHForCausalLM) |
| Parametros totales | 31,2B |
| Parametros activos | ~3,2B por token |
| Longitud de contexto | 262.144 en config; 64K recomendados y validados |
| Tipos de cuantizacion | BF16 (algunos parametros pequenos en FP32); no se documentan otras |
| Idiomas soportados | Japones e ingles principalmente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Datos adicionales de arquitectura: 52 capas (23 Mamba-2, 23 MoE, 6 de atencion), 128 expertos enrutados mas 1 experto compartido, 6 expertos enrutados activos por token, hidden size 2.688 y vocabulario de 65.280 tokens basado en el tokenizer de CyberAgent CALM3-22B con tokens especiales anadidos para tool calling.

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con capas Mamba-2 (state space model) alternadas con capas MoE y un pequeno numero de capas de atencion completa (6 de 52). El enrutado MoE activa 6 de 128 expertos enrutados por token, ademas de un experto compartido, lo que da los ~3,2B parametros activos. Este diseno busca combinar la eficiencia de Mamba-2 en secuencias largas con la capacidad expresiva de la atencion y la escalabilidad del MoE.

El entrenamiento se realizo desde cero sobre corpus publicos en japones e ingles seleccionados conforme a la legislacion japonesa. El post-entrenamiento incluye supervised fine-tuning (SFT) y reinforcement learning (RL). El tokenizer deriva de CALM3-22B con tokens especiales para tool calling. No se detallan el numero exacto de tokens de pre-entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto mediante etiquetas think.
- Presupuesto de razonamiento configurable: se recomienda limitar el thinking a 32.768 tokens y forzar el cierre con `\n\n\n` para que el modelo emita respuesta final (hasta 4.096 tokens adicionales).
- Tool calling / function calling en formato OpenAI, con soporte en vLLM mediante `--enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Razonamiento multi-paso y uso en agentes, segun el diseno de research preview orientado a "Models and Agents".
- Capacidades multilingues centradas en japones e ingles.
- Modo sin razonamiento mediante `enable_thinking=False` en los argumentos del chat template.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente en japones e ingles: con 64K tokens de contexto validados y modo de pensamiento desactivable, el modelo puede gestionar conversaciones multi-turno con historial extenso y responder sin el coste adicional del razonamiento cuando no se necesita.
- Agentes con tool calling: integrado en vLLM con parser de tool calls, puede encadenar llamadas a funciones (por ejemplo, consulta de clima, APIs internas) y devolver resultados estructurados en `tool_calls`, adecuado para prototipos de agentes.
- Evaluacion de investigacion en modelos hibridos Mamba-2/MoE: al ser un research preview entrenado desde cero con foco en japones, sirve para estudiar el comportamiento de arquitecturas hibridas en idiomas no ingleses.
- Generacion de codigo asistida con razonamiento: el modo think permite resolver problemas de programacion paso a paso antes de emitir codigo, util en entornos de desarrollo con presupuesto de tokens controlado.
- Procesamiento de documentos largos en japones: la ventana de 64K tokens permite resumir o extraer informacion de contratos, informes o articulos extensos en japones.
- Clasificacion y analisis de texto con razonamiento acotado: usando `enable_thinking=False` se obtiene una respuesta directa de bajo coste para tareas de etiquetado o extraccion donde no se requiere cadena de pensamiento.
- Prototipado de asistentes bilingues ja/en: el modelo cubre ambos idiomas de forma nativa y puede servir como base para asistentes conversacionales en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las evaluaciones se realizaron en una NVIDIA B200 (178 GB) por modelo, sin mensaje de sistema, pero no incluye tablas de resultados numericos.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 62 GB para los pesos (31,2B x 2 bytes).
- Cabe en una GPU de 80 GB (por ejemplo A100 80GB o H100 80GB), pero solo quedan unos 10 GB para KV cache y activaciones, lo que limita la longitud de contexto y el numero de peticiones en paralelo.
- GPU recomendadas: NVIDIA B200 (178 GB), usada por el autor para todas las evaluaciones; H100 80GB o A100 80GB con contexto reducido.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; no se documentan cuantizaciones GGUF ni versiones de menor precision en la informacion disponible.
- Despliegue: vLLM (`vllm serve` con `--max-model-len 65536`, `--reasoning-parser nemotron_v3`, `--enable-auto-tool-choice --tool-call-parser qwen3_coder`); compatible con transformers via `NemotronHForCausalLM`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. Como referencia estructural, el modelo sigue la arquitectura NVIDIA Nemotron 3 Nano, que seria el comparable directo en diseno (hibrido Mamba-2/atencion/MoE), pero no se aportan cifras de parametros, contexto ni benchmarks de ese modelo en la informacion disponible para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| edama-petit-0.1-31b-a3b | 31,2B totales / ~3,2B activos | 64K recomendados (262.144 en config) | Apache 2.0 | Hugging Face, research preview |
| NVIDIA Nemotron 3 Nano | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Research preview: no validado para produccion; el autor desaconseja su uso en decisiones que afecten a salud, seguridad, derechos o finanzas.
- Riesgo de alucinacion no cuantificado; no se publican benchmarks que permitan estimarlo.
- En problemas dificiles el modelo puede seguir razonando sin cerrar el bloque de pensamiento; se recomienda truncar a 32.768 tokens y forzar el cierre.
- En tool calling el modelo a veces responde en texto plano en lugar de emitir `tool_calls`; se recomienda comprobar `msg.tool_calls` y proporcionar siempre `description` en cada funcion.
- Contexto: aunque `max_position_embeddings` es 262.144, solo se ha verificado calidad y estabilidad hasta ~64K tokens; contextos mayores no estan soportados en esta preview.
- Idiomas: cobertura principal japones e ingles; el rendimiento en otros idiomas no esta documentado.
- El chat template anade un mensaje de sistema por defecto ("You are edama, a language model developed by Third Intelligence.") si no se proporciona uno; los resultados y la longitud del razonamiento pueden variar considerablemente segun el mensaje de sistema.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero la condicion de research preview limita su idoneidad para produccion.
- No se documentan cuantizaciones alternativas (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en hardware de menor VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Paper de referencia de la arquitectura Nemotron 3 Nano (arxiv:2512.20848): https://arxiv.org/abs/2512.20848
- Paper de referencia Mamba-2 (arxiv:2405.21060): https://arxiv.org/abs/2405.21060
