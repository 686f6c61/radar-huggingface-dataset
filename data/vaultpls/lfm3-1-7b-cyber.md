# vaultpls/LFM3-1.7B-Cyber

## Resumen

LFM3-1.7B-Cyber es un ajuste fino completo del modelo base LiquidAI/LFM3-1.7B-Base (1,73 mil millones de parametros), desarrollado por el usuario vaultpls y especializado en tareas de ciberseguridad. El modelo parte de la arquitectura LFM3 de Liquid AI, que combina capas de atencion con capas convolucionales personalizadas (ficheros `lfm3_conv.py`), y se ha entrenado sobre un corpus de 286.376 ejemplos de SFT en formato asistente, con 67,5 millones de tokens procedentes de 28 fuentes publicas de seguridad.

El ajuste se realizo en una unica GPU AMD Instinct MI300X bajo ROCm, durante 1 epoca y 5.719 pasos, con una duracion total de 51 minutos y un pico de VRAM de 85,4 GB. La evaluacion sobre 1.000 ejemplos retenidos muestra una mejora sustancial frente al modelo base: la puntuacion global pasa de 0,475 a 0,829, con mejoras especialmente marcadas en clasificacion de vulnerabilidades (de 0,67 a 0,99), deteccion de anomalias en logs HDFS (de 0,41 a 0,99) y analisis de eventos Sysmon (de 0,02 a 0,85).

