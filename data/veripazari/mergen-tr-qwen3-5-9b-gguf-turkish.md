# veripazari/Mergen-TR-Qwen3.5-9B-GGUF-TURKISH

## Resumen

Mergen-TR-Qwen3.5-9B-GGUF-TURKISH es una cuantizacion en formato GGUF del modelo Mergen-TR-Qwen3.5-9B, un modelo de lenguaje de aproximadamente 9.000 millones de parametros orientado al turco y construido sobre Qwen3.5-9B. El modelo original fue desarrollado por SelimKeskin y esta version del repositorio ha sido archivada y documentada en turco por VeriPazari, un agregador de modelos para la comunidad turca de IA. El modelo se distribuye bajo licencia Apache-2.0.

El modelo incorpora un modo de razonamiento hibrido (etiquetas think) que permite alternar entre generacion con cadena de pensamiento y respuestas directas. Segun la model card, su objetivo es reforzar el razonamiento matematico, la cadena de pensamiento y la generacion de texto en turco, manteniendo el conocimiento linguistico de la base Qwen3.5-9B. El autor reporta resultados destacados en benchmarks turcos: 74,3 en el leaderboard publico Turkish-MMLU y 84,4 en el benchmark academico TurkishMMLU con cadena de pensamiento, superando a modelos de 27B-70B en esos conjuntos.

La relevancia actual reside en que pocos modelos abiertos de tamano medio (9B) estan tan especializados en turco. El repositorio ocupa 9,3 GB y contiene pesos cuantizados en GGUF, lo que facilita su despliegue en hardware de consumo mediante llama.cpp, Ollama o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~9.000 millones, segun metadatos del Hub); la model card indica ~9.5B |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (hasta 16K usado en evaluacion) |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la informacion disponible) |
| Idiomas soportados | Turco (principal); el modelo base Qwen3.5-9B soporta otros idiomas, pero la ficha solo declara `tr` |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de 9,3 GB); el modelo base se distribuye en safetensors/bfloat16 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5-9B, un transformer decoder-only de aproximadamente 9.000 millones de parametros con modo de razonamiento hibrido. La model card no detalla la composicion interna (numero de capas, dimensiones, atencion, etc.), por lo que esos datos se consideran no disponibles en la informacion proporcionada. El entrenamiento se realizo sobre el modelo base Qwen3.5-9B con un corpus turco especifico disenado para reforzar el razonamiento matematico, la cadena de pensamiento y la generacion de texto en turco.

La innovacion tecnica destacable es el modo de razonamiento hibrido con etiquetas think: el modelo puede activar o desactivar la cadena de pensamiento mediante un parametro (`enable_thinking=True/False`). La model card advierte que, para tareas de razonamiento, se debe configurar `max_new_tokens >= 8192`; un presupuesto limitado trunca la cadena de pensamiento y degrada la calidad. En la evaluacion se uso precision bfloat16 y se indica que el protocolo de evaluacion es reproducible, con `no_answer = 0` en todas las ejecuciones. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en turco con calidad reforzada respecto al modelo base.
- Razonamiento matematico y resolucion de problemas de primaria (GSM8K-TR: 87,5).
- Cadena de pensamiento (chain-of-thought) activable o desactivable mediante el parametro `enable_thinking`.
- Conocimiento academico en ciencias y ciencias sociales (matematicas, fisica, geografia, quimica con puntuaciones en el rango alto de 80).
- Generacion de respuestas cortas y directas cuando se desactiva el modo de pensamiento.
- Capacidad conversacional multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision, audio ni otras modalidades.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno con hasta 16K tokens de contexto, suficiente para historiales de soporte y documentacion de producto, con respuestas directas si se desactiva el modo de pensamiento.
- Educacion y tutoria academica en turco: con 84,4 en TurkishMMLU con cadena de pensamiento, es adecuado para explicar conceptos de ciencias y humanidades paso a paso, activando el modo de razonamiento.
- Resolucion de problemas matematicos escolares: su 87,5 en GSM8K-TR lo hace util en aplicaciones de ayuda a deberes y generacion de ejercicios resueltos en turco.
- Analisis y generacion de textos literarios turcos: aunque el turco y la literatura turca es su area mas debil segun la model card, sigue siendo viable para resumenes, parafraseo y generacion de contenido editorial.
- Despliegue local en hardware de consumo: al estar en GGUF, puede ejecutarse en equipos con GPU de gama media o incluso CPU mediante llama.cpp u Ollama, para prototipos y uso personal en turco.
- Servicio de inferencia en produccion con vLLM: la model card incluye un comando de despliegue con `vllm serve` a bfloat16 y 16K de contexto, apto para APIs internas en turco.
- Archivado y evaluacion comparativa de modelos turcos: como repositorio documentado por VeriPazari, sirve como referencia reproducible para investigacion en NLP turco.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | Comparacion reportada |
|---|---|---|
| Turkish-MMLU (leaderboard, 6.200 preguntas) | 74,3 | Por encima de Llama 3.1 70B (70,4), Qwen3 14B (71,7) y Gemma 2 27B (72,1); al nivel de Gemma 3 27B (75,1) |
| TurkishMMLU (Yuksel et al. 2024), con CoT | 84,4 | Por encima de Claude 3 Opus (81,8) y GPT-4 Turbo (79,2) |
| GSM8K-TR (matematicas de primaria) | 87,5 | +1,2 respecto al modelo base |

