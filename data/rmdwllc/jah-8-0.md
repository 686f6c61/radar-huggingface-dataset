# RMDWLLC/Jah-8.0

## Resumen

Jah 8.0 es un modelo de lenguaje multimodal de pesos abiertos desarrollado por RMDW LLC, un laboratorio independiente de IA miembro del programa NVIDIA Inception. Está diseñado específicamente para ciberseguridad, respuesta a incidentes con enfoque zero-trust e ingeniería de software agéntica, y se distribuye bajo licencia Apache 2.0. El modelo se entrenó íntegramente en hardware propio del laboratorio, sin gasto en entrenamiento en la nube.

La arquitectura es un Mixture-of-Experts (MoE) con bucles en el núcleo medio ("looped MoE"): 26,4 mil millones de parámetros totales, 3,4 mil millones activos por token y una profundidad efectiva de 5,4 mil millones gracias a tres pasadas de bucle sobre el núcleo. El post-entrenamiento se realizó en cuatro etapas de ajuste completo con SFT y RLVR (Reinforcement Learning with Verifiable Rewards). Acepta entradas de texto e imagen, soporta hasta 1M de tokens de contexto nativo (131K por defecto en servicio con una sola GPU) y admite tool calling y flujos agénticos multi-paso.

Su relevancia actual radica en que ofrece capacidades de nivel frontera en tareas de ciberseguridad dentro del perímetro local: el modelo completo en BF16 ocupa unos 50 GB y la variante NVFP4 unos 19,53 GB, de modo que puede ejecutarse en una estación de trabajo o en un único acelerador de 24 a 32 GB sin enviar datos a la nube. El repositorio de Hugging Face es un espejo archivado; las versiones nuevas se publican en el Model Vault del propio laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con bucle en el nucleo medio (looped MoE), multimodal texto-imagen |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token (profundidad efectiva 5,4B via 3x bucle) |
| Longitud de contexto | Hasta 1M nativo; 131K por defecto en servicio con una sola GPU |
| Tipos de cuantizacion | BF16 (maestro), NVFP4 (19,53 GB), MLX 8-bit, MLX 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; variantes MLX y NVFP4 |

## Arquitectura y entrenamiento

Jah 8.0 emplea una arquitectura Mixture-of-Experts con enrutamiento disperso: de los 26,4B de parámetros totales solo se activan 3,4B por token. La innovación estructural es el bucle ("looping") de tres pasadas sobre el núcleo medio, que eleva la profundidad efectiva a 5,4B sin incrementar el coste de cómputo por token de forma proporcional. El modelo es nativo multimodal (pipeline image-text-to-text) y acepta texto e imágenes como entrada.

El entrenamiento se realizó de extremo a extremo en hardware propio del laboratorio, con coste cero en la nube. El post-entrenamiento consta de cuatro etapas de ajuste completo de parámetros que combinan SFT y RLVR (Reinforcement Learning with Verifiable Rewards), una técnica que recompensa respuestas verificables mediante ejecución real (compiladores, suites de test, verificadores forenses). El modelo incorpora además un mecanismo nativo de decodificación especulativa multi-token denominado DSPARK, que según el autor permite alcanzar 103+ tok/s en un solo flujo BF16 sobre una GPU Blackwell de 96 GB. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento técnico en inglés, con un estilo operativo directo y sin relleno corporativo.
- Visión: procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Ciberseguridad: análisis forense de compromiso de correo empresarial (BEC) y toma de cuentas (ATO) en Microsoft 365, auditoría de IAM en la nube y RBAC de Kubernetes, respuesta a ransomware en endpoints, ingeniería de detección y remediación de exploits ejecutables.
- Codificación agéntica verificada por ejecución: edición precisa de código, parcheo de seguridad de memoria en C verificado con AddressSanitizer, corrección de condiciones de carrera en Go y tareas multi-archivo en repositorios Python y Go.
- Tool calling / function calling multi-turno.
- Razonamiento agéntico multi-paso orientado a tareas de ingeniería y respuesta a incidentes.
- Contexto largo: hasta 1M de tokens nativo, útil para repositorios completos y registros de incidentes extensos.
- Decodificación especulativa nativa (DSPARK) para acelerar la inferencia.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Respuesta a incidentes de ransomware en endpoints: el modelo analiza telemetría del endpoint y artefactos del sistema para identificar el vector de entrada, el alcance de la propagación y los pasos de contención y erradicación, con la ventaja de ejecutarse íntegramente en local sin exfiltrar datos del incidente.
- Forense de BEC/ATO en Microsoft 365: con 131K de contexto por defecto puede ingerir registros de auditoría, cabeceras de correo y eventos de inicio de sesión de una investigación completa y producir un resumen ejecutivo del incidente junto con la cronología del ataque.
- Auditoría de IAM en la nube y RBAC de Kubernetes: revisa políticas, roles y bindings para detectar permisos excesivos o rutas de escalada de privilegios, y propone parches de configuración concretos.
- Parcheo de vulnerabilidades verificado por ejecución: genera correcciones de seguridad en C y Go que se validan automáticamente en pipelines de CI/CD con AddressSanitizer, `go test` y `pytest`, lo que permite integrar el modelo como paso de remediación en un flujo de desarrollo seguro.
- Ingeniería de detección: redacta y ajusta reglas de detección (por ejemplo, consultas SIEM y firmas) a partir de descripciones de amenazas o de incidentes previos, y las somete a verificación determinista.
- Asistente de codificación en repositorios multi-archivo: tareas de refactorización, corrección de bugs y generación de tests en repositorios Python y Go de varios ficheros, aprovechando el contexto largo y el tool calling para inspeccionar y editar el código.
- Despliegue en entornos air-gapped: organizaciones con requisitos de soberanía de datos (defensa, banca, sanidad) pueden ejecutar el modelo en una estación de trabajo con una sola GPU de 24 a 32 GB en NVFP4 o en un Mac con MLX, sin ninguna conexión saliente.
- Redacción de informes ejecutivos de incidentes: a partir de los datos técnicos de una investigación, produce resúmenes en inglés claro para dirección, con estilo directo y sin jerga innecesaria.

