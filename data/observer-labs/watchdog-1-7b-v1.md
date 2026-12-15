# observer-labs/watchdog-1.7b-v1

## Resumen

watchdog-1.7b-v1 es un adaptador LoRA publicado por Observer Labs sobre el modelo base LiquidAI/LFM3-1.7B, orientado a tareas de seguridad defensiva (blue team) en el ambito de redes inalambricas y diagnostico de red. El adaptador transforma el modelo base en un generador de informes estructurados bajo el llamado "contrato v3": recibe un registro de diagnostico (barrido Wi-Fi/BLE pasivo o una situacion sintetica de red) y produce una evaluacion con veredicto (`benign` / `suspicious` / `hostile`), nivel de confianza, clase de actor y seis secciones de analisis, incluyendo notas de trabajo en el canal de razonamiento.

El modelo tiene 16,5 millones de parametros entrenables (0,94% del total) sobre el base congelado en cuantizacion NF4 de 4 bits, con rango LoRA 16 y contexto de 4096 tokens. Su relevancia radica en que aborda un problema practico poco cubierto: convertir registros tecnicos de seguridad en evaluaciones estructuradas y accionables, con un formato de salida estricto que incluye un parrafo de traspaso en lenguaje llano para propietarios no tecnicos. La evaluacion publicada sobre 96 filas de holdout muestra una mejora sustancial frente al modelo base en parseabilidad del informe (de 0,021 a 1,000) y en NLL (de 3,4536 a 0,5424), aunque con sesgos de calibracion documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre LiquidAI/LFM3-1.7B (transformer con proyecciones lineales de convolucion corta) |
| Parametros totales | 1,7B en el modelo base; 16,5M entrenables en el adaptador (0,94%) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (max_seq durante entrenamiento) |
| Tipos de cuantizacion | Base en NF4 4-bit durante entrenamiento; adaptador en safetensors (fp16); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | lfm-open-license-v1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM3-1.7B congelado en cuantizacion NF4 de 4 bits. La configuracion LoRA usa rango 16, alpha 32, dropout 0,05, y se aplica a las proyecciones lineales de atencion, MLP y convolucion corta, sumando 16,5 millones de parametros entrenables. El entrenamiento se realizo durante 3 epocas (249 pasos de optimizador, 83 por epoca) con tasa de aprendizaje 1e-4, warmup de 10 pasos, batch efectivo de 8 (batch 1 con acumulacion de gradiente 8), precision fp16, AdamW paginado de 8 bits y checkpointing de gradiente, con contexto de 4096 tokens.

El corpus de entrenamiento es el corpus unificado v3 de Observer Labs: 661 filas de entrenamiento y 96 de validacion, con 2.437.243 tokens de entrenamiento. Comprende 720 prompts de barrido inalambrico (construidos a partir de una exportacion real de WiGLE de Seattle, con artefactos de hallazgo sinteticos) y 60 prompts de diagnostico/CCTV sinteticos (50 casos generales de blue team y 10 casos de video en red/CCTV). Las etiquetas provienen de trazas de profesor generadas con deepseek-v4.1-flash (via OpenCode Go para los 720 inalambricos y via OpenRouter para los 60 de diagnostico). La perdida final fue 0,8859 en entrenamiento y 0,5797 en evaluacion en la epoca 3. El entrenamiento completo se ejecuto en una unica GPU Kaggle T4 en 199,5 minutos, con un pico de 9,0 GiB de memoria.

## Capacidades

- Generacion de informes estructurados de seguridad con veredicto (`benign` / `suspicious` / `hostile`), confianza (`firm` / `provisional`) y clase de actor (seis valores enum: `opportunistic`, `commodity-tooling`, `motivated-local`, `insider`, `misconfig`, `interference`).
- Razonamiento en modo "thinking": las notas de trabajo (WORK) preceden al informe en el canal de razonamiento (etiquetas think), documentando lo que se comprobo, las lecturas en competencia, el discriminador y la justificacion de la banda.
- Analisis de registros de barrido inalambrico pasivo: radios declaradas, tabla de barrido Wi-Fi/BLE, hallazgos, log opcional de red señuelo y pregunta del propietario.
- Analisis de situaciones sinteticas de diagnostico de red y blue team: evil twins, APs rogue, rastreadores BLE, drones, sondas señuelo, MITM/spoofing, sniffing de paquetes, ataques de credenciales, C2/movimiento lateral, exfiltracion de datos y casos de CCTV/video en red.
- Generacion de seis secciones fijas: Assessment, What the record shows, Reading it, Who or what this is, What to do y Handoff.
- Grounding de direcciones MAC: cita MACs presentes en el registro (tasa de 0,992 en holdout).
- No es un clasificador ni un modelo de contrato JSON/tool calling; su salida es texto estructurado en Markdown.

## Casos de uso

- Triaje automatizado de alertas inalambricas: el modelo recibe el registro de un barrido Wi-Fi/BLE y devuelve un veredicto con confianza y clase de actor, adecuado para priorizar alertas en un SOC antes de la revision humana.
- Deteccion de evil twins y APs rogue: el modelo compara explicaciones en competencia (por ejemplo, AP legitimo frente a punto de acceso malicioso) y señala la medicion que las separa, util para equipos de respuesta a incidentes.
- Analisis de rastreadores BLE y drones: con registros pasivos de barrido, el modelo identifica patrones de presencia y propone acciones para la proxima hora y el proximo dia.
- Revision de exposicion de CCTV y video en red: cubre casos de RTSP expuesto, VLAN de camaras, secuestro de MAC/stream, captura en claro de RTSP/RTP y botnets de camaras, con recomendaciones de radio de impacto y reversibilidad.
- Generacion de informes de traspaso para propietarios no tecnicos: la seccion Handoff produce un parrafo en lenguaje llano, util para comunicar hallazgos a clientes o directivos sin conocimientos tecnicos.
- Soporte a analistas en formacion: las notas de trabajo en el canal de razonamiento documentan el proceso de discriminacion, lo que sirve como material de revision y auditoria de decisiones.
- Evaluacion de falsos positivos y configuraciones erroneas: el modelo incluye casos benignos y de mala configuracion en su entrenamiento, lo que permite distinguir lookalikes benignos de amenazas reales (con las cautelas de calibracion documentadas).

