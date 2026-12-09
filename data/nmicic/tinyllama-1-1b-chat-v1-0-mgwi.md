# nmicic/TinyLlama-1.1B-Chat-v1.0-MGWI

## Resumen

TinyLlama-1.1B-Chat-v1.0-MGWI es una derivación cuantizada del modelo TinyLlama-1.1B-Chat-v1.0 en la que cada parámetro se almacena como un entero con signo de 16 bits en formato de coma fija. Lo publica el desarrollador independiente nmicic como artefacto de un estudio sobre inferencia entera exacta, y no introduce ningún entrenamiento adicional: se limita a redondear los pesos del modelo base original. El resultado es un checkpoint de 2,2 GB en un formato propietario denominado MGWI, que requiere un runtime específico en C++ o CUDA para ejecutarse.

La relevancia del artefacto es metodológica más que de producto. El autor documenta con detalle la fidelidad numérica de la inferencia entera frente a las referencias en coma flotante (BF16 y FP32) y publica mediciones de latencia en CPU y GPU, lo que lo convierte en un banco de pruebas útil para quienes investigan cuantización de coma fija, reproducibilidad numérica o inferencia sin dependencias de frameworks de aprendizaje profundo.

Arquitectura, tamaño y contexto heredan los del modelo base TinyLlama: un transformer decoder de aproximadamente 1.100 millones de parámetros con una ventana de contexto de 2.048 tokens. La licencia Apache-2.0 se mantiene tanto en el original como en esta derivación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (heredada de TinyLlama-1.1B-Chat-v1.0) |
| Parametros totales | Aproximadamente 1.100 millones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Coma fija entera de 16 bits con signo: 12 bits fraccionarios en proyecciones de atención y feed-forward, 11 bits fraccionarios en tensores globales y de normalización; activaciones y estado KV en Q16.16 |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | MGWI (checkpoint propietario de 2.200.116.192 bytes); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del transformer decoder de TinyLlama-1.1B-Chat-v1.0, con atención multi-cabeza, capas feed-forward y normalización RMSNorm. La model card no repite los detalles de entrenamiento del original; remite explícitamente a la model card del modelo base para los datos de entrenamiento, el uso previsto y las limitaciones. No hay, por tanto, información sobre número de tokens, composición del dataset ni fases de RLHF o DPO en la información proporcionada.

La innovación técnica de esta derivación es el esquema de representación numérica. Los tensores de proyección de atención y feed-forward usan 12 bits fraccionarios; los tensores globales y de normalización usan 11. Las activaciones y el estado KV se evalúan en Q16.16. El runtime compañero (int-llm-exact-inference v0.1.0) implementa motores enteros optimizados que reproducen los logits de una referencia entera de 128 bits: 28.160.000 logits por motor en la comparación numérica publicada. El estudio comparativo del autor también analiza el uso de limbos de byte frente a CRT (teorema chino del resto) en distintas combinaciones de formato de pesos y estado; los limbos de byte ganaron diez de doce comparaciones de prefill.

## Capacidades

- Generación de texto autoregresiva en inglés, con decodificación greedy en el ejemplo de uso incluido.
- Conversación multi-turno, heredada del ajuste chat del modelo base.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 1.100 millones de parámetros.
- Generación de código y matemáticas elementales, sin garantías de calidad propias de modelos mayores.
- Reproducibilidad numérica exacta frente a la referencia entera de 128 bits del runtime.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en cuantización de coma fija: el modelo y su runtime permiten medir la divergencia de logits y la perplejidad frente a BF16 y FP32 con protocolos reproducibles, útil para validar nuevos esquemas de redondeo.
- Verificación de fidelidad numérica en pipelines de inferencia: los resultados de acuerdo de token superior (97,66 % frente a BF16 en la muestra publicada) sirven como referencia para comprobar implementaciones enteras propias.
- Inferencia en entornos sin frameworks de aprendizaje profundo: el ejecutable en C++ con tokenizador independiente permite desplegar generación de texto en sistemas donde instalar PyTorch no es viable.
- Despliegue en CPU de bajo coste: con 0,934 s por petición de 64 tokens de prompt más 32 pasos de decodificación en un Ryzen 7 7700 de ocho hilos, encaja en servicios de baja concurrencia y presupuesto ajustado.
- Evaluación comparativa de motores (CPU frente a CUDA, planos en caché frente a streaming): el repositorio incluye muestras pareadas y protocolo de tiempos para reproducir las medianas publicadas.
- Docencia y experimentación sobre formatos de checkpoint: el formato MGWI y el código de conversión documentado permiten estudiar el empaquetado de pesos enteros y su impacto en memoria y latencia.
- Pruebas de regresión numérica en GPUs de nueva generación: los ejemplos con sm_120 en RTX 5090 sirven para validar kernels CUDA enteros en arquitecturas recientes.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks estándar (MMLU, HumanEval, GSM8K) sino métricas de fidelidad numérica y latencia sobre WikiText-2 y ventanas sintéticas.

