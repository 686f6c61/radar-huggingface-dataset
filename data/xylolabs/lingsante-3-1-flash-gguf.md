# Xylolabs/LingSante-3.1-flash-GGUF

## Resumen

LingSante-3.1-flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de pesos abiertos desarrollado por inclusionAI, especializado en razonamiento médico complejo, comunicacion sanitaria profesional, investigacion basada en evidencia y tareas medicas de horizonte largo. Se construye sobre Ling-3.1-flash y cuenta con 560 mil millones de parametros totales, de los cuales activa 25 mil millones por token, con una ventana de contexto de 1 millon de tokens. Esta ficha describe la version cuantizada a Q8_0 en formato GGUF publicada por Xylolabs para su uso con llama.cpp.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de 560B en infraestructura relativamente modesta mediante offload de expertos a CPU: el repositorio ocupa 608,3 GB repartidos en 31 partes, y el autor documenta configuraciones desde una RTX 5090 de 32 GB (con offload) hasta 8 x H200 para cargar el Q8_0 completo en VRAM. Es, por tanto, una de las pocas vias practicas de desplegar un modelo medico de esta escala en local o en clústeres pequenos.

El modelo emplea una arquitectura hibrida que combina atencion lineal KDA (Kimi Delta Attention) con Gated MLA en una proporcion 7:1, 512 expertos enrutados y capas densas adicionales. Su entrenamiento incluye preentrenamiento mixto medico nativo, mid-training, SFT, RL especifico de tareas y destilacion on-policy multi-profesor. La licencia declarada por el autor original es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (KDA + Gated MLA) |
| Parametros totales | 572.120.680.768 (segun safetensors); 560B declarados por el autor |
| Parametros activos | 25B por token |
| Longitud de contexto | 1.000.000 tokens (modelo base); 32K documentados en la configuracion de llama.cpp |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (31 partes, 608,33 GB) |

## Arquitectura y entrenamiento

LingSante-3.1-flash conserva la arquitectura de Ling-3.1-flash: un transformer MoE hibrido con 63 capas KDA (atencion lineal) y 9 capas Gated MLA en proporcion 7:1, 4 capas densas, 512 expertos enrutados y expertos compartidos. Esta combinacion busca reducir el coste de atencion en contextos muy largos (hasta 1M de tokens) manteniendo la calidad de recuperacion de informacion de la atencion completa en un subconjunto de capas. El modelo activa 25B parametros por token sobre un total de 560B, lo que permite un throughput alto con un coste de computo por token muy inferior al de un modelo denso equivalente.

El entrenamiento se articula en varias fases: preentrenamiento mixto medico nativo, mid-training, ajuste supervisado, aprendizaje por refuerzo especifico de tareas medicas y destilacion on-policy multi-profesor. El autor declara marcos propios de alineacion evidencia-razonamiento, de tareas medicas de horizonte largo (con entornos interactivos y verificacion estructurada) y de alineacion de comportamiento profesional sanitario. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

La cuantizacion de Xylolabs convierte el checkpoint FP8 original a Q8_0 GGUF. Requiere una build de llama.cpp con soporte `bailingmoe3` (commit `cd959bae`) y permite offload de expertos a CPU mediante `--cpu-moe`, con un minimo de 640 GiB de RAM de sistema separada para esa modalidad.

## Capacidades

- Razonamiento medico complejo: identificacion de factores clave en decisiones clinicas, validacion de evidencia y resolucion de conflictos entre fuentes.
- Comunicacion sanitaria profesional: respuestas contextualizadas y accionables segun estandares clinicos.
- Investigacion profunda basada en evidencia (deep research) sobre documentacion medica.
- Tareas medicas de horizonte largo: ejecucion de flujos de trabajo multi-etapa con coordinacion de herramientas.
- Uso de herramientas (tool calling) en entornos interactivos medicos, segun el marco de entrenamiento descrito.
- Razonamiento multi-paso y planificacion adaptativa ante informacion nueva.
- Generacion de texto conversacional (pipeline declarado: text-generation).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Triage clinico asistido: el modelo puede procesar historiales extensos de un paciente (analiticas, informes, notas de evolucion) dentro de su ventana de 1M tokens y sintetizar factores de riesgo con trazabilidad de evidencia, adecuado por su entrenamiento en alineacion evidencia-razonamiento.
- Revision de literatura medica: con 1M de contexto puede ingerir multiples articulos completos y contrastar hallazgos, senalando conflictos entre fuentes, tarea para la que fue entrenado explicitamente.
- Soporte a la documentacion clinica: generacion de informes y resumenes con lenguaje profesional sanitario, gracias al marco de alineacion de comportamiento profesional descrito por el autor.
- Agentes de flujo de trabajo hospitalario: ejecucion de tareas multi-etapa (consulta de sistemas, verificacion de protocolos, escalado) mediante tool calling, apoyandose en el entrenamiento en entornos interactivos.
- Investigacion traslacional: extraccion y correlacion de evidencia preclinica y clinica en proyectos de descubrimiento, aprovechando la ventana larga para corpus completos.
- Despliegue en infraestructura propia con requisitos de confidencialidad: al ser MIT y ejecutable con llama.cpp y offload de expertos, permite procesar datos de salud sin salir de la infraestructura del hospital o empresa.
- Formacion medica: simulacion de casos clinicos multi-turno con contexto largo y respuestas ajustadas a estandares profesionales.

