# Xylolabs/LingSante-3.1-flash-GGUF

## Resumen
LingSante-3.1-flash-GGUF es la version cuantizada en formato GGUF (Q8_0) de LingSante-3.1-flash, un modelo de lenguaje de tipo Mixture-of-Experts desarrollado por inclusionAI y distribuido en cuantizacion por Xylolabs. Se trata de un modelo especializado en razonamiento medico complejo, comunicacion profesional sanitaria, investigacion basada en evidencia y tareas medicas de largo horizonte. La cuantizacion permite ejecutarlo con llama.cpp sin necesidad del checkpoint original en FP8.

El modelo base cuenta con 560.000 millones de parametros totales y activa 25.000 millones por token, con una ventana de contexto de 1.000.000 de tokens. La arquitectura es un MoE hibrido (lineal y atencion) derivado de Ling-3.1-flash, con capas KDA y Gated MLA en una proporcion 7:1. El repositorio GGUF pesa 608,3 GB en Q8_0, con 572.120.680.768 parametros registrados en los metadatos del Hub.

Su relevancia actual radica en que ofrece un rendimiento de referencia en tareas medicas entre modelos de pesos abiertos, con licencia MIT, y en que su soporte en llama.cpp (con `bailingmoe3`) facilita el despliegue en entornos locales y servidores propios, incluyendo el uso de `--cpu-moe` para offload de expertos a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (63 KDA + 9 Gated MLA, ratio 7:1; 4 capas densas) |
| Parametros totales | 560B (572.120.680.768 segun metadatos del Hub) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens (32K en la configuracion recomendada de llama-server) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
LingSante-3.1-flash conserva la arquitectura de Ling-3.1-flash: un Mixture-of-Experts hibrido con 63 capas KDA y 9 capas Gated MLA en proporcion 7:1, 4 capas densas, 512 expertos enrutados, 1 experto compartido y 8 expertos enrutados activados por token. La dimension oculta es de 4096, con 64 cabezas de atencion, tamano intermedio de experto de 1280 y tamano intermedio denso no disponible (el dato aparece truncado en la model card).

El entrenamiento combina preentrenamiento mixto nativo de dominio medico, mid-training, fine-tuning supervisado, aprendizaje por refuerzo especifico de tarea y destilacion on-policy con multiples profesores. inclusionAI menciona tres marcos de trabajo especificos: alineacion razonamiento-evidencia medica, tareas medicas de largo horizonte con entornos interactivos y verificacion estructurada, y alineacion de comportamiento profesional sanitario. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. La cuantizacion la realiza Xylolabs a partir del checkpoint FP8 original.

## Capacidades
- Razonamiento medico complejo: identifica factores determinantes en decisiones clinicas, valida evidencia y resuelve conflictos entre fuentes.
- Tareas medicas de largo horizonte: planificacion multi-paso con coordinacion de herramientas y adaptacion ante nueva informacion.
- Comportamiento profesional sanitario: respuestas contextualizadas y accionables conforme a estandares clinicos.
- Soporte de tool calling y entornos interactivos con verificacion estructurada (mencionado en el marco de tareas de largo horizonte).
- Modo de razonamiento (etiquetas think): desactivado por defecto en esta cuantizacion; se activa con `--chat-template-kwargs '{"enable_thinking": true}'`.
- Generacion de texto conversacional en servidor compatible con endpoints (`endpoints_compatible`).
- Capacidades multilingues: no disponible.

## Casos de uso
- Apoyo a la decision clinica: el modelo puede analizar historiales extensos y sintetizar evidencia para proponer hipotesis diagnosticas, gracias a su ventana de hasta 1M tokens que permite cargar informes completos.
- Documentacion medica automatizada: generacion de resumenes de alta, informes de evolucion y notas clinicas coherentes con el estilo profesional, usando el modo pensamiento para casos complejos.
- Revision de literatura y deep research basado en evidencia: consulta y contraste de fuentes con verificacion estructurada en flujos multi-paso.
- Gestion de flujos asistenciales multi-etapa: coordinacion de herramientas (agenda, formularios, sistemas de historia clinica) mediante tool calling dentro de un mismo workflow.
- Despliegue local en entornos con requisitos de confidencialidad: al ejecutarse con llama.cpp y pesos descargables, permite operar sin enviar datos clinicos a servicios externos.
- Triage de consultas de pacientes: clasificacion y respuesta profesional a consultas con informacion incompleta, orientando hacia la siguiente accion recomendada.
- Simulacion de entornos medicos para investigacion: uso del modelo como agente en entornos interactivos para evaluar politicas de actuacion.

