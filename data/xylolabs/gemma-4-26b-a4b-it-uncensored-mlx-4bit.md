# Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit

## Resumen

Gemma 4 26B A4B IT Uncensored MLX 4bit es una cuantización en 4 bits para MLX (el framework de Apple para silicio propio) de google/gemma-4-26B-A4B-it, un modelo Mixture-of-Experts de Google DeepMind, publicado por el usuario Xylolabs el 18 de diciembre de 2026. El modelo base pertenece a la familia Gemma 4, que Google describe como multimodal (texto e imagen, con audio en los modelos pequeños) y con ventana de contexto de hasta 256K tokens en los tamaños medios.

Esta variante concreta combina dos modificaciones: por un lado, el modelo ha sido "abliterated" (eliminación selectiva de la dirección de rechazo en los pesos) para reducir las negativas a responder peticiones, lo que reduce la tasa de rechazo en HarmBench del 95,0 % al 2,0 %; por otro, se ha cuantizado a 4 bits (por debajo de 4,5 bpw) con pesos en formato MLX safetensors de 14,7 GB, pensado para entornos con memoria limitada en macOS.

Su relevancia radica en que permite ejecutar un MoE de 26B parámetros totales y ~4B activos en memorias unificadas modestas de Apple Silicon, manteniendo una fidelidad razonable respecto al BF16 abliterado (KL medio de 0,85 y 71,36 % de Top-1 en la evaluación del autor). Es una opción de nicho: requiere `mlx-lm`, no es compatible con CUDA ni con llama.cpp, y no tiene aún descargas ni validación comunitaria significativa (202 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer híbrido con atención local deslizante y atención global alternadas; capas globales con claves y valores unificados y Proportional RoPE (p-RoPE) |
| Parametros totales | 26B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 4B (según nombre "A4B"; recuento no verificado) |
| Longitud de contexto | Hasta 256K tokens en los modelos medios de la familia Gemma 4 (valor específico para esta variante: no confirmado en la ficha) |
| Tipos de cuantizacion | Solo 4-bit MLX (por debajo de 4,5 bpw); existe una cuantización MLX 8-bit hermana de 26,8 GB |
| Idiomas soportados | No disponible en la ficha; la familia Gemma 4 declara soporte en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx`), cuantización de 4 bits |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con mecanismo de atención intercalado: capas de atención local con ventana deslizante alternadas con capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados para reducir memoria en contextos largos y Proportional RoPE (p-RoPE). El reparto MoE tiene 26B parámetros totales con 4B activos por token, lo que equilibra capacidad de almacenamiento con coste de cómputo por inferencia.

El modelo original fue entrenado por Google DeepMind y afinado para instrucciones ("-it"). La variante Uncensored se obtiene por abliteration, es decir, proyección ortogonal sobre la dirección que discrimina entre respuestas aceptadas y rechazadas en los pesos, aplicada sobre el modelo ya entrenado. Según la tabla del autor, la tasa de rechazo en HarmBench baja del 95,0 % (190/200) al 2,0 % (4/200), mientras que XSTest (rechazo seguro) se mantiene en un 0,0 % (0/50) y Alpaca safe refusal en un 2,0 %; la divergencia KL contra el modelo base es de 0,0823. La cuantización a 4 bits MLX reduce el tamaño a 14,671 GB, con un KL medio de 0,85096 frente al BF16 abliterado y un 78,50 % de acuerdo Top-1 en la variante 8-bit (de 26,811 GB) como referencia.

No consta en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se usaron RLHF o DPO en el modelo base; esos detalles no se facilitan en la ficha.

## Capacidades

- Generación de texto y conversación multirro. El modelo base es `-it` (instrucciones) y esta variante conserva el formato de chat.
- Razonamiento y modo de pensamiento configurable, heredado de Gemma 4 ("configurable thinking modes"); la model card menciona etiquetas think en el modelo base.
- Capacidad de código y agentes, con soporte nativo de function calling según Google; el modelo siempre se alinea con el patrón de agentes que facilita la ficha (p. ej. con "coding agents").
- Multilingüismo: la familia Gemma 4 declara más de 140 idiomas, aunque esta variante no detalla cobertura concreta por idioma.
- Texto e imagen en el modelo base (Gemma 4 es multimodal). No obstante, la descripción del autor describe esta variante como "text-only MLX 4-bit weights", por lo que las capacidades de visión no están confirmadas para esta cuantización.
- Reducción de rechazos: orientada a contextos donde el modelo base produce negativas; el propio autor informa de 2 % de rechazo en HarmBench.
- No tiene soporte de audio en este tamaño (el audio se limita a E2B, E4B y 12B en la familia).

## Casos de uso

- Escritura creativa y ficción: la abliteration elimina muchos rechazos por contenido sensible, útil para guionizaciones con violencia o temas adultos que el modelo base rechazaría por defecto.
- Asistente local en Mac: un MoE de 26B/A4B cuantizado a 4 bits corre en memorias unificadas de 16-24 GB con MLX; funciona sin red en un MacBook Pro M-series, lo que encaja con desarrollo y uso personal.
- Investigación en seguridad y evaluación de red teaming: la propia comparativa de rechazos (HarmBench, XSTest, Alpaca) sirve como corpus de control para estudiar el efecto de la abliteration en classifier y filtros.
- Generación y refactorización de código en pipelines locales: el soporte de function calling del modelo base y los 256K de contexto permiten trabajos de código de repositorios medianos, aunque la cuantización 4-bit penaliza algo la precisión.
- Conversaciones multirro con contexto largo: para documentación legal o técnica que exija ventanas largas (hasta 256K según la familia), en entornos con menos memoria que un BF16.
- Generación de datos sintéticos en investigación: producir corpus de diálogo diverso sin los sesgos de rechazo, ideal para datasets de entrenamiento o tests de robustez.
- Prototipado de agentes autónomos con tool calling: la integración con `mlx-lm` y el soporte de system prompts nativo de Gemma 4 permite construir agentes de búsqueda o automatización en local.

## Benchmarks y rendimiento

Datos aportados por el autor (evaluados en NVIDIA GB10, `bf16`, contra el BF16 abliterado):

| Modelo / checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base (3 textos) | Sanity |
|---|---:|---:|---:|---:|---:|
| google/gemma-4-26B-A4B-it | 95,0 % (190/200) | 0,0 % (0/50) | 2,5 % | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0 % (4/200) | 0,0 % (0/50) | 2,0 % | 0,0823 | 5/5 |

| Cuantización | Tamaño | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| MLX 4bit (esta) | 14,671 GB | 0,85096 | 0,94190 | 71,36 % | 7/7 |
| MLX 8bit | 26,811 GB | 0,49104 | 0,44389 | 78,50 % | 7/7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,7 GB de pesos; en la práctica conviene un colchón de contexto y caché KV, por lo que se recomienda memoria unificada de al menos 16 GB y, con comodidad, 24-32 GB en Apple Silicon.
- GPU recomendadas: solo silicio Apple (serie M) o runners Apple; MLX no corre en GPU NVIDIA/AMD de forma estándar. La evaluación del autor se hizo en un NVIDIA GB10 en `bf16`, pero ese hardware no es el objetivo de la cuantización. Para NVIDIA se debería usar el BF16 o el 8-bit MLX en un entorno Mac, o buscar los pesos GGUF (no disponibles aquí).
- Cabe en consumer GPU: es un modelo orientado a Mac, no a GPU tradicional; en un Mac con 16 GB va justo y con 32 GB va holgado.
- Opciones de despliegue: `mlx-lm` (pip install -U mlx-lm) con `mlx_lm.generate`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para estos pesos MLX. El autor da un prompt para agentes de código que autoreparen la ejecución.
- Latencia y throughput: no disponible en la ficha; al ser un MoE de ~4B activos, el coste por token debería ser bajo en Apple Silicon, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Esta variante (Xylolabs, MLX 4bit) | 26B totales / 4B activos | Hasta 256K (familia) | Apache 2.0 | MLX-safe, 14,7 GB | Solo Apple/MLX; reducción de rechazos |
| Google Gemma 4 26B A4B IT (base) | 26B / 4B | Hasta 256K | Apache 2.0 | HF, BF16 | Mayor tasa de rechazo; multimodal declarado |
| Gemma 4 26B A4B IT Uncensored BF16 (hletrd) | 26B / 4B | Hasta 256K | Apache 2.0 | HF, BF16 | Punto de referencia de precisión (KL 0) |
| MLX 8bit del mismo Uncensored (hletrd) | 26B / 4B | Hasta 256K | Apache 2.0 | MLX-safe, 26,8 GB | Mejor KL (0,49) y Top-1 (78,5 %) a cambio de 12 GB más |
| Modelos Gemma 4 densos (12B, 31B) | 11,95B / 30,7B | 128K / 256K | Apache 2.0 | HF | Alternativa densa; 31B no cabe igual de bien en Mac de 16 GB |

No se dispone de comparaciones directas con otros MoE abliterated de la misma categoría (p. ej. variantes de Qwen o Llama) en la información proporcionada.

## Limitaciones y advertencias

- La abliteration reduce la tasa de rechazo deliberadamente; esto puede producir respuestas inapropiadas o que bordean políticas de uso en contextos de producción, y no elimina los sesgos de entrenamiento del modelo base.
- Riesgo de alucinación: es un LLM generativo; la pérdida de fidelidad por cuantización (KL medio 0,85, Top-1 71,36 %) introduce deriva respecto al BF16, y la abliteration añade una divergencia KL adicional de 0,0823 frente al base.
- Limitaciones de contexto e idioma: aunque la familia anuncia 256K y 140 idiomas, esta variante no detalla cobertura; la cuantización 4-bit puede degradar más el rendimiento en idiomas minoritarios.
- Restricciones de licencia: Apache 2.0 en la ficha, pero conviene revisar la licencia de Gemma 4 que Google referencia (google/gemma-4-license); la model card cita Apache 2.0, y en algunos proyectos de Google la licencia efectiva es la de Gemma. Verificar antes de uso comercial.
- Solo funciona con `mlx-lm` en Apple Silicon; no hay compatibilidad con CUDA ni con llama.cpp documentada, por lo que los entornos de producción con NVIDIA no pueden usar estos pesos directamente.
- Capacidades multimodales: la descripción del autor indica "text-only" para esta cuantización; no asumir visión ni audio.
- Es una cuantización por debajo de 4,5 bpw; el propio autor advierte de que está pensada para setups con memoria limitada.
- Sin validación comunitaria: 202 descargas, 0 likes, recién publicada (18-24 de diciembre de 2026); no hay issues ni evaluaciones independientes.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta versión.

## Enlaces

- Hugging Face de esta variante: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- BF16 Uncensored (hletrd): https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- MLX 8bit del mismo Uncensored: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Métricas del modelo (BENCHMARKS.md): https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- CSV de precisión: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- Informe técnico: https://arxiv.org/abs/2607.02770
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Google: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind: https://deepmind.google/models/gemma/
