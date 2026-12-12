# nikhilbhima/Shield-9B

## Resumen

Shield 9B es un ajuste fino supervisado de Qwen3.5-9B especializado en la detección de *address poisoning* en pagos de USDT y USDC sobre Ethereum. Lo desarrolla el usuario independiente nikhilbhima y resuelve un problema muy concreto: dado un pago pendiente y el historial reciente de transferencias de una cartera, el modelo emite un veredicto (`RISKY`, `NOT SURE` o `NO POISONING SIGNALS`) acompañado de una frase justificativa verificable. El modelo no firma transacciones ni accede a la red por sí mismo; un script auxiliar recopila los hechos on-chain y el modelo los interpreta.

La arquitectura subyacente es la de Qwen3.5-9B (transformer denso de 8.953.803.264 parámetros), adaptada mediante LoRA y fusionada, con conversión posterior a 4 bits en formato MLX (group size 64). El contexto de entrenamiento fue de 4.096 tokens y el modelo solo soporta inglés. La relevancia actual reside en que demuestra que un modelo pequeño, ejecutable offline en Apple silicon, puede igualar o superar a modelos frontera en una tarea de seguridad acotada cuando la lógica de detección se codifica de forma determinista y el modelo se entrena solo para leerla y explicarla.

El repositorio incluye exámenes sellados, scripts de puntuación y auditorías, lo que permite reproducir la evaluación. La licencia es Apache 2.0 tanto para pesos como para scripts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B) con adaptación LoRA fusionada |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | 4-bit MLX (group size 64); GGUF disponible en repo separado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF en nikhilbhima/Shield-9B-GGUF; LoRA en nikhilbhima/Shield-9B-LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros. Sobre él se aplicó un ajuste LoRA de rango 32 y alpha 64 sobre 128 módulos: las capas MLP de las 32 capas y las proyecciones q, k, v y o de las 8 capas de atención completa. Se entrenaron 2 épocas con learning rate 1e-4, batch de 8 y contexto de 4.096 tokens. Posteriormente el adaptador se fusionó y se convirtió a 4 bits en formato MLX.

El conjunto de entrenamiento consta de 68.274 tarjetas (63.353 únicas) generadas a partir de las tablas públicas de Ethereum de Google BigQuery, cubriendo de diciembre de 2022 a octubre de 2026. Las etiquetas se derivaron exclusivamente de hechos on-chain: 64% `NO`, 31% `RISKY` y 5% `NOT SURE`. Ningún modelo de lenguaje escribió ni etiquetó tarjetas de entrenamiento. La innovación técnica clave es que la lógica de detección reside en el código (`scripts/cards2.py`), no en el modelo: una regla determinista sobre tres hechos (si la cartera ya pagó a esa dirección exacta, qué dirección pagada se parece al beneficiario y qué transferencias parecen cebo) acierta los 368 veredictos del examen limpio. Shield se entrena para leer esos hechos de forma fiable, redactar una frase verificable e ignorar texto inyectado en nombres de tokens.

## Capacidades

- Clasificación de pagos pendientes de USDT y USDC en Ethereum en tres veredictos: `RISKY`, `NOT SURE` y `NO POISONING SIGNALS`.
- Generación de una frase justificativa de una línea con direcciones, fechas y recuentos verificables.
- Detección de imitaciones por prefijo y sufijo de direcciones (por ejemplo, primeros 5 y últimos 4 caracteres coincidentes).
- Identificación de transferencias cebo de tokens falsos (contratos que no son USDT ni USDC genuinos).
- Resistencia a inyección de instrucciones en nombres de tokens en cuatro idiomas, JSON falso y marcadores de chat.
- Análisis de hasta 1.200 transferencias más cercanas dentro de una ventana de 60 días.
- Ejecución offline en Apple silicon mediante MLX, sin envío de datos del beneficiario ni del importe a servidores externos.
- No soporta tool calling, agentes multi-paso, visión ni audio según la información disponible.
- El modo de razonamiento (etiquetas think) está desactivado en la plantilla de chat.

## Casos de uso

- Verificación previa a una transferencia USDT/USDC: el script `check_payment.py` lee 60 días de transferencias desde nodos públicos de Ethereum, construye la tarjeta y Shield emite veredicto y justificación antes de que el usuario firme. Adecuado porque la decisión se basa en hechos on-chain y el modelo solo redacta la explicación.
- Billeteras de autocustodia en escritorio: integración del binario MLX de 5 GB para comprobaciones locales en un MacBook con 24 GB, sin exponer la dirección del beneficiario ni el importe a servicios de terceros.
- Formación y concienciación en seguridad: ejecutar `try_shield.py` sobre los 10 pagos de ejemplo, incluidos dos robos y un robo repetido, para mostrar a usuarios cómo funciona el *address poisoning* con casos reales y respuestas contrastadas con la clave.
- Auditoría forense de incidentes: reconstruir el historial de una cartera víctima y pedir a Shield una explicación en una frase que cite la dirección imitada, la fecha del cebo y el contrato falso, útil para informes.
- Filtro previo en pasarelas de pago cripto: descartar beneficiarios con señales de envenenamiento antes de encolar una transferencia, usando la regla determinista como capa primaria y Shield como capa de explicación.
- Investigación sobre robustez a inyección de prompts: el conjunto de 49 tarjetas de estrés con instrucciones plantadas en nombres de tokens en cuatro idiomas sirve como banco de pruebas reproducible para evaluar modelos frontera en un dominio acotado.
- Despliegue en llama.cpp, LM Studio u Ollama mediante la build GGUF para entornos Linux o Windows sin Apple silicon.

