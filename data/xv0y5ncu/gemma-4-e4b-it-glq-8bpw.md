# xv0y5ncu/Gemma-4-E4B-it-GLQ-8bpw

## Resumen

Gemma-4-E4B-it-GLQ-8bpw es una cuantización de 8 bits por peso (8,0 bpw uniforme) del modelo google/gemma-4-E4B-it, publicada por el usuario xv0y5ncu el 2 de mayo de 2026 y actualizada el 20 de diciembre de 2026. El modelo base es un transformer instructivo de Google con aproximadamente 4.281 millones de parámetros según los metadatos del Hub, orientado a generación de texto y conversación en inglés y con soporte de modo razonamiento ("thinking mode").

La cuantización emplea GLQ (Golay-Leech Quantization), un esquema que combina un codebook de red E8, rotación mediante transformada de Hadamard aleatoria (RHT) y retroalimentación LDLQ durante la codificación. El resultado es un fichero de 7,98 GB, un 1,87× más pequeño que los pesos originales en bf16, con una puntuación de 88 % de coincidencia estricta en GSM8K (límite 50) en modo chat y thinking, frente al 86 % del baseline bf16. Es relevante porque demuestra que una cuantización de 8 bpw con código reticular puede igualar o superar ligeramente al modelo original en razonamiento matemático con una reducción de tamaño significativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Gemma 4) |
| Parámetros totales | 4.281.666.122 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8,0 bpw uniforme (esquema GLQ: codebook de red E8 de 65.536 entradas en bloques de 8 dimensiones, RHT, LDLQ, cuantización residual N-stage para capas ≥3 bpw) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (términos de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-E4B-it, es un transformer instructivo de Google con unos 4.281 millones de parámetros, publicado para generación de texto conversacional y con etiquetas think para modo de razonamiento. Los detalles finos de arquitectura (número de capas, dimensiones de atención, mecanismos de atención) y de entrenamiento del modelo base no están disponibles en la información proporcionada. El author del modelo cuantizado indica que el modelo usa un chat template con `enable_thinking=True` para modo razonamiento y que el ajuste de `transformers` debe fijarse entre 5.13.1 y 5.14.x, porque la versión 5.15.0 introdujo un cambio de configuración por capa en gemma-4 que rompe la carga de `config.head_dim` y provoca el fallo de vLLM antes de cargar ningún peso.

La innovación técnica principal de esta ficha es el esquema GLQ. La codificación usa un codebook de red E8 con 65.536 entradas para bloques de 8 dimensiones, rotación de entrada y salida mediante transformada de Hadamard aleatoria (RHT), retroalimentación LDLQ basada en descomposición LDL por bloques, cuantización residual en N etapas para capas de 3 bpw o más, y asignación de precisión mixta mediante un proxy de sensibilidad derivado de la traza del Hessiano cuando corresponde. El adaptador `glq.hf_integration` registra la configuración de cuantización en `transformers` y el kernel CUDA se compila JIT en el primer uso (unos 30 s), con requisitos de `torch>=2.0`, `transformers>=5.0` y CUDA 12.x.

## Capacidades

- Generación de texto conversacional en inglés mediante `apply_chat_template`.
- Modo razonamiento ("thinking") activable con `enable_thinking=True`; recomendado para matemáticas y problemas de varios pasos.
- Razonamiento matemático: 88 % de coincidencia estricta en GSM8K (límite 50) en modo chat y thinking, frente al 86 % de bf16.
- Resolución de problemas de varios pasos dentro de un presupuesto de generación de 2.048 tokens (`max_new_tokens`) para la variante de 8 bpw.
- Integración con `transformers` y `vllm` mediante el paquete `glq`.
- Soporte de *tool calling* y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma de la model card.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada en inglés: el chat template del modelo y el modo conversacional permiten gestionar turnos de usuario con `apply_chat_template` e inferencia directa en `transformers` o `vLLM`; el inglés es la única lengua soportada de forma declarada.
- Tutoría de matemáticas y problemas de varios pasos: el modo thinking con un presupuesto de 2.048 tokens resuelve problemas tipo GSM8K con un rendimiento del 88 % en strict-match, prácticamente el del modelo bf16 y con un fichero de 7,98 GB.
- Despliegue en GPU de consumo: la reducción a 8,0 bpw (1,87× menor que bf16) permite servir una variante de 4.281 millones de parámetros con menor huella de memoria y sin kernel de cuantización de 4 bits, lo que simplifica la latencia y el rendimiento.
- Generación de respuestas verificables en pipelines de evaluación: el modelo se ha validado con un monkey-patch de `apply_chat_template` para `lm-evaluation-harness`, por lo que puede integrarse en flujos de evaluación automática de modelos.
- Prototipado de razonamiento asistido por modelo con presupuesto explícito: el patrón recomendado de `max_new_tokens=2048` y `do_sample=False` produce respuestas deterministas y fáciles de auditar en producción.
- Experimentación en cuantización: investigadores pueden reproducir el esquema GLQ con el repositorio `cnygaard/glq` y comparar variantes de 8 bpw, 7 bpw, 6 bpw, 5 bpw mixto y 4 bpw sobre el mismo base.
- Servicio de inferencia con vLLM: el modelo se integra con `vllm` mediante el extra `glq[vllm]`, siempre que se fije `transformers` por debajo de 5.15.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado | Baseline |
|---|---|---|---|
| GSM8K (límite 50, strict-match) | chat + thinking | 88 % | 86 % (bf16) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card; el peso de los parámetros cuantizados es de 7,98 GB en disco, a lo que hay que sumar la memoria de activaciones y del contexto.
- GPU recomendadas: no disponible en la información proporcionada.
- Ajuste en GPU de consumo: no disponible explícitamente; el tamaño del fichero (7,98 GB) es inferior a la memoria de muchas GPU de gama alta de consumo, pero no se confirma el ajuste.
- Opciones de despliegue: `transformers` (con `pip install 'glq[vllm]' "transformers>=5.13.1,<5.15"`) y vLLM 0.27.1 con `transformers` 5.14.1 verificado. Otros backends (llama.cpp, Ollama, TGI) no están disponibles en la información proporcionada.
- Latencia y throughput: no disponible. Se conoce que el kernel CUDA se compila JIT en el primer uso (unos 30 s) y que el modo thinking requiere `max_new_tokens` de 2.048 para 8 bpw y 7 bpw, y de 8.192 a 16.384 para 4 bpw, 5 bpw mixto y 6 bpw.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-GLQ-8bpw | 4.281.666.122 (8,0 bpw) | No disponible | GSM8K 88 % strict-match | Apache 2.0 (Gemma) | Hugging Face, safetensors |
| google/gemma-4-E4B-it (bf16) | 4.281.666.122 | No disponible | GSM8K 86 % strict-match | Apache 2.0 (Gemma) | Hugging Face, safetensors |
| Otras variantes GLQ (7 bpw, 6 bpw, 5 bpw mix, 4 bpw) | No disponible | No disponible | Convergen dentro del error estándar de bf16 en GSM8K con presupuesto suficiente | Apache 2.0 (Gemma) | Repositorio GLQ / Hugging Face |

No se han proporcionado datos de modelos comparables de otros proveedores; los únicos valores comparativos son los del modelo base y las demás variantes GLQ.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés (`language: en`); el uso en castellano u otros idiomas no está respaldado.
- Presupuesto de razonamiento: con `max_new_tokens` insuficiente, el modelo trunca a mitad del razonamiento y puede no emitir respuesta final. Para 8 bpw y 7 bpw se recomienda 2.048; para 4 bpw, 5 bpw mixto y 6 bpw, entre 8.192 y 16.384.
- Compatibilidad de `transformers`: debe fijarse por debajo de 5.15; la versión 5.15.0 rompe la carga de `config.head_dim` en gemma-4 y hace fallar a vLLM. El fallo no es específico de GLQ.
- Dependencia del kernel CUDA: el kernel GLQ se compila en JIT en el primer uso (~30 s) y requiere `torch>=2.0`, `transformers>=5.0` y CUDA 12.x.
- Evaluación en modo thinking: `lm-evaluation-harness` no expone `enable_thinking=True` en `apply_chat_template`, por lo que hay que aplicar un monkey-patch al tokenizer antes de evaluar.
- Licencia: la model card declara Apache 2.0 con enlace a los términos de Gemma 4; las etiquetas del Hub indican `license:apache-2.0` y `license_name: gemma`. Es necesario revisar los términos de Gemma 4 para uso comercial.
- Alucinaciones y sesgos: no se ha documentado información específica en la model card; deben considerarse los riesgos habituales del modelo base y verificarse en el caso de uso.
- Adopción: el modelo tiene 24 descargas y 0 likes en el momento de la consulta, lo que indica una adopción temprana y poca validación comunitaria.
- Datos no disponibles: longitud de contexto, temperatura y penalizaciones de generación, y resultados de benchmarks adicionales no se publican en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/Gemma-4-E4B-it-GLQ-8bpw
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio GLQ: https://github.com/cnygaard/glq
- Términos de licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
