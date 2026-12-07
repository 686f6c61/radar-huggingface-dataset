# RaameshB/qwen38-27b-gdn2-bf16-gguf

## Resumen

Qwen3.8-27B GDN-2 BF16 GGUF es una conversión a formato GGUF sin cuantizar (BF16) del modelo Qwen/Qwen3.8-27B, publicada por el usuario RaameshB. El interés técnico de esta release no reside en el modelo base, sino en la modificación de su arquitectura de atención lineal: las 48 capas de atención lineal emplean proyecciones densas e independientes de borrado (erase), escritura (write) y decaimiento (decay), inicializadas a partir de las proyecciones GDN-1 originales. El autor advierte explícitamente de que no se trata de un checkpoint GDN-2 entrenado, sino de una reconfiguración de pesos existentes.

El paquete incluye un parche propietario para NVIDIA y un cargador personalizado para vLLM 0.34.0, ya que ni el plugin GGUF estándar de vLLM ni llama.cpp pueden ejecutar este modelo GDN-2 tal cual. El repositorio ocupa 64,8 GB y el modelo declara 32.287.683.312 parámetros. La licencia es Apache 2.0 y el acceso es público y sin gating.

Es relevante ahora porque documenta un flujo de trabajo poco habitual: empaquetar pesos en GGUF para un runtime que no los soporta de forma nativa, acompañándolos de un parche reproducible y de una validación numérica frente a una referencia en PyTorch/FLA. Aunque el nombre comercial indica 27B, la configuración upstream declara `Qwen3_5ForConditionalGeneration`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 48 capas de atención lineal GDN-2 (proyecciones densas erase/write/decay), config upstream `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 32.287.683.312 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin cuantizar (GGUF); no se ofrecen otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (60,1 GiB), más sidecars de config y tokenizer originales de Qwen |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revisión `37561816e66b5b9153b1b64c10968c18c1e6f4a0`) y sustituye las proyecciones de las 48 capas de atención lineal por proyecciones densas e independientes de erase, write y decay. Estas proyecciones se inicializaron a partir de las proyecciones GDN-1 originales, de modo que no hay entrenamiento adicional: es una transformación de pesos, no un checkpoint GDN-2 entrenado. El autor verificó bit a bit la expansión de los 144 tensores de gate expandidos.

La atención mantiene 16 cabezas para Q/K, mientras que gates y estados conservan 48 cabezas. El prefill agrupado nativo (16→48) se implementa mediante un parche MIT sobre el paquete flash-linear-attention (FLA) fijado a un commit concreto; el decode con caché usa el kernel recurrente FLA existente. No se documentan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque el modelo base no se reentrena en esta release. Tampoco se declaran innovaciones de decodificación especulativa ni cuantización.

## Capacidades

- Generación de texto autoregresiva en BF16, validada con prefill eager y decode con caché a través de la API Python de vLLM.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.8-27B (no se detallan capacidades específicas en la información disponible).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no se declaran).
- Servicio de API compatible con OpenAI mediante el modo `serve` del runner de HF Jobs (endpoint `/v1/chat/completions` con `"model": "qwen38-gdn2"`).
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Investigación en atención lineal: permite comparar el comportamiento de proyecciones GDN-2 densas frente a GDN-1 sobre los mismos pesos, usando la referencia en PyTorch/FLA incluida en la validación.
- Pruebas de paridad numérica de kernels: el reporte de validación compara logits de vLLM contra la referencia FLA (prefill y decode con caché), útil para equipos que desarrollan kernels de atención lineal.
- Despliegue de un endpoint compatible con OpenAI en HF Jobs: el modo `serve` expone `/v1/chat/completions` con autenticación por proxy, adecuado para prototipos y demos internas.
- Reproducción de entornos vLLM personalizados: el runner fija versiones (vLLM 0.34.0, gguf 0.19.0, FLA en un commit concreto) y aplica el parche tras verificar el hash del fichero original, lo que sirve como plantilla de CI para builds reproducibles.
- Evaluación de prefill agrupado nativo en A100: el backend `native` (16→48) puede compararse con el backend NVIDIA por defecto sin cambiar los pesos, útil para medir impacto de kernels en entrenamiento.
- Formación y auditoría de arquitecturas híbridas: al ser un GGUF sin cuantizar con sidecars de config y tokenizer, sirve para inspeccionar la estructura de tensores y la expansión de gates.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son de validación numérica y de kernel:

| Medición | Resultado |
|---|---|
| Acuerdo de token top en prefill (vs. referencia FLA) | 159/159 |
| Diferencia absoluta media de logits en prefill | 0,0352 |
| Diferencia absoluta máxima de logits en prefill | 5,0625 |
| Acuerdo de token top en decode con caché | 84/84 |
| Diferencia absoluta media de logits en decode | 0,0213 |
| Diferencia absoluta máxima de logits en decode | 0,5000 |
| Tokens greedy coincidentes (96 generados) | 96/96 |
| Kernel FLA nativo a 32K tokens (forward+backward) | 82,50 ms, 15,50 GiB pico |
| Kernel FLA estándar con expansión Q/K a 32K tokens | 85,23 ms, 16,01 GiB pico |

El smoke test en A100 generó 32 tokens desde el GGUF BF16 completo. El autor aclara que las mediciones de kernel son de entrenamiento, no de serving con vLLM, y que no establecen una mejora de velocidad.

## Requisitos de hardware

- VRAM estimada: el GGUF pesa 60,1 GiB en BF16; se necesita al menos una GPU de 80 GB para cargarlo completo con margen para estados y caché.
- GPU recomendadas: A100 de 80 GB (flavor `a100-large` en HF Jobs, la única configuración validada). No se documentan pruebas en H100, RTX 4090 ni otras GPU.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB ni de 48 GB en BF16; no se ofrecen cuantizaciones alternativas.
- Opciones de despliegue: vLLM 0.34.0 con el parche NVIDIA y el cargador personalizado incluidos; llama.cpp y el plugin GGUF estándar de vLLM no son compatibles. El runner oficial usa HF Jobs con imagen `pytorch/pytorch:2.14.0-cuda13.0-cudnn9-devel`.
- Latencia y throughput: no disponibles. El autor indica que batching, prefix caching, decodificación especulativa y cuantización quedan fuera del setup validado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B GDN-2 BF16 GGUF (este) | 32.287.683.312 | no disponible | GGUF BF16 | Apache 2.0 | Público, sin gating |
| Qwen/Qwen3.8-27B (base) | no disponible en la información | no disponible | safetensors | Apache 2.0 (según este repo) | Público |
| Alternativas de atención lineal comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un checkpoint GDN-2 entrenado: las proyecciones se inicializan desde GDN-1, por lo que el comportamiento puede diferir del de un modelo GDN-2 real.
- Requiere un parche NVIDIA y un cargador personalizado para vLLM 0.34.0; no funciona con llama.cpp ni con el plugin GGUF estándar de vLLM.
- Los logits no son bit-exactos frente a la referencia FLA: hay diferencias máximas de hasta 5,0625 en prefill.
- El modo de serving HTTP no se probó en el job de validación; batching, prefix caching, decodificación especulativa y cuantización quedan fuera del alcance validado.
- El nombre comercial indica 27B pero los parámetros reales son 32,3B y la config upstream declara `Qwen3_5ForConditionalGeneration`; conviene verificar la compatibilidad antes de integrarlo.
- No se declaran idiomas soportados ni sesgos conocidos; el riesgo de alucinación no se documenta.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de validación en producción debe tenerse en cuenta.
- El servidor en HF Jobs mantiene la GPU reservada hasta cancelar el job o alcanzar el timeout, con el coste asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RaameshB/qwen38-27b-gdn2-bf16-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Job de smoke test en A100: https://huggingface.co/jobs/RaameshB/6b13487e5f905d98005799cd
- Job de benchmark de kernel en A100: https://huggingface.co/jobs/RaameshB/6b133934dccc34da944f7c0c
- Job de validación en A100: https://huggingface.co/jobs/RaameshB/6b11eb88eac0109646acbf97
- Documentación de HF Jobs: https://huggingface.co/docs/hub/en/jobs
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Paquete flash-linear-attention (commit fijado): https://codeload.github.com/fla-org/flash-linear-attention/zip/cb596f052927829cc835413f7a825c7e742b9692
