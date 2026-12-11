# SJTU-DENG-Lab/WaveForcing-1.3B

## Resumen

WaveForcing-1.3B es un modelo de generación de vídeo a partir de texto (text-to-video) desarrollado por SJTU-DENG-Lab, un grupo de investigación de la Universidad Jiao Tong de Shanghái. Se trata de un ajuste fino del modelo Wan2.1-T2V-1.3B de Alibaba, reentrenado para operar en modo streaming: en lugar de generar el vídeo completo de una sola pasada, el modelo produce fotogramas de forma incremental manteniendo un contexto causal de clave-valor, lo que permite emitir vídeo de manera continua con latencia reducida.

La innovación principal es la reducción del número de pasos de denoising: frente a los 50 pasos típicos de los modelos de difusión de vídeo, WaveForcing opera con 4 o 5 pasos, distribuyendo el trabajo entre etapas de VAE particionadas en el tiempo. El repositorio incluye únicamente los pesos del generador (5,7 GB en safetensors), por lo que el codificador de texto, el tokenizador y el VAE deben cargarse desde el modelo base Wan2.1.

El modelo es relevante para quienes investigan generación de vídeo en tiempo real o de baja latencia, ya que combina un tamaño contenido (1.300 millones de parámetros) con una licencia permisiva Apache 2.0 y una arquitectura de inferencia orientada a streaming, publicada junto a un paper (arXiv 2611.00859) y un repositorio de código abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión latente de vídeo basada en transformer (Wan2.1-T2V), inferencia en streaming con contexto causal de clave-valor |
| Parámetros totales | 1.300 millones (aproximado, según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (contexto causal de clave-valor en streaming; ventana gestionada por `--kv-context causal`) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (el prompt de texto depende del codificador de texto de Wan2.1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, variantes `5step/` y `4step/`) |

## Arquitectura y entrenamiento

WaveForcing parte del modelo Wan2.1-T2V-1.3B, un modelo de difusión latente para vídeo con backbone transformer. Sobre esa base, el ajuste introduce un esquema de "forzado" (forcing) orientado a streaming: la generación se organiza en ventanas de fotogramas (`--wp-size 6` para 5 pasos, `--wp-size 5` para 4 pasos) y el modelo mantiene un contexto causal de clave-valor que le permite reutilizar la atención de ventanas anteriores, en lugar de recalcular el vídeo completo. El VAE se particiona en el tiempo (`--vae-stages 2` o `3`, `--vae-partition time`) para decodificar por etapas a medida que se generan los fotogramas.

El entrenamiento reduce el muestreo de difusión a una lista fija de pasos de denoising (1000, 800, 600, 400, 200 para 5 pasos; 1000, 750, 500, 250 para 4 pasos), lo que exige que el modelo aprenda a producir fotogramas de calidad con muy pocos pasos. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información debe consultarse en el paper (arXiv 2611.00859). El modo de intercambio de contexto es paginado (`--exchange-mode paged`) y el backend de atención por defecto es `torch_sdpa`.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con salida en streaming, fotograma a fotograma.
- Inferencia de baja latencia con 4 o 5 pasos de denoising, frente a decenas de pasos en modelos de difusión convencionales.
- Contexto causal de clave-valor que permite mantener coherencia temporal entre ventanas de generación.
- Decodificación VAE particionada en el tiempo, apta para pipelines de emisión continua.
- Dos variantes de pesos (5 pasos y 4 pasos) que permiten intercambiar calidad por velocidad.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; el modelo es exclusivamente generativo de vídeo.

## Casos de uso

- Generación de vídeo en tiempo real para demos interactivas: el modo streaming con 4-5 pasos permite emitir fotogramas conforme se generan, adecuado para prototipos donde la latencia importa más que la calidad máxima.
- Previsualización rápida de storyboards: un equipo de producción puede convertir guiones en texto a clips de vídeo de baja resolución para validar escenas antes de renderizar en alta calidad.
- Investigación en difusión de vídeo: el modelo sirve como referencia reproducible para estudiar técnicas de reducción de pasos y contexto causal, con código y paper disponibles.
- Generación de contenido para redes sociales: clips cortos generados a partir de descripciones textuales, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Integración en pipelines de creación de vídeo automatizada: el particionado del VAE en etapas facilita encadenar la generación con módulos de postprocesado o ensamblado.
- Experimentación educativa: al ser un modelo de 1.300 millones de parámetros con pesos abiertos, es viable para laboratorios y cursos que quieran estudiar generación de vídeo sin infraestructura masiva.
- Benchmarking de técnicas de streaming: permite comparar el enfoque WaveForcing con modelos de difusión de vídeo de una sola pasada sobre el mismo backbone Wan2.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FVD, CLIP score, VBench u otras) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa 5,7 GB, por lo que se requiere al menos esa cantidad más la memoria del codificador de texto y el VAE de Wan2.1, lo que sitúa el mínimo práctico por encima de 8 GB en función de la resolución y la longitud del vídeo.
- GPU recomendadas: no especificadas por el autor; por el tamaño del backbone (1.300 millones de parámetros) y el uso de `torch_sdpa`, cabría esperar viabilidad en GPUs de consumo de gama alta (RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) para mayor throughput.
- ¿Cabe en GPU de consumo? Probablemente sí en GPUs con 16-24 GB de VRAM, aunque el autor no lo confirma.
- Opciones de despliegue: el código oficial es `wave_rt` (Python, invocado como módulo) con backend `torch_sdpa`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son aplicables a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles. La reducción a 4-5 pasos de denoising sugiere una latencia notablemente menor que los modelos de difusión de vídeo convencionales, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / pasos | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveForcing-1.3B | ~1.300 M | 4-5 pasos de denoising, streaming | Difusión de vídeo con contexto causal | Apache 2.0 | Pesos en Hugging Face, código en GitHub |
| Wan2.1-T2V-1.3B (base) | ~1.300 M | Decenas de pasos, generación completa | Difusión de vídeo convencional | Apache 2.0 | Pesos y Diffusers en Hugging Face |
| Otros modelos text-to-video de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base Wan2.1-T2V-1.3B, del que WaveForcing hereda arquitectura y componentes auxiliares pero modifica el régimen de inferencia para streaming y pocos pasos. No se dispone de datos de benchmarks para comparar calidad objetivamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el backbone y los datos de Wan2.1, es probable que arrastre sesgos presentes en el modelo base, pero no se aporta información al respecto.
- Riesgo de alucinación: inherente a los modelos generativos de vídeo; el contenido generado puede no corresponder fielmente al prompt, especialmente con solo 4-5 pasos de denoising.
- Limitaciones de contexto o idioma: el modelo no incluye codificador de texto ni tokenizador, por lo que el soporte de idiomas depende enteramente de Wan2.1; no se especifican idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Wan2.1 y de los componentes auxiliares cargados por separado.
- Caveats para producción: el repositorio solo contiene los pesos del generador; es necesario descargar el VAE, el codificador de texto y el tokenizador desde Wan2.1-T2V-1.3B-Diffusers. La inferencia depende del código `wave_rt` del repositorio GitHub, cuya madurez y soporte no se detallan. No hay datos publicados de calidad, latencia ni throughput, lo que dificulta evaluar su idoneidad en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DENG-Lab/WaveForcing-1.3B
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Repositorio de código: https://github.com/SJTU-DENG-Lab/WaveForcing
- Página del proyecto: https://sjtu-deng-lab.github.io/WaveForcing/
- Paper (arXiv 2611.00859): https://huggingface.co/papers/2611.00859
