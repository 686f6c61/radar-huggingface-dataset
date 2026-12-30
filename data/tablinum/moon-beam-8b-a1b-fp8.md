# tablinum/Moon-Beam-8B-A1B-FP8

## Resumen

Moon-Beam 1 · 8B-A1B · FP8 es una cuantizacion en punto flotante de 8 bits del modelo base tablinum/Moon-Beam-8B-A1B, desarrollado por tablinum. Se trata de un modelo de lenguaje de tipo mixture of experts (MoE) con 8.000 millones de parametros totales y aproximadamente 1.000 millones activos por token, disenado para generacion de texto y preguntas y respuestas. Su rasgo diferencial es que esta entrenado para responder a partir de pasajes recuperados de una biblioteca consultable ("the library"), lo que multiplica su exactitud en tareas factuales.

La cuantizacion FP8 reduce los pesos a 8,41 GB, aproximadamente la mitad de los 16 GB que ocupan los pesos completos en BF16, lo que facilita el despliegue en servidores con vLLM o SGLang. El modelo base incorpora una ventana de contexto de 131.072 tokens, modo de razonamiento ("thinking") activado por defecto y soporte de tool calling. Su relevancia actual radica en la combinacion de un MoE eficiente con una arquitectura hibrida (bailing_hybrid) y un flujo de trabajo de recuperacion integrado mediante la herramienta terrabeam.

El modelo se publica bajo licencia MIT y esta orientado al idioma ingles. No es un checkpoint aislado: forma parte de un ecosistema que incluye los pesos completos, una build GGUF para consumo local y el dataset tablinum-3 que alimenta la biblioteca de recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) hibrida, arquitetura `bailing_hybrid` |
| Parametros totales | 7.893.392.800 (aprox. 8B) |
| Parametros activos | Aproximadamente 1B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (este repositorio); existen pesos completos en BF16 y versiones GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 8,4 GB; pesos FP8 de 8,41 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE hibrida etiquetada como `bailing_hybrid`, con 8.000 millones de parametros totales de los que aproximadamente 1.000 millones se activan por token. Este diseno permite mantener la capacidad representacional de un modelo de 8B mientras el coste de inferencia se aproxima al de un modelo de 1B activo. La ventana de contexto alcanza los 131.072 tokens y el modelo esta entrenado para trabajar con pasajes recuperados que una biblioteca consultable le entrega en cada consulta.

Segun la model card, Moon-Beam 1 supera a su modelo base, Ling-3.0-tiny, en las 11 pruebas de razonamiento evaluadas, lo que indica un entrenamiento posterior orientado a razonamiento y verificacion. El modelo incorpora un modo de razonamiento ("thinking") activado por defecto que puede desactivarse por peticion mediante `chat_template_kwargs`. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. La informacion disponible tampoco especifica innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Razonamiento explicito mediante modo "thinking", activado por defecto y desactivable por peticion.
- Resolucion de problemas matematicos y de razonamiento cientifico (GSM8K, MATH-500, AIME, GPQA Diamond, HMMT, IMO-AnswerBench, Humanity's Last Exam).
- Soporte de tool calling y function calling.
- Trabajo agentico con la biblioteca externa: el modelo esta entrenado para invocar la herramienta de recuperacion y responder a partir de los pasajes obtenidos.
- Integracion con el proxy terrabeam, que anade recuperacion, memoria a largo plazo y preservacion del razonamiento.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Preguntas y respuestas factuales con recuperacion: desplegando terrabeam delante del servidor vLLM o SGLang, el modelo responde a partir de pasajes recuperados; en SimpleQA paso de 30 aciertos de 1.000 sin biblioteca a 601 con biblioteca abierta, lo que lo hace adecuado para asistentes de conocimiento verificable.
- Atencion al cliente automatizada: con 131.072 tokens de contexto y soporte multi-turno, el modelo puede mantener conversaciones largas con historial extenso e inyectar documentacion recuperada de una base interna en cada turno.
- Agentes con memoria a largo plazo: el proxy terrabeam expone la opcion `--memory long-term`, permitiendo conversaciones persistentes entre sesiones sobre el mismo modelo.
- Generacion de codigo asistida con tool calling: el soporte de function calling permite integrar el modelo en pipelines que invocan herramientas externas, ejecutan tests o consultan documentacion.
- Razonamiento matematico y cientifico en produccion: sus resultados en GSM8K (95,53 % en el propio modelo base) y MATH-500 (86,00 %) lo hacen util para tutoria automatica o verificacion de problemas.
- Extraccion y consulta sobre tablas propias: en EngramBench, 503 preguntas sobre tablas de la biblioteca, el modelo paso de 12,1 % a 86,5 % con la biblioteca abierta, lo que lo hace adecuado para consulta de datos estructurados en lenguaje natural.
- Evaluacion de conocimiento de dominio con trazabilidad: al responder a partir de pasajes recuperados, es posible auditar las fuentes de cada respuesta, algo relevante en entornos regulados.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelo frente a su base Ling-3.0-tiny, todos medidos sin la biblioteca):

