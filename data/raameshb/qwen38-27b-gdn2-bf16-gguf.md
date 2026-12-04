# RaameshB/qwen38-27b-gdn2-bf16-gguf

## Resumen

Qwen3.8-27B GDN-2 BF16 GGUF es una conversión a formato GGUF sin cuantizar (BF16) del modelo Qwen/Qwen3.8-27B, publicada por el usuario RaameshB. No se trata de un modelo entrenado desde cero ni de un checkpoint oficial de Qwen: es un artefacto de empaquetado que reescribe las 48 capas de atención lineal del modelo original para usar proyecciones densas separadas de erase, write y decay (la variante que el autor denomina GDN-2), inicializadas a partir de las proyecciones GDN-1 originales. El resultado ocupa 60,1 GiB y requiere un parche de NVIDIA y un cargador personalizado para vLLM 0.34.0.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de conversión de un transformer híbrido con atención lineal a GGUF y de los obstáculos que aparecen al intentar ejecutarlo con herramientas estándar: ni el plugin GGUF de vLLM de serie ni llama.cpp estándar pueden cargar este modelo. Por otro, advierte de que el nombre del repositorio (27B) no coincide con el recuento real de parámetros en safetensors (32.287.683.312), y de que la configuración upstream declara `Qwen3_5ForConditionalGeneration`, lo que sugiere que el modelo base es multimodal aunque el artefacto se presente como generador de texto.

