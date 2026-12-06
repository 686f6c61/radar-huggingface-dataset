# ToTo-40417/EXLLM

## Resumen

EXLLM-0.005B-Instruct es un modelo de lenguaje japonés de tipo decoder-only Transformer con solo 5.377.824 parámetros, desarrollado por el usuario ToTo-40417. Su propósito no es competir con los grandes modelos generativos, sino demostrar que es posible ejecutar inferencia de un modelo de instrucciones en hardware embebido de muy bajas prestaciones, concretamente en las agendas electrónicas CASIO EX-word (plataformas DATAPLUS 6 y 7 con CPU SH-4A). El proyecto se presenta como "Little Language Model" (juego con la sigla LLM) y se distribuye bajo licencia Apache-2.0.

El modelo se entrenó desde inicialización aleatoria, sin usar ningún checkpoint preentrenado externo ni corpus público importado, únicamente con datos de instrucción/respuesta generados dentro del propio proyecto. La arquitectura es un transformer de 6 capas, hidden size 288, 9 cabezas de atención de dimensión 32, FFN de 896 y activación ReLU, con RMSNorm pre-norm y embeddings posicionales absolutos aprendidos. El contexto es de 128 tokens y el vocabulario de 868 tokens basado en caracteres japoneses frecuentes con fallback a bytes UTF-8.