| Prueba | Moon-Beam 1 | Ling-3.0-tiny (base) |
|---|---|---|
| GSM8K-Platinum | 98,10 % | 97,77 % |
| GSM8K | 95,53 % | 94,92 % |
| MATH-500 | 86,00 % | 84,40 % |
| AIME 2024 | 72,08 % | 65,00 % |
| AIME 2026 | 60,83 % | 51,67 % |
| AIME 2025 | 55,00 % | 53,33 % |
| GPQA Diamond | 54,17 % | 50,51 % |
| HMMT Feb 2025 | 52,92 % | 42,92 % |
| HMMT Feb 2026 | 31,82 % | 28,03 % |
| IMO-AnswerBench | 18,75 % | 15,25 % |
| Humanity's Last Exam | 5,89 % | 4,08 % |

Resultados con y sin biblioteca:

| Prueba | Sin biblioteca | Con biblioteca |
|---|---|---|
| SimpleQA (1.000 preguntas) | 30 | 601 |
| EngramBench (503 preguntas) | 12,1 % | 86,5 % |
| AA-Omniscience (200 preguntas) | 10,5 % | 28,0 % |

No se han publicado en la informacion disponible resultados de benchmarks para esta cuantizacion FP8 especifica ni comparaciones con otros modelos de terceros.

## Requisitos de hardware

- Pesos FP8: 8,41 GB, aproximadamente la mitad de los 16 GB que requieren los pesos completos en BF16.
- La card indica de forma explicita que esta build esta pensada para vLLM y SGLang sobre Linux (o WSL 2 en Windows).
- Con el repo de 8,4 GB y una ventana de contexto de hasta 131.072 tokens, la VRAM necesaria para atender contexto completo es considerablemente superior a la de los pesos; no se publica una cifra concreta de VRAM total para contexto maximo.
- Para consumo local se recomienda la build GGUF del modelo base, que configura la biblioteca con un solo comando.
- Opciones de despliegue documentadas: `vllm serve tablinum/Moon-Beam-8B-A1B-FP8 --trust-remote-code --max-model-len 131072` y `python -m sglang.launch_server --model-path tablinum/Moon-Beam-8B-A1B-FP8 --trust-remote-code --port 8000`.
- No se publican cifras de latencia ni throughput en la informacion disponible.
- Ajustes de muestreo recomendados: temperature 1.0, top-p 0.95 y top-k 20; evitar decodificacion greedy por riesgo de bucles de repeticion en razonamientos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Moon-Beam 1 · 8B-A1B · FP8 | 8B totales / ~1B activos | 131.072 | MIT | Cuantizacion FP8 para vLLM/SGLang |
| Moon-Beam 8B-A1B (BF16) | 8B totales / ~1B activos | 131.072 | MIT | Pesos completos, 16 GB |
| Moon-Beam 8B-A1B GGUF | 8B totales / ~1B activos | 131.072 | MIT | Build para consumo local, configura la biblioteca con un comando |
| Moon-Beam 1.5 · 8B-A1B (Preview) FP8 | 8B totales / ~1B activos | no disponible | no disponible | Version mas nueva; razonamiento un 31 % mas corto segun el autor |
| Ling-3.0-tiny (modelo base) | no disponible | no disponible | no disponible | Base de Moon-Beam 1; resultados inferiores en las 11 pruebas de razonamiento |

No se han identificado en la informacion disponible modelos de terceros directamente comparables.

## Limitaciones y advertencias

- El modelo esta entrenado y etiquetado exclusivamente para ingles; el rendimiento en otros idiomas no esta documentado.
- Existe una dependencia fuerte de la biblioteca: en SimpleQA, sin biblioteca solo acierta 30 de 1.000 preguntas, frente a 601 con ella. Desplegado como modelo autonomo sin recuperacion, su rendimiento factual es bajo.
- Riesgo de alucinacion en consultas fuera del alcance de los pasajes recuperados; el diseno asume que la respuesta se fundamenta en el contexto inyectado.
- La decodificacion greedy puede provocar bucles de repeticion en razonamientos largos; se recomienda usar los parametros de muestreo de `generation_config.json`.
- El despliegue requiere `--trust-remote-code` en vLLM y SGLang, lo que implica ejecutar codigo personalizado del repositorio; revise el codigo antes de usarlo en produccion.
- Esta cuantizacion FP8 esta pensada para vLLM y SGLang, no para consumo local directo; para ello se indica la build GGUF.
- La biblioteca por defecto pesa 6,6 GB y no incluye Wikipedia (33,6 GB adicionales con `--pack wiki`), por lo que las respuestas que dependan de Wikipedia no estaran cubiertas sin esa opcion.
- Licencia MIT, sin restricciones conocidas para uso comercial.
- Los resultados de benchmarks publicados corresponden al modelo base sin cuantizar y sin biblioteca; no hay evaluaciones publicadas de esta build FP8.

## Enlaces

- Repositorio HF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8
- Pesos completos: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Resultados graduados de la build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Version 1.5 (Preview) FP8: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8
- Formatos disponibles de 1.5: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Dataset de la biblioteca: https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluacion Engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release de terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Guia de instalacion de WSL 2: https://learn.microsoft.com/windows/wsl/install
