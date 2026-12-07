# sraivante/tiny-superfast-agentic-MLM-6.5m-v1

## Resumen

tiny-superfast-agentic-MLM-6.5m-v1 es un modelo seq2seq de 6.441.472 parámetros (≈6,4 M) desarrollado por el usuario sraivante, diseñado para convertir una orden corta hablada o escrita en un comando estructurado ejecutable por un programa. Cubre 371 acciones (audio, pantalla, Wi-Fi, aplicaciones, ficheros, temporizadores, energía, red, servicios y GPIO/I2C de Raspberry Pi) y entiende inglés, hinglish (hindi-inglés en grafía latina) y algo de hindi en devanagari. Su relevancia radica en que sustituye a un LLM grande en la fase de comprensión de un asistente local: la inferencia corre solo en CPU con NumPy, sin GPU, sin PyTorch y sin conexión a internet.

La arquitectura es un Transformer encoder-decoder pequeño (la sigla "MLM" del nombre significa *micro language model*, no masked language model), que genera el comando token a token. El autor reporta una precisión del 97,53 % exacta sobre 6.611 comandos de plantillas no vistas (`test_strict`), 99,10 % en validación y 100 % sobre 461 formulaciones de Wi-Fi nunca vistas, con una latencia mediana de 18 ms en un portátil con i7-1360P y 30 ms en una Raspberry Pi 5.

