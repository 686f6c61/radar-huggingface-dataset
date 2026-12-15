# terry-ai/SocialDecider-Auto-4B-v1.0

## Resumen

SocialDecider-Auto-4B-v1.0 es un modelo de clasificación de texto y toma de decisiones condicionada por políticas, desarrollado por terry-ai y publicado en diciembre de 2026. Se trata de un ajuste fino (finetune) del backbone Qwen3.5-4B con una cabeza de decisión conjunta entrenada en FP32, orientado específicamente a texto del sector de la automoción en chino, con evaluación adicional sobre traducciones emparejadas al inglés. El modelo no es un chat-completion al uso: recibe texto o estado JSON junto con instrucciones y criterios definidos por el usuario, y devuelve decisiones categóricas (`choice`), juicios booleanos (`noul`) y puntuaciones ordenadas (`score`) acompañadas de distribuciones de probabilidad.

Su relevancia radica en que aborda un problema concreto de producción: convertir criterios de negocio configurables en decisiones estructuradas y calibradas sobre publicaciones sociales de automoción (relevancia, sentimiento hacia la marca, categorización de contenido y selección de vehículo). Para ello se sirve mediante un motor de pooling nativo de vLLM con el endpoint `/v1/systemone`, lo que exige vLLM 0.34.0 más una capa de compatibilidad incluida en el propio repositorio; una instalación estándar de vLLM sin parchear no está cualificada.

