# Thox-ai/thox-pro-24b

## Resumen

thox-pro-24b es una distribucion configurada de Devstral-Small-2-24B-Instruct-2512, el modelo de Mistral AI orientado a ingenieria de software y flujos de trabajo agenticos. El autor, Thox-ai, declara explicitamente que no ha entrenado los pesos: su aportacion consiste en la configuracion, una capa de agrupacion (clustering) y la documentacion, empaquetadas como build ejecutable en Ollama (etiqueta Q4_K_M de 15,18 GB).

El modelo resuelve la necesidad de ejecutar localmente un asistente de programacion con function calling y uso de herramientas sobre infraestructura propia, sin enviar codigo a servicios de terceros. Su base es un transformer de 24B parametros heredado de Devstral Small 2, con soporte de tool calling nativo y una postura agentica orientada a tareas de software engineering.

Es relevante porque ejemplifica una tendencia de 2026: derivaciones no entrenadas que redistribuyen modelos abiertos bajo configuraciones propias para inferencia local (llama.cpp, Ollama). La propia model card corrige afirmaciones de versiones anteriores (reclamos de cumplimiento ITAR, cifras de ahorro economico y resultados atribuidos indebidamente al release), lo que conviene tener presente al evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Devstral-Small-2-24B-Instruct-2512) |
| Parametros totales | 24B (segun nombre del modelo y base) |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M publicado (15,18 GB); soporte de cuantizacion GGUF generica via llama.cpp |
| Idiomas soportados | Ingles (etiqueta 'en' en metadatos) |
| Licencia | Apache-2.0 (terminos upstream de Mistral; ver advertencias) |
| Formato de pesos | GGUF (build Ollama `thox-pro-24b:latest`, 15.177.370.240 B) |

## Arquitectura y entrenamiento

La model card describe el modelo como una configuracion, no un entrenamiento: THOX no ha entrenado los pesos y todo lo hereda de mistralai/Devstral-Small-2-24B-Instruct-2512. La base es un transformer de 24B parametros de Mistral orientado a codigo agentico, con soporte nativo de function calling y tool use. El trabajo propio de THOX se limita a configuracion, una capa de clustering y documentacion; no se documentan datos de entrenamiento propios, token counts ni procesos de RLHF/DPO adicionales.

La unica cuantizacion publicada es Q4_K_M en formato GGUF, ejecutada mediante Ollama (version 0.40.22 en las pruebas del autor) y compatible con el ecosistema llama.cpp. La evaluacion publicada usa 50 items por conjunto, seed por item, sin modo de pensamiento y con prompt de sistema plano (se reemplaza el prompt de persona de la pagina), sobre una instancia GPU AWS (NVIDIA L40S).

## Capacidades

- Generacion de texto orientada a codigo y tareas de ingenieria de software.
- Function calling y tool use nativo, segun las capacidades de la base Devstral Small 2 24B y la integracion de herramientas del usuario.
- Flujos agenticos multi-paso para coding workflows (heredados del modelo base).
- Razonamiento matematico y de sentido comun medido en GSM8K, MATH niveles 1-4 y ARC-Challenge.
- Capacidad declarada de no invocar herramientas cuando ninguna encaja (100% en 100 prompts de control).
- Multilingue: no disponible; solo ingles declarado.
- Modo de pensamiento: no soportado (las evaluaciones se hicieron sin thinking mode).

## Casos de uso

- Asistencia de programacion local: ejecutar `ollama run Thox-ai/thox-pro-24b` en una estacion de trabajo para completado y refactorizacion de codigo, manteniendo el codigo fuera de servicios externos gracias a la inferencia local.
- Pipelines agenticos con herramientas: integrar el modelo como planificador que emite llamadas a funciones (`tool calls` nativas) en agentes que acceden a repositorios, terminales o APIs internas.
- Analisis de repositorios en CI/CD: usar la capacidad de tool calling para tareas de revision estatica o generacion de parches dentro de un runner con GPU, donde la latencia de red a un SaaS no es aceptable.
- Evaluacion de la propia configuracion: comparar la derivacion con su base (Devstral-Small-2-24B-Instruct-2512) en GSM8K, MATH y ARC para decidir si la configuracion THOX introduce regresiones.
- Automatizacion de tareas aritmeticas y de preguntas cortas: con mediana de 2 tokens de respuesta en ARC-Challenge y 256 en GSM8K, es util para Q&A de sentido comun con requisitos bajos de latencia.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse via Ollama en PC o GPU propio, permite cumplir politicas internas que prohien enviar codigo a terceros.
- Docencia y pruebas de agentes: los conjuntos de evaluacion y prompts publicados en la card permiten reproducir experimentos con seeds fijos.

## Benchmarks y rendimiento

Datos publicados por el autor (una ejecucion el 2026-12-13, Ollama 0.40.22, NVIDIA L40S, 50 items por conjunto, sin thinking mode, seed por item):