El modelo es relevante porque demuestra que un ajuste fino de bajo coste sobre un modelo de 1,7B puede especializarse de forma notable en dominios tecnicos concretos, con requisitos de hardware modestos en inferencia (la cuantizacion GGUF Q4_K_M ocupa 1,04 GB). Su licencia es la LFM Open License v1.0, que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer con capas convolucionales personalizadas, `custom_code`) |
| Parametros totales | 1,73 mil millones (1.73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | bf16 (pesos originales) y GGUF Q4_K_M (5,05 bits por peso) |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (3,46 GB, bf16) y GGUF (1,04 GB, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 del modelo base de Liquid AI, que incorpora capas convolucionales personalizadas junto con mecanismos de atencion estandar. El codigo de modelado se distribuye en el propio repositorio (`modeling_lfm3.py`, `configuration_lfm3.py`, `lfm3_conv.py`), por lo que es necesario cargar el modelo con `trust_remote_code=True`. En transformers 5.x es obligatorio desactivar los kernels del Hub (`USE_HUB_KERNELS=NO`) para que las capas convolucionales de LFM3 funcionen correctamente.

El entrenamiento consistio en un ajuste fino completo en bf16 con perdida unicamente sobre los tokens del asistente. Se uso una epoca con tasa de aprendizaje 1e-5, programacion coseno, 171 pasos de calentamiento y AdamW fusionado (betas 0,9/0,95, weight decay 0,05). El batching se realizo por presupuesto de tokens (12.288 posiciones con relleno por lote, maximo 128 secuencias) con longitud maxima de 2.048 tokens. No se empleo gradient checkpointing porque resultaba 22 veces mas lento en esta arquitectura. La perdida final (EMA) fue de 0,165.

El corpus de entrenamiento contiene 286.376 ejemplos de SFT (67.577.279 tokens) construidos a partir de 28 fuentes publicas, entre ellas NSL-KDD y UNSW-NB15 para flujos de red (57.000 ejemplos), PhiUSIIL, PhishTank y urlhaus para phishing, CVE_CWE_2025, registros estilo NVD, CISA KEV y EPSS para vulnerabilidades, PrimeVul para vulnerabilidades en codigo, HDFS (Loghub) y muestras Sysmon EVTX para logs, MITRE ATT&CK y reglas Sigma para inteligencia de amenazas, y conjuntos de inyeccion de prompt, dominios DGA y triaje de alertas (HALO, JEV). Las licencias de cada fuente se registran en el script de construccion (`fetch.py`), e incluyen Apache-2.0, MIT, CC-BY/CC-BY-SA, CC-BY-NC-SA, GPL/LGPL y dominio publico.

## Capacidades

- Clasificacion de vulnerabilidades (CVE/CWE) y estimacion de severidad.
- Deteccion de anomalias en logs de sistema (HDFS, Sysmon EVTX).
- Analisis de flujos de red y clasificacion de trafico malicioso (NSL-KDD, UNSW-NB15).
- Deteccion de dominios DGA y de phishing en correo y URL.
- Deteccion de inyeccion de prompt.
- Triaje de alertas de seguridad y decisiones tipadas.
- Deteccion de vulnerabilidades en codigo fuente (PrimeVul).
- Generacion de texto conversacional en ingles con plantilla de chat y persona fija de analista de ciberseguridad.
- Soporte de modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Triaje automatizado de alertas de seguridad: el modelo puede clasificar alertas de SIEM o EDR en categorias tipadas y priorizar incidentes, aprovechando su entrenamiento especifico en conjuntos de triaje (HALO, JEV) y su salida concisa.
- Analisis de logs de sistema: puede procesar eventos Sysmon y logs HDFS para identificar anomalias, con una tasa de acierto del 0,85 en Sysmon y 0,99 en HDFS sobre el conjunto de evaluacion retenido.
- Clasificacion de vulnerabilidades CVE/CWE: util para enriquecer inventarios de activos o tickets de seguridad con categoria CWE y severidad estimada, aunque requiere verificacion humana por riesgo de alucinacion.
- Deteccion de phishing en correo y URL: el modelo puede evaluar remitentes, asuntos y enlaces sospechosos para generar una decision binaria o categorica, integrándose en pasarelas de correo.
- Analisis de flujos de red: clasificacion de trafico a partir de caracteristicas de flujo (estilo NSL-KDD) para deteccion de intrusiones en entornos con sensores de red.
- Deteccion de inyeccion de prompt: el modelo puede actuar como filtro previo en pipelines de LLM para identificar intentos de manipulacion en entradas de usuario.
- Revision de codigo en busca de vulnerabilidades: analisis de fragmentos de codigo para senalar patrones asociados a CWE, aunque con rendimiento mas limitado (0,50 en PrimeVul) que otras tareas.
- Generacion de reglas y resumenes de inteligencia de amenazas: a partir de descripciones de tacticas MITRE ATT&CK o indicadores, el modelo puede producir resumenes concisos para analistas.

## Benchmarks y rendimiento

Evaluacion sobre 1.000 ejemplos retenidos (maximo 100 por fuente), comparando el modelo base con el ajustado. La puntuacion es automatica (coincidencia exacta o por contencion para clasificacion, coincidencia de Event-ID para Sysmon y solapamiento de palabras >= 0,5 para QA extenso). El arnes de evaluacion es propio y los numeros no son directamente comparables con otros papers.

| Fuente de evaluacion | Base | Ajustado | n |
|---|---:|---:|---:|
| puyang (clasificacion de vulnerabilidades) | 0,67 | 0,99 | 100 |
| hdfs (anomalias en logs) | 0,41 | 0,99 | 100 |
| cybersectony (CWE) | 0,69 | 0,98 | 100 |
| dga-hunter | 0,49 | 0,91 | 100 |
| pirocheto (phishing) | 0,78 | 0,86 | 100 |
| sysmon | 0,02 | 0,85 | 100 |
| nsl-kdd (flujos de red) | 0,32 | 0,78 | 100 |
| deepset (inyeccion de prompt) | 0,52 | 0,76 | 100 |
| typed-decisions | 0,40 | 0,67 | 100 |
| primevul (deteccion de vulnerabilidades) | 0,45 | 0,50 | 100 |
| **Global** | **0,475** | **0,829** | **1.000** |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,5 GB de pesos mas overhead de activaciones y cache; con contexto de 2.048 tokens y `use_cache=False` (necesario por un bug de cache de LFM3) el consumo es menor.
- VRAM estimada con GGUF Q4_K_M (1,04 GB): cabe en GPUs consumer de 4-6 GB, como RTX 3050, RTX 4060 o superiores.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16 (RTX 3060, RTX 4070, RTX 4090, A10, L4); para entrenamiento se uso una AMD Instinct MI300X con 85,4 GB de pico.
- Cabe en GPU consumer: si, tanto en bf16 (a partir de 6-8 GB) como en GGUF Q4_K_M (a partir de 2-4 GB).
- Opciones de despliegue: transformers con `trust_remote_code=True` y `use_kernels=False`; llama.cpp mediante el GGUF incluido (verificar que la build soporte `lfm3`); no se documenta soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Cyber | 1,73B | 2.048 | Ciberseguridad (SFT) | LFM Open License v1.0 | Hugging Face (repo vaultpls) |
| LiquidAI/LFM3-1.7B-Base | 1,73B | no disponible | Base generalista | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Modelos de ciberseguridad de 1-3B | no disponible | no disponible | Ciberseguridad | no disponible | no disponible |

No se dispone de datos verificados de otros modelos especializados en ciberseguridad del mismo tamano en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Optimizado para respuestas concisas de clasificacion y triaje bajo una persona fija ("You are a cybersecurity analyst."); no es un modelo de chat generalista.
- Solo ingles; no se ha evaluado en otros idiomas.
- La evaluacion se realizo unicamente sobre la particion retenida del propio corpus de entrenamiento, no sobre un benchmark independiente, por lo que los resultados pueden estar sesgados al alinearse con la distribucion de entrenamiento.
- Riesgo de alucinacion en detalles de CVE y de sobreestimar o subestimar la severidad de vulnerabilidades; es obligatorio verificar antes de actuar.
- Licencia LFM Open License v1.0: revisar los terminos antes de cualquier uso comercial.
- Requiere `trust_remote_code=True` y ejecucion de codigo personalizado del repositorio (`modeling_lfm3.py`, `lfm3_conv.py`), lo que implica riesgos de seguridad en la carga.
- En transformers 5.x es necesario definir `USE_HUB_KERNELS=NO` y usar `use_kernels=False`; ademas, `use_cache=False` evita un bug de cache de LFM3, con la penalizacion de rendimiento que ello conlleva.
- El GGUF Q4_K_M requiere una build de llama.cpp que soporte la arquitectura `lfm3`; no se garantiza compatibilidad con versiones antiguas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vaultpls/LFM3-1.7B-Cyber
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia: https://huggingface.co/vaultpls/LFM3-1.7B-Cyber/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
