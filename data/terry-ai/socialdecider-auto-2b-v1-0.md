# terry-ai/SocialDecider-Auto-2B-v1.0

## Resumen

SocialDecider-Auto-2B v1.0 es un modelo de clasificación de texto especializado en decisiones condicionadas por políticas para el dominio automovilístico, desarrollado por terry-ai. Se trata de un ajuste fino (finetune) del modelo base Qwen3.5-2B, al que se le ha añadido una cabeza de decisión entrenada en FP32 que devuelve tres tipos de salida: elecciones categóricas (`choice`), juicios booleanos (`noul`) y puntuaciones ordenadas (`score`), todas ellas acompañadas de distribuciones de probabilidad.

El modelo no es un modelo conversacional ni de generación de texto libre: es un artefacto de decisión que, dada una entrada de texto (o un estado JSON) junto con preguntas e instrucciones definidas por el usuario, devuelve decisiones estructuradas. Está orientado específicamente al análisis de texto automovilístico en chino: relevancia, sentimiento hacia un objetivo, categorización de contenido y selección de vehículos. También se ha evaluado sobre traducciones al inglés de publicaciones sociales chinas del sector.

La relevancia de esta versión radica en su enfoque de despliegue cerrado: requiere vLLM 0.34.0 más un overlay de compatibilidad incluido, expone su funcionalidad a través del endpoint `/v1/systemone` y no funciona como modelo de chat estándar. Con 2.274.069.824 parámetros totales (backbone de 2B más la cabeza de decisión), licencia Apache-2.0 y un contexto cualificado de 8.192 tokens para evidencias de calidad (16.384 tokens solo como capacidad de servicio), se posiciona como una alternativa ligera y de pesos abiertos para pipelines de decisión en el sector de la automoción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-2B) con cabeza de decisión conjunta entrenada en FP32 |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (evidencia de calidad); 16.384 tokens (capacidad de servicio probada) |
| Tipos de cuantización | no disponible (el artefacto se distribuye en BF16) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (los componentes de runtime tienen licencias distintas) |
| Formato de pesos | safetensors (backbone BF16 fusionado; cabeza de decisión en FP32) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-2B y le añade una cabeza de decisión conjunta entrenada en FP32. El artefacto publicado es un backbone BF16 fusionado de forma independiente, acompañado del tokenizador exacto y de calibración por tipo de decisión. El checkpoint seleccionado es el 50, tras un proceso de reparación revisada documentado en `export_provenance.json`. No se ha publicado información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni sobre el uso de RLHF o DPO.

La innovación técnica principal es el esquema de decisión multi-tipo: el modelo recibe un estado (texto o JSON) junto con preguntas y criterios definidos por el usuario, y devuelve simultáneamente elecciones categóricas, juicios booleanos y puntuaciones ordenadas con sus distribuciones de probabilidad. El despliegue se realiza mediante el motor de pooling nativo en GPU de vLLM 0.34.0 con un overlay de compatibilidad incluido, a través del endpoint `/v1/systemone`. No requiere servidor de inferencia separado ni proceso externo de cabeza de decisión. La integración se validó sobre hardware NVIDIA A800; el paquete no incluye binarios de GPU ni librerías de compatibilidad de drivers.

## Capacidades

- Clasificación de texto automovilístico: relevancia, sentimiento hacia un objetivo, categorización de contenido y selección de vehículos.
- Decisiones categóricas (`choice`) con distribución de probabilidad asociada.
- Juicios booleanos (`noul`) con distribución de probabilidad asociada.
- Puntuaciones ordenadas (`score`) con distribución de probabilidad asociada.
- Aceptación de texto plano o estado JSON junto con preguntas e instrucciones definidas por el usuario.
- Capacidades multilingües limitadas a chino e inglés (el inglés se ha evaluado sobre traducciones emparejadas de publicaciones chinas).
- No dispone de tool calling, function calling ni capacidades de agente multi-paso.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión, audio o vídeo (la inferencia multimodal no está cualificada).

## Casos de uso

