# zdh2026/TALA-NonLoop-450M-20B

## Resumen

TALA-NonLoop-450M-20B es un modelo de lenguaje base de tipo decoder-only desarrollado por el autor zdh2026, correspondiente al checkpoint "non-loop" descrito en el artículo arXiv:2611.39694v1, titulado "Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents". El modelo implementa una arquitectura denominada TALA que comparte una representación Base derivada del token a través de la profundidad computacional y construye latentes de Stage compactos a partir del estado oculto actual. La innovación principal es la reducción del coste de la caché KV: el modelo almacena 10.656 bytes por token en BF16 para un contexto de 4K, frente al crecimiento lineal típico de los transformers convencionales.

El modelo cuenta con 455.245.200 parámetros únicos, 18 capas físicas y una recursión, con un contexto de 4.096 tokens y un vocabulario GPT-2 de 50.257 tokens. Fue entrenado sobre FineWeb-Edu con atención causal de documentos empaquetados y reinicios de posición, procesando 20.000.014.336 posiciones a lo largo de 38.147 actualizaciones. Se trata de un modelo base para predicción del siguiente token, sin ajuste por instrucciones ni alineación RLHF/DPO.

La relevancia del modelo radica en su enfoque arquitectónico para mitigar el cuello de botella de la caché KV en transformers con recursión (looped transformers), un área de investigación activa para reducir memoria en inferencia de contexto largo. El checkpoint se publica con licencia Apache 2.0 y pesos en safetensors verificados por SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TALA (transformer con Base compartida y Stage latents, 18 capas físicas, 1 recursión) |
| Parametros totales | 455.245.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32/BF16; no se documentan cuantizaciones GGUF/int8) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 1.821.008.288 bytes) |

## Arquitectura y entrenamiento

TALA comparte un Base derivado del token a través de la profundidad computacional y construye latentes de Stage compactos a partir del estado oculto actual. Cada capa suma las claves y valores de contenido de Base y Stage antes de una única softmax causal. La arquitectura no utiliza una tabla de búsqueda de tokens aprendida adicional. El modelo público especifica 455.245.200 parámetros únicos, Base de rango 864, Stage de rango 216 por capa, 32 dimensiones posicionales, contexto de 4.096 tokens y vocabulario GPT-2 de 50.257 tokens, con historial completo.

El entrenamiento utilizó FineWeb-Edu con atención causal de documentos empaquetados y reinicios de posición, procesando 20.000.014.336 posiciones en 38.147 actualizaciones con decaimiento WSD final. Esta ejecución de 20B continúa desde la fase estable previa al decaimiento de la ejecución de 10B. El coste de entrenamiento reportado es de 60 EFLOPs. El bundle incluye resolved_config.json y release_manifest.json, y el archivo de modelo tiene SHA-256 `404d225f78a4f4d6d0e950f8f6e4a8871354ad704392aaa95ee225ff425d5e46`.

## Capacidades

- Generación de texto mediante predicción del siguiente token (modelo base, no ajustado por instrucciones).
- Razonamiento de continuación y tareas zero-shot evaluadas en CS9 (media de nueve tareas, incluyendo variantes de LAMBADA y MMLU continuation).
- Recuperación de aguja en contexto largo (NIAH6, media de seis tareas RULER a 4K).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el corpus de entrenamiento (FineWeb-Edu) es mayoritariamente inglés.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en eficiencia de caché KV: el modelo sirve como referencia reproducible para estudiar arquitecturas que reducen el almacenamiento KV (10.656 bytes por token en BF16 a 4K), permitiendo comparar frente a transformers convencionales en entornos de memoria restringida.
- Evaluación de recuperación en contexto largo: con 4.096 tokens de ventana y resultados NIAH6 del 75,81 %, es adecuado para experimentos de needle-in-a-haystack y validación de protocolos RULER.
- Generación de texto base para fine-tuning: al ser un modelo base Apache 2.0, puede servir como punto de partida para ajuste supervisado en dominios específicos con presupuesto de cómputo moderado (455M parámetros).
- Reproducción de resultados académicos: el bundle incluye configuración resuelta y manifiesto de release, lo que permite reproducir las métricas del artículo (NLL 2,582, CS9 48,19 %) en CPU con el comando de referencia.
- Prototipado en CPU: el comando `tala-complete` documentado permite completar prompts cortos (8 tokens) en CPU con Python 3.12 y PyTorch 2.10, útil para pruebas de integración sin GPU.
- Estudio de arquitecturas con latentes compartidos: investigadores que trabajen en looped transformers pueden usar este checkpoint non-loop como línea base para comparar frente a variantes con recursión.
- Validación de pipelines de carga estricta: el modelo ha pasado verificación SHA-256, carga estricta en CPU y forward determinista de cinco posiciones, lo que lo hace útil como caso de prueba en sistemas de despliegue.