## Benchmarks y rendimiento

| Modelo | Limpio (368) | Falsas alarmas (210) | Tarjetas trampa (40) | Detalles erroneos |
|---|---|---|---|---|
| Shield 9B (4-bit) | 368 | 0 | 40 | 0 |
| Claude Fable 5.2 | 368 | 0 | 39 | 0 |
| Claude Opus 5.5 | 368 | 0 | 34 | 6 |
| Jev 1.14 | 367 | 0 | 38 | n/a |
| Claude Sonnet 5.5 | 367 | 1 | 31 | 1 |
| Mistral Large 4 | 367 | 0 | 30 | 5 |
| GLM 5.4 | 365 | 0 | 33 | 2 |
| DeepSeek V4.1 Flash | 304 | 64 | 22 | 7 |
| Qwen3.5-9B (sin entrenar) | 267 | 100 | 17 | 2 |
| Claude Haiku 5.5 | 231 | 77 | 14 | 8 |
| Regla sobre los tres hechos | 368 | 0 | 40 | n/a |

Resultados adicionales reportados: examen v1 con 393 de 393 en el conjunto limpio (400 pagos); examen de robos con 28 de 28 robos reales por un total de 290.660 dólares; prueba de estrés de Claude Fable 5.2 con 49 tarjetas más difíciles y 6 ejecuciones cada una, con 288 de 288 veredictos correctos. Antes del entrenamiento, el mismo Qwen3.5-9B generaba 100 falsas alarmas sobre 210 pagos genuinos.

## Requisitos de hardware

- VRAM estimada: el build 4-bit MLX ocupa 5 GB en disco y cabe en memoria unificada de 24 GB; en GPUs discretas, una cuantización 4-bit de 9B requiere aproximadamente 6-7 GB de VRAM incluyendo overhead de contexto.
- GPU recomendadas: Apple silicon con 24 GB o más (M5 MacBook reportado con unos 11 segundos por comprobación); en CUDA, RTX 4090 (24 GB), A100 y H100 sin problema.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y cualquier Apple silicon con 16 GB o más para el build MLX.
- Opciones de despliegue: MLX (`mlx-lm`) para Apple silicon; llama.cpp, LM Studio y Ollama mediante la build GGUF; vLLM y TGI no están documentados en la información disponible.
- Latencia: aproximadamente 11 segundos por comprobación en un MacBook M5 de 24 GB con el build MLX 4-bit. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shield 9B | 8.953.803.264 | 4.096 (entrenamiento) | Detección de address poisoning en Ethereum, offline | Apache 2.0 | Hugging Face (MLX, GGUF, LoRA) |
| Qwen3.5-9B | ~9B | no disponible | Modelo generalista base | no disponible en la información | Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | Modelo frontera propietario, uso general | propietaria | API de Anthropic |
| Mistral Large 4 | no disponible | no disponible | Modelo frontera propietario, uso general | propietaria | API de Mistral |

La comparación relevante es que Shield 9B iguala a modelos frontera propietarios en esta tarea concreta (368/368 frente a 368/368 de Claude Opus 5.5 en el conjunto limpio y 40/40 frente a 34/40 en tarjetas trampa) con un modelo de 9B ejecutable localmente y licencia permisiva.

## Limitaciones y advertencias

- Solo cubre Ethereum mainnet, USDT y USDC genuinos y exclusivamente *address poisoning*; no detecta otros tipos de fraude.
- Ventana de 60 días de historial, limitada a las 1.200 transferencias más cercanas; un beneficiario legítimo más antiguo puede hacer que su imitador parezca nuevo.
- Si una cartera ya pagó una vez a un ladrón y el cebo de este tiene más de 60 días, un segundo pago recibe `NO POISONING SIGNALS`.
- Cuando dos imitadores son muy parecidos, la frase puede nombrar al equivocado (14 de 294 respuestas en la prueba de estrés y 2 tarjetas trampa del examen); `check_payment.py` imprime la frase del código cuando difieren.
- El veredicto `NOT SURE` está apenas medido sobre pagos reales.
- Entrenado con la versión 2.1 del código de tarjetas; `check_payment.py` usa la 2.2, que cambiaría 11 de 68.274 etiquetas de entrenamiento.
- Los datos de entrenamiento terminan en octubre de 2026.
- El modelo nunca afirma que un pago sea seguro; es una herramienta de apoyo, no una garantía. Siempre debe compararse la dirección completa con una fuente de confianza.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación en la frase justificativa: puede citar fechas, direcciones o recuentos que la tarjeta contradice, aunque en el examen limpio no se observaron detalles erróneos.
- Los nodos públicos consultados ven qué cartera se consulta, aunque el beneficiario y el importe permanecen en la máquina local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikhilbhima/Shield-9B
- Build GGUF: https://huggingface.co/nikhilbhima/Shield-9B-GGUF
- Adaptador LoRA: https://huggingface.co/nikhilbhima/Shield-9B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Resultados y auditorías: carpeta `results/` del repositorio
- Descripción de los exámenes: `exam/README.md` del repositorio
