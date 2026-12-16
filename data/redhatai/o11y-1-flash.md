# RedHatAI/o11y-1-flash

## Resumen

O11y-1 Flash es un modelo vision-language de 27.000 millones de parametros desarrollado por Red Hat AI mediante ajuste fino supervisado de Qwen3.8-27B. Su especializacion es la observabilidad: agentes capaces de construir y modificar cuadros de mando en Grafana, escribir consultas y llevar a cabo investigaciones de incidentes sobre infraestructura propia. El modelo se disena para operar junto al servidor MCP de Grafana, que expone acceso basado en herramientas a Grafana y su ecosistema.

El ajuste se realizo con LoRA sobre las proyecciones de atencion del modelo de lenguaje, manteniendo congelados el resto de pesos y los componentes de vision, a partir de 11.976 ejemplos supervisados de trazas de agentes generadas con Grafana Assistant sobre datos sinteticos. El repositorio publica el checkpoint en BF16 con licencia Apache 2.0.

Su relevancia radica en que demuestra una mejora sustancial en tareas de observabilidad respecto al modelo base: 81,3% de Pass^3 en o11y-bench 1.1 (52 de 64 tareas resueltas en los tres intentos) frente al 64,1% (41 de 64) de la mejor configuracion publicada de Qwen3.8-27B, sin degradar el rendimiento general de instrucciones y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language conditional generation sobre Qwen3.8-27B (transformer con atencion completa y capas Gated DeltaNet) |
| Parametros totales | 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (longitud de contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un modelo de generacion condicional vision-language con atencion completa y capas Gated DeltaNet. El ajuste fino emplea LoRA (rango 16, alpha 32, dropout 0,05) aplicado unicamente a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de la atencion completa del modelo de lenguaje, asi como a `in_proj_qkv`, `in_proj_z` y `out_proj` de las capas Gated DeltaNet. Los componentes de vision y el resto de pesos del modelo base permanecen congelados.

El entrenamiento se ejecuto con Axolotl y DeepSpeed ZeRO-3 con offload de parametros a CPU sobre 6 GPU NVIDIA B200, durante 1 epoca y 499 actualizaciones del optimizador (AdamW, tasa de aprendizaje maxima 5e-5 con decaimiento coseno hasta 2.5e-6, warmup del 3%). La funcion de perdida combina entropia cruzada sobre la respuesta completa del asistente con dos terminos de regularizacion KL hacia el modelo base congelado: 0,05 sobre el prefijo de razonamiento y 0,10 sobre la respuesta o carga de llamada a herramienta. Los datos son 11.976 ejemplos de entrenamiento (408 con imagen) y 790 de validacion (30 con imagen), particionados por escenario completo y con todas las muestras en modo thinking.

## Capacidades

- Generacion de texto y razonamiento con modo thinking habilitado (razonamiento preservado en los ejemplos de entrenamiento).
- Vision-language: interpretacion de entradas de imagen, incluidas salidas visuales de herramientas.
- Creacion y modificacion de cuadros de mando, paneles, visualizaciones, consultas y variables en Grafana.
- Investigacion de incidentes combinando metricas, logs, trazas y evidencia de cuadros de mando.
- Seleccion y ejecucion de herramientas en flujos de multiples pasos (tool calling / function calling).
- Recuperacion ante errores de herramientas.
- Compatibilidad con el servidor MCP de Grafana para acceso basado en herramientas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de observabilidad en produccion: el modelo se conecta al servidor MCP de Grafana y resuelve peticiones como "crea un panel de latencia p99 por servicio" seleccionando herramientas, ejecutando consultas y ajustando el panel a partir de los resultados.
- Investigacion automatica de incidentes: ante una alerta, el modelo consulta metricas, logs y trazas en varios pasos, correlaciona evidencia y propone una hipotesis de causa raiz con los datos citados.
- Generacion asistida de consultas: traduce lenguaje natural a consultas de Grafana (PromQL, LogQL, etc.) y las valida contra los resultados devueltos por las herramientas.
- Analisis de salidas visuales: interpreta capturas de paneles o graficos devueltos por herramientas para detectar anomalias y decidir el siguiente paso de la investigacion.
- Recuperacion de errores en pipelines de agentes: cuando una herramienta falla o devuelve un resultado inesperado, el modelo reformula la llamada o cambia de estrategia dentro del mismo flujo.
- Asistente integrado en flujos de trabajo de SRE: ayuda a construir y mantener cuadros de mando estandarizados a partir de plantillas y convenciones internas del equipo.
- Evaluacion comparativa de agentes de observabilidad: sirve como referencia open-weight para medir configuraciones de agentes en o11y-bench 1.1.

## Benchmarks y rendimiento

| Benchmark | O11y-1 Flash | Qwen3.8-27B (base) |
|---|---|---|
| o11y-bench 1.1 (Pass^3) | 81,3% (52/64) | 64,1% (41/64) |
| IFBench | 79 | 79,5 |
| HLE | 30,2 | 30,8 |

Las diferencias en IFBench y HLE se situan dentro del ruido de evaluacion segun la model card. Con la instantanea del leaderboard del 4 de diciembre de 2026, el resultado de o11y-bench 1.1 colocaria al modelo en el puesto 24 global y el 2 entre configuraciones open-weight.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible en la informacion proporcionada. El repositorio ocupa 55,6 GB.
- GPU recomendadas: no disponible. El entrenamiento se realizo sobre 6 x NVIDIA B200.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: libreria `transformers`, con pipeline `image-text-to-text`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | o11y-bench 1.1 (Pass^3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| O11y-1 Flash | 27B | 131.072 tokens | 81,3% | Apache 2.0 | Hugging Face (RedHatAI) |
| Qwen3.8-27B (base) | 27B | no disponible | 64,1% | no disponible | Hugging Face (Qwen) |
| Otros modelos de observabilidad | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base Qwen3.8-27B. No se identifican en la informacion disponible otros modelos especializados en observabilidad con los que comparar.

## Limitaciones y advertencias

- El ajuste se realizo unicamente sobre proyecciones de atencion del modelo de lenguaje; los componentes de vision no se ajustaron, por lo que la interpretacion visual depende del modelo base.
- El entrenamiento se hizo con datos sinteticos generados con Grafana Assistant; el rendimiento sobre infraestructuras y flujos reales puede diferir.
- La evaluacion principal (o11y-bench 1.1) es un benchmark interno del ecosistema Grafana; no hay resultados independientes publicados.
- Los terminos KL de regularizacion limitan la deriva respecto al base, pero el modelo esta optimizado para un dominio estrecho y puede degradarse en tareas ajenas a observabilidad.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; en tareas de investigacion de incidentes, las afirmaciones sobre causas raiz deben verificarse contra la evidencia de las herramientas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y de las herramientas externas (servidor MCP de Grafana).
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente y no cuenta aun con validacion de la comunidad.
- Idiomas soportados no disponibles: no se garantiza un comportamiento multilingue especifico.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/o11y-1-flash
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Grafana Assistant: https://grafana.com/products/cloud/ai-assistant/
- Servidor MCP de Grafana: https://github.com/grafana/mcp-grafana
