# observer-labs/watchdog-1.7b-v1-GGUF

## Resumen

watchdog-1.7b-v1 es un modelo de razonamiento especializado en seguridad defensiva (blue team) y análisis de redes inalámbricas, desarrollado por Observer Labs (Observer.to) como un ajuste fino LoRA sobre LiquidAI/LFM3-1.7B. Este repositorio concreto contiene únicamente la conversión a GGUF del modelo fusionado, lista para su uso con llama.cpp. El modelo consume un registro de diagnóstico (una ventana de sondeo pasivo Wi-Fi/BLE o una situación sintética de red/blue team) y produce un informe estructurado con veredicto, explicaciones alternativas, clase de actor, acciones recomendadas y un resumen para propietarios no técnicos.

Con 1.728.801.600 parámetros y una ventana de contexto de 4096 tokens durante el entrenamiento, el modelo está diseñado como un razonador, no como un clasificador ni como un modelo de contratos JSON o tool calling. Su relevancia radica en que demuestra que un ajuste LoRA de apenas 16,5 millones de parámetros entrenables (0,94 % del total) sobre un modelo base de 1,7B puede transformar un modelo que apenas produce informes parseables (2,1 %) en uno que genera informes estructurados de forma consistente (100 % parseables en el holdout evaluado), con una mejora sustancial en la pérdida de validación cruzada (NLL de 3,4536 a 0,5424).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | lfm3 (transformer con proyecciones lineales short-conv, según el adaptador LoRA) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento) |
| Tipos de cuantización | Q4_K_M (5,0503 BPW) y F16 |
| Idiomas soportados | en (inglés) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (287 tensores, plantilla de chat embebida, vocabulario de 128.000 filas) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, congelado en cuantización NF4 de 4 bits durante el entrenamiento del adaptador. Sobre él se entrenó un adaptador LoRA de rango 16, alpha 32 y dropout 0,05, aplicado a las proyecciones lineales de atención, MLP y short-conv, con 16,5 millones de parámetros entrenables (0,94 % del total). El corpus de entrenamiento es el "v3 unified corpus" de Observer Labs: 661 filas de entrenamiento y 96 de validación, 2.437.243 tokens de entrenamiento, con longitud máxima de secuencia de 4096. Se compone de 720 prompts de sondeo inalámbrico (construidos a partir de una exportación real de WiGLE de Seattle, con geometría de recorrido y datos de radio reales pero presencia por tick, jitter de ±1,4 dB, espaciado de barrido de 3 s y artefactos de hallazgos sintéticos) más 60 prompts de diagnóstico/CCTV (50 casos generales de blue team y 10 de vídeo en red/CCTV).

La receta de entrenamiento fue de 3 épocas, 249 pasos de optimizador (83 por época), learning rate 1e-4, warmup 10, batch 1 con acumulación de gradiente 8, fp16, AdamW paginado de 8 bits y checkpointing de gradientes. El cómputo fue una única Kaggle T4, con 199,5 minutos de entrenamiento (205,4 minutos de reloj) y un pico de 9,0 GiB de memoria. La pérdida final fue de 0,8859 en entrenamiento y 0,5797 en evaluación en la época 3. Las etiquetas v3 provienen de trazas de un modelo profesor (teacher traces). El sensor es pasivo: los prompts nunca afirman captura de paquetes, tramas de deauth, datos de cliente ni intentos de unión.

## Capacidades

- Generación de informes estructurados de seguridad con secciones fijas: Assessment (veredicto y confianza), What the record shows, Reading it, Who or what this is, What to do y Handoff.
- Razonamiento explícito mediante un canal de notas de trabajo (etiquetas think) que documenta qué se comprobó, las lecturas en competencia, el discriminador y por qué la banda de veredicto no es ni un nivel más alta ni más baja.
- Análisis de sondeos inalámbricos pasivos: redes Wi-Fi/BLE, SSID/BSSID, canales, seguridad, prefijos de fabricante, RSSI y geometría de recorrido.
- Diagnóstico de escenarios blue team: evil twins, APs rogue, rastreadores BLE, drones, sondas decoy, MITM/spoofing, sniffing de paquetes, ataques de credenciales, web/C2/movimiento lateral, exfiltración de datos y casos de vídeo en red/CCTV.
- Clasificación de actor en una de seis clases enum, con indicación de qué cambiaría esa clasificación.
- Discriminación entre amenazas reales y falsos positivos benignos o mal configurados.
- Grounding de evidencia: cita direcciones MAC presentes en el registro (0,992 de precisión en el holdout).
- Generación de un párrafo de handoff en lenguaje llano para propietarios no técnicos.
- No soporta tool calling ni function calling de forma nativa (el autor indica explícitamente que es un modelo de razonamiento, no un modelo de contratos JSON o tool calling).
- Capacidades multilingües: solo inglés.

## Casos de uso

- Auditoría de sondeos Wi-Fi pasivos: el modelo recibe una tabla de sondeo con SSID/BSSID, canales, seguridad y RSSI y emite un veredicto con evidencia citada, útil para triaje de redes sospechosas en entornos corporativos.
- Detección de evil twins y APs rogue: a partir de un registro con radios declaradas y hallazgos, el modelo compara explicaciones en competencia y señala la medición que las separa, lo que ayuda a priorizar verificaciones manuales.
- Análisis de rastreadores BLE y drones: el modelo interpreta tablas de sondeo BLE y distingue dispositivos benignos de rastreadores o drones hostiles, con una clase de actor asignada.
- Diagnóstico blue team en redes cableadas: con un registro sintético de entorno y líneas de log, el modelo evalúa escenarios de MITM, sniffing, C2, movimiento lateral o exfiltración y propone acciones para la próxima hora y el próximo día.
- Defensa de CCTV y vídeo en red: cubre casos de exposición RTSP, VLAN de cámaras, hijack de MAC/stream, captura en claro de RTSP/RTP, botnets de cámaras, exportación web de NVR y acceso ONVIF/PTZ desde Wi-Fi de invitados.
- Informes para propietarios no técnicos: la sección Handoff traduce el diagnóstico a un párrafo en lenguaje llano, útil para comunicar hallazgos a responsables de negocio sin formación técnica.
- Triaje con revisión humana: dado que el modelo produce bandas de veredicto con sesgo de calibración conocido (subestima lo hostil), es adecuado como primera pasada que genera un informe estructurado que un analista revisa, no como veredicto autoritativo.

