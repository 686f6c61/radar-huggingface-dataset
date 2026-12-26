# xv0y5ncu/gemma-4-26B-A4B-it-GLQ-3bpw

## Resumen

`xv0y5ncu/gemma-4-26B-A4B-it-GLQ-3bpw` es una cuantización GLQ de 3,0 bits por peso del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por el usuario `xv0y5ncu`. GLQ combina un codebook basado en la retícula E8 con una transformada de Hadamard aleatorizada (RHT) y cuantización LDLQ para comprimir los pesos del decodificador de texto manteniendo la calidad a 3,0 bpw, lo que reduce sustancialmente la huella de memoria frente al modelo base en bfloat16.

El modelo base es un Gemma 4 de 26B de parámetros totales con 4B activos (variante MoE, según la nomenclatura A4B) y capacidad image-text-to-text, orientado a conversación instructiva. Esta versión GLQ cuantiza únicamente el decodificador de texto: las torres de visión y audio se conservan en su formato nativo.

Es relevante porque permite servir localmente y en GPU de consumo un modelo multimodal grande con el runtime vLLM, y porque GLQ incluye además una caché KV cuantizada en E8 (hasta ~4× menor que fp16). Advertir que el autor indica que esta build ha sido superada por `xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-3bpw` (11,9 GB frente a ~15 GB), que ofrece mejor calidad al mismo rate; los pesos de esta versión permanecen disponibles sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificador de texto cuantizado; modelo base Gemma 4 26B-A4B (MoE) |
| Parametros totales | 26B (modelo base); pesos reportados en metadatos del Hub: 7.485.075.406 (tensores cuantizados/almacenados) |
| Parametros activos | 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GLQ 3,0 bits/peso (codebook E8, RHT, LDLQ); caché KV E8 opcional (`e8_relaxed:2` ≈ 4-bit, `:1` ≈ 2-bit, `:3` ≈ 6-bit) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (repo de 15,0 GB), librería `transformers` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer multimodal MoE (26B totales, ~4B activos) con launcher instructivo (it). Esta ficha corresponde a una cuantización post-entrenamiento, no a un entrenamiento independiente: el autor aplica GLQ sobre el decodificador de texto, dejando las torres de visión y audio en su formato nativo.

GLQ comprime los pesos en grupos de 8. Aplica una transformada de Hadamard aleatorizada (sign-flip fijo y rotación de Hadamard) que hace incoherentes los pesos y la Hessiana de calibración, distribuyendo los valores atípicos para que una retícula de 8 dimensiones los cuantice mejor; a continuación, LDLQ redondea cada grupo a la entrada más cercana de un codebook E8 de 65.536 puntos y propaga el error de redondeo entre grupos. Calibración: 128 muestras × 2048 tokens (WikiText-2). Respuesta medida: SQNR medio de pesos de 14,16 dB sobre 7.885 capas cuantizadas. Los pesos se mantienen comprimidos en memoria y se descomprimen al vuelo mediante kernels CUDA fusionados.

## Capacidades

- Generación de texto y conversación instructiva multi-turno (modelo "it").
- Razonamiento y matemáticas (la model card reporta evaluaciones AIME-2026 en la build sucesora, no en esta).
- Capacidad multimodal image-text-to-text en el modelo base; en esta build GLQ las torres de visión/audio se conservan nativas, y el ejemplo de vLLM mostrado limita las modalidades (`image/video/audio: 0`) para servicio exclusivamente de texto.
- Servicio compatible con la API OpenAI mediante vLLM, utilizable por agentes de código (pi-code, opencode).
- Tool calling / function calling: no disponible en la información proporcionada (depende del modelo base y del chat template).
- Modo pensamiento (etiquetas think): no disponible en la información proporcionada.
- Multilingüismo: no disponible (los idiomas no están listados).
- Ahorro de memoria de contexto mediante la caché KV cuantizada E8 opcional (~4× menor que fp16, aproximadamente idéntica a 4-bit).

## Casos de uso

- Servicio local de un modelo multimodal de 26B (4B activos) en GPU única: GLQ a 3 bpw y repo de 15 GB permiten cargar el decodificador con menos VRAM que bf16 y servirlo con vLLM (`--quantization glq`).
- Asistente de código con agentes (pi-code, opencode): levantar `vllm serve ... --port 8000` y apuntar el agente al endpoint OpenAI-compatible en `http://localhost:8000/v1`.
- Inferencia de chat de texto a bajo coste de memoria: el ejemplo oficial usa `limit_mm_per_prompt={"image":0,"video":0,"audio":0}` para descartar las modalidades y ahorrar VRAM.
- Razonamiento matemático y de competición: la familia GLQ del mismo modelo se evalúa con AIME-2026 (datos de la build trellis). Sirve para experimentar con el compromiso precisión/memoria a 3 bpw.
- Contextos largos con la caché KV E8: activando `GLQ_KV_QUANT=e8_relaxed:2` (≈4-bit) se reduce el KV hasta ~4×, permitiendo mayor longitud de contexto en la misma VRAM.
- Evaluación e investigación sobre cuantización con retícula: como referencia reproducible (calibración WikiText-2, SQNR medio 14,16 dB) para medir el impacto de 3 bpw en un MoE multimodal frente al bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta build concreta. El único dato cuantitativo propio es la señal de cuantización: SQNR medio de pesos de 14,16 dB sobre 7.885 capas cuantizadas.

