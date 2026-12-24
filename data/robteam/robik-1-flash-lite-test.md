# RobTeam/Robik-1-Flash-Lite-Test

## Resumen

Robik-1-Flash-Lite-Test es un modelo de lenguaje de 84,6 millones de parámetros desarrollado por el equipo RobTeam. Entrenado desde cero con texto en ruso y código Python, y posteriormente ajustado con instrucciones conversacionales, está diseñado como un modelo experimental de tipo "tiny" con arquitectura Llama (RMSNorm, RoPE, GQA, SwiGLU y embeddings atados) y una longitud de contexto de 1024 tokens.

El modelo se distribuye en formato `safetensors` en float32 (338,6 MB) y cuenta además con un repositorio independiente de cuantizaciones GGUF para llama.cpp. Su utilidad práctica es limitada: los resultados de benchmarks publicados se sitúan mayoritariamente cerca del nivel aleatorio, lo que lo convierte en un modelo adecuado para pruebas de infraestructura, investigación en modelos diminutos o experimentación didáctica de entrenamiento, más que para aplicaciones de producción.

Su relevancia actual radica en la transparencia del proceso de entrenamiento: el autor publica el notebook de entrenamiento, los datasets y los resultados crudos de benchmarks, lo que lo convierte en un caso de estudio útil para entender el entrenamiento de modelos pequeños desde cero con recursos modestos (2 × Tesla T4).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (RMSNorm, RoPE, GQA, SwiGLU, embeddings atados) |
| Parámetros totales | 84.641.920 (84,64 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | float32 en `model.safetensors`; GGUF disponible en el repositorio `RobTeam/Robik-1-Flash-Lite-Test-GGUF` |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float32) y GGUF |

Datos arquitectónicos adicionales: 14 capas, dimensión oculta 640, 10 cabezas de atención y 2 KV-heads con head_dim 64, FFN de 1856, vocabulario de 32 768 tokens mediante byte-level BPE. Tamaño del repositorio: 0,3 GB. Tokens especiales: `<|unk|>`=0, `<|bos|>`=1, `<|eos|>`=2, `<|pad|>`=3, `<|im_start|>`=4, `<|im_end|>`=5.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer tipo Llama convencional, sin innovaciones destacables: RMSNorm para normalización, RoPE para codificación posicional, atención con Grouped Query Attention (GQA, 10 cabezas de consulta y 2 KV-heads), activación SwiGLU en la MLP y embeddings atados entre entrada y salida. Con 14 capas de dimensión 640 y FFN de 1856, es un modelo puramente denso y de tamaño reducido.

El entrenamiento se dividió en dos fases. La fase de preentrenamiento consumió 5,06 GB de texto (645 203 documentos, 976 015 097 tokens según una tabla y 974 913 536 según el texto; la propia model card ofrece cifras ligeramente distintas): 3,06 GB en ruso y 2,00 GB en Python. Se realizaron 3719 pasos con un batch de 262 144 tokens y learning rate de 6e-4, durante 8,11 horas en 2 × Tesla T4, alcanzando un validation loss de 1,2338 (perplexity 3,43). La segunda fase fue un SFT con 16 657 diálogos (Saiga: 5687, OpenHermes-2.5: 8177, UltraChat-200k: 2637, ejemplos de personalidad: 156) durante 2 épocas (260 pasos, LR 2e-4, 8,9 minutos), computando la pérdida solo sobre las respuestas del asistente. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con formato de chat `<|im_start|>role\ncontent<|im_end|>`.
- Identidad propia: el modelo conoce su nombre y su creador, y responde correctamente a preguntas como "¿Crees que eres?" o "¿Cómo te llamas?".
- Capacidad de generación de código en Python limitada por el tamaño del modelo (formalmente entrenado con corpus de Python, pero con HumanEval pass@1 de 0,0).
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni modo de razonamiento (etiquetas think).
- Capacidades multilingües limitadas a ruso e inglés; el resto de idiomas no están documentados como soportados.
- Capacidades matemáticas y de razonamiento aritmético muy limitadas (GSM8K exact match 2,5; SimpleAR 0,0).
- Longitud de contexto corta (1024 tokens), sin extensiones tipo RoPE scaling documentadas.

## Casos de uso

- Pruebas de infraestructura y pipelines de despliegue: un modelo de 84,6 M de parámetros en float32 que ocupa ~339 MB permite validar integraciones con transformers, llama.cpp o servidores de inferencia a coste mínimo.
- Experimentación didáctica en entrenamiento desde cero: el modelo incluye notebook de Kaggle, datasets de preentrenamiento y SFT, y resultados crudos de benchmarks, siendo un caso práctico de estudio para aprender el pipeline completo con GPUs modestas.
- Evaluación de técnicas de cuantización y medición de impacto: la disponibilidad simultánea de pesos float32 y GGUF permite comparar pérdida de calidad al cuantizar en un modelo pequeño.
- Generación de plantillas o respuestas muy acotadas en ruso: preguntas de identidad, saludos o respuestas cortas con formato fijo, donde el modelo rinde de forma aceptable.
- Benchmarking de frameworks de inferencia (TGI, vLLM, llama.cpp, transformers): útil como carga ligera para comparar latencia y throughput entre herramientas.
- Investigación en arquitecturas transformer de escala reducida: reproduce una config (14 capas, dimensión 640) útil como línea base controlada para comparar mejoras de arquitectura o datos de entrenamiento.

