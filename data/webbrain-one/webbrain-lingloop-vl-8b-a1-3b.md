# webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B

## Resumen

WebBrain-LingLoop-VL-8B-A1.3B es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por webbrain-one, construido como un fine-tuning del backbone de texto LingLoop (derivado de inclusionAI/Ling-3.0-tiny) al que se le acopla una torre de vision congelada procedente de Ling-3.0-flash-VL. El modelo resuelve la necesidad de un sistema que pueda leer capturas de pantalla, graficos y paginas web manteniendo a la vez un rendimiento solido en tareas puramente textuales como el tool calling. Su relevancia radica en que el autor es el motor de un agente de navegador de codigo abierto (WebBrain), por lo que el modelo esta optimizado para interpretar interfaces y automatizar tareas de navegacion.

La arquitectura combina un transformer hibrido MoE con una innovacion estructural denominada "looped-transformer": las capas 4 a 19 se ejecutan dos veces compartiendo pesos, de modo que el modelo logra una profundidad efectiva de 40 capas con solo 24 capas fisicas. El modelo tiene 7.906 millones de parametros totales (aproximadamente 7,9 B) y 1,3 B activos por token, con una ventana de contexto de 4096 tokens segun los comandos de ejemplo de la model card.

El modelo se distribuye con licencia MIT, lo que permite uso comercial sin restricciones significativas, y esta pensado para ejecutarse en local mediante llama.cpp con soporte para el tipo de capa `bailingmoe3_loop` y vision `libmtmd`. En su check interno `dev_80` obtiene un 90,00% combinado frente al 88,75% del modelo solo de texto, lo que indica que la adicion de vision no degrada el rendimiento textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con looped-transformer (bailing_moe_v3) y torre de vision congelada |
| Parametros totales | 7.906.024.864 (aprox. 7,9 B) |
| Parametros activos | 1,3 B (MoE) |
| Longitud de contexto | 4096 tokens (segun ejemplo de ejecucion con `-c 4096`) |
| Tipos de cuantizacion | GGUF, incluye Q4_K_M; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo principal), GGUF (repo de despliegue) |

## Arquitectura y entrenamiento

El backbone es el modelo hibrido MoE Ling-3.0-tiny de 24 capas. La innovacion principal es el esquema de bucle: las capas 0 a 3 y 20 a 23 se ejecutan una sola vez, mientras que las capas 4 a 19 se ejecutan dos veces (en las posiciones 4 a 19 y 24 a 39) compartiendo pesos y con un adaptador entre pasadas de 12,63 M de parametros en FP32. El modelo mantiene estado KDA y MLA separado por pasada. Segun la model card, el ajuste de texto consistio en 144 adaptadores LoRA de rango 32 sobre atencion MLA y KDA, fusionados en el modelo base.

La parte de vision se compone de una torre congelada de 27 capas procedente de Ling-3.0-flash-VL (licencia MIT) y un proyector `mm_projector` de 18,88 M de parametros. Los tokens de vision entran por el proyector y se procesan en el mismo nucleo con bucle que el texto. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes: lectura de capturas de pantalla, graficos y paginas web.
- Tool calling / function calling, con un resultado medio de 61,25% en BFCL medido sobre el backbone de texto.
- Capacidades de agente y razonamiento multi-paso, orientadas a la automatizacion de tareas de navegador.
- Lectura de valores clave en interfaces de usuario y descripcion de elementos de UI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de navegador autonomo: el modelo puede interpretar capturas de pantalla de paginas web y decidir la siguiente accion (clic, rellenado de formularios, extraccion de datos) gracias a su combinacion de vision y tool calling, que es precisamente el proposito del proyecto WebBrain.
- Extraccion de datos de interfaces: dado un screenshot de un panel de control o una aplicacion, el modelo identifica y transcribe valores clave, util para monitorizacion y scraping asistido.
- Automatizacion de tareas sobre PDFs y documentos: lectura de paginas escaneadas o renderizadas y respuesta a preguntas sobre su contenido dentro de los 4096 tokens de contexto.
- Asistente de soporte tecnico con capturas: el usuario envia una imagen de un error o pantalla y el modelo describe el problema y propone pasos de resolucion.
- Procesamiento de graficos y tablas visuales: interpretacion de charts en informes para resumir tendencias o responder preguntas sobre los datos representados.
- Despliegue local en estaciones de trabajo: al caber en cuantizacion Q4_K_M con llama.cpp, permite ejecutar el modelo en equipos consumer sin depender de la nube, algo relevante para entornos con requisitos de privacidad.
- Integracion en pipelines de agentes con tool calling: el modelo puede invocar APIs y herramientas externas en flujos de automatizacion de back-office.