El modelo solo analiza la orden: nunca ejecuta nada. El repositorio incluye un ejecutor de muestra que clasifica cada acción por riesgo (seguro, precaución, crítico) y pide confirmación antes de las acciones peligrosas. Está pensado como la pieza intermedia entre un ASR (Whisper, Vosk, etc.) y un ejecutor de comandos del sistema operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) |
| Parametros totales | 6.441.472 (≈6,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32; el modelo es tan pequeño que no se documentan cuantizaciones) |
| Idiomas soportados | en, hi (incluye hinglish, hindi-inglés en grafía latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | NPZ (`model/model.npz`, 23,9 MB, float32) y PyTorch (`pytorch/model.pt` para fine-tuning) |

## Arquitectura y entrenamiento

El modelo es un Transformer encoder-decoder de 6,4 M de parámetros que recibe el texto de la orden y emite el comando estructurado (nombre de acción más argumentos tipados) junto con una puntuación de confianza. El nombre incluye "MLM", pero el autor aclara explícitamente que significa *micro language model* y que no guarda relación con los modelos de lenguaje enmascarados tipo BERT. El catálogo de salida abarca 371 acciones predefinidas.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se indica que el modelo se evaluó sobre conjuntos separados por plantilla (`test_strict`, 6.611 comandos) y sobre 461 formulaciones de Wi-Fi no vistas, lo que sugiere un diseño de generalización a paráfrasis. La inferencia está implementada en NumPy puro, con un runtime propio (`runtime.CommandModel`) y ajuste de hilos OpenBLAS para el despliegue en Raspberry Pi 5.

## Capacidades

- Análisis de intención (intent classification) sobre un catálogo cerrado de 371 acciones.
- Relleno de slots (slot-filling) con argumentos tipados: valores numéricos, unidades, SSID y contraseña, pines GPIO, numeración de placa, etc.
- Comprensión de inglés, hinglish e hindi parcial en devanagari, incluyendo mezcla de idiomas en una misma frase.
- Generación de salida estructurada (JSON con acción, argumentos y confianza).
- Manejo de comandos con múltiples parámetros, como `connect_wifi {"ssid": ..., "password": ...}` o `shutdown {"amount": 10, "unit": "min"}`.
- Salida de confianza para permitir patrones de agente con umbral y escalado a un modelo mayor.
- Inferencia totalmente offline en CPU, sin dependencias de GPU ni de PyTorch en producción.
- Integración con cualquier ASR externo (Whisper, faster-whisper, Vosk) y con un ejecutor posterior.

## Casos de uso

- Asistente de voz personal en Raspberry Pi: se coloca un ASR ligero delante del modelo y un ejecutor detrás; el modelo convierte "board pin 11 pe led jalao" en `gpio_on {"pin": 11, "numbering": "board"}` y el ejecutor activa el pin, todo en local y con latencias de decenas de milisegundos.
- Control de domótica y dispositivos del hogar: comandos de volumen, pantalla, Wi-Fi, temporizadores y energía se resuelven sin salir a la nube, lo que es adecuado para entornos con requisitos de privacidad.
- Automatización de escritorio en Windows o Linux: el modelo interpreta órdenes como "10 min baad shutdown kar dena" y el ejecutor lanza el apagado programado, útil para scripts de administración personal.
- Kiosco o terminal de voz sin conectividad: al no requerir internet ni GPU, puede desplegarse en equipos aislados o con hardware muy limitado.
- Prototipado rápido de interfaces de voz: el repositorio incluye un bucle mínimo con faster-whisper que permite validar un pipeline ASR → parser → ejecutor en pocas líneas de código.
- Prefiltro en pipelines de agentes: cuando la confianza es alta y el riesgo es bajo se ejecuta directamente; cuando la salida es `clarify` o `unknown` se delega a un LLM mayor, reduciendo coste y latencia en el caso común.
- Investigación sobre modelos code-mixed: sirve como referencia pequeña y reproducible para estudiar el parseo de hinglish en tareas de intención y slots.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precisión exacta en `test_strict` (6.611 comandos de plantillas no vistas) | 97,53 % |
| Precisión en validación | 99,10 % |
| Precisión en 461 formulaciones de Wi-Fi no vistas | 100 % |
| Latencia mediana por comando (portátil i7-1360P) | 18 ms |
| Latencia mediana por comando (Raspberry Pi 5, 10 min de carga sostenida) | 30 ms |
| Tiempo de carga (portátil) | 0,13 s |
| Tiempo de carga (Raspberry Pi 5) | 0,20 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son las reportadas por el autor para la tarea específica de parseo de comandos.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es solo CPU. El fichero de pesos ocupa 23,9 MB en float32.
- GPU: no necesaria. El modelo no requiere CUDA ni tarjetas A100, H100 o RTX 4090.
- Cabe en cualquier CPU consumer, incluida una Raspberry Pi 5; el autor reporta 30 ms por comando en esa placa.
- Despliegue: runtime propio en NumPy (`runtime.CommandModel`), con ajuste de `OPENBLAS_NUM_THREADS` (4 en portátil, 2 en Raspberry Pi 5). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Throughput estimado: aproximadamente 33 comandos por segundo en el portátil de referencia y 33 por segundo en Raspberry Pi 5 según las latencias medianas reportadas (cálculo derivado de 18 ms y 30 ms por comando).
- Almacenamiento: el repositorio figura con 0,0 GB, aunque el fichero de pesos declarado es de 23,9 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-superfast-agentic-MLM-6.5m-v1 | 6,4 M | no disponible | Parseo de comandos de voz, 371 acciones | Apache 2.0 | Hugging Face |
| tiny-agentic-home-robotic-for-edge-device-v10 (mismo autor) | 23,9 M | no disponible | Parseo de comandos, basado en MiniLM | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo analiza comandos; no ejecuta acciones. El ejecutor incluido es una muestra de prueba, no un producto terminado.
- El catálogo está cerrado a 371 acciones: cualquier orden fuera de ese conjunto devolverá `unknown` o `clarify`.
- La cobertura lingüística se limita a inglés, hinglish y algo de hindi; no se documenta soporte de castellano ni de otras lenguas.
- No se detallan sesgos conocidos ni tasas de alucinación; al ser un modelo de clasificación cerrada, el riesgo principal es asignar una acción incorrecta con confianza alta, por lo que se recomienda el filtro por umbral y la puerta de riesgo del ejecutor.
- No se documenta la longitud de contexto, lo que limita el diseño de entradas largas o conversaciones multi-turno.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor advierte de que el ejecutor de muestra debe probarse en una máquina de pruebas y revisarse antes de ejecutar comandos.
- El ajuste de hilos OpenBLAS afecta al rendimiento; una configuración incorrecta puede degradar la latencia en Raspberry Pi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/tiny-superfast-agentic-MLM-6.5m-v1
- Modelo hermano (23,9 M, basado en MiniLM): https://huggingface.co/sraivante/tiny-agentic-home-robotic-for-edge-device-v10