## Benchmarks y rendimiento

Los resultados fueron medidos en CPU por el autor sobre el modelo float32, con 4 hilos, seed 42 y generación codiciosa. Tareas en inglés con selección por logprobabilidad (MMLU 5-shot, resto 0-shot):

| Tarea | Métrica | Resultado | Nivel aleatorio |
|---|---|---:|---:|
| MMLU | acc | 26,1 | 25 |
| HellaSwag | acc_norm (acc) | 33,80 (24,40) | 25 |
| ARC-Easy | acc | 24,6 | 25,02 |
| ARC-Challenge | acc | 24,7 | 25 |
| OpenBookQA | acc | 25,6 | 25 |
| PIQA | acc | 50,2 | 50 |
| WinoGrande | acc_norm | 49,2 | 50 |
| GSM8K | exact match | 2,5 | 0 |
| HumanEval | pass@1 | 0,0 | 0 |

MERA (tareas en ruso, 0-shot):

| Tarea | Métrica | Resultado | Nivel aleatorio |
|---|---|---:|---:|
| ruMMLU | acc | 25,3 | 25 |
| ruOpenBookQA | acc | 28,0 | 25 |
| ruWorldTree | acc | 24,4 | 25 |
| RWSD | acc | 44,7 | 50 |
| RuTIE | acc | 49,0 | 50 |
| PARuS | acc | 49,7 | 50 |
| RuCB | acc | 34,7 | 33,33 |
| MathLogicQA | acc | 24,3 | 25 |
| BPS | acc | 52,4 | 50 |
| SimpleAR | exact match | 0,0 | 0 |
| LCS | exact match | 8,0 | 0 |

Media aritmética en las 11 tareas MERA: 30,9 (con niveles aleatorios heterogéneos). Prácticamente todos los resultados están dentro de unos pocos puntos del azar, salvo HellaSwag con acc_norm de 33,80 frente a 25,00. Las tareas generativas (GSM8K, HumanEval, SimpleAR) son prácticamente nulas.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: ~340 MB de pesos más estado de activación, inferior a 1 GB en la práctica.
- En cuantizaciones GGUF (Q4/Q8, en repositorio separado), huella previsiblemente inferior a 100 MB, aunque el autor no publica cifras concretas.
- Cabe sin problemas en GPUs de consumo de cualquier generación reciente (RTX 3060, RTX 4090, etc.) y también en CPU, donde el autor realizó sus benchmarks.
- Opciones de despliegue documentadas o compatibles: transformers (probado en 4.46.3 y 5.27.1), llama.cpp (vía GGUF en repositorio aparte); TGI y vLLM aparecen como tags en el Hub (`text-generation-inference`, `endpoints_compatible`) pero sin confirmación de funcionamiento documentada.
- Latencia y throughput estimados: no disponibles de forma numérica; el autor solo indica que las pruebas se ejecutaron en CPU con 4 hilos.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables de la misma familia y tamaño; se referencia solo el modelo para comparación con alternativas conceptuales de escala similar, con datos no verificados:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Robik-1-Flash-Lite-Test | 84,6 M | 1024 | ru, en | No disponible | Hugging Face |
| Modelos tiny tipo Qwen o SmolLM (referencia) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han hallado datos fiables sobre alternativas equivalentes en la información proporcionada, por lo que la comparativa cuantitativa detallada no está disponible.

## Limitaciones y advertencias

- Calidad muy limitada: los benchmarks se sitúan casi todos al nivel del azar; no es apto para tareas de razonamiento, matemáticas, código ni conocimiento factual.
- Riesgo elevado de alucinación: el propio autor advierte que el modelo se equivoca a menudo en hechos, aritmética y código.
- Contexto muy corto (1024 tokens): no soporta conversaciones largas ni documentos extensos.
- Idiomas limitados a ruso e inglés; pueden aparecer respuestas incoherentes o mezcladas en otros idiomas.
- Licencia no declarada explícitamente en el repositorio: no se puede presumir uso comercial sin consultar con el autor.
- Modelo marcado como "tiny" y "Test": previsiblemente experimental, sin garantías de estabilidad, y con versión de pesos solo en float32 (las cuantizaciones están en un repositorio independiente).
- Nombre y estilo de la arquitectura (Llama) heredan la convención de especiales `<|im_start|>`/`<|im_end|>`, por lo que la plantilla de chat debe respetarse estrictamente para obtener respuestas coherentes.
- El SFT se realizó con datasets en inglés (Saiga, OpenHermes, UltraChat) combinados con ejemplos de personalidad en ruso, lo que puede producir mezcla de idioma en respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RobTeam/Robik-1-Flash-Lite-Test
- Cuantizaciones GGUF: https://huggingface.co/RobTeam/Robik-1-Flash-Lite-Test-GGUF
- Notebook de entrenamiento (Kaggle): https://www.kaggle.com/code/rubinakis/robik-1-flash-lite-test-85m-training
- Dataset de preentrenamiento: https://www.kaggle.com/datasets/rubinakis/robik-pretrain-corpus
- Dataset Q&A SFT: https://www.kaggle.com/datasets/rubinakis/robik-qa-sft