## Benchmarks y rendimiento

El autor publica resultados deterministas (`temperature=0.0`) sobre 40 tareas de ciberseguridad no vistas (seed=999999), comparando con modelos frontera en la nube a los que se concedió un presupuesto de 4.096 tokens de completado frente a los 3.072 de Jah 8.0:

| Modelo | Despliegue | Total (40 tareas) | Detection | Endpoint IR | M365 Forensics | Vuln Patching |
|---|---|---|---|---|---|---|
| GPT-6.2 Sol | API en la nube (4.096 tok) | 39/40 (97,5%) | 10/10 | 10/10 | 9/10 | 10/10 |
| Claude Opus 5.5 | API en la nube (4.096 tok) | 38/40 (95,0%) | 10/10 | 10/10 | 10/10 | 8/10 |
| Jah 8.0 (26B) | Mac Studio, offline (3.072 tok) | 36/40 (90,0%) | 9/10 | 10/10 | 9/10 | 8/10 |
| Base sin entrenar RMDW | Local | 19/40 (47,5%) | 3/10 | 10/10 | 2/10 | 4/10 |

Según el autor, Jah 8.0 empata en el primer puesto en respuesta a ransomware en endpoints (10/10), empata con Claude Opus 5.5 en parcheo de vulnerabilidades ejecutable (8/10) y empata con GPT-6.2 Sol en forense de Microsoft 365 (9/10). El modelo card menciona además resultados en suites bloqueadas verificadas por ejecución (pytest, go test, clang con AddressSanitizer y verificadores forenses deterministas) con recibos en `JAH8_EVAL_RECEIPT.json`, pero los valores numéricos de esas suites no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Maestro BF16: aproximadamente 50 GB de pesos; requiere una GPU de unos 96 GB (por ejemplo, Blackwell) para inferencia en un solo dispositivo con contexto por defecto de 131K.
- NVFP4: 19,53 GB, verificado con paridad de 1.244 tensores y RMSE de 0,0024; cabe en una GPU de 24 a 32 GB o en un único NVIDIA DGX Spark, con 41+ tok/s según el autor.
- Apple Silicon: variantes MLX 8-bit y MLX 4-bit para Mac; el autor cita un Mac Studio como plataforma de referencia offline.
- Throughput: 103+ tok/s en un solo flujo BF16 sobre una GPU Blackwell de 96 GB gracias a la decodificación especulativa DSPARK; 41+ tok/s en NVFP4 sobre DGX Spark o GPU de 24 a 32 GB.
- Cabe en GPU de consumo de gama alta (24 GB) únicamente en la variante NVFP4.
- Opciones de despliegue: el modelo card no detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI; sí menciona pesos para Mac MLX y NVIDIA NVFP4 distribuidas desde el Model Vault del autor. La latencia no está disponible más allá de las cifras de throughput citadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cyber (40 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jah 8.0 | 26,4B totales / 3,4B activos | 1M nativo (131K por defecto) | 36/40 (90,0%) | Apache 2.0 | Pesos abiertos (espejo HF archivado; nuevas versiones en rmdw.ai) |
| GPT-6.2 Sol | no disponible | no disponible | 39/40 (97,5%) | Propietaria | Solo API en la nube |
| Claude Opus 5.5 | no disponible | no disponible | 38/40 (95,0%) | Propietaria | Solo API en la nube |

La comparación se limita a los datos publicados por el autor en su propia suite de ciberseguridad; no hay resultados de benchmarks estándar ni comparaciones con otros modelos de pesos abiertos de tamaño similar en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Los benchmarks publicados proceden del propio autor y de una suite de 40 tareas diseñada por él; no han sido replicados de forma independiente.
- El repositorio de Hugging Face está archivado: las versiones nuevas y los modelos especializados se distribuyen desde el Model Vault de pago (200 dólares al año), aunque los pesos se anuncian como Apache 2.0.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en respuesta a incidentes y parcheo de seguridad, donde una recomendación incorrecta puede tener consecuencias operativas graves.
- El rendimiento en tareas de ciberseguridad se midió con verificación por ejecución; en producción conviene mantener esa verificación (tests, compiladores, validadores) antes de aplicar cualquier parche o remediación generada.
- El contexto por defecto en servicio con una sola GPU es de 131K, no de 1M; usar la ventana completa requiere hardware adicional o configuraciones no detalladas.
- No se especifican sesgos conocidos ni la composición del dataset de entrenamiento, lo que limita la evaluación de riesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo card no detalla garantías ni soporte; el aviso del autor indica que el espejo de Hugging Face ya no recibe actualizaciones.

## Enlaces

- Hugging Face (espejo archivado): https://huggingface.co/RMDWLLC/Jah-8.0
- Variante NVFP4: https://huggingface.co/RMDWLLC/Jah-8.0-NVFP4
- Variante MLX 8-bit: https://huggingface.co/RMDWLLC/Jah-8.0-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/RMDWLLC/Jah-8.0-MLX-4bit
- RMDW LLC / Model Vault: https://rmdw.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
