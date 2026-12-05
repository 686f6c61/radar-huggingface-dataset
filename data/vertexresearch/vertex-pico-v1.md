# VertexResearch/Vertex-Pico-v1

## Resumen

Vertex Pico v1 es un modelo de lenguaje base de 798.726 parámetros (0,8M) entrenado desde cero por Vertex Research. Se trata del primer lanzamiento de la serie Vertex Pico, una familia de modelos de tamaño extremadamente reducido orientada a investigación y a la evaluación comparativa de arquitecturas minúsculas. El modelo se distribuye bajo licencia Apache 2.0 y solo soporta inglés.

La relevancia del modelo no reside en su capacidad, sino en su papel como banco de pruebas: permite estudiar dinámicas de entrenamiento, tokenizadores y curvas de escalado en un régimen de menos de un millón de parámetros, con un coste computacional trivial. Emplea una arquitectura transformer de 3 capas, anchura 128 y 2 cabezas de atención, con embeddings atados y RoPE, junto con un tokenizador BPE a nivel de byte de 3.072 tokens.

El modelo fue entrenado sobre aproximadamente 155M tokens en una sola época y no está ajustado por instrucciones. El propio autor advierte que su salida es a menudo incoherente y factualmente incorrecta, por lo que debe tratarse exclusivamente como objeto de investigación. Existe una versión posterior, Vertex-Pico-v2, ya publicada como sucesora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (3 capas, anchura 128, 2 cabezas, embeddings atados, RoPE) |
| Parametros totales | 798.726 (0,8M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventana de atención de 1.024 tokens; hasta 2.048 posiciones con ventana deslizante |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo indica float32 para evaluación) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` por código personalizado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3 capas con anchura de 128 dimensiones y 2 cabezas de atención. Usa embeddings atados entre entrada y salida y codificación posicional rotatoria (RoPE). El tokenizador es un BPE a nivel de byte con un vocabulario de 3.072 tokens. La atención opera sobre una ventana de 1.024 tokens, con ventana deslizante más allá de ese límite y hasta 2.048 posiciones.

El entrenamiento se realizó desde cero sobre aproximadamente 155M tokens en una única época. La mezcla de datos incluye ClimbMix, DCLM-Edu, FineWeb-Edu, UltraX, TxT360 QA, Wikipedia, WikiHow, FineMath, MegaMath QA y SciQ; conviene señalar que ClimbMix está licenciado bajo CC-BY-NC 4.0, lo que afecta a la trazabilidad de los datos. No se documenta ninguna fase de RLHF, DPO ni ajuste por instrucciones, ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva a nivel de continuación de secuencia (modelo base, sin ajuste por instrucciones).
- Razonamiento aritmético elemental limitado, evaluado mediante ArithMark-3.
- Comprensión lectora básica y sentido común a pequeña escala (HellaSwag, ARC, PIQA).
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Modo thinking, visión o audio: no disponible.
- Capacidad especial: ninguna documentada más allá de su rol como base de investigación.

## Casos de uso

- Investigación sobre escalado en régimen submillonario: sirve para estudiar cómo se comportan curvas de pérdida, tokenizadores y mezclas de datos cuando el presupuesto de parámetros es mínimo, sin coste de cómputo relevante.
- Docencia y divulgación: permite ilustrar de forma tangible el funcionamiento interno de un transformer (3 capas, 2 cabezas) y ejecutarlo en cualquier portátil sin GPU.
- Pruebas de infraestructura de despliegue: útil para validar pipelines de `transformers`, serialización safetensors o carga con `trust_remote_code` antes de pasar a modelos mayores.
- Evaluación comparativa de modelos diminutos: sirve como referencia base en la Open SLM Leaderboard y en suites propias para calibrar métricas como HellaSwag o PIQA en este rango de tamaño.
- Generación de texto de relleno controlada: para pruebas de interfaz o maquetación donde el contenido no importa y se requiere una salida rápida y de coste nulo.
- Experimentos de destilación o inicialización: puede actuar como punto de partida o baseline en estudios de inicialización y transferencia a modelos ligeramente mayores.

## Benchmarks y rendimiento

Evaluación zero-shot en float32 sobre la totalidad de cada conjunto (sin submuestreo). Mejor puntuación por columna en negrita.

| Modelo | Params | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 | Intelligence Index |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Vertex Pico v1** | 0,80M | **27,49** | **32,03** | 21,59 | 54,24 | 28,30 | 4,68 |
| GPT-S-1.4M | 1,43M | 26,89 | 31,57 | 21,93 | **55,17** | 30,20 | **5,40** |
| Supra2-Nano | 0,80M | 26,81 | 30,81 | 20,65 | 53,43 | 29,00 | 3,76 |
| Sol-Milkshake | 2,99M | 25,02 | 29,76 | **22,70** | 52,50 | **30,60** | 3,16 |

Los resultados de Vertex Pico v1 proceden de evaluación propia del autor y están pendientes de verificación en la Open SLM Leaderboard. Las métricas HellaSwag, ARC y PIQA se obtuvieron con lm-evaluation-harness (acc_norm) y ArithMark-3 con su script oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en float32 (798.726 parámetros × 4 bytes ≈ 3,2 MB de pesos), por lo que cabe en cualquier GPU, CPU o incluso en memoria de un dispositivo embebido.
- GPU recomendadas: ninguna en particular; el modelo se ejecuta sin problemas en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobradamente suficiente.
- Cabe en GPU consumer: sí, en todas, incluidas las integradas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No se confirma soporte en vLLM, llama.cpp, Ollama o TGI, y el uso de código personalizado complica la conversión a GGUF.
- Latencia y throughput estimados: no disponible; por el tamaño, la latencia sería de milisegundos en CPU y prácticamente despreciable en GPU.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | HellaSwag | Intelligence Index | Disponibilidad |
|:---|:---:|:---:|:---:|:---:|:---:|:---|
| Vertex Pico v1 | 0,80M | 1.024 (hasta 2.048) | Apache 2.0 | 27,49 | 4,68 | Hugging Face |
| GPT-S-1.4M | 1,43M | No disponible | No disponible | 26,89 | 5,40 | Open SLM Leaderboard |
| Supra2-Nano | 0,80M | No disponible | No disponible | 26,81 | 3,76 | Open SLM Leaderboard |
| Sol-Milkshake | 2,99M | No disponible | No disponible | 25,02 | 3,16 | Open SLM Leaderboard |

Vertex Pico v1 lidera HellaSwag y ARC-Easy entre los modelos comparados, pero queda por detrás de GPT-S-1.4M en PIQA, ArithMark-3 e Intelligence Index global. Los datos de contexto y licencia de los competidores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No está ajustado por instrucciones: no sigue comandos ni mantiene formato conversacional.
- Salida frecuentemente incoherente y factualmente incorrecta, según advierte el propio autor; no debe usarse en aplicaciones con consecuencias reales.
- Ventana de contexto muy reducida (1.024 tokens efectivos, 2.048 posiciones máximas), insuficiente para documentos o diálogos largos.
- Solo inglés; sin soporte multilingüe.
- Riesgo elevado de alucinación y de sesgos heredados de los corpus de entrenamiento (FineWeb-Edu, Wikipedia, etc.), no evaluados ni mitigados.
- La mezcla de datos incluye ClimbMix bajo CC-BY-NC 4.0, lo que introduce una caveat de trazabilidad aunque los pesos se distribuyan como Apache 2.0.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el módulo antes de usarlo en entornos sensibles.
- Existe una versión posterior (Vertex-Pico-v2); se recomienda evaluar esta última para nuevos trabajos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VertexResearch/Vertex-Pico-v1
- Versión sucesora: https://huggingface.co/VertexResearch/Vertex-Pico-v2
- Open SLM Leaderboard (referencia de benchmarks comparados): no disponible como URL en la información proporcionada
- lm-evaluation-harness: no disponible como URL en la información proporcionada
- Paper o blog técnico: no disponible