## Benchmarks y rendimiento

Evaluación sobre 96 filas de holdout v3 no vistas (37,3 minutos en una Kaggle T4, decodificación greedy, ambos modelos con la misma base de 4 bits). Mezcla esperada: 44 benign, 36 suspicious, 16 hostile.

| Métrica | Base (LFM3-1.7B) | watchdog-1.7b-v1 |
|---|---:|---:|
| Informe parseable (veredicto + confianza presentes) | 0,021 | 1,000 |
| Las seis secciones presentes | 0,000 | 0,833 |
| Alcanza `## Handoff` | 0,000 | 0,833 |
| Precisión de veredicto vs teacher | — (solo 2 parseados) | 0,604 |
| Precisión de confianza vs teacher | — | 0,625 |
| Precisión de clase de actor vs teacher | — | 0,729 |
| MAE de veredicto (benign=0 … hostile=2) | — | 0,458 |
| Discriminación (media hostile − benign) | 0,000 | 0,670 |
| Sobre-llamada (esperado benign → suspicious/hostile) | — | 0,409 |
| Sub-llamada (esperado hostile → benign/suspicious) | — | 0,625 |
| Grounding (MACs citadas presentes en el registro) | 0,999 | 0,992 |
| NLL en holdout, 114.549 tokens (30 filas) | 3,4536 | 0,5424 |

Mezcla de predicciones del adaptador en las 96 filas de holdout: benign 37, suspicious 48, hostile 11. La conversión GGUF en sí no ha sido evaluada por separado; las métricas anteriores corresponden a la evaluación del adaptador. La build de CPU en Kaggle verificó los ficheros con llama-cli (código de salida 0; prompt 54,7 t/s, generación 18,2 t/s).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 1.099.632.608 bytes (1040,82 MiB, 5,0503 BPW); el F16 ocupa 3.466.625.568 bytes (2,64 GiB). Con overhead de contexto y KV cache, el Q4_K_M cabe holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 4090 sobrada); para F16 se recomienda al menos 6-8 GB. El entrenamiento del adaptador se realizó en una Kaggle T4 con pico de 9,0 GiB.
- Cabe en GPU consumer: sí, en Q4_K_M con 4 GB o más; también en CPU (verificado en Kaggle CPU con 54,7 t/s de prompt y 18,2 t/s de generación).
- Opciones de despliegue: llama.cpp (llama-cli verificado), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, etc.); la model card no menciona vLLM ni TGI.
- Latencia y throughput estimados: 54,7 t/s de prompt y 18,2 t/s de generación en la build de CPU de Kaggle; no se han publicado cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| watchdog-1.7b-v1 | 1,73B | 4096 | Seguridad blue team / wireless | lfm-open-license-v1.0 | GGUF (Q4_K_M, F16) |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | Propósito general | lfm-open-license-v1.0 | Hugging Face |
| Modelos de seguridad de 1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo con datos en la información disponible es el modelo base LiquidAI/LFM3-1.7B, sobre el que se mide la mejora: el adaptador eleva el informe parseable de 0,021 a 1,000 y reduce la NLL de 3,4536 a 0,5424, a costa de una ligera caída de grounding (0,999 a 0,992). No se dispone de datos de otros modelos de seguridad de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de calibración conocido: subestima lo hostil (sub-llamada 0,625; solo 11 de 96 predicciones son hostile frente a 16 esperadas) y sobre-llama algunos lookalikes benignos (sobre-llamada 0,409).
- El 16,7 % de las generaciones no alcanzó `## Handoff` dentro del límite de evaluación de 1200 tokens; la estructura completa y el handoff comparten esa tasa.
- El grounding es alto (0,992) pero no perfecto; las bandas de veredicto deben tratarse como una opinión a verificar, no como un veredicto autoritativo.
- Solo inglés: no hay soporte multilingüe.
- No es un clasificador ni un modelo de contratos JSON o tool calling; no debe usarse como tal.
- La licencia lfm-open-license-v1.0 (etiquetada como "other") impone restricciones que deben revisarse antes de uso comercial; el enlace a la licencia está en el repositorio del modelo base.
- La conversión GGUF no ha sido evaluada por separado; las métricas publicadas corresponden al adaptador antes de la conversión.
- El corpus de sondeo inalámbrico es parcialmente sintético (presencia por tick, jitter, artefactos de hallazgos) aunque la geometría y los datos de radio son reales; el modelo puede no generalizar a registros con características distintas.
- Riesgo de alucinación en la evidencia citada: aunque el grounding medido es 0,992, un 0,8 % de las MAC citadas no estaba en el registro.

## Enlaces

- Repositorio GGUF: https://huggingface.co/observer-labs/watchdog-1.7b-v1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Organización: https://huggingface.co/observer-labs
- Sitio del autor: https://observer.to
- Kernel de evaluación: aliciajgonzalez/watchdog-1-7b-v1-eval (referenciado en la model card; no se proporciona URL directa)
