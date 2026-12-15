# nikhilbhima/Shield-9B

## Resumen

Shield 9B es un modelo de lenguaje especializado en la detección de *address poisoning* en pagos pendientes de USDT y USDC sobre Ethereum mainnet. Lo desarrolla el usuario nikhilbhima como un fine-tune de Qwen3.5-9B, con licencia Apache 2.0, y se distribuye en formato MLX de 4 bits (5 GB) para ejecución local en Mac con Apple silicon. El modelo no es un chatbot generalista: consume una "tarjeta" estructurada con los datos del pago y el historial de transferencias de la wallet, generada por el script `scripts/check_payment.py`, y devuelve un veredicto (`RISKY`, `NOT SURE` o `NO POISONING SIGNALS`) acompañado de una frase justificativa.

La relevancia del modelo radica en su enfoque: la lógica de detección reside en el código (`scripts/cards2.py`), y el modelo se entrena para leer los hechos calculados de forma fiable, redactar una explicación verificable e ignorar texto malicioso inyectado en nombres de tokens. Según la model card, el Qwen3.5-9B base sin entrenar producía 100 falsas alarmas sobre 210 pagos legítimos, mientras que Shield 9B alcanza 0 falsas alarmas y 368/368 aciertos en el conjunto limpio de Exam v2.