El modelo tiene 4.659.865.088 parámetros totales (clase 4B de backbone más los parámetros de la cabeza de decisión), un tamaño de repositorio de 9,5 GB, licencia Apache-2.0 y soporte de contexto cualificado de 8.192 tokens para evidencia de calidad y de 16.384 tokens como capacidad de servicio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-4B con cabeza de decisión conjunta (joint schema head) entrenada en FP32; ejecución en motor de pooling de vLLM |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (evidencia de entrenamiento/calidad); 16.384 tokens (capacidad de servicio probada) |
| Tipos de cuantización | No disponible (el repositorio distribuye BF16 para el backbone y FP32 para la cabeza; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Chino (zh) e inglés (en); el inglés se evalúa sobre traducciones emparejadas de publicaciones chinas |
| Licencia | Apache-2.0 para los pesos; los componentes del runtime tienen licencias distintas |
| Formato de pesos | safetensors (backbone BF16 fusionado y autónomo, tokenizador exacto y calibración por tipo) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-4B y le añade una cabeza de decisión conjunta entrenada en FP32 que emite simultáneamente tres tipos de salida: elección categórica, juicio booleano y puntuación ordenada, cada una con su distribución de probabilidad. El artefacto publicado es un backbone BF16 fusionado y autónomo, con tokenizador exacto y calibración por tipo de decisión; no requiere descargar el modelo base por separado ni fusionar adaptadores. El checkpoint seleccionado es el 50 tras un proceso de reparación revisado (documentado en `export_provenance.json`).

El entrenamiento se orienta a decisiones de texto en el dominio de la automoción en chino, con evaluación sobre un conjunto holdout en inglés emparejado (`terry-ai/SocialDecider-Auto-Holdout-EN-v1.0`). El informe técnico describe la receta de entrenamiento y de reparación de flujos de trabajo, los resultados separados por idioma y las limitaciones. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es de tipo de despliegue: el modelo se ejecuta en el motor de pooling nativo de vLLM mediante el endpoint `/v1/systemone`, sin servidor de inferencia separado ni proceso externo de cabeza de decisión.

## Capacidades

- Clasificación de texto condicionada por políticas: devuelve `choice` (categórica), `noul` (booleana) y `score` (ordenada) con distribuciones de probabilidad.
- Decisiones de relevancia, sentimiento hacia el objetivo/marca, categorización de contenido y selección de vehículo en texto de automoción.
- Acepta texto plano o estado JSON junto con preguntas y criterios definidos por el usuario.
- Calibración por tipo de decisión incluida en el artefacto.
- Capacidades multilingües limitadas a chino e inglés (este último evaluado sobre traducciones emparejadas).
- No es un modelo de chat-completion ni de generación libre de texto.
- No soporta tool calling, agentes ni razonamiento multi-paso según la documentación disponible.
- Solo texto: la inferencia de imagen, audio y vídeo no está cualificada.

## Casos de uso

- Monitorización de marca en redes sociales: el modelo recibe publicaciones sociales de automoción en chino y devuelve el sentimiento hacia la marca objetivo y la relevancia de la publicación, con distribuciones de probabilidad que permiten fijar umbrales de escalado a revisión humana.
- Categorización de contenido automovilístico: clasifica publicaciones en categorías predefinidas por criterios de negocio (por ejemplo, tipo de consulta, queja, comparativa o reseña), útil para enrutar tickets y alimentar paneles de análisis.
- Selección de vehículo en asistentes de compra: dada una consulta de usuario y criterios configurables (presupuesto, tipo de carrocería, uso), el modelo emite una elección categórica y una puntuación ordenada entre candidatos.
- Moderación y priorización de quejas: los juicios booleanos (`noul`) permiten filtrar publicaciones que cumplen condiciones como "¿menciona un defecto de seguridad?" antes de pasar a un agente humano.
- Evaluación de campañas con criterios editables: al ser las preguntas y criterios parte de la entrada, el mismo despliegue sirve para distintos equipos sin reentrenar, cambiando solo la definición de criterios en la petición.
- Análisis de publicaciones traducidas al inglés: para equipos internacionales que trabajan con traducciones emparejadas de publicaciones chinas, con la advertencia de que la calidad en inglés nativo no está establecida.
- Enrutado en pipelines de atención al cliente: como paso previo a un modelo conversacional, el modelo decide la categoría y la urgencia de la consulta y devuelve una puntuación ordenada que el pipeline usa para asignar cola o prioridad.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Exactitud en chino (1.817 decisiones) | 91,25% |
| Exactitud en inglés (1.817 decisiones emparejadas) | 86,74% |
| Exactitud combinada (3.634 decisiones específicas por idioma) | 88,99% |

Las puntuaciones miden la concordancia con referencias adjudicadas por IA; el conjunto en inglés incluye traducciones marcadas para revisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 9,5 GB y el despliegue de referencia usa `--dtype bfloat16` con `--kv-cache-memory-bytes 2147483648` (2 GiB de caché KV), lo que sitúa el consumo en el entorno de una GPU de clase A800/A100 de 40-80 GB para el despliegue validado.
- GPU recomendadas: la integración se validó en NVIDIA A800; se requiere una GPU NVIDIA compatible con el driver y el compilador C/C++ del entorno.
- GPU de consumo: no disponible; no se documenta compatibilidad con tarjetas consumer.
- Opciones de despliegue: vLLM 0.34.0 con la capa de compatibilidad incluida (`install_compat.py` y directorio `compat/`); no está cualificado vLLM estándar sin parchear. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de referencia usa `--max-num-seqs 1`, `--enforce-eager`, sin prefix caching ni chunked prefill, y `--max-num-batched-tokens 32768`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores de decisión condicionados por políticas en el dominio de automoción) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El modelo está orientado a texto de automoción en chino; la calidad en inglés nativo o en otros dominios no está establecida.
- Las puntuaciones de benchmark miden concordancia con referencias adjudicadas por IA, no con anotación humana independiente, y el conjunto en inglés incluye traducciones marcadas para revisión.
- No es un modelo de chat-completion: no debe usarse para generación libre de texto ni como asistente conversacional.
- Requiere vLLM 0.34.0 más la capa de compatibilidad incluida; una instalación estándar de vLLM no está cualificada y el despliegue no es portable a otras versiones sin validación.
- El contexto cualificado para calidad es de 8.192 tokens; los 16.384 tokens son solo capacidad de servicio probada.
- Solo texto: la inferencia de imagen, audio y vídeo no está cualificada (la configuración de referencia limita `image` y `video` a 0).
- Los pesos tienen licencia Apache-2.0, pero los componentes del runtime tienen licencias distintas que deben revisarse antes de uso comercial.
- El servidor escucha en local por defecto; para despliegue en red hay que configurar autenticación y control de acceso.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un clasificador, el riesgo principal es de calibración y de acuerdo con las referencias, no de generación inventada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/terry-ai/SocialDecider-Auto-4B-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Colección de la familia: https://huggingface.co/collections/terry-ai/socialdecider-auto-v10-6b0ec9ca770e58a601f7eba9
- Informe técnico (PDF): https://huggingface.co/terry-ai/SocialDecider-Auto-4B-v1.0/resolve/main/docs/SocialDecider-Auto-Technical-Report-v1.0.pdf
- Conjunto de test en inglés: https://huggingface.co/datasets/terry-ai/SocialDecider-Auto-Holdout-EN-v1.0
- Repositorio de uso, servicio y scripts de benchmark: https://github.com/terry-code-lab/SocialDecider-Auto
- Detalles de benchmark: https://github.com/terry-code-lab/SocialDecider-Auto/blob/main/docs/benchmark.md
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/terry-ai/SocialDecider-Auto-Playground