## Benchmarks y rendimiento

La model card incluye resultados de tool calling (BFCL) medidos sobre el backbone de texto antes de anadir vision:

| Modelo | BFCL media |
|---|---:|
| Qwen3.8-27B | 67,50% |
| WebBrain-LingLoop-8B-A1.3B | 61,25% |
| Qwen3.6-35B-A3B | 53,13% |
| Ling-3.0-tiny | 50,63% |
| Inkling-2-Mini | 40,63% |
| SenseNova-Loop-9B | 11,88% |

Ademas, el autor reporta un 90,00% combinado en su check interno `dev_80` para la version con vision, frente al 88,75% del modelo solo de texto. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M, un modelo de 7,9 B ocupa aproximadamente 5-6 GB de pesos; el proyector mmproj en BF16 anade un consumo adicional modesto.
- Cabe en GPUs consumer: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090).
- GPUs de datacenter recomendadas para mayor throughput: A100, H100, L40S.
- Opciones de despliegue: llama.cpp con soporte `bailingmoe3_loop` y `libmtmd` (`ling3vl`); el repo GGUF incluye builds ejecutables y comandos de servidor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | BFCL | Licencia |
|---|---|---|---|---|---|
| WebBrain-LingLoop-VL-8B-A1.3B | 7,9 B | 1,3 B | 4096 | 61,25% | MIT |
| Qwen3.8-27B | 27 B | no disponible | no disponible | 67,50% | no disponible |
| Qwen3.6-35B-A3B | 35 B | 3 B (MoE) | no disponible | 53,13% | no disponible |
| Ling-3.0-tiny | 7,9 B (base) | 1,3 B | no disponible | 50,63% | no disponible |

El modelo ofrece un rendimiento en tool calling superior al de alternativas de mayor tamano como Qwen3.6-35B-A3B, con una fraccion de los parametros activos, y se acerca a Qwen3.8-27B. La licencia MIT es un punto diferencial frente a alternativas con licencias mas restrictivas.

## Limitaciones y advertencias

- Ventana de contexto de 4096 tokens, insuficiente para documentos largos o conversaciones extensas sin estrategias de troceado.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta garantizado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en la lectura de valores numericos en imagenes.
- Los benchmarks publicados se limitan a BFCL y a un check interno del autor (`dev_80`), sin validacion externa en suites estandar.
- Requiere una build especifica de llama.cpp con soporte `bailingmoe3_loop` y `libmtmd`, lo que limita la compatibilidad con herramientas de despliegue genericas.
- El modelo base Ling-3.0-tiny tiene un rendimiento modesto en tool calling (50,63%), por lo que el margen de mejora sobre el estado del arte es limitado.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones de los modelos base de inclusionAI por si imponen requisitos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B
- Repo GGUF: https://huggingface.co/webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B-GGUF
- Modelo de texto mas reciente (LingLoop-2): https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B
- Sitio del proyecto WebBrain: https://webbrain.one/
- Modelo base de texto: inclusionAI/Ling-3.0-tiny
- Modelo base de vision: inclusionAI/Ling-3.0-flash-VL