La relevancia del modelo es fundamentalmente técnica y demostrativa: verifica inferencia real en dispositivo físico (EX-word) a 0,52–0,55 token/s con cuantización int8 y activaciones Q12, y ofrece un runtime de referencia en PyTorch que alcanza 239 token/s en una RTX 3060. Incluye además un modelo GGUF "compañero" de 5.441.184 parámetros, entrenado por separado sobre los mismos datos, compatible con llama.cpp y LM Studio, que no es una conversión numérica del checkpoint embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (custom), 6 capas, hidden 288, 9 cabezas, head dim 32, FFN 896, ReLU, RMSNorm pre-norm (eps 1e-5), embeddings posicionales absolutos aprendidos, output head atado a embeddings |
| Parametros totales | 5.377.824 (checkpoint embebido); 5.441.184 (GGUF compañero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | fp32 (checkpoint de referencia), int8 (pesos) con activaciones Q12 (EXQ12) para despliegue embebido; GGUF F16 para LM Studio/llama.cpp |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch custom (fp32, 0,0215 GB), artefactos int8/EXQ12 (0,00544 GB), GGUF F16 (0,0109 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de pequeño tamaño con tokenizador híbrido de caracteres japoneses frecuentes más fallback a bytes UTF-8 y normalización NFC. Usa embeddings posicionales absolutos aprendidos (no RoPE) y una única matriz de embedding atada a la cabeza de salida, lo que explica que el recuento de parámetros únicos sea inferior a la suma bruta de tensores. El vocabulario es de 868 tokens y el contexto máximo de 128 tokens, coherente con su orientación a respuestas cortas en dispositivo.

El entrenamiento partió de inicialización aleatoria, sin checkpoint base externo ni corpus público importado. Se usaron 86.408 registros JSONL publicados (total de registros de fichero, con solapamiento entre conjuntos base, robustez, recuperación y corrección; no es un recuento deduplicado). Optimizador AdamW con LR base 5e-4, betas 0,9/0,95, weight decay 0,03, gradient clipping 1,0 y schedule de warm-up lineal más decaimiento coseno. El checkpoint publicado corresponde al paso global 1.810, seguido de una etapa correctiva final de 100 pasos a LR 6e-6 que redujo la pérdida de 0,03875 a 0,02420. El modelo de 0,005B se expandió desde un checkpoint EXLLM anterior del mismo proyecto mediante trasplante de parámetros compatibles en dimensión y entrenamiento por etapas.

## Capacidades

- Generación de texto conversacional e instrucciones en japonés, con respuestas de longitud corta (el ejemplo documentado produce 24 tokens).
- Instruction tuning sobre datos propios de instrucción/respuesta.
- Inferencia en hardware embebido de muy baja memoria (heap de aplicación contiguo verificado de 0,00786 GB en EX-word).
- Runtime de referencia en PyTorch para evaluación en host y runtime entero int8/Q12 para dispositivo.
- Compatibilidad con llama.cpp y LM Studio mediante el GGUF compañero F16.
- Modo "Thinking" conmutable (desactivado en las pruebas de rendimiento documentadas).

No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, código, visión ni audio.

## Casos de uso

- Demostración de inferencia de un modelo de instrucciones en agendas electrónicas CASIO EX-word: el modelo se almacena en memoria interna y responde a prompts cortos en japonés a 0,52–0,55 token/s, lo que lo hace adecuado para prototipos de asistencia textual offline en dispositivo.
- Investigación en modelos de lenguaje ultra pequeños: sirve como banco de pruebas reproducible (datasets por etapas, `tools/replay_5m.py`, hashes de parámetros) para estudiar entrenamiento desde cero con presupuesto mínimo.
- Evaluación de pipelines de cuantización int8/Q12: el proyecto publica artefactos y métricas de memoria y latencia que permiten comparar estrategias de despliegue en CPU de gama muy baja.
- Pruebas de integración con llama.cpp y LM Studio: el GGUF F16 de 0,0109 GB permite validar flujos de carga, tokenización y generación en herramientas estándar con un modelo de huella mínima.
- Educación y divulgación: por su tamaño (5,4 M parámetros) y su licencia Apache-2.0, es útil para explicar el funcionamiento interno de un transformer decoder-only con código de referencia.
- Pruebas de regresión de runtimes embebidos: los benchmarks publicados (TTFT mediano de 23,711 s y tiempo total de 54,145 s en XD-B4800) sirven como línea base para comparar versiones de runtime o dispositivos.

## Benchmarks y rendimiento

| Runtime | Cómputo | Formato | Memoria | Carga | TTFT | Throughput de decodificación |
|---|---|---|---:|---:|---:|---:|
| PyTorch 2.11.0+cu130 | RTX 3060, 12 GB VRAM | fp32 | 0,0307584 GB pico asignado | 0,4645 s | 0,003990 s (mediana) | 239,082 token/s |
| Runtime entero EX-word | SH-4A clase, 1C/1T, 0,024184 GHz | int8 / Q12 | 0,00786432 GB heap verificado | almacenamiento del dispositivo | 23,711 s (mediana) | 0,52–0,55 token/s |

Metodología RTX 3060: 40 inferencias de calentamiento y 120 medidas, decodificación greedy, filtrado Tukey 1,5 IQR sin observaciones descartadas; TTFT observado entre 0,003913 y 0,004072 s; tiempo total mediano de generación 0,079589 s; primera inferencia en frío con TTFT de 0,193056 s.

Metodología EX-word: cinco ejecuciones base en CASIO EX-word XD-B4800 (DATAPLUS 6), cinco prompts, Thinking desactivado, incluyendo renderizado de UI y manejo UTF-8; TTFT observado entre 12,705 y 28,440 s. En la comprobación emparejada v1.2.0, dos ejecuciones de "こんにちは" por dispositivo produjeron la misma respuesta de 24 tokens a 0,55 token/s, con TTFT/tiempo total de 12,702 s/54,138 s en XD-B4800 y 12,707 s/54,164 s en XD-N6500.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0,0307584 GB de pico asignado en fp32 en RTX 3060; el modelo cabe holgadamente en cualquier GPU consumer, incluida una RTX 3060 de 12 GB y tarjetas con 4 GB o menos.
- GPU recomendadas: RTX 3060 (verificada), cualquier GPU NVIDIA con CUDA 13.0 y PyTorch 2.11; el modelo es tan pequeño que la GPU no es un requisito real.
- Cabe en GPU consumer: sí, en cualquier modelo actual; el cuello de botella no es la memoria.
- Despliegue en CPU/embebido: runtime entero propio con pesos int8 y activaciones Q12, verificado en CPU SH-4A a 0,024184 GHz con 0,00786432 GB de heap.
- Opciones de despliegue: PyTorch (runtime de referencia), llama.cpp y LM Studio mediante el GGUF F16 compañero, y runtime entero propietario para EX-word. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: 239,082 token/s en RTX 3060 (fp32, greedy); 0,52–0,55 token/s en EX-word con TTFT mediano de 23,711 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXLLM-0.005B-Instruct | 5,38 M (5,44 M GGUF) | 128 tokens | Japonés | Apache-2.0 | Hugging Face, GGUF para llama.cpp/LM Studio, runtime embebido |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | Inglés (principalmente) | Apache-2.0 | Hugging Face, GGUF, amplio ecosistema |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Multilingüe (incluye japonés) | Apache-2.0 | Hugging Face, GGUF, vLLM, TGI |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens | Inglés (principalmente) | Apache-2.0 | Hugging Face, GGUF, llama.cpp |

La comparación relevante es de escala: EXLLM es entre 25 y 200 veces más pequeño que las alternativas citadas, con un contexto de 128 tokens frente a miles, y está especializado exclusivamente en japonés. Su ventaja no es la calidad, sino la viabilidad de ejecución en hardware sin GPU y con memoria de un solo dígito en megabytes. No se dispone de datos de benchmarks comparativos con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El contexto de 128 tokens limita severamente las conversaciones multi-turno y cualquier tarea que requiera contexto amplio.
- El vocabulario de 868 tokens y el entrenamiento exclusivamente en japonés implican un rendimiento muy pobre o nulo fuera del japonés.
- El modelo embebido no es compatible con las clases auto de `transformers` ni con runtimes GGUF estándar; requiere el runtime de referencia o el GGUF compañero, que es un modelo entrenado por separado y no una conversión numérica del checkpoint.
- Al ser un modelo de 5,4 M de parámetros entrenado desde cero con datos generados por el propio proyecto, la calidad factual es muy limitada y el riesgo de alucinación y de respuestas incoherentes es alto.
- No se han publicado evaluaciones de sesgo, toxicidad o seguridad; los datos de entrenamiento son sintéticos y de alcance restringido.
- La licencia Apache-2.0 permite uso comercial de los pesos y el código de referencia, pero no se ofrece ninguna garantía de calidad ni de idoneidad para producción.
- El recuento de 86.408 registros de datos incluye conjuntos solapados y no representa ejemplos únicos deduplicados; la reproducibilidad exacta del entrenamiento no está garantizada.
- No se documentan tiempos de entrenamiento ni telemetría del dispositivo de entrenamiento, por lo que no es posible estimar el coste de reproducción.
- El rendimiento en EX-word (0,52–0,55 token/s con TTFT de decenas de segundos) hace inviable cualquier uso interactivo en ese hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToTo-40417/EXLLM
- Procedencia de datos: `DATA_PROVENANCE.md` (en el repositorio del modelo)
- Metadatos de release: `training/release-5m.json` (en el repositorio del modelo)
- Parámetros y hashes por etapas: `training/release-5m-stages.json` (en el repositorio del modelo)
- Resultados de benchmark RTX 3060: `benchmarks/rtx3060-cuda-robust-20260925.json` (en el repositorio del modelo)
- Herramienta de reproducción: `tools/replay_5m.py` (en el repositorio del modelo)