La model card cita, a modo de referencia, resultados de la build sucesora `gemma-4-26B-A4B-it-GLQ-trellis-3inst-3bpw` (no de esta): AIME-2026 avg@8 82,1 % a 3 bpw y 86,25 % a 4 bpw.

| Modelo | Configuración | AIME-2026 avg@8 |
|---|---|---|
| GLQ-3bpw (esta build, E8) | 3 bpw E8 | no reportado |
| GLQ-trellis-3inst-3bpw | 3 bpw trellis | 82,1 % |
| GLQ-trellis (4 bpw) | 4 bpw trellis | 86,25 % |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 15,0 GB; con pesos GLQ el decodificador se almacena comprimido y se descomprime al vuelo. Con `dtype="bfloat16"` en vLLM hay que sumar la caché KV y activaciones de cómputo en bf16, por lo que 15 GB de pesos no equivalen a una carga total de 15 GB.
- GPU recomendadas: no hay cifras publicadas; por tamaño de repo (15,0 GB) es apto, en principio, para GPUs de ~24 GB o superiores (por ejemplo RTX 4090, L4, A10, A100, H100) según longitud de contexto y caché KV.
- GPU de consumo: cabe en GPUs de 24 GB (p. ej. RTX 4090) sin cuantizar el KV; con caché KV E8 el margen de contexto aumenta.
- Despliegue: vLLM es el runtime recomendado (`vllm serve ... --quantization glq`, plugin auto-registrado). También funciona con `transformers` (`AutoModelForImageTextToText` + `glq.hf_integration`). Sin datos de llama.cpp, Ollama o TGI.
- Dependencias: `glq[vllm]` y `transformers>=5.13.1,<5.15`; verificado con 5.14.1 y vLLM 0.27.1. Con transformers 5.15.0 el servidor falla al cargar por cambio de configuración por capa en Gemma 4 (no es específico de GLQ).
- Latencia y throughput: no disponible.
- Nota operativa: al ejecutar vLLM como script es obligatorio el guard `if __name__ == "__main__":` porque vLLM cambia a multiprocessing "spawn" tras inicializar CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Calidad | Licencia |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it (bf16, base) | 26B (4B activos) | no disponible | bf16, safetensors | referencia sin pérdida | apache-2.0 / licencia Gemma 4 |
| Esta build: GLQ-3bpw (E8) | 26B (4B activos) | no disponible | GLQ 3,0 bpw, safetensors, 15,0 GB | SQNR medio 14,16 dB; sin benchmark | apache-2.0 |
| GLQ-trellis-3inst-3bpw (sucesora) | 26B (4B activos) | no disponible | GLQ trellis 3 bpw, 11,9 GB | AIME-2026 82,1 % a 3 bpw | apache-2.0 |

Otros modelos cuantizados comparables a 3–4 bpw (por ejemplo variantes GGUF de la familia Gemma): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Build superada por el autor: `GLQ-trellis-3inst-3bpw` es 11,9 GB (frente a 15,0 GB de esta) y de mayor calidad; los índices de etapa 2 de esta build E8 caen en int16, por lo que el ahorro real de tamaño no es el esperado para 3 bpw. Los pesos siguen disponibles sin cambios.
- Licencia: la ficha declara `apache-2.0`, pero el `license_link` remite a la licencia de Gemma 4 de Google; conviene verificar términos del modelo base antes de uso comercial.
- Idiomas soportados no declarados: riesgo de cobertura desigual en idiomas distintos del inglés (no confirmado).
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; la cuantización agresiva a 3 bpw puede degradar tareas sensibles a precisión (código, matemáticas) frente al bf16.
- Multimodalidad: GLQ solo cuantiza el decodificador de texto; las torres de visión/audio permanecen nativas y el ejemplo de vLLM las desactiva. El uso multimodal completo no está validado en esta build.
- Dependencia de versión: no usar transformers 5.15.x (falla al cargar Gemma 4). Requiere el paquete `glq` y kernels CUDA para descompresión al vuelo; no hay soporte documentado en runtimes tipo llama.cpp.
- Advertencia de compatibilidad: el plugin GLQ se registra automáticamente en vLLM; el ejemplo necesita `limit_mm_per_prompt` para servicio solo texto y el guard `__main__` en scripts.
- La cifra de "parámetros" en metadatos del Hub (7.485.075.406) difiere de los 26B del modelo base; refleja los tensores almacenados, no la definición del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-3bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Build sucesora: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-3bpw
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Configuración opencode: https://opencode.ai/config.json
- Paper, blog y demo: no disponible
