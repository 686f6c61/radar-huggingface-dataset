# Xylolabs/LingSante-3.1-flash-GGUF

## Resumen

LingSante-3.1-flash-GGUF es la version cuantizada en formato GGUF (Q8_0) del modelo inclusionAI/LingSante-3.1-flash, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo Mixture-of-Experts (MoE) de 560.000 millones de parametros totales que activa 25.000 millones por token, disenado especificamente para razonamiento medico complejo, comunicacion sanitaria profesional, investigacion basada en evidencia y tareas medicas de largo horizonte.

El modelo parte de la arquitectura de Ling-3.1-flash y anade un entrenamiento especifico de dominio medico que combina pretraining mixto (general + medico), mid-training, ajuste supervisado, aprendizaje por refuerzo por tarea y destilacion on-policy multi-profesor. Su ventana de contexto es de 1 millon de tokens, lo que permite manejar historiales clinicos extensos y flujos de trabajo multi-etapa.

Esta variante Q8_0 esta orientada a despliegues locales o en servidor con llama.cpp: ocupa 608,33 GB en disco y requiere CUDA con soporte para la arquitectura `bailingmoe3` (commit `cd959bae` de llama.cpp). Su relevancia actual radica en que permite ejecutar un modelo medico de frontera en infraestructura propia sin depender de APIs propietarias, con licencia MIT heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida linear (63 capas KDA + 9 capas Gated MLA, ratio 7:1) |
| Parametros totales | 560B (572.120.680.768 segun metadatos del Hub) |
| Parametros activos | 25B por token (8 expertos enrutados de 512 + 1 compartido) |
| Longitud de contexto | 1M tokens (32K en la configuracion de ejemplo de llama.cpp) |
| Tipos de cuantizacion | Q8_0 GGUF |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), 31 shards |
| Capas densas | 4 |
| Cabezas de atencion | 64 |
| Tamano oculto | 4096 |
| Tamano intermedio de experto | 1280 |
| Tamano intermedio denso | 10240 |
| Vocabulario | 151.184 tokens |

## Arquitectura y entrenamiento

LingSante-3.1-flash conserva la arquitectura de Ling-3.1-flash: un MoE hibrido que combina 63 capas KDA (atencion linear) con 9 capas Gated MLA, en proporcion 7:1, mas 4 capas densas. El enrutado activa 8 de los 512 expertos por token junto con un experto compartido, lo que da 25B parametros activos sobre 560B totales. La combinacion de atencion linear y MLA es lo que hace viable una ventana de contexto de 1M tokens en terminos de memoria y computo.

En el entrenamiento se mezclan datos generales y medicos durante todo el proceso (pretraining, mid-training y SFT). Los datos medicos aportan conocimiento de dominio y ejemplos clinicamente fundamentados, mientras que los generales mantienen capacidades transversales de razonamiento, codigo, busqueda y uso de herramientas. Los datos de la model card se cortan en la fase de post-entrenamiento, por lo que no se dispone del detalle completo de RLHF/DPO ni del numero exacto de tokens de entrenamiento. La cuantizacion a Q8_0 se realizado por Xylolabs a partir del checkpoint original en FP8.

## Capacidades

- Razonamiento medico complejo: identifica factores clave en decisiones clinicas, valida evidencia y resuelve conflictos entre fuentes.
- Comunicacion sanitaria profesional alineada con estandares clinicos reales y expectativas de seguridad.
- Tareas medicas de largo horizonte: ejecucion autonoma de flujos multi-etapa con coordinacion de herramientas.
- Deep research basado en evidencia: verificacion de evidencia a traves de escenarios.
- Uso de herramientas (tool calling / function calling) en entornos interactivos.
- Conversacion multi-turno (tag `conversational`).
- Capacidades generales heredadas de Ling-3.1-flash: razonamiento, codigo, busqueda y uso de herramientas.
- Soporte de contexto extremadamente largo (hasta 1M tokens, 32K en la configuracion recomendada con llama.cpp).

## Casos de uso

- Razonamiento clinico asistido: apoyo a profesionales sanitarios en la evaluacion de casos complejos, cruzando evidencia y detectando conflictos entre fuentes, aprovechando sus 1M tokens de contexto.
- Revision de historiales clinicos extensos: procesar expedientes de multiples pacientes o episodios en una sola pasada gracias a la ventana de 1M tokens.
- Investigacion medica basada en evidencia: sintetizar literatura y verificar argumentos frente a multiples referencias antes de emitir recomendaciones.
- Automatizacion de flujos administrativos sanitarios: orquestacion multi-etapa con tool calling (consulta a EHR, generacion de informes, derivaciones).
- Generacion de informes profesionales: redaccion de resumenes y comunicaciones acordes a estandares clinicos mediante un despliegue local en llama.cpp.
- Asistencia a desarrolladores de salud digital: evaluacion de calidad de contenido medico en pipelines internos, ejecutando el modelo on-premise sin enviar datos a terceros.
- Educacion medica: generacion de explicaciones razonadas y casos de estudio con verificacion de evidencia.