La model card advierte que las filas de comparacion no provienen del mismo arnes de evaluacion: los rivales de Turkish-MMLU se tomaron del leaderboard oficial (mayoritariamente Q4 GGUF) y los de TurkishMMLU academico de la tabla CoT del articulo original. Los tamanos de muestra fueron n=1.895 (Turkish-MMLU, estratificado), 900 (TurkishMMLU academico, conjunto completo) y n=256 (GSM8K-TR), con precision bfloat16. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de ~9B en bfloat16 se requieren aproximadamente 18-20 GB; en cuantizaciones GGUF de 4 bits, del orden de 5-6 GB, aunque la informacion proporcionada no detalla las variantes GGUF incluidas.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cabria en A100, H100, RTX 4090, RTX 3090 y GPUs con 16 GB o mas en bfloat16; en GGUF de baja precision podria ejecutarse en GPUs de 8 GB.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090/3090 con cuantizacion, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM (comando incluido en la model card: `vllm serve dogukanvzr/Mergen-TR-Qwen3.5-9B --dtype bfloat16 --max-model-len 16384`), Transformers con `enable_thinking`, y llama.cpp/Ollama al estar en GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Turkish-MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mergen-TR-Qwen3.5-9B | ~9B | 16K | 74,3 | Apache-2.0 | GGUF en Hub; base en safetensors |
| Llama 3.1 70B | 70B | no disponible | 70,4 | Llama 3.1 Community | Abierto |
| Qwen3 14B | 14B | no disponible | 71,7 | Apache-2.0 (segun Qwen) | Abierto |
| Gemma 2 27B | 27B | no disponible | 72,1 | Gemma Terms | Abierto |
| Gemma 3 27B | 27B | no disponible | 75,1 | Gemma Terms | Abierto |

Los datos de comparacion proceden de la model card y del leaderboard Turkish-MMLU citado por el autor. No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El turco y la literatura turca es el area mas debil del modelo segun la propia model card; el autor la senala como objetivo de trabajo futuro.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje de este tamano.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Limitaciones de contexto: la evaluacion se realizo hasta 16K tokens; no se confirma soporte para contextos mayores.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y sus terminos deben verificarse por separado.
- Caveat importante para produccion: el modo de pensamiento requiere presupuestos de generacion amplios (`max_new_tokens >= 8192`); presupuestos cortos degradan la calidad. Si se parsea la salida programaticamente, debe leerse lo que aparece despues de la etiqueta de cierre think.
- La comparacion de benchmarks con otros modelos no usa un arnes comun, segun admite la propia model card, por lo que las cifras no son estrictamente comparables.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/veripazari/Mergen-TR-Qwen3.5-9B-GGUF-TURKISH
- Modelo base: https://huggingface.co/dogukanvzr/Mergen-TR-Qwen3.5-9B
- Fuente original citada en la model card: https://huggingface.co/SelimKeskin/Mergen-TR-Qwen3.5-9B-GGUF-TURKISH
- Plataforma que archiva: https://veripazari.com.tr
- Articulo referenciado en los tags (arXiv:2407.12402): https://arxiv.org/abs/2407.12402