- Moderación y filtrado de contenido automovilístico: el modelo puede clasificar publicaciones sociales del sector según relevancia y categoría, devolviendo una elección categórica con su distribución de probabilidad para priorizar la revisión humana.
- Análisis de sentimiento hacia marcas y concesionarios: dada una publicación sobre un vehículo y el servicio de un concesionario, el modelo devuelve un juicio de sentimiento (por ejemplo, "mixed" cuando coexisten elogio y crítica) útil para paneles de reputación de marca.
- Enrutamiento de consultas de atención al cliente: con instrucciones y criterios definidos por el usuario, el modelo decide la categoría de una consulta automovilística y la deriva al equipo o flujo adecuado.
- Selección de vehículos en asistentes de compra: el modelo evalúa texto de usuario frente a criterios y devuelve una puntuación ordenada que permite clasificar candidatos de un catálogo de vehículos.
- Investigación de mercado y escucha social: procesamiento por lotes de publicaciones chinas del sector para extraer sentimiento y categorías con distribuciones de probabilidad que permiten umbralizar la confianza.
- Evaluación de calidad de traducciones en dominio automovilístico: el modelo se ha evaluado sobre traducciones emparejadas al inglés, por lo que puede emplearse como señal de consistencia entre el texto original y su traducción en tareas de control de calidad.

## Benchmarks y rendimiento

| Benchmark | Decisiones | Precisión |
|---|---|---|
| Benchmark en chino | 1.817 | 90,59% |
| Benchmark en inglés (traducciones emparejadas) | 1.817 | 83,98% |
| Combinado (por idioma) | 3.634 | 87,29% |

Las puntuaciones reflejan la concordancia con referencias adjudicadas por IA; el conjunto en inglés incluye traducciones marcadas para revisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.274 millones de parámetros en BF16, los pesos ocupan aproximadamente 4,5 GB, a lo que hay que sumar la caché KV (el ejemplo de despliegue reserva 2.147.483.648 bytes, es decir, 2 GB, para la caché KV).
- GPU recomendadas: la integración se validó en NVIDIA A800; no se han publicado recomendaciones adicionales.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: exclusivamente vLLM 0.34.0 con el overlay de compatibilidad incluido, mediante `vllm serve` con `--runner pooling` y el endpoint `/v1/systemone`. No se ha cualificado llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de ejemplo limita a `--max-num-seqs 1` y `--max-num-batched-tokens 32768`, con `--enforce-eager` y sin prefix caching ni chunked prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SocialDecider-Auto-2B v1.0 | 2.274.069.824 | 8K (calidad) / 16K (servicio) | Clasificación y decisión automovilística | Apache-2.0 | Hugging Face, requiere vLLM 0.34.0 + overlay |
| Qwen3.5-2B (modelo base) | 2B (backbone) | no disponible | Generación de texto general | no disponible | Hugging Face |
| Alternativas de clasificación de texto de 2B | no disponible | no disponible | Clasificación general | no disponible | no disponible |

No se dispone de información sobre otros modelos de decisión especializados en el dominio automovilístico con los que establecer una comparación directa.

## Limitaciones y advertencias

- El modelo solo está cualificado para texto; la inferencia de imagen, audio y vídeo no está soportada.
- La calidad en inglés nativo general o en dominios cruzados no está establecida; el inglés se ha evaluado únicamente sobre traducciones emparejadas de publicaciones chinas, algunas marcadas para revisión.
- Requiere vLLM 0.34.0 más el overlay incluido; una instalación estándar de vLLM sin parchear no está cualificada. No es una promesa de compatibilidad con otras versiones de vLLM.
- No es un modelo de chat-completion: solo funciona a través del endpoint `/v1/systemone` con el esquema de preguntas y criterios previsto.
- El contexto de 16.384 tokens es capacidad de servicio probada, no evidencia de calidad; la evidencia de calidad se limita a 8.192 tokens.
- Las puntuaciones de benchmark miden concordancia con referencias adjudicadas por IA, no con anotación humana independiente, lo que puede introducir sesgos del adjudicador.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- La licencia Apache-2.0 cubre los pesos, pero los componentes de runtime tienen licencias distintas que deben revisarse para uso comercial.
- El servidor se enlaza por defecto a localhost; para despliegue en red es necesario configurar autenticación y control de acceso.
- El paquete no incluye binarios de GPU ni librerías de compatibilidad de drivers; se requiere un compilador C/C++ y Python 3.12.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/terry-ai/SocialDecider-Auto-2B-v1.0
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación en inglés: https://huggingface.co/datasets/terry-ai/SocialDecider-Auto-Holdout-EN-v1.0
- Repositorio con scripts de uso, servicio y benchmarks: https://github.com/terry-code-lab/SocialDecider-Auto
- Detalles del benchmark: https://github.com/terry-code-lab/SocialDecider-Auto/blob/main/docs/benchmark.md
- Playground en ZeroGPU: https://huggingface.co/spaces/terry-ai/SocialDecider-Auto-Playground
- Colección de la familia de modelos: https://huggingface.co/collections/terry-ai/socialdecider-auto-v10-6b0ec9ca770e58a601f7eba9
