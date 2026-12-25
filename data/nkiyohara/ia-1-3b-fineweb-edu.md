# nkiyohara/ia-1.3b-fineweb-edu

## Resumen

ia-1.3b-fineweb-edu es un modelo de lenguaje causal de 1.352.406.784 parámetros desarrollado por Naoki Kiyohara y colaboradores, presentado en el paper *Interdomain Attention: Beyond Token-Level Key-Value Memory* (arXiv:2605.24330, ICLR 2027). Se trata de un modelo base (no instruido) para generación de texto que sustituye la atención estándar por un mecanismo denominado Interdomain Attention, en el que cada query lee una memoria recurrente de claves que combina información de una segunda memoria de valores.

El interés principal reside en su arquitectura: combina atención interdominio con máquinas de estado estructuradas S4D (64 modos por cabeza) y mantiene una huella de memoria fija por secuencia (51.511.296 bytes en FP32) independiente de la longitud del prefijo. Con 24 capas, anchura 2.048 y 32 cabezas de 64 dimensiones, el modelo se entrenó con 25.980.567.552 tokens del subconjunto FineWeb-Edu 100BT en secuencias de 4.096 tokens.

Es relevante como referencia abierta (licencia Apache 2.0) de una arquitectura híbrida alternativa a los transformers clásicos, con resultados publicados en evaluación de perplejidad y tareas de sentido común, pero con degradación clara en recuperación exacta a larga distancia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Interdomain Attention LM (atención interdominio + S4D, híbrido recurrente/atención) |
| Parámetros totales | 1.352.406.784 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | entrenado con secuencias de 4.096 tokens; evaluado en contexto largo hasta 14K en el paper |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible (no se declaran idiomas en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |
| Tokenizer | Llama 2 (externo, meta-llama/Llama-2-7b-hf), vocabulario de 32.000 tokens, proyección de salida sin atar |
| Capas / anchura / cabezas | 24 capas, 2.048 de anchura, 32 cabezas de 64 dimensiones |
| Memoria recurrente | 51.511.296 bytes por secuencia en FP32 (sin pesos, activaciones ni logits) |
| Tamaño del repositorio | 5,4 GB |

## Arquitectura y entrenamiento

El modelo es un decoder causal de 24 capas y anchura 2.048. En lugar de la atención token-a-token convencional, cada query lee una memoria recurrente de claves que combina información de una segunda memoria de valores; las dos memorias y los historiales de convolución ocupan 51.511.296 bytes por secuencia en FP32, un coste constante independiente de la longitud del prefijo. El bloque recurrente emplea S4D con 64 modos por cabeza (32 cabezas de 64 dimensiones), y la proyección de salida es de 32.000 tokens sin atar a la entrada.

El entrenamiento utilizó 25.980.567.552 tokens procedentes del subconjunto FineWeb-Edu 100BT barajado, en secuencias de 4.096 tokens. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base entrenado únicamente para predicción del siguiente token. El checkpoint exportado corresponde al paso 49.554, cerca del mejor resultado del run en el paper (paso 47.000). El tokenizer es externo (Llama 2), por lo que los assets del tokenizer no se incluyen en el repositorio.

## Capacidades

- Generación de texto autorregresiva y completion de prompts (modelo base, sin ajuste instruccional).
- Modelado de lenguaje con ventana de entrenamiento de 4.096 tokens y evaluación publicada hasta 14K tokens de contexto.
- Razonamiento de sentido común evaluado en ocho tareas (54,54 % de precisión media según el paper).
- Capacidad de recuperación de información aproximada en contexto largo, con degradación marcada en tareas de recuperación exacta.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades multimodales (visión, audio).
- Multilingüismo: no disponible; no se declaran idiomas soportados.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como referencia reproducible para comparar mecanismos de atención interdominio y SSM frente a atención estándar, con código de referencia y paper asociados.
- Experimentos de escalado y perplejidad: útil para replicar curvas de validación en FineWeb-Edu y estudiar el efecto de la memoria recurrente de tamaño fijo.
- Generación de texto en entornos con memoria acotada: el coste de estado por secuencia constante (51,5 MB en FP32) permite procesar prefijos largos sin crecimiento lineal del estado recurrente, útil en prototipos de streaming.
- Fine-tuning posterior sobre dominios concretos: al ser un modelo base con licencia Apache 2.0, puede ajustarse para clasificación, resumen o generación especializada partiendo de un checkpoint de 1,35B parámetros.
- Evaluación de límites de recuperación en contexto largo: sirve para medir empíricamente dónde falla la recuperación exacta (RULER passkey cae del 65,50 % a 1K al 3,50 % a 8K) antes de desplegar arquitecturas similares.
- Docencia y divulgación técnica: ejemplo práctico de implementación de S4D y atención híbrida en PyTorch con un paquete de referencia instalable.
- Benchmarking de herramientas de inferencia: modelo de tamaño medio para medir throughput y latencia de frameworks que soporten arquitecturas personalizadas.

## Benchmarks y rendimiento

Resultados de validación en FineWeb-Edu (perplejidad = exponencial del NLL medio, 200 iteraciones de validación):

| FineWeb-Edu validation | Paso | NLL | Perplejidad |
|---|---:|---:|---:|
| Mejor del run (paper) | 47.000 | 2,077238 | 7,98 |
| Checkpoint final exportado | 49.554 | 2,080848 | 8,01 |

Resultados publicados en el paper (no verificados en el checkpoint exportado):

| Evaluación | Resultado |
|---|---|
| Precisión media en ocho tareas de sentido común | 54,54 % |
| Perplejidad LAMBADA | 14,76 |
| Perplejidad WikiText-2 | 19,77 |
| Perplejidad media en seis corpus de contexto largo (4K) | 15,77 |
| Perplejidad media en seis corpus de contexto largo (8K) | 15,56 |
| Perplejidad media en seis corpus de contexto largo (14K) | 15,71 |
| RULER passkey accuracy a 1K | 65,50 % |
| RULER passkey accuracy a 2K | 28,00 % |
| RULER passkey accuracy a 4K | 9,50 % |
| RULER passkey accuracy a 8K | 3,50 % |
| Phonebook accuracy (1K, 2K, 4K, 8K) | 0 % en todos los tamaños |

No hay comparación directa con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 5,4 GB solo para pesos (1,35B × 4 bytes), más activaciones y el estado recurrente de 51,5 MB por secuencia; en FP16/BF16 bajaría a unos 2,7 GB de pesos.
- GPU recomendadas: A100 o H100 para entrenamiento o evaluación a gran escala; para inferencia, cualquier GPU con 8 GB o más de VRAM en FP16 resulta suficiente en teoría, aunque el modelo requiere el paquete `interdomain_attention` y no es compatible con implementaciones estándar de transformers.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070/4080 y RTX 4090 en FP16, siempre que se disponga de kernels compatibles con la arquitectura.
- Opciones de despliegue: el autor solo documenta inferencia con PyTorch y el paquete de referencia (`pip install ".[text]"` desde el repositorio de código). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF, llama.cpp y Ollama no son opciones directas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas directas en la información disponible. Como referencia de categoría (modelos base de ~1,3B parámetros), se puede situar frente a:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ia-1.3b-fineweb-edu | 1,35B | 4.096 (entrenamiento) | Apache 2.0 | Arquitectura híbrida interdomain attention + S4D; requiere paquete propio |
| Llama 2 7B (tokenizer usado) | 6,7B | 4.096 | Llama 2 Community License | Solo se usa su tokenizer; no es comparable en tamaño |
| Otros modelos base ~1,3B | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

La comparación cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Es un modelo base entrenado solo para completion de texto: no sigue instrucciones de forma fiable y puede generar texto falso, sesgado u ofensivo.
- La memoria recurrente de tamaño fijo puede descartar detalles necesarios para recuperación exacta: RULER passkey cae del 65,50 % a 1K al 3,50 % a 8K, y Phonebook marca 0 % en todos los tamaños probados.
- El contexto de entrenamiento es de 4.096 tokens; aunque el paper evalúa hasta 14K, el rendimiento fuera de esa ventana no está garantizado.
- No se declaran idiomas soportados; el comportamiento fuera del inglés (dominante en FineWeb-Edu) no está documentado.
- Licencia Apache 2.0 para los pesos, pero el tokenizer es externo (Llama 2 Community License Agreement) y no se incluye en el repositorio: el uso comercial requiere aceptar también esa licencia de Meta.
- El modelo necesita el paquete `interdomain_attention` y una revisión fijada por commit; no es un modelo estándar de `transformers` y la integración en herramientas de producción es limitada.
- Los resultados de benchmarks de tareas y contexto largo son del paper; la verificación de conversión del checkpoint solo usó entradas sintéticas cortas.
- El dataset FineWeb-Edu está bajo ODC-By 1.0; revisar atribución en el archivo NOTICE del repositorio.
- El número de descargas es muy bajo (138) y no hay likes, por lo que el soporte de la comunidad y la validación externa son escasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkiyohara/ia-1.3b-fineweb-edu
- Paper (arXiv): https://arxiv.org/abs/2605.24330
- Código de referencia v1.0.0: https://github.com/nkiyohara/interdomain-attention
- Tokenizer Llama 2 (externo): https://huggingface.co/meta-llama/Llama-2-7b-hf
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