| Test | Base (Devstral-Small-2-24B-Instruct-2512) | thox-pro-24b |
|---|---|---|
| GSM8K accuracy | 92,0% | 92,0% |
| MATH L1-4 accuracy | 74,0% | 72,0% |
| ARC-Challenge accuracy | 94,0% | 92,0% |
| Tool calls: llamada nativa realizada | 96,0% | 96,0% |
| Tool calls: coincidencia exacta | 66,0% | 48,0% |
| Sin llamada cuando no hay herramienta aplicable | 100,0% | 100,0% |
| GSM8K mediana de tokens de respuesta | 256 | 256 |
| MATH mediana de tokens de respuesta | 476 | 469 |
| ARC mediana de tokens de respuesta | 2 | 2 |

Notas: la card indica ±4 puntos de margen a 150 items y ±7 a 50; los conjuntos solo tienen 50 items, por lo que las diferencias de 2 puntos se consideran empates. La caida mas relevante es la coincidencia exacta en tool calls (48% frente a 66%). Las cifras de SWE-Bench Verified y Terminal Bench que la card mencionaba anteriormente son de Mistral sobre el modelo base y no mediciones de THOX.

## Requisitos de hardware

- VRAM/RAM para el GGUF Q4_K_M publicado (15,18 GB): se recomienda al menos 16 GB de memoria utilizable; en GPU, una tarjeta de 16 GB puede alojarlo ajustado, y 24 GB o mas deja margen.
- GPU recomendadas: NVIDIA L40S (usada en las pruebas del autor), A100 y H100 para mayor throughput; en consumo, RTX 4090 (24 GB) es la opcion mas solida para el archivo Q4_K_M.
- No cabe en los dispositivos THOX: la propia card indica que ThoxMini y ThoxClip tienen 12 GB de RAM, insuficientes para el archivo de 15,2 GB. En consumer GPU cabe en 24 GB; en 12-16 GB habria que comprimir mas o usar offload parcial.
- Opciones de despliegue: Ollama (canal principal declarado), llama.cpp y servidores compatibles GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La card declara explicitamente que no reclama cifras de throughput, latencia, concurrencia ni uptime para este release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-pro-24b | 24B | No disponible | GSM8K 92%, MATH 72%, ARC 92%, exact tool match 48% | Apache-2.0 (upstream) | Ollama + Hugging Face (pagina de card) |
| Devstral-Small-2-24B-Instruct-2512 (base) | 24B | No disponible | GSM8K 92%, MATH 74%, ARC 94%, exact tool match 66%; cifras SWE-Bench de Mistral | Apache-2.0 (segun esta card) | Hugging Face, Mistral AI |
| Otras derivaciones cuantizadas GGUF de Devstral Small 2 | 24B | No disponible | No disponible | Apache-2.0 | Comunidad, Ollama / Hugging Face |

El modelo comparable directo es su propia base: en precision aritmetica y sentido comun los resultados son equivalentes o ligeramente inferiores, y en coincidencia exacta de tool calls la derivacion pierde 18 puntos. Para evaluar alternativas de otro autor no hay datos en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo entrenado por THOX: cualquier mejora o degradacion proviene de la configuracion y la cuantizacion Q4_K_M, y los benchmarks muestran caidas en MATH, ARC y, sobre todo, coincidencia exacta de tool calls (48% frente a 66% de la base).
- Muestras pequenas: las evaluaciones son de 50 items por conjunto, con margen publicado de ±7 puntos; no deben extrapolarse a produccion sin evaluacion propia.
- Solo ingles declarado en metadatos; comportamiento en castellano no evaluado.
- La card conserva una seccion de la version anterior con afirmaciones que no se re-midieron para esta pagina; se recomienda ignorar cifras no atribuidas expresamente al release actual.
- Historial de correcciones: versiones anteriores afirmaban cumplimiento ITAR, beneficios economicos por escenario, licencia MIT y atribuian a este release resultados SWE-Bench de la base. Todas esas afirmaciones se retiraron; si aparecen en documentacion derivada, son incorrectas.
- Riesgo de alucinacion estandar en modelos de 24B cuantizados a 4 bits; no hay medicion especifica de tasa de alucinacion.
- Licencia: la card indica Apache-2.0 como terminos upstream pero advierte que THOX no puede conceder MIT sobre pesos de Mistral; conviene verificar los terminos exactos del modelo base antes de uso comercial.
- El repositorio de Hugging Face es una pagina de model card y registro de empaquetado (tamano 0,0 GB); el build ejecutable se sirve desde Ollama. No hay pesos descargables directamente desde el repo de HF.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Thox-ai/thox-pro-24b
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Ejecucion en Ollama: `ollama run Thox-ai/thox-pro-24b`
- Recursos graficos citados en la card: https://huggingface.co/Thox-ai/thox-pro-24b/resolve/main/assets/thox-pro-24b-stack.png, https://huggingface.co/Thox-ai/thox-pro-24b/resolve/main/assets/thox-pro-24b-accuracy.png, https://huggingface.co/Thox-ai/thox-pro-24b/resolve/main/assets/thox-pro-24b-tools.png, https://huggingface.co/Thox-ai/thox-pro-24b/resolve/main/assets/thox-pro-24b-tokens.png
- Paper, blog o demo oficiales de THOX: no disponibles en la informacion proporcionada.
