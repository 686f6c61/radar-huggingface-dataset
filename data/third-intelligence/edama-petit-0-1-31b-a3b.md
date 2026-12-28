# third-intelligence/edama-petit-0.1-31b-a3b

## Resumen

edama-petit-0.1-31b-a3b es un modelo de lenguaje de razonamiento entrenado desde cero por Third Intelligence (Kan Hatakeyama, Holy-fox, Atsushi Saito), con foco en japones e ingles. Emplea una arquitectura hibrida Mamba-2 / atencion con mezcla de expertos (MoE), basada en la arquitectura de NVIDIA Nemotron 3 Nano (`NemotronHForCausalLM`), con 31.2B parametros totales y alrededor de 3.2B activos por token.

Se distribuye como research preview de diciembre de 2026 bajo licencia Apache 2.0, con pesos en BF16 y formato safetensors (62.4 GB de repositorio). Su relevancia inmediata reside en que combina un diseno de estado hibrido (Mamba-2) con MoE esparso para reducir el coste por token manteniendo la ventana de contexto, y en que incluye plantilla de chat con modo de razonamiento (etiquetas think), presupuesto de pensamiento configurable y soporte de tool calling en formato OpenAI.

El modelo no ha sido validado para produccion y el propio autor lo restringe a usos de investigacion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE (`NemotronHForCausalLM`), 52 capas (23 Mamba-2, 23 MoE, 6 atencion) |
| Parametros totales | 31.224.242.496 (31.2B) |
| Parametros activos | ~3.2B por token (6 expertos ruteados activos de 128 + 1 compartido) |
| Longitud de contexto | 262.144 en `max_position_embeddings`; calidad verificada hasta ~64K tokens (recomendado 64K, maximos superiores no soportados en la preview) |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales en la informacion disponible; los pesos se publican en BF16 (algunos parametros pequenos en FP32) |
| Idiomas soportados | Principalmente japones e ingles (tags: ja, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, BF16) |

## Arquitectura y entrenamiento

El modelo se basa en `NemotronHForCausalLM`, una arquitectura hibrida que alterna bloques Mamba-2, bloques de mezcla de expertos y un numero reducido de bloques de atencion (6 de las 52 capas). El MoE dispone de 128 expertos ruteados mas 1 experto compartido, con 6 expertos ruteados activos por token; el tamano oculto es de 2,688. El tokenizador deriva del de CALM3-22B de CyberAgent, ampliado con tokens especiales para tool calling, con un vocabulario de 65,280 entradas.

El entrenamiento se realizo desde cero sobre corpus publicos principalmente en japones e ingles, seleccionados conforme a la legislacion y normativa japonesa. El post-entrenamiento consta de ajuste fino supervisado (SFT) y aprendizaje por refuerzo (RL). La plantilla de chat abre por defecto un bloque de razonamiento (etiquetas think) que puede desactivarse con `enable_thinking=False`. Se recomienda fijar un presupuesto de pensamiento de 32.768 tokens: si el razonamiento no ha terminado, se cierra el bloque y se fuerza la respuesta con un presupuesto adicional de 4.096 tokens. Los parametros de muestreo recomendados son temperature 1.0, top_p 0.95 y top_k 20, con presence_penalty 0. Por defecto, si no hay mensaje de sistema, la plantilla inserta "You are edama, a language model developed by Third Intelligence."

## Capacidades

- Generacion de texto y razonamiento explicito en modo thinking, con presupuesto de tokens de razonamiento configurable y cierre forzado.
- Tool calling y function calling en formato OpenAI, soportado en vLLM con `--enable-auto-tool-choice --tool-call-parser qwen3_coder` y parser de razonamiento `nemotron_v3`.
- Flujos de varios pasos con devolucion de resultados de herramientas al modelo (multi-turno con mensajes de rol `tool`).
- Capacidad multilingue centrada en japones e ingles; el tag de idiomas incluye `ar`, pero la model card solo declara soporte principal para ja y en.
- Conversacion multi-turno con ventana recomendada de 64K tokens.
- No se documentan capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Evaluacion de arquitecturas hibridas Mamba-2/MoE en investigacion: el modelo sirve como referencia reproducible para medir calidad frente a coste por token con 3.2B parametros activos.
- Atencion al cliente en japones: conversaciones multi-turno con hasta 64K tokens de contexto permiten mantener historial extenso de cliente sin reentrenamiento.
- Asistentes con llamadas a herramientas en servicios internos: mediante la API compatible con OpenAI en vLLM, se conectan funciones como consultaS de clima, bases de datos o ticketing.
- Generacion y revision de codigo en japones e ingles como asistente de desarrollo en editor, aprovechando el modo thinking para tareas de depuracion.
- Traduccion y adaptacion de contenido entre japones e ingles en pipelines de documentacion tecnica, con contexto largo para mantener coherencia terminologica.
- Prototipado de agentes que requieren razonamiento previo a la accion: el presupuesto de pensamiento acotado a 32.768 tokens evita derivas infinitas en cadenas de razonamiento.
- Analisis de documentos japoneses extensos (informes, normativa) con resumenes y preguntas sobre el contenido dentro de la ventana verificada de 64K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que todas las evaluaciones se ejecutaron con una NVIDIA B200 (178 GB) por modelo y que los resultados se midieron sin mensaje de sistema, pero no incluye cifras de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 62 GB solo de pesos (31.2B x 2 bytes).
- GPU de 80 GB: cabe en una sola unidad, pero quedan unos 10 GB para cache KV y activaciones, lo que limita la longitud de contexto y el numero de peticiones en paralelo.
- GPU recomendada por el autor para evaluacion: NVIDIA B200 de 178 GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; requeriria cuantizacion, no documentada oficialmente.
- Despliegue: vLLM con `--max-model-len 65536 --reasoning-parser nemotron_v3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`. No se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| edama-petit-0.1-31b-a3b | 31.2B totales, ~3.2B activos | 262K configurado, 64K verificado | Apache 2.0 | Hibrido Mamba-2 + atencion + MoE, research preview, ja/en |
| NVIDIA Nemotron 3 Nano | No disponible en la informacion | No disponible | No disponible | Arquitectura base declarada por el autor |
| CyberAgent CALM3-22B | 22B | No disponible | No disponible | Fuente del tokenizador; modelo denso japones/ingles |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Research preview: no validado para produccion ni para decisiones que afecten a salud, seguridad, derechos o finanzas.
- En problemas dificiles el modelo puede pensar indefinidamente sin cerrar el razonamiento; se recomienda truncar a 32.768 tokens y forzar el cierre.
- Debilidades conocidas en function calling: a veces responde en texto plano en lugar de emitir `tool_calls`; se recomienda incluir `description` en todas las funciones.
- Los resultados y la longitud del razonamiento varian notablemente segun el mensaje de sistema.
- Contexto: aunque `max_position_embeddings` es 262.144, la calidad solo se ha verificado hasta ~64K tokens; contextos mayores no estan soportados en esta preview.
- Idiomas: soporte principal para japones e ingles; el tag `ar` aparece en metadatos pero no se detalla cobertura.
- Riesgo de alucinacion: no se publican tasas ni evaluaciones especificas; aplican las cautelas habituales de un modelo de razonamiento en preview.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la condicion de research preview desaconseja su despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Paper de referencia de la arquitectura Nemotron 3: arXiv:2512.20848
- Paper de Mamba-2: arXiv:2405.21060
