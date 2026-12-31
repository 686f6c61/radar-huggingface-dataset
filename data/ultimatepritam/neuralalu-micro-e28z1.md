# Ultimatepritam/NeuralALU-Micro-E28Z1

## Resumen

NeuralALU-Micro-E28Z1 es un checkpoint experimental de generación de texto desarrollado por Ultimatepritam, derivado del modelo TinyStories GPT-2 de 10 millones de parámetros de vijaymohan. Se trata de un GPT-2 de 67.678.432 parámetros con 52 bloques y anchura de 480 que incorpora, mediante ingeniería de pesos manual sin entrenamiento adicional, un circuito aritmético decimal y un lector de eventos capaz de resolver problemas de transferencias entre dos personas dentro de historias cortas y controladas. El contexto es de 512 tokens y la generación utiliza el pipeline estándar de Transformers sin calculadora externa ni clase de modelo personalizada.

Su relevancia es investigadora más que práctica: es un caso de estudio de interpretabilidad mecanística y de "weight engineering", en el que se insertan pesos programados a mano sobre un modelo de lenguaje base de juguete para ejecutar aritmética exacta. Hereda 250.560 parámetros entrenados de roles de evento de la variante E28Y, y la revisión E28Z1 añade las capacidades de negación y de transferencias denegadas.

