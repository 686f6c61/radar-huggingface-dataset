# third-intelligence/edama-petit-0.1-31b-a3b

## Resumen

edama-petit-0.1-31b-a3b es un modelo de lenguaje de razonamiento entrenado desde cero por Third Intelligence (Kan Hatakeyama, Holy-fox y Atsushi Saito), con foco en japones e ingles. Se trata de un Mixture-of-Experts hibrido que combina capas Mamba-2, capas de atencion y capas MoE, siguiendo la arquitectura NVIDIA Nemotron 3 Nano (`NemotronHForCausalLM`). Cuenta con 31.2B parametros totales y aproximadamente 3.2B activos por token.

El modelo se publica como research preview en diciembre de 2026 bajo licencia Apache 2.0, con pesos en BF16 y un tamano de repositorio de 62.5 GB. Su interes radica en ser un entrenamiento desde cero en un stack hibrido Mamba-2/MoE, una alternativa a las arquitecturas transformer densas que reduce el coste de inferencia al activar solo una fraccion de los parametros, manteniendo una ventana de contexto recomendada de 64K tokens.

El modelo incluye modo de razonamiento con etiquetas think, soporte de tool calling en formato OpenAI y una plantilla de chat con presupuesto de pensamiento configurable. No obstante, el propio autor advierte de que no ha sido validado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE (`NemotronHForCausalLM`) |
| Parametros totales | 31.224.242.496 (31.2B) |
| Parametros activos | Aproximadamente 3.2B por token |
| Longitud de contexto | 262.144 en `config.json`; 64K recomendados y verificados |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16, algunos parametros pequenos en FP32) |
| Idiomas soportados | Japones e ingles principalmente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de arquitectura: 52 capas (23 Mamba-2, 23 MoE, 6 de atencion), 128 expertos enrutados mas 1 experto compartido, 6 expertos enrutados activos por token, hidden size de 2.688 y vocabulario de 65.280 tokens basado en el tokenizer de CALM3-22B de CyberAgent con tokens especiales anadidos para tool calling.

## Arquitectura y entrenamiento

La arquitectura es un hibrido Mamba-2 / atencion / MoE basado en el diseno de NVIDIA Nemotron 3 Nano. Las capas Mamba-2 aportan estado recurrente eficiente para secuencias largas, las capas de atencion (6 de 52) cubren la interaccion global y las capas MoE (23 de 52) escalan la capacidad del modelo con un coste de computo reducido: de 31.2B parametros totales solo se activan unos 3.2B por token, con 6 de los 128 expertos enrutados mas el experto compartido.