## Benchmarks y rendimiento

La model card del upstream menciona que el modelo alcanza rendimiento lider entre modelos abiertos en razonamiento medico complejo y que ocupa el segundo puesto global en benchmarks de comportamiento profesional medico, solo por detras de GPT-6 Astra. No obstante, no se detallan en la informacion proporcionada las metricas numericas concretas ni los conjuntos de evaluacion comparados.

Tabla de cuantizacion (proporcionada por Xylolabs):

| Cuantizacion | Tamano | Memoria recomendada | Contexto |
|---|---|---|---|
| Xylolabs Q8_0 | 608,33 GB | 768 GB | 32K |

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM: 608,33 GB para el archivo Q8_0 completo.
- Memoria total recomendada: 768 GB para ejecutar con 32K tokens de contexto.
- Nota de la model card: con 24 GB solo es posible realizar offload a CPU/almacenamiento (sin contexto definido).
- GPU recomendadas: hardware de gama alta con al menos ~768 GB de memoria agregada (multi-GPU A100/H100/H200 o equivalentes). Para forzar offload de los expertos a CPU puede usarse `--cpu-moe` con menor presupuesto de VRAM.
- GPU de consumo (RTX 4090, 24 GB): no cabe. Solo es viable con offload masivo y rendimiento muy reducido.
- Despliegue: exclusivamente llama.cpp (no vLLM/TGI, al ser GGUF). Requiere build de llama.cpp >= `cd959bae` con soporte `bailingmoe3` y CUDA.
- Comando de ejemplo del autor: `llama-server -m LingSante-3.1-flash-Q8_0-00001-of-00031.gguf --jinja -ngl 99 --cpu-moe --fit off --spec-type none -fa on -c 32768`.
- Alternativa de despliegue: descargar el modelo original inclusionAI/LingSante-3.1-flash en FP8 para usar vLLM u otros motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| LingSante-3.1-flash-GGUF | 560B (25B activos) | 1M | Lider open-source en razonamiento medico (segun autores) | MIT | GGUF Q8_0 |
| inclusionAI/LingSante-3.1-flash (original FP8) | 560B (25B activos) | 1M | Identico | MIT | Pesos FP8 |
| inclusionAI/Ling-3.1-flash | 560B (25B activos) | 1M | Modelo base, sin especializacion medica | No disponible | No disponible |
| GPT-6 Astra (referencia cerrada) | No disponible | No disponible | Supera a LingSante en comportamiento profesional medico segun autores | Propietaria | API |

Los datos comparativos son limitados porque los numeros concretos de benchmarks no se han publicado en la informacion disponible. Como alternativa open-source de la misma categoria solo se identifica el modelo base Ling-3.1-flash (sin especializacion medica) y el original en FP8 del que procede esta cuantizacion.

## Limitaciones y advertencias

- Es una cuantizacion Q8_0: aunque Q8_0 suele tener perdidas minimas, cualquier decision critica de produccion deberia validarse contra el checkpoint original FP8.
- Requiere llama.cpp con soporte `bailingmoe3`: versiones mas antiguas no cargaran el modelo.
- Infraestructura muy exigente: ~768 GB de memoria para contexto de 32K; no debe asumirse ejecucion en un servidor estandar.
- El modelo esta orientado a aplicaciones medicas: no debe usarse en decisiones clinicas reales sin supervision profesional y validacion regulatoria (por ejemplo, MDR/IVDR en la UE).
- Riesgo de alucinacion, especialmente si se solicita evidencia que el modelo no puede verificar; el propio diseno recalca la validacion de evidencia, pero no la garantiza.
- Idiomas soportados: no disponibles. No se confirma soporte de castellano.
- La model card recomienda usar `-c 32768`; el contexto maximo de 1M puede no ser alcanzable con esta cuantizacion en hardware de 768 GB.
- Licencia MIT segun inclusionAI, pero debe revisarse el archivo LICENSE del upstream para casos concretos.
- No se han detallado datos de sesgos ni composicion exacta del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Modelo base relacionado: https://huggingface.co/inclusionAI/Ling-3.1-flash
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/lingsante-3.1-flash-gguf/
- Repositorio llama.cpp (commit requerido): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- BENCHMARKS.md: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF/blob/main/accuracy-by-size.csv
