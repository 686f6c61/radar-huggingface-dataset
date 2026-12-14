# observer-labs/watchdog-1.7b-preview-GGUF

## Resumen

watchdog-1.7b-preview es un modelo de lenguaje especializado en analisis defensivo (blue-team) de telemetria de radiofrecuencia pasiva. Se trata de un adaptador LoRA entrenado sobre LiquidAI/LFM3-1.7B que recibe una ventana de sondeo de un observador inalambrico pasivo (balizas Wi-Fi y anuncios Bluetooth con nombre, BSSID, banda/canal, seguridad, fabricante, rango RSSI, barridos escuchados y desfase de llegada) y produce un informe estructurado de evaluacion defensiva con seis secciones fijas. Lo desarrolla observer-labs y se distribuye en formato GGUF listo para llama.cpp.

El modelo no es un detector en vivo ni un SIEM: lee una unica ventana de telemetria y redacta notas de trabajo mas un informe con severidad, riesgo y confianza, explicaciones alternativas, clase de actor y recomendaciones operativas. Su relevancia radica en que convierte datos crudos de sondeo inalambrico en un analisis legible y accionable para equipos de seguridad, con una calibracion conservadora medida sobre un conjunto de validacion de 84 ventanas.

Esta es una version preview y el propio autor advierte que no debe desplegarse como version final. La arquitectura subyacente es la de LFM3-1.7B de Liquid AI, con 1.700 millones de parametros y una ventana de contexto que el autor recomienda fijar en 8.192 tokens al servir el modelo. Solo soporta ingles y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (LLM_ARCH_LFM3 en llama.cpp), transformer con adaptador LoRA fusionado |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (recomendado por el autor al servir; contexto nativo del base no disponible) |
| Tipos de cuantizacion | F16 (3,47 GB) y Q4_K_M (1,10 GB) |
| Idiomas soportados | ingles |
| Licencia | LFM Open License v1.0 (uso comercial con umbral de 10.000.000 USD de ingresos anuales) |
| Formato de pesos | GGUF (287 tensores por archivo) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre LiquidAI/LFM3-1.7B, fusionado con el base y convertido a GGUF mediante llama.cpp con el identificador de arquitectura LLM_ARCH_LFM3. Los archivos incluyen el vocabulario completo (128.000 entradas) y la plantilla de chat en los metadatos, de modo que llama-server aplica el prompt correcto de forma automatica. El adaptador se entreno contra un system prompt exacto (la rubrica de severidad/riesgo) y una instruccion de turno de usuario concretos; el autor advierte que parafrasearlos desplaza las bandas de salida.

El entrenamiento se realizo sobre ventanas de sondeo inalambrico pasivo con sus informes correspondientes, segun el pipeline de kernels de Kaggle referenciado (watchdog-1-7b-sft para el SFT y watchdog-1-7b-gguf para la conversion). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset. La evaluacion se hizo sobre un conjunto held-out de 84 ventanas nunca vistas, con decodificacion greedy y comparando base frente a adaptador sobre el mismo base de 4 bits.

## Capacidades

- Generacion de informes estructurados de seguridad con seis encabezados fijos: Assessment, What the record shows, Reading it, Who or what this is, What to do y Handoff.
- Razonamiento sobre telemetria Wi-Fi y Bluetooth: interpreta BSSID, canales, seguridad, fabricante, RSSI y desfases de llegada.
- Clasificacion de severidad, riesgo y confianza con rubrica predefinida.
- Explicaciones alternativas con discriminador explicito entre hipotesis competidoras.
- Recomendaciones operativas por horizonte temporal (proxima hora, proximo dia, disparador de escalado).
- Grounding: cita direcciones MAC presentes en el registro de entrada (0,982 de acierto en validacion).
- Soporte de plantilla de chat embebida y ruta compatible con OpenAI /v1/chat/completions en llama-server.
- No soporta tool calling, agentes multi-paso, vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Analisis de sondeos inalambricos en auditorias de seguridad: el modelo recibe la ventana de telemetria de un observador pasivo y produce un informe de evaluacion listo para revisar por un analista, gracias a su formato de salida fijo y parseable.
- Triaje de alertas en un SOC: integrado detras de una herramienta de sondeo, convierte lecturas crudas en severidad y recomendaciones, reduciendo el tiempo de lectura manual de tablas de balizas y anuncios.
- Deteccion de radios no autorizados en emplazamientos corporativos: identifica clases de actor (radio rogue, gemelo del SSID propio, dron dentro del perimetro) a partir de las lecturas y sugiere el siguiente paso operativo.
- Documentacion de hallazgos para handoff entre turnos: la seccion Handoff genera un parrafo en lenguaje llano que resume el estado para el siguiente analista.
- Formacion y simulacion blue-team: al ser un modelo pequeno y desplegable en CPU, permite generar informes de practica sobre ventanas sinteticas o historicas sin infraestructura GPU.
- Despliegue en entornos con recursos limitados: con Q4_K_M (1,10 GB) puede servirse con llama-server en CPU o GPU consumer, lo que facilita su inclusion en herramientas de campo.
- Preprocesado de logs de sondeo antes de un analisis humano: las notas de trabajo y el informe estructurado sirven como borrador que un analista valida y corrige.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 84 ventanas held-out, decodificacion greedy, base frente a adaptador sobre el mismo base de 4 bits. La tabla refleja el comportamiento del adaptador en fp16; el coste de cuantizacion sobre estas metricas no esta medido.