El modelo está pensado para experimentación e investigación sobre atención lineal y decodificación con caché, no para producción directa. La validación publicada se limita a una GPU A100 de 80 GB, prefill eager en BF16 y decodificación con caché mediante la API Python de vLLM, con coincidencia de tokens top-1 pero sin exactitud bit a bit en los logits de vocabulario completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 48 capas de atención lineal GDN-2 (proyecciones densas separadas de erase, write y decay); configuración upstream `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 32.287.683.312 (según safetensors); el nombre del repo indica 27B |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin cuantizar (único formato publicado); no se han validado cuantizaciones posteriores |
| Idiomas soportados | no disponible (la validación usa un prompt en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16, 60,1 GiB); requiere cargador personalizado y parche de NVIDIA para vLLM 0.34.0 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida en la que las 48 capas de atención lineal usan mecanismos de decaimiento con compuertas (gated decay networks, GDN). Esta conversión sustituye las proyecciones GDN-1 originales por proyecciones densas independientes de erase, write y decay, inicializadas a partir de las anteriores. El autor indica explícitamente que no es un checkpoint GDN-2 entrenado: no hay entrenamiento adicional ni ajuste fino, solo una reparametrización de las proyecciones existentes. Los 144 tensores de compuerta expandidos se verificaron bit a bit contra la expansión esperada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO) del modelo base en la documentación proporcionada. La innovación técnica destacable es el propio formato de empaquetado: un GGUF BF16 que conserva los sidecars de configuración y tokenizer originales de Qwen y que necesita un cargador específico para vLLM, porque el plugin GGUF estándar no interpreta las capas GDN-2. La validación publicada compara la salida de vLLM contra una referencia PyTorch/FLA sobre un prompt de scheduling en inglés: coincidencia de 159/159 tokens top-1 en prefill y 84/84 en decodificación con caché, con diferencia media absoluta de logits de 0,0352 y 0,0213 respectivamente, y máximas de 5,0625 y 0,5.

## Capacidades

- Generación de texto autoregresiva en BF16, validada con prefill eager y decodificación con caché en vLLM.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3.8-27B, no verificadas de forma independiente en este artefacto.
- Posible soporte multimodal heredado: la configuración upstream declara `Qwen3_5ForConditionalGeneration`, pero el artefacto se distribuye como GGUF de texto y no se documenta el procesamiento de imágenes.
- Tool calling y function calling: no documentado para este artefacto; depende de que el cargador y el tokenizer sidecar expongan el chat template adecuado.
- Modo de razonamiento con etiquetas think: no documentado en la model card de esta conversión.
- Capacidades multilingües: no disponibles; la única validación publicada usa un prompt en inglés.
- Servido compatible con OpenAI: opcional mediante `GDN2_MODE=serve` y el proxy autenticado de HF Jobs, exponiendo `/v1/chat/completions` con `"model": "qwen38-gdn2"`.

## Casos de uso

- Investigación sobre atención lineal: permite comparar la salida de las capas GDN-2 reparametrizadas frente a una referencia PyTorch/FLA, usando la coincidencia de tokens top-1 y las diferencias de logits como métrica de fidelidad numérica.
- Validación de kernels y cargadores: sirve como banco de pruebas para desarrollar plugins GGUF que soporten arquitecturas híbridas con atención lineal, ya que el plugin estándar de vLLM y llama.cpp no cargan este modelo.
- Reproducción de experimentos en HF Jobs: el flujo documentado lanza un job con una A100 de 80 GB, instala vLLM 0.34.0 y gguf 0.19.0, aplica el parche tras verificar el hash del fichero original y ejecuta un smoke test de un solo prompt en menos de 30 minutos.
- Servido de una API compatible con OpenAI para pruebas internas: con `GDN2_MODE=serve` y el puerto 8000 expuesto, se puede apuntar un cliente compatible con OpenAI al endpoint mientras el job mantenga la GPU asignada.
- Estudio de precisión numérica en decodificación con caché: las diferencias de logits publicadas (media 0,0213 en decode frente a 0,0352 en prefill) permiten analizar cómo se acumula el error entre fases y diseñar criterios de aceptación para decodificación especulativa.
- Docencia y divulgación sobre formatos de pesos: el caso ilustra las diferencias entre safetensors y GGUF, el papel de los sidecars de configuración y tokenizer, y los riesgos de confiar en el nombre del repositorio frente al recuento real de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única tabla publicada es la de fidelidad numérica frente a la referencia PyTorch/FLA en un prompt de scheduling en inglés:

| Fase | Coincidencia token top-1 | Diferencia media absoluta de logits | Diferencia máxima absoluta de logits |
|---|---:|---:|---:|
| Prefill | 159/159 | 0,0352 | 5,0625 |
| Decodificación con caché | 84/84 | 0,0213 | 0,5000 |

El autor indica que los logits de vocabulario completo no son bit a bit exactos y que estos resultados no establecen una mejora de velocidad. Batching, prefix caching, decodificación especulativa y cuantización quedan fuera del alcance validado.

## Requisitos de hardware

- VRAM estimada: el GGUF BF16 ocupa 60,1 GiB, por lo que la inferencia necesita al menos 64 GB de memoria de GPU para los pesos, más overhead de activaciones y caché KV.
- GPU validadas: una A100 de 80 GB, que es el flavor `a100-large` usado en el job de validación.
- GPU consumer: no cabe en tarjetas de 24 GB (RTX 4090) ni de 32 GB en BF16; requeriría cuantización, que no se ha validado.
- Despliegue: vLLM 0.34.0 con el parche de NVIDIA y el cargador personalizado incluidos en el repo; llama.cpp estándar no funciona; Ollama y TGI no están soportados en la documentación.
- Dependencias: `vllm==0.34.0`, `gguf==0.19.0` y `flash-linear-attention` desde el commit `cb596f052927829cc835413f7a825c7e742b9692`.
- Latencia y throughput: no disponibles; el autor no publica cifras y advierte que la validación no demuestra speedup.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado de validación |
|---|---|---|---|---|---|
| Qwen3.8-27B GDN-2 BF16 GGUF (este) | 32.287.683.312 | no disponible | GGUF BF16, cargador propio | Apache 2.0 | Prefill y decode en A100 con vLLM 0.34.0 parcheado |
| Qwen/Qwen3.8-27B (base) | 27B (según nombre) | no disponible | safetensors | Apache 2.0 | Modelo original; no se detalla en la información disponible |
| Conversiones GGUF estándar de la familia Qwen | no disponible | no disponible | GGUF | Apache 2.0 | Cargables con llama.cpp y plugin GGUF de vLLM; no aplican a GDN-2 |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento queda como no disponible.

## Limitaciones y advertencias

- No es un checkpoint GDN-2 entrenado: las proyecciones se inicializan desde GDN-1, por lo que el comportamiento puede diferir del de un modelo entrenado con esa arquitectura.
- El nombre del repositorio indica 27B, pero safetensors declara 32.287.683.312 parámetros; conviene verificar el tamaño real antes de planificar recursos.
- El plugin GGUF estándar de vLLM y llama.cpp estándar no cargan este modelo; sin el parche y el cargador propios la inferencia falla.
- Los logits de vocabulario completo no son bit a bit exactos frente a la referencia; la diferencia máxima absoluta en prefill alcanza 5,0625.
- Batching, prefix caching, decodificación especulativa y cuantización no están validados; no hay garantías de rendimiento en esos regímenes.
- El modo de servido HTTP opcional no se probó en el job de validación.
- La configuración upstream declara `Qwen3_5ForConditionalGeneration`, lo que sugiere un modelo multimodal; el artefacto no documenta el procesado de imágenes.
- Idiomas soportados no disponibles; la validación se limita a un prompt en inglés.
- Riesgo de alucinación y sesgos: no evaluados en la documentación proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de validación en producción desaconsejan su uso directo sin pruebas adicionales.
- El servidor de HF Jobs mantiene la GPU asignada hasta cancelar el job o alcanzar el timeout; hay que ejecutar `hf jobs cancel <job_id>` para evitar costes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RaameshB/qwen38-27b-gdn2-bf16-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Job de validación en A100: https://huggingface.co/jobs/RaameshB/6b11eb88eac0109646acbf97
- Informe de validación: validation/a100-vllm-v034-nvidia/report.json (dentro del repositorio)
- Trayectoria greedy: validation/a100-vllm-v034-nvidia/vllm_museum_schedule_greedy.json (dentro del repositorio)
- Flash Linear Attention (commit fijado): https://github.com/fla-org/flash-linear-attention
- Documentación de HF Jobs: https://huggingface.co/docs/hub/en/jobs
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