El preentrenamiento se realizo desde cero sobre corpus publicos principalmente en japones e ingles, seleccionados conforme a la legislacion japonesa. El postentrenamiento combino supervised fine-tuning (SFT) y reinforcement learning (RL). El tokenizer deriva del de CyberAgent CALM3-22B con tokens especiales para tool calling. La model card referencia dos articulos de arXiv: uno asociado al modelo (2512.20848) y otro correspondiente a la arquitectura base (2405.21060).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo de pensamiento (etiquetas think) activado por defecto en la plantilla de chat.
- Tool calling / function calling en formato OpenAI, con soporte en vLLM mediante `--enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Razonamiento con presupuesto de pensamiento configurable: se recomienda limitar a 32.768 tokens y forzar el cierre del bloque de razonamiento con `\n\n\n` si no ha terminado, dejando 4.096 tokens para la respuesta.
- Capacidad de desactivar el razonamiento mediante `enable_thinking=False` en la plantilla de chat.
- Multilinguee limitado a japones e ingles.
- Integracion con servidores compatibles con la API de OpenAI (endpoints compatibles indicados en los tags del Hub).
- No se declaran capacidades de vision, audio ni generacion de codigo especializada mas alla del tool calling.

## Casos de uso

- Atencion al cliente en japones e ingles: el modelo gestiona conversaciones multi-turno con hasta 64K tokens de contexto, suficiente para historiales largos y documentacion de producto, y su modo de razonamiento permite resolver consultas ambiguas antes de responder.
- Agentes con tool calling: con el parser `qwen3_coder` de vLLM, el modelo devuelve `tool_calls` en formato OpenAI, lo que permite orquestar funciones externas (clima, bases de datos, APIs internas) en flujos de agente multi-paso.
- Asistentes de investigacion en japones: el entrenamiento desde cero sobre corpus japoneses y el contexto de 64K lo hacen adecuado para resumen y analisis de documentos tecnicos o legales en japones.
- Evaluacion de razonamiento en investigacion: al ser un research preview con arquitectura hibrida Mamba-2/MoE, sirve como banco de pruebas para estudiar el comportamiento de modelos hibridos frente a transformers densos.
- Prototipado de pipelines RAG: la ventana de 64K y el tool calling permiten construir prototipos de recuperacion aumentada con citas y llamadas a buscadores, siempre en entornos de evaluacion.
- Clasificacion y extraccion estructurada en entornos controlados: con el modo de pensamiento desactivado (`enable_thinking=False`) se obtienen respuestas directas de menor latencia para tareas de extraccion de informacion.
- Traduccion y generacion bilingue japones-ingles: el modelo esta entrenado explicitamente en ambos idiomas, util para contenidos que requieran alternancia de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 62 GB para los pesos (31.2B x 2 bytes). Cabe en una GPU de 80 GB, pero solo quedan unos 10 GB para KV cache y activaciones, lo que limita el contexto y el numero de peticiones en paralelo.
- GPU recomendadas: NVIDIA B200 (178 GB), que es la GPU usada por el autor para todas las evaluaciones; H100/A100 de 80 GB son viables con contexto reducido; no se recomienda para GPUs consumer.
- No cabe en GPUs consumer (RTX 4090, 24 GB) en BF16. No se han publicado pesos cuantizados (GGUF, AWQ, GPTQ) en la informacion disponible.
- Despliegue: vLLM con `--max-model-len 65536 --reasoning-parser nemotron_v3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`. Tambien es compatible con transformers y con endpoints compatibles con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| edama-petit-0.1-31b-a3b | 31.2B totales / ~3.2B activos | 64K verificados (262K en config) | Apache 2.0 | Hugging Face, research preview |
| NVIDIA Nemotron 3 Nano | No disponible en la informacion | No disponible | No disponible | No disponible |
| CyberAgent CALM3-22B | 22B | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos referenciados en la model card (Nemotron 3 Nano como arquitectura base y CALM3-22B como origen del tokenizer), ya que no se dispone de datos de rendimiento ni de especificaciones completas de los mismos en la informacion proporcionada.

## Limitaciones y advertencias

- Research preview: el autor indica explicitamente que no ha sido validado para produccion y que no debe usarse para decisiones que afecten a salud, seguridad, derechos o finanzas.
- El modelo puede seguir razonando sin cerrar el bloque de pensamiento en problemas dificiles; se recomienda aplicar el presupuesto de 32.768 tokens y forzar el cierre.
- Tool calling debil: la propia model card advierte de que el modelo a veces responde en texto plano en lugar de emitir `tool_calls`; se recomienda dar siempre una `description` a cada funcion.
- Contexto: aunque `max_position_embeddings` es 262.144, la calidad y estabilidad solo se han verificado hasta 64K; contextos mayores no estan soportados en esta preview.
- Idiomas: solo japones e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero la condicion de research preview y la falta de validacion desaconsejan su uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al ser un modelo de razonamiento con modo think, puede generar cadenas de razonamiento extensas.
- Sin cuantizaciones publicadas: el despliegue requiere hardware de 80 GB o superior en BF16.
- La plantilla de chat anade un mensaje de sistema por defecto ("You are edama, a language model developed by Third Intelligence.") si no se proporciona uno; los benchmarks de la model card se midieron sin mensaje de sistema.

## Enlaces

- Hugging Face: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Paper del modelo (arXiv): https://arxiv.org/abs/2512.20848
- Paper de arquitectura base (arXiv): https://arxiv.org/abs/2405.21060