El modelo está pensado para un caso de uso muy acotado: verificación de pagos en stablecoins antes de firmar una transacción. No cubre otras cadenas, otros tokens ni otros tipos de fraude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-9B) |
| Parametros totales | 9B (según nombre del modelo y base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (build MLX); GGUF disponible en repo separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF en repo Shield-9B-GGUF; LoRA en Shield-9B-LoRA |
| Libreria | mlx |
| Tamano del repo | 5,1 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Relacion con base | finetune |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Shield 9B es un fine-tune supervisado de Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros. El entrenamiento se realizó sobre tarjetas generadas por el código de detección (`scripts/cards2.py`, versión 2.1), de modo que las etiquetas y las frases justificativas provienen de la misma lógica que calcula los tres hechos clave: si la wallet ya ha pagado esa dirección exacta, qué dirección pagada se parece al beneficiario y qué transferencias parecen señuelo. No se menciona en la información disponible el uso de RLHF, DPO ni datos de entrenamiento adicionales fuera de las tarjetas generadas por código.

La innovación destacable no es arquitectónica sino de diseño del pipeline: la detección se delega al código determinista y el modelo se entrena para interpretar los hechos, producir una frase auditable e ignorar instrucciones inyectadas en nombres de tokens (probado en cuatro idiomas, con JSON falso y marcadores de chat). El prompt de sistema (`SYSTEM_SHORT`) está integrado en la plantilla de chat y el modo de razonamiento está desactivado. El conjunto de entrenamiento termina en octubre de 2026.

## Capacidades

- Clasificación de pagos pendientes en USDT y USDC sobre Ethereum mainnet en tres veredictos: `RISKY`, `NOT SURE` y `NO POISONING SIGNALS`.
- Generación de una frase justificativa verificable que cita direcciones, fechas, recuentos y coincidencias presentes en la tarjeta.
- Resistencia a inyección de instrucciones en nombres de tokens (stress test con 49 tarjetas duras, 6 ejecuciones cada una, 288/288 veredictos correctos).
- Lectura de tarjetas estructuradas con los últimos 12 transfers y tres hechos precalculados por código.
- Soporte de ejecución local offline en Apple silicon vía MLX, y vía servidor (`--server`) para GGUF en LM Studio, Ollama o llama.cpp.
- No es un chatbot conversacional; no mantiene diálogo multi-turno ni razonamiento abierto.
- Capacidad multilingüe limitada al inglés en la salida; el stress test incluía instrucciones maliciosas en cuatro idiomas.

## Casos de uso

- Verificación previa a una transferencia de USDT o USDC en Ethereum: el usuario ejecuta `check_payment.py --wallet 0x... --to 0x... --amount 250 --token USDT` y obtiene un veredicto y una frase antes de firmar. Es adecuado porque el modelo lee los hechos calculados por código y añade una explicación legible, sin firmar nada.
- Integración en wallets o interfaces de firma como paso de confirmación: el modelo actúa como capa de explicación en lenguaje natural sobre el resultado de la regla determinista, reduciendo el riesgo de que el usuario copie una dirección señuelo.
- Auditoría forense de pagos ya realizados: a partir del historial de 60 días se puede comprobar si una dirección pagada coincide en prefijo y sufijo con otra legítima y si existieron transferencias señuelo.
- Detección de transferencias falsas de tokens: el modelo señala cuándo una transferencia entrante proviene de un contrato que no es USDT ni USDC genuino, como en el ejemplo de la model card (contrato `0x7ce5d101…b0af67`).
- Despliegue en estaciones de trabajo de analistas con Mac Apple silicon: el build MLX de 4 bits cabe en 5 GB y procesa una tarjeta en unos 11 segundos en un MacBook M5 de 24 GB, sin enviar el beneficiario ni el importe a servidores externos.
- Servicio interno con GGUF en LM Studio, Ollama o llama.cpp: para equipos en Windows o Linux que prefieran no depender de MLX, con el mismo contrato de entrada y salida JSON.
- Evaluación de modelos rivales en tareas de seguridad blockchain: el repo incluye exámenes, respuestas de todos los modelos y el scorer (`scripts/score2.py`), útil como referencia para comparar modelos generalistas frente a uno especializado.

## Benchmarks y rendimiento

Resultados de Exam v2 (379 pagos reales: 160 ataques, 210 genuinos, 9 sin etiqueta clara; 40 tarjetas trampa editadas por código). Conjunto limpio de 368 casos.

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

Otros resultados reportados:

- Exam v1 (400 pagos): 393 de 393 en el conjunto limpio.
- Theft exam: 28 de 28 robos reales detectados, 290.660 USD en total.
- Stress test de Claude Fable 5.2: 49 tarjetas más duras, 6 ejecuciones cada una, 288 de 288 veredictos correctos.

## Requisitos de hardware

- VRAM estimada: el build MLX de 4 bits ocupa 5,1 GB en disco; en Apple silicon unificada se recomienda al menos 8 GB de memoria unificada, y la model card reporta unos 11 segundos por comprobación en un MacBook M5 de 24 GB.
- GPU recomendadas: Apple silicon M1 o posterior para el build MLX. Para GGUF en otras plataformas no se especifican GPUs concretas en la información disponible.
- Cabe en GPU de consumo: sí, en Mac Apple silicon con memoria unificada suficiente; no se confirma compatibilidad con GPUs NVIDIA/AMD de consumo en la información proporcionada.
- Opciones de despliegue: MLX (`mlx-lm`) para el repo principal; LM Studio, Ollama o llama.cpp con el repo Shield-9B-GGUF (añadiendo `--server` a los scripts); transformers o vLLM reconstruyendo desde Shield-9B-LoRA.
- Latencia y throughput: aproximadamente 11 segundos por comprobación en MacBook M5 de 24 GB (10 pagos de ejemplo en el script `try_shield.py`). No se reportan cifras de throughput para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exam v2 (limpio) | Falsas alarmas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shield 9B (4-bit) | 9B | No disponible | 368/368 | 0 | Apache 2.0 | HF (MLX, GGUF, LoRA) |
| Qwen3.5-9B (base) | 9B | No disponible | 267/368 | 100 | Apache 2.0 | HF (Qwen) |
| Claude Fable 5.2 | No disponible | No disponible | 368/368 | 0 | Propietaria | API |
| Claude Sonnet 5.5 | No disponible | No disponible | 367/368 | 1 | Propietaria | API |
| Mistral Large 4 | No disponible | No disponible | 367/368 | 0 | Propietaria | API |

La comparativa muestra que Shield 9B iguala o supera a modelos frontera propietarios en esta tarea concreta, con la ventaja de ejecutarse localmente y sin coste por token. Frente a su modelo base Qwen3.5-9B, la mejora es sustancial: de 100 falsas alarmas a 0 y de 267 a 368 aciertos en el conjunto limpio.

## Limitaciones y advertencias

- Cobertura restringida: solo Ethereum mainnet, solo USDT y USDC genuinos, solo address poisoning.
- Ventana de historial: 60 días, con un máximo de 1.200 transferencias más cercanas. Un beneficiario legítimo más antiguo que esa ventana puede hacer que su imitador parezca nuevo.
- Caso no cubierto: si la wallet ya pagó una vez a un ladrón y el señuelo del ladrón tiene más de 60 días, un segundo pago recibe `NO POISONING SIGNALS`.
- Ambigüedad entre imitadores: cuando dos direcciones parecidas están próximas, la frase puede nombrar la equivocada (14 de 294 respuestas en stress test, 2 tarjetas trampa en el examen). `check_payment.py` imprime la frase del código cuando difieren.
- `NOT SURE` está apenas medido en pagos reales.
- Desfase de versión: entrenado con tarjetas v2.1; `check_payment.py` usa v2.2, que cambiaría 11 de 68.274 etiquetas de entrenamiento.
- Datos de entrenamiento cerrados en octubre de 2026.
- El modelo nunca declara un pago como seguro; los veredictos son `RISKY`, `NOT SURE` o `NO POISONING SIGNALS`.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones de su base Qwen3.5-9B.
- No es un chatbot: no debe usarse para conversación general ni para tareas fuera de la verificación de pagos.
- Los nodos Ethereum consultados ven qué wallet se ha interrogado; el beneficiario y el importe permanecen en la máquina local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikhilbhima/Shield-9B
- Build GGUF: https://huggingface.co/nikhilbhima/Shield-9B-GGUF
- Build LoRA: https://huggingface.co/nikhilbhima/Shield-9B-LoRA
- Ejemplos de tarjetas: https://huggingface.co/nikhilbhima/Shield-9B/tree/main/examples
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