## Benchmarks y rendimiento

El autor original publica una vision general de benchmarks en su model card (imagen "Benchmark Overview") y afirma liderazgo entre modelos abiertos en razonamiento medico complejo, y segundo puesto global en benchmarks de comportamiento profesional medico por detras de GPT-6 Astra. Sin embargo, los valores numericos concretos no estan incluidos en la informacion proporcionada, por lo que no se presentan cifras.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM para Q8_0 completo: 608,33 GB de pesos; se necesitan 4 x B200 (768 GB) u 8 x H200 (1.128 GB) para cargarlo entero en VRAM con 32K de contexto y KV en F16.
- Configuraciones con offload de expertos (`--cpu-moe`): una H100 (80 GB), una H200 (141 GB), una B200 (192 GB), una B300 (288 GB), RTX PRO 6000 Blackwell (96 GB), RTX 6000 Ada o 2 x 24 GB (48 GB) y RTX 5090 (32 GB) pueden ejecutarlo con 32K de contexto segun la tabla del autor.
- Requisito de RAM de sistema para offload: al menos 640 GiB de RAM separada.
- GPU de consumo: una RTX 4090 o 3090 de 24 GB aparece en la tabla con "offload" y contexto no aplicable; el autor indica bajar `-ngl` para colocar mas capas en RAM del sistema. No cabe integramente en ninguna GPU de consumo.
- Mac: Mac Studio M5 Max (128 GB unificada), M5 Ultra (256 GB y 512 GB) y DGX Spark (128 GB unificada) figuran como opciones con offload y contexto no aplicable.
- Despliegue: llama.cpp con soporte `bailingmoe3` (commit `cd959bae`), servidor `llama-server` con `--jinja`, `-fa on` y `--spec-type none`. No se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| LingSante-3.1-flash (este, Q8_0 GGUF) | 560B / 25B | 1M (32K en config llama.cpp) | MIT | GGUF Q8_0 | Especializado en dominio medico |
| Ling-3.1-flash (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | Modelo general del que deriva; misma arquitectura |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos medicos abiertos de escala similar en la informacion proporcionada |

## Limitaciones y advertencias

- Dominio medico: el modelo esta orientado a asistencia profesional; no debe usarse como sustituto del juicio clinico ni para diagnostico autonomo sin supervision humana.
- Riesgo de alucinacion: como todo LLM, puede generar afirmaciones clinicas plausibles pero incorrectas; el propio autor enfatiza la verificacion de evidencia, lo que implica que la verificacion externa sigue siendo necesaria.
- Idiomas: no se especifica la cobertura linguistica; el rendimiento en castellano no esta documentado.
- Contexto practico: aunque el modelo base soporta 1M de tokens, la configuracion documentada para llama.cpp limita a 32K con KV en F16, y varias configuraciones de hardware no admiten contexto ("n/a").
- Requisitos de infraestructura: el Q8_0 completo exige 608 GB de pesos y, con offload, al menos 640 GiB de RAM de sistema; no es desplegable en una unica GPU de consumo.
- Dependencia de una build concreta de llama.cpp (commit `cd959bae`, soporte `bailingmoe3`); otras versiones pueden no cargar el modelo.
- Licencia MIT declarada por inclusionAI sobre el modelo original; la cuantizacion es de un tercero (Xylolabs) y no se detallan garantias adicionales.
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones independientes de esta cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Model card del base (referencia): https://huggingface.co/inclusionAI/LingSante-3.1-flash/blob/9d92993a197c21d43e3866bccae22a44c3a8966f/README.md
- Modelo predecesor: https://huggingface.co/inclusionAI/Ling-3.1-flash
- llama.cpp (commit requerido): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