| Metrica | Base | watchdog-1.7b-preview |
|---|---:|---:|
| Informe parseable (tres bandas presentes) | 0,00 | 1,00 |
| Seis encabezados presentes | 0,04 | 1,00 |
| Discriminacion (severidad media hostil − inofensivo) | 0,00 | 0,801 |
| Sobre-llamada (inofensivo respondido alto/critico) | — | 0,024 |
| Sub-llamada (hostil respondido bajo/medio) | — | 0,35 |
| Grounding (MACs citadas presentes en el registro) | 0,999 | 0,982 |
| NLL held-out (102.126 tokens) | 3,6205 | 0,5574 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2-1,5 GB para Q4_K_M (1,10 GB de pesos mas overhead de contexto) y unos 3,6-4 GB para F16 (3,47 GB de pesos).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para Q4_K_M; una RTX 3060, RTX 4060 o superior es suficiente. Para F16 basta con 6-8 GB. No requiere A100 ni H100.
- Cabe en GPU consumer y tambien en CPU: el autor indica que el build se verifico con llama-cli sobre CPU.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), con ruta compatible con OpenAI /v1/chat/completions. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Contexto de servicio recomendado: -c 8192. Presupuesto de generacion: aproximadamente 1.200 tokens nuevos; con 512 se trunca antes de la seccion Assessment en los prompts largos. Decodificacion greedy (--temp 0).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| watchdog-1.7b-preview | 1.700 M | 8.192 (recomendado) | Blue-team inalambrico, informe estructurado | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B | 1.700 M | no disponible | Proposito general | LFM Open License v1.0 | Hugging Face |
| Modelos de seguridad genericos | no disponible | no disponible | Analisis de logs y alertas | variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Version preview: el autor advierte explicitamente que no debe desplegarse como version final.
- Sub-llamada de critical: de 19 filas held-out calificadas como criticas por el profesor, solo 2 se respondieron como critical (11 como high, 6 como medium). Los fallos se concentran en gemelos del SSID propio, drones dentro del perimetro y senuelos co-ocurrentes con radio rogue.
- Nunca emite low y el campo Risk nunca supera high: en la practica hay unas tres bandas de severidad efectivas.
- La confianza es casi siempre medium (73 de 84 casos).
- Sesgo conservador en la direccion segura: solo 1 de 42 ventanas inofensivas se sobre-llamo.
- No es un identificador de personas ni una herramienta ofensiva; nombra clases de actor, no individuos.
- No es un detector en vivo ni un SIEM: lee una ventana a la vez y no correlaciona entre dias.
- Solo ingles y solo texto. Celular, SDR/IQ y series CSI estan fuera de la distribucion de entrenamiento.
- La licencia LFM Open License v1.0 fija un umbral de 10.000.000 USD de ingresos anuales por encima del cual aplican terminos separados de Liquid AI; revisar antes de uso comercial.
- El coste de cuantizacion sobre las metricas de validacion no esta medido; la tabla de rendimiento corresponde al adaptador en fp16.
- Es imprescindible renderizar la conversacion con la plantilla de chat y el turno del asistente abierto; alimentar el texto crudo del sondeo hace que el modelo repita la ultima linea hasta agotar el presupuesto.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/observer-labs/watchdog-1.7b-preview-GGUF
- Model card del adaptador: https://hf.co/observer-labs/watchdog-1.7b-preview
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Kernel de conversion a GGUF: https://www.kaggle.com/code/aliciajgonzalez/watchdog-1-7b-gguf
- Kernel de SFT: https://www.kaggle.com/code/aliciajgonzalez/watchdog-1-7b-sft