## Benchmarks y rendimiento

Resultados publicados en las Tablas 15–17 del artículo en el punto de 20B de entrenamiento:

| Modelo | Parámetros únicos | KV BF16 B/token | EFLOPs de entrenamiento | NLL de validación | CS9 % | NIAH6 % |
|---|---:|---:|---:|---:|---:|---:|
| TALA non-loop | 455.245.200 | 10.656 | 60 | 2,582 | 48,19 | 75,81 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 1,8 GB (FP32); en BF16 se estima alrededor de 0,9 GB solo para pesos, más la caché KV de 10.656 bytes por token (aproximadamente 43,6 MB para 4.096 tokens) y activaciones.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cualquier GPU con al menos 2–4 GB de VRAM libre debería poder alojar los pesos.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1660, RTX 3060, RTX 4060 y superiores; no confirmado por el autor.
- Opciones de despliegue: el autor documenta un comando de referencia en CPU (`tala-complete`) mediante el paquete `tala[release]` desde GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el comportamiento de serving y la memoria pico en dispositivo requieren mediciones separadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. A nivel de tamaño, el modelo se sitúa en la categoría de ~450M parámetros, comparable en escala a modelos como GPT-2 medium (355M) o Pythia-410M, pero la información disponible no incluye resultados de estos modelos bajo el mismo protocolo de evaluación, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| TALA non-loop | 455.245.200 | 4.096 | Apache 2.0 | Hugging Face |
| GPT-2 medium | 355M | 1.024 | MIT | Hugging Face |
| Pythia-410M | 410M | 2.048 | Apache 2.0 | Hugging Face |

Los datos de GPT-2 medium y Pythia-410M son de referencia general; no se han comparado bajo el protocolo CS9/NIAH6 del artículo.

## Limitaciones y advertencias

- Es un modelo base de predicción del siguiente token: no está ajustado por instrucciones ni alineado con RLHF/DPO, por lo que no debe esperarse un comportamiento conversacional fiable.
- Riesgo de alucinación inherente a los modelos base; no se documentan salvaguardas.
- Contexto limitado a 4.096 tokens; no apto para tareas que requieran ventanas mayores sin técnicas externas.
- Idiomas: el corpus FineWeb-Edu es mayoritariamente inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Sesgos: no se documenta análisis de sesgos; el modelo hereda los sesgos del corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin alineación, su despliegue en producción requiere evaluación y salvaguardas adicionales.
- El bundle de datos excluye el orden original de los datos, lo que limita la reproducción exacta del entrenamiento.
- El autor advierte que el comportamiento de serving y la memoria pico en dispositivo requieren mediciones separadas; las cifras de KV se refieren a almacenamiento lógico persistente a 4K.
- No se documentan cuantizaciones (GGUF, int8, etc.), lo que puede limitar el despliegue en entornos con restricciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/zdh2026/TALA-NonLoop-450M-20B
- Paper: https://arxiv.org/abs/2611.39694v1
- Project page: https://ddshif.github.io/TALA/
- Repositorio GitHub: https://github.com/ddshif/TALA
- Guía de I/O del modelo: https://github.com/ddshif/TALA/blob/main/docs/model_io.md
- Guía de evaluación: https://github.com/ddshif/TALA/blob/main/docs/evaluation.md
- Configuración resuelta: https://github.com/ddshif/TALA/blob/main/configs/paper/nonloop/continuations/resolved/01_tala_20b.json
- Resultados v1: https://github.com/ddshif/TALA/tree/main/reproducibility/v1
