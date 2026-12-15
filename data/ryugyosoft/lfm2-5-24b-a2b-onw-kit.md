# ryugyosoft/LFM2.5-24B-A2B-onw-kit

## Resumen

LFM2.5-24B-A2B-onw-kit es un kit de configuracion para convertir y ejecutar el modelo LFM2.5-24B-A2B de Liquid AI en unidades de procesamiento neuronal (NPU) de Intel, concretamente en plataformas Lunar Lake y posteriores. El repositorio no contiene pesos ni tokenizer: incluye un archivo `kit.json` de pocos kilobytes que la herramienta onw (version 3.3.0 o superior) utiliza para descargar el modelo base, convertirlo localmente al formato NPU y eliminar los archivos originales.

El modelo base es un MoE de 24.000 millones de parametros totales con unos 2.000 millones activos por token, formado por 64 expertos de los que se seleccionan 4. La conversion aplica cuantizacion NF4 por canal tanto a los expertos como al resto de capas, lo que reduce el peso en disco de unos 48 GB a aproximadamente 12 GB y mantiene una calidad cercana al modelo original en bf16 (perdida de log-verosimilitud negativa media de 1.637 frente a 1.569 en bf16, para texto en japones).

La relevancia de este kit radica en que permite ejecutar un modelo MoE de 24B en hardware consumer con NPU integrada, sin GPU dedicada, con un rendimiento medido de unos 20 tokens por segundo en generacion y unos 400 tokens por segundo en procesamiento de prompt sobre un Core Ultra X7 358H de Panther Lake con 64 GB de RAM. El proceso completo de descarga y conversion tarda entre 30 y 60 minutos y requiere temporalmente unos 60 GB de disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base LFM2.5-24B-A2B |
| Parametros totales | 24.000 millones (24B) |
| Parametros activos | Aproximadamente 2.000 millones (2B) por token; 4 de 64 expertos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 por canal (expertos y resto de capas); formato INT4 propio de onw como alternativa |
| Idiomas soportados | No disponibles en la model card del kit; se menciona evaluacion con texto en japones |
| Licencia | Apache-2.0 para el kit; LFM Open License v1.0 para el modelo base y su conversion |
| Formato de pesos | Conversion propietaria para NPU de Intel gestionada por onw (no se distribuyen pesos en el repositorio) |

## Arquitectura y entrenamiento

El kit no entrena ningun modelo: es una configuracion de conversion para el modelo base LFM2.5-24B-A2B de Liquid AI. El modelo base emplea una arquitectura MoE con 64 expertos y enrutamiento que activa 4 expertos por token, lo que da lugar a unos 2B parametros activos sobre un total de 24B. La model card del kit no detalla la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La conversion realizada por onw introduce tres decisiones tecnicas destacables. Primero, cuantiza los pesos a NF4 por canal, tanto los expertos como las demas capas, lo que mejora la fidelidad respecto al formato INT4 previo de onw (1.637 frente a 1.715 de log-verosimilitud negativa media en japones, con 1.569 como referencia en bf16). Segundo, agrupa el calculo del prompt por experto mediante un grafo "mixer" de bloques de 128 tokens combinado con productos matriciales de expertos. Tercero, normaliza RMSNorm dividiendo cada fila por su maximo antes de calcular, para evitar que la media cuadratica caiga en valores subnormales y se colapse a cero en fp16 sobre la NPU.

## Capacidades

- Generacion de texto autoregresiva con decodificacion token a token sobre NPU de Intel.
- Procesamiento de prompts largos mediante agrupacion por experto en bloques de 128 tokens.
- Razonamiento y generacion de codigo heredados del modelo base LFM2.5-24B-A2B (capacidades no detalladas en la model card del kit).
- Soporte multilingue: no disponible en la informacion proporcionada; la evaluacion de calidad menciona texto en japones.
- Ejecucion local en PC con NPU Lunar Lake o posterior, sin GPU dedicada.
- Compatibilidad con la herramienta onw 3.3.0 o superior para descarga, conversion y ejecucion integradas.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Asistentes locales en portatiles con NPU: el kit permite ejecutar un MoE de 24B en un Core Ultra X7 358H con 64 GB de RAM a unos 20 tokens por segundo, sin GPU dedicada, lo que habilita asistentes conversacionales privados que no salen del equipo.
- Procesamiento de documentos largos en local: con unos 400 tokens por segundo en prompt, el modelo puede ingerir prompts de aproximadamente 1.200 tokens en unos 3 segundos, adecuado para resumen y extraccion sobre documentos que deben permanecer en el dispositivo.
- Desarrollo sin conexion: al no requerir GPU ni servicios en la nube, el kit sirve para entornos de desarrollo aislados donde se necesita generacion de texto o codigo con un modelo de 24B.
- Evaluacion de modelos MoE en hardware NPU: el kit y sus metricas de log-verosimilitud permiten comparar la fidelidad de la cuantizacion NF4 frente a bf16 e INT4 en un caso real.
- Prototipado de aplicaciones de IA en el borde: equipos que quieran validar cargas de trabajo de generacion de texto en NPU antes de pasar a produccion pueden usar el kit como referencia reproducible con `--compact --fmt nf4`.
- Conversion personalizada de modelos: el procedimiento documentado en `CONVERT_LFM.md` permite reproducir la conversion manualmente y adaptarla a otros modelos LFM o a otras configuraciones de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye metricas de rendimiento de ejecucion y de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Generacion (Panther Lake, Core Ultra X7 358H, 64 GB) | Aproximadamente 20 tok/s |
| Prompt de unos 1.200 tokens | Aproximadamente 400 tok/s |
| Memoria en ejecucion | Aproximadamente 12,6 GB (11,5 GB de expertos) |
| Carga inicial (compilacion para NPU) | Aproximadamente 2 minutos (decenas de segundos en cargas posteriores) |
| Log-verosimilitud negativa media (japones, NF4) | 1,637 |
| Log-verosimilitud negativa media (japones, INT4 de onw) | 1,715 |
| Log-verosimilitud negativa media (japones, bf16 original) | 1,569 |
| Tiempo total de descarga y conversion | 30 a 60 minutos (unos 33 minutos en Panther Lake) |
| Tiempo de conversion en local | Aproximadamente 9 minutos (CPU y unos 5 GB de memoria) |
| Espacio en disco durante el proceso | Aproximadamente 60 GB temporales; 12 GB tras la conversion |