| Metrica | Valor |
|---|---|
| Acuerdo de token superior frente a BF16 (32 ventanas WikiText-2, 768 tokens con teacher forcing) | 750 de 768 (97,66 %) |
| Perplejidad de muestra, coma fija | 17,327 |
| Perplejidad de muestra, BF16 | 17,303 |
| Aciertos del token observado (ambos modelos) | 323 |
| Diferencias de token superior frente a FP32, coma fija | 8 |
| Diferencias de token superior frente a FP32, BF16 | 8 a 13 según dispositivo |
| Divergencia KL media frente a FP32 (64 ventanas, 511 predicciones cada una) | 0,001250 (v0.1.0); 0,000330 (BF16 de PyTorch) |
| Divergencia KL con redondeo único tras la suma | 0,000309 |
| Latencia RTX 5090, prompt de 64 tokens más 32 pasos, planos en caché | 53,89 ms |
| Latencia RTX 5090, planos en streaming | 56,50 ms |
| Latencia RTX 5090, control BF16 con CUDA graph (PyTorch 2.8) | 93,30 ms |
| Latencia CPU Ryzen 7 7700, ocho hilos, entero empaquetado | 0,934 s |
| Latencia CPU Ryzen 7 7700, ocho hilos, BF16 de PyTorch | 1,818 s |

No se han publicado resultados de benchmarks estándar de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,2 GB en disco y, al estar en enteros de 16 bits, el peso residente ronda esa cifra; el estado KV en Q16.16 añade una cantidad no especificada en la model card.
- GPU validadas: RTX 5090 con arquitectura sm_120, compilando `make build/width-gpu CUDA_ARCH=sm_120`. No se documentan otras GPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos; la única GPU con mediciones publicadas es la RTX 5090.
- CPU: validado en Ryzen 7 7700 con ocho hilos y `OMP_NUM_THREADS=8`.
- Opciones de despliegue: exclusivamente el runtime compañero int-llm-exact-inference v0.1.0 (motores `cpu`, `cuda` y `cuda-stream`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato MGWI no es compatible con esos ecosistemas.
- Latencia y throughput: 53,89 ms por petición en RTX 5090 con planos en caché y 0,934 s en CPU de ocho hilos, para la forma de 64 tokens de prompt más 32 pasos de decodificación; son medianas de diez peticiones por motor y forma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLlama-1.1B-Chat-v1.0-MGWI | ~1,1 B | 2.048 | MGWI entero de 16 bits | Apache-2.0 | Hugging Face más runtime propio |
| TinyLlama-1.1B-Chat-v1.0 (base) | ~1,1 B | 2.048 | Safetensors BF16 | Apache-2.0 | Hugging Face, ecosistema estándar |
| TinyLlama-1.1B-Chat en GGUF (cuantizaciones de la comunidad) | ~1,1 B | 2.048 | GGUF (Q4, Q8, etc.) | Apache-2.0 | llama.cpp, Ollama y derivados |

Frente al modelo base, esta derivación intercambia compatibilidad de ecosistema por inferencia entera exacta y un runtime propio. Frente a las cuantizaciones GGUF, la diferencia es el esquema numérico: coma fija con bits fraccionarios definidos por tensor y estado Q16.16, en lugar de cuantización de bloque con escalas. No se dispone de comparaciones de calidad estándar entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El formato MGWI es propietario y solo lo lee el runtime del autor; no es convertible directamente a safetensors, GGUF ni a ningún formato estándar sin herramientas adicionales no documentadas.
- La interfaz de generación acepta un único prefijo de texto en bruto, añade BOS y emite continuación greedy; no hay muestreo, plantillas de chat ni procesamiento por lotes documentados.
- Solo se declara inglés; el comportamiento en otros idiomas no está evaluado.
- La ventana de contexto es de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Con 1.100 millones de parámetros, la calidad de razonamiento, código y matemáticas es limitada; no se han publicado benchmarks estándar que la cuantifiquen.
- Riesgo de alucinación heredado del modelo base, agravado por el tamaño reducido.
- Sesgos del modelo base no reevaluados en esta derivación; la model card remite a la del original.
- La atención de la versión v0.1.0 redondea hacia abajo cada valor ponderado antes de sumar, lo que eleva la divergencia KL frente a FP32 (0,001250 frente a 0,000309 con redondeo único); el autor lo corrige en la siguiente versión, por lo que los resultados numéricos pueden cambiar entre versiones del runtime.
- Uso comercial permitido por Apache-2.0, pero la viabilidad en producción exige mantener y compilar el runtime C++/CUDA del autor y validar su comportamiento en hardware distinto del probado.
- El repositorio registra cero descargas y cero likes, sin comunidad que haya validado la reproducibilidad de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nmicic/TinyLlama-1.1B-Chat-v1.0-MGWI
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Checkpoint fuente del modelo base (revisión fijada): https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0/tree/5243d158d6f4b356f1142ea8fd6a99cb5ac2c0e1
- Runtime: https://github.com/nmicic/int-llm-exact-inference/tree/v0.1.0
- Instrucciones de compilación y reproducción: https://github.com/nmicic/int-llm-exact-inference/blob/v0.1.0/docs/REPRODUCE.md
- Informe completo de tiempos: https://github.com/nmicic/int-llm-exact-inference/blob/v0.1.0/RESULTS.md
- Comparación de métodos (CRT frente a limbos de byte): https://github.com/nmicic/int-llm-exact-inference/blob/v0.1.0/inference/WIDTH.md
- Puntuaciones de acuerdo numérico: https://github.com/nmicic/int-llm-exact-inference/blob/v0.1.0/results/float-agreement.json
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