## Benchmarks y rendimiento
La model card original incluye una figura de benchmarks ("LingSante-3.1-flash Benchmark Overview") y afirma rendimiento lider entre modelos abiertos en razonamiento medico complejo y segundo puesto global detrás de GPT-6 Astra en comportamiento profesional sanitario. Sin embargo, no se proporcionan tablas numericas con valores concretos (MMLU, HumanEval, GSM8K u otros).

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM para Q8_0 completo con 32K de contexto: aproximadamente 768 GB de memoria combinada (GPU y CPU), segun la tabla de hardware del autor.
- Despliegue mixto GPU/CPU: la configuracion recomendada usa `-ngl 99 --cpu-moe`, con offload de expertos a CPU; el autor indica que con 24 GB de memoria es posible ejecutar con offload, aunque sin contexto especificado (n/a).
- GPU recomendadas: no disponible en detalle; por tamano de modelo se requiere un servidor multi-GPU con al menos 768 GB de memoria total para Q8_0 sin offload.
- GPU de consumo (RTX 4090, etc.): no cabe el modelo completo; solo es viable parcialmente con `--cpu-moe` y gran cantidad de RAM del sistema.
- Opciones de despliegue: llama.cpp (commit `cd959bae` o posterior con soporte `bailingmoe3`) mediante `llama-server -hf Xylolabs/LingSante-3.1-flash-GGUF:Q8_0 --jinja -ngl 99 --cpu-moe --fit off --spec-type none -fa on -c 32768`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| LingSante-3.1-flash-GGUF (Xylolabs) | 560B totales / 25B activos | 1M (32K en config recomendada) | MIT | GGUF Q8_0 | Referencia abierta en tareas medicas segun la card |
| LingSante-3.1-flash (inclusionAI, base) | 560B totales / 25B activos | 1M | MIT | FP8 (checkpoint original) | Igual que la cuantizacion, sin perdida cuantizada en Q8_0 no medida publicamente |
| Ling-3.1-flash (inclusionAI, base arquitectonica) | 560B totales / 25B activos | 1M | No disponible | No disponible | Modelo generalista sin especializacion medica |
| GPT-6 Astra | No disponible | No disponible | Propietaria | API | Segundo la card en comportamiento profesional? No: la card indica que LingSante queda segundo detrás de GPT-6 Astra |

## Limitaciones y advertencias
- Tareas clinicas: el modelo no sustituye el juicio de un profesional sanitario; cualquier salida debe revisarse antes de uso real.
- Riesgo de alucinacion en evidencia medica: aunque el entrenamiento enfatiza verificacion de evidencia, no hay garantia de exactitud y los errores en contexto clinico tienen alto impacto.
- Carga de hardware muy elevada: 608,3 GB en Q8_0 y ~768 GB de memoria con 32K de contexto; no es desplegable en estaciones de trabajo convencionales sin offload a CPU.
- Contexto practico: aunque el modelo soporta 1M tokens, la configuracion de llama.cpp recomendada por el autor es 32K; el rendimiento con ventanas mayores no esta documentado.
- Dependencia de version de llama.cpp: requiere una build concreta (`cd959bae`) con soporte `bailingmoe3`; versiones antiguas no cargaran el modelo.
- Modo pensamiento: desactivado por defecto en este GGUF, lo que puede reducir el rendimiento en tareas de razonamiento complejo si no se activa explicitamente.
- Idiomas y sesgos: no se declara soporte multilingue ni analisis de sesgos en la informacion disponible.
- Licencia MIT declarada para el modelo original por inclusionAI; la cuantizacion hereda la misma licencia segun la card.
- Cualquier uso en aplicaciones que tomen decisiones sobre personas deberia someterse a evaluacion regulatoria y de seguridad especifica del dominio sanitario.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Modelo arquitectonico base: https://huggingface.co/inclusionAI/Ling-3.1-flash
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/lingsante-3.1-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama.cpp (commit recomendado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF/blob/main/accuracy-by-size.csv