## Requisitos de hardware

- NPU de Intel Lunar Lake o posterior obligatoria; las NPU 3720 no pueden calcular los pesos NF4 y el modelo no aparece en la lista de modelos disponibles en esos equipos.
- Memoria en ejecucion: aproximadamente 12,6 GB, de los cuales 11,5 GB corresponden a los expertos.
- Espacio en disco: unos 60 GB temporales durante la descarga y conversion (48 GB del modelo original mas el resultado), y unos 12 GB tras eliminar los archivos originales.
- Memoria durante la conversion: unos 5 GB de RAM y uso de CPU.
- GPU dedicada: no requerida; el kit esta orientado a ejecucion en NPU.
- Despliegue: mediante la aplicacion onw 3.3.0 o superior, que gestiona descarga, conversion y ejecucion. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Rendimiento medido en Panther Lake (Core Ultra X7 358H, 64 GB): unos 20 tok/s en generacion y unos 400 tok/s en prompt de aproximadamente 1.200 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-onw-kit (este) | 24B totales, 2B activos | No disponible | Unos 20 tok/s en NPU Panther Lake; log-verosimilitud 1,637 en NF4 | Apache-2.0 (kit); LFM Open License v1.0 (modelo y conversion) | Hugging Face, requiere onw 3.3.0+ |
| LFM2.5-24B-A2B (modelo base) | 24B totales, 2B activos | No disponible | No disponible en la informacion proporcionada | LFM Open License v1.0 | Hugging Face, LiquidAI |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica comparacion interna disponible es entre formatos de cuantizacion del mismo modelo: NF4 (1,637) frente a INT4 de onw (1,715) y bf16 (1,569) en log-verosimilitud negativa media sobre japones.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni tokenizer; sin onw 3.3.0 o superior y sin conexion a Hugging Face para descargar el modelo base, el kit no es utilizable.
- Requiere hardware especifico: NPU de Intel Lunar Lake o posterior. Las NPU 3720 quedan excluidas porque no pueden calcular pesos NF4.
- La licencia del modelo base y de la conversion es LFM Open License v1.0, que excluye el uso comercial a empresas con ingresos anuales superiores a 10 millones de dolares. La licencia Apache-2.0 solo cubre el kit de configuracion.
- La cuantizacion NF4 introduce una degradacion medible respecto a bf16 (1,637 frente a 1,569 de log-verosimilitud negativa media en japones), que puede afectar a tareas sensibles a la precision.
- El proceso de conversion consume temporalmente unos 60 GB de disco y entre 30 y 60 minutos, lo que puede ser problematico en equipos con almacenamiento limitado.
- La model card no documenta la longitud de contexto, los idiomas soportados, sesgos conocidos ni riesgos de alucinacion del modelo base; estos datos deben consultarse en la ficha de LiquidAI/LFM2.5-24B-A2B.
- No se documentan mecanismos de tool calling, agentes, vision ni audio, por lo que no deben asumirse en produccion sin verificacion previa.
- El rendimiento medido (20 tok/s en generacion) corresponde a un unico equipo de referencia (Core Ultra X7 358H, 64 GB); en otros modelos de NPU o configuraciones de memoria puede variar.

## Enlaces

- Repositorio del kit en Hugging Face: https://huggingface.co/ryugyosoft/LFM2.5-24B-A2B-onw-kit
- Modelo base LFM2.5-24B-A2B: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Herramienta onw: https://huggingface.co/ryugyosoft/onw
- Guia de conversion manual de LFM: https://huggingface.co/ryugyosoft/onw/blob/main/CONVERT_LFM.md
- README en ingles del kit: README_en.md (referenciado en la model card, sin URL directa disponible)