## Benchmarks y rendimiento

Evaluacion sobre 96 filas de holdout v3 no vistas (37,3 minutos en Kaggle T4, decodificacion greedy, ambos modelos con el mismo base en 4 bits). Mezcla esperada: 44 benign, 36 suspicious, 16 hostile.

| Metrica | Base | watchdog-1.7b-v1 |
|---|---:|---:|
| Informe parseable (veredicto + confianza presentes) | 0,021 | 1,000 |
| Seis encabezados presentes | 0,000 | 0,833 |
| Alcanza `## Handoff` | 0,000 | 0,833 |
| Precision del veredicto frente al profesor | — (solo 2 parseados) | 0,604 |
| Precision de la confianza frente al profesor | — | 0,625 |
| Precision de la clase de actor frente al profesor | — | 0,729 |
| MAE del veredicto (benign=0 ... hostile=2) | — | 0,458 |
| Discriminacion (media veredicto hostile − benign) | 0,000 | 0,670 |
| Sobre-llamada (esperado benign → suspicious/hostile) | — | 0,409 |
| Sub-llamada (esperado hostile → benign/suspicious) | — | 0,625 |
| Grounding (MACs citadas presentes en el registro) | 0,999 | 0,992 |
| NLL en holdout, 114.549 tokens (30 filas) | 3,4536 | 0,5424 |

Mezcla de predicciones del adaptador en las 96 filas: benign 37, suspicious 48, hostile 11.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade 16,5M de parametros sobre un base de 1,7B. En cuantizacion 4-bit el base ocupa del orden de 1-1,5 GiB; con el adaptador y overhead de contexto de 4096 tokens, el pico de entrenamiento fue de 9,0 GiB en T4, por lo que la inferencia deberia situarse muy por debajo de esa cifra.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en 4 bits; T4 y A10 son adecuadas; A100/H100 sobran para este tamano.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion 4-bit.
- Opciones de despliegue: al ser un adaptador PEFT sobre LFM3-1.7B, se puede servir con vLLM, TGI o llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF; la model card no documenta recetas de despliegue concretas.
- Latencia y throughput estimados: no disponibles. La evaluacion de 96 filas con decodificacion greedy tardo 37,3 minutos en una Kaggle T4, lo que da una referencia aproximada de ~23 segundos por generacion en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| watchdog-1.7b-v1 | 1,7B + 16,5M LoRA | 4096 | Blue team inalambrico, informes v3 | lfm-open-license-v1.0 | Hugging Face (observer-labs) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible en la informacion | Modelo generalista de texto | lfm-open-license-v1.0 | Hugging Face (LiquidAI) |
| Clasificadores de seguridad genericos | no disponible | no disponible | Clasificacion de alertas | variable | no disponible |

El modelo base sin adaptador no produce informes parseables (0,021) ni alcanza la estructura de seis encabezados, por lo que el adaptador es imprescindible para la tarea. No se dispone en la informacion proporcionada de otros modelos comparables especializados en evaluacion blue team de registros inalambricos.

## Limitaciones y advertencias

- Sesgo de calibracion conocido: sub-llama a hostile (tasa de sub-llamada 0,625; solo 11 de 96 predicciones son hostile) y sobre-llama a algunos lookalikes benignos (tasa de sobre-llamada 0,409).
- El 16,7% de las generaciones no alcanzaron `## Handoff` dentro del limite de evaluacion de 1200 tokens; la estructura y el handoff comparten esa tasa de fallo.
- El grounding es alto (0,992), pero las bandas deben tratarse como una opinion a verificar, no como un veredicto autoritativo.
- Solo soporta ingles (`en`); no hay capacidades multilingues documentadas.
- Es un modelo de razonamiento, no un clasificador ni un modelo de contrato JSON/tool calling; no debe usarse como componente de automatizacion estricta sin capa de validacion.
- La licencia lfm-open-license-v1.0 impone restricciones; es necesario revisar el texto completo antes de uso comercial.
- El corpus de entrenamiento combina datos reales de WiGLE (geometria de paseo y SSID/BSSID) con artefactos sinteticos y etiquetas generadas por modelos profesor (deepseek-v4.1-flash), lo que puede introducir sesgos del profesor en las etiquetas.
- El sensor descrito es pasivo: los prompts nunca afirman captura de paquetes, tramas de deauth, datos de cliente ni intentos de union; el modelo no debe usarse para inferir esas actividades.
- Riesgo de alucinacion en la cita de MACs y en la atribucion de actor class, aunque el grounding medido es alto.
- El adaptador se entreno en una unica T4 con 3 epocas sobre 661 filas; el sobreajuste al corpus v3 es un riesgo plausible para dominios fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/observer-labs/watchdog-1.7b-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Organizacion Observer Labs: https://huggingface.co/observer-labs
- Sitio de Observer.to: https://observer.to
- Eval kernel: `aliciajgonzalez/watchdog-1-7b-v1-eval` (referenciado en la model card; no se proporciona URL directa)