No está pensado para uso en producción general: el propio autor recomienda usar una calculadora para trabajo real y advierte de errores confiados ante nombres poco familiares, pronombres, negaciones complejas y cantidades adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only GPT-2 (52 bloques, anchura 480) con circuito aritmético decimal y lector de eventos integrados en los pesos |
| Parametros totales | 67.678.432 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible; el autor recomienda FP32 en CPU y desaconseja FP16 (85.868 valores de parámetros exceden su rango finito) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors` en FP32, SHA-256 `1b6380236159c82f228d9c7d3538b7f0d5488ee7e6ab2a2e2ecb214f0240a9a2`) |

## Arquitectura y entrenamiento

El modelo es un GPT-2 de 52 bloques y anchura 480 (67,7 millones de parámetros en total, de los que 67,4 corresponden a los pesos del Hub). Sobre la base lingüística de vijaymohan (un GPT-2 de 10 millones de parámetros entrenado desde cero con TinyStories) se ha construido un circuito de aritmética decimal más un lector de eventos que detecta dos propietarios, sus cantidades iniciales y hasta dos sucesos en historias cortas. El circuito puede ignorar transferencias denegadas y objetos no relacionados.

El entrenamiento se estructura en dos etapas documentadas: primero se heredan 250.560 parámetros entrenados de roles de evento de la variante E28Y, y después E28Z1 añade pesos programados a mano sin entrenamiento adicional, lo que constituye la innovación principal del checkpoint (weight engineering y mechanistic interpretability aplicados a un LM). No se documentan datos de RLHF, DPO ni número de tokens de entrenamiento en la información disponible. El autor indica que la generación usa Transformers estándar con versiones de referencia PyTorch 2.8.0 y Transformers 4.57.3, en CPU FP32 y con una única petición sin padding.

## Capacidades

- Generación de texto en inglés sobre historias cortas y controladas (dominio TinyStories).
- Aritmética decimal exacta sobre cantidades de hasta cuatro dígitos, ejecutada por el circuito integrado en los pesos, sin calculadora externa.
- Comprensión de eventos de transferencia entre dos propietarios (dador y receptor) en una historia breve.
- Manejo de negaciones sencillas del tipo "did not give" (ignorar transferencias denegadas) y de objetos no relacionados.
- Distinción de preguntas sobre el dador o sobre el receptor (por ejemplo, "How many coins does Lila have now?" frente a "…does Omar have now?").
- Generación con API estándar de Transformers (`AutoModelForCausalLM` / `AutoTokenizer`) sin `trust_remote_code`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso general, visión, audio, modo de pensar ni multilingüismo más allá del inglés.

## Casos de uso

- Evaluación de interpretabilidad mecanística: sirve como modelo de juguete controlado para estudiar cómo se representan circuitos aritméticos dentro de un transformer, ya que el autor publica el compilador del circuito (`circuit28z1.py`) y el informe de evaluación.
- Investigación en weight engineering: permite reproducir la inserción manual de pesos y comparar el comportamiento antes y después de la programación (por ejemplo, heredando los 250.560 parámetros de E28Y).
- Validación de experimentos de razonamiento aritmético en tareas de libros de texto: los datasets SVAMP y MAWPS se emplearon durante el desarrollo, por lo que el checkpoint sirve como punto de partida reproducible para medir subconjuntos elegibles.
- Entrenamiento y demostración en un GPT-2 reducido: por su tamaño (67 M de parámetros, repo de 0,3 GB) cabe en CPU y permite ejecutar experimentos docentes sobre circuitos de aritmética y negación.
- Análisis de fallos y robustez ante negaciones: el checkpoint permite reproducir sistemáticamente fallos como los 24 ejemplos con "At no point did", útiles para diseñar pruebas adversariales.
- Base para prototipos de laboratorio de circuitos: la demo Circuit Lab y los scripts de evaluación permiten probar modificaciones del circuito (cambiar el número de eventos, propietarios o roles) antes de aplicar la técnica a modelos mayores.
- Pruebas de inferencia en CPU FP32: útil como caso de referencia para pipelines de Transformers en entornos sin GPU (el autor configura dos hilos de CPU y una única petición).

## Benchmarks y rendimiento

Evaluaciones publicadas por el autor en la model card (respuestas exactas incluyendo el token de fin):

| Evaluacion | Resultado |
|---|---:|
| Controles de aritmética directa | 28.006 / 28.006 |
| Preguntas controladas con dos propietarios | 1.152 / 1.152 |
| Panel de transferencias escrito por el autor (primera ejecución) | 355 / 480 |
| SVAMP, subconjunto elegible | 233 / 533 |
| MAWPS, subconjunto elegible | 138 / 193 |
| SVAMP, completo | 262 / 1.000 |
| MAWPS, completo | 640 / 2.065 |

Además, el panel de transferencias produjo 30 falsas activaciones sobre 120 prompts no aptos, y los 24 ejemplos con "At no point did" fallaron en su totalidad. Los datasets públicos se usaron durante el desarrollo. La prueba ciega E29 evaluó un checkpoint distinto (E28); la revisión de negación de E28Z1 no está incluida en esa prueba.

## Requisitos de hardware

- Inferencia en CPU en FP32, con dos hilos sugeridos por el autor; el modelo pesa 67,7 M de parámetros (repo de 0,3 GB), por lo que caben en memoria RAM convencional.
- El autor recomienda evitar FP16 porque 85.868 valores de parámetros exceden el rango finito de FP16.
- No se documenta cuantización disponible; no hay estimaciones publicadas de VRAM para GPU, ni recomendaciones de GPU concretas.
- Cabe en GPU de consumo por tamaño (67,7 M de parámetros en FP32 ocupan aproximadamente 0,27 GB solo de pesos), aunque no hay mediciones oficiales.
- Despliegue: Transformers estándar (`AutoModelForCausalLM`), con etiquetas de text-generation-inference y endpoints_compatible en el Hub; no se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el autor solo indica CPU FP32 y una petición a la vez.
- Requisitos de ejecución: PyTorch 2.8.0 y Transformers 4.57.3 como versiones de referencia, `trust_remote_code=False` y `add_special_tokens=False`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| NeuralALU-Micro-E28Z1 | 67.678.432 | 512 | GPT-2 con circuito aritmético y lector de eventos programados en los pesos | No disponible | Hugging Face, 0 descargas, 1 like |
| vijaymohan/gpt2-tinystories-from-scratch-10m (modelo base) | ~10 M (según nombre del repositorio) | No disponible | GPT-2 TinyStories entrenado desde cero | No disponible | Hugging Face |
| E28Y (variante anterior de NeuralALU) | No disponible | No disponible | Misma familia, con 250.560 parámetros entrenados de roles de evento | No disponible | No disponible |
| E28 (checkpoint usado en la prueba ciega E29) | No disponible | No disponible | Versión previa a la revisión de negación de E28Z1 | No disponible | No disponible |

No se dispone de datos comparativos con modelos de mayor escala o de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Recomendación explícita del autor: usar una calculadora para trabajo real y limitar las cantidades a cuatro dígitos.
- El modelo puede producir una lectura incorrecta del problema y, aun así, calcular correctamente, lo que dificulta detectar el error en producción.
- Fallos confiados ante nombres poco familiares, negaciones complejas (todos los 24 ejemplos con "At no point did" fallaron), pronombres y cantidades adicionales.
- Las transferencias denegadas funcionan solo de forma parcial: 30 falsas activaciones sobre 120 prompts no aptos.
- Solo inglés y contexto de 512 tokens; orientado a historias cortas TinyStories, no a texto general ni a tareas abiertas.
- Restricciones de licencia no disponibles: no se puede verificar la compatibilidad con uso comercial ni las condiciones de redistribución.
- Desaconsejado FP16 por desbordamiento de rango finito en 85.868 valores de parámetros; no se documenta cuantización segura.
- Los benchmarks corresponden a evaluaciones internas del autor; parte de los datasets (SVAMP, MAWPS) se usó durante el desarrollo, y la revisión de negación E28Z1 no se validó en la prueba ciega E29.
- El modelo base procede de un TinyStories de 10 M de parámetros: la calidad lingüística fuera de su dominio es muy limitada.
- Checkpoint recién creado (0 descargas, 1 like): muy poca validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Ultimatepritam/NeuralALU-Micro-E28Z1
- Demo Circuit Lab: https://huggingface.co/spaces/Ultimatepritam/NeuralALU-Circuit-Lab
- Informe de experimento: https://github.com/ultimatepritam/NeuralALU/blob/main/EXPERIMENT28z1.md
- Hashes de ficheros: https://github.com/ultimatepritam/NeuralALU/blob/main/build28z1.json
- Compilador del circuito: https://github.com/ultimatepritam/NeuralALU/blob/main/circuit28z1.py
- Repositorio NeuralALU: https://github.com/ultimatepritam/NeuralALU
- Modelo base en Hugging Face: https://huggingface.co/vijaymohan/gpt2-tinystories-from-scratch-10m/tree/05adc1f2172f56876246fa05eb1ddb1c3bb7b6e8
- Atribución upstream: `NOTICE.md` (en el repositorio del modelo)
