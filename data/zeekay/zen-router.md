# zeekay/zen-router

## Resumen

Zen Router 0.6B es un modelo enrutador ligero de clasificación de texto desarrollado por Zach Kelling (zeekay) como edición personal de investigación a partir del modelo canónico `zenlm/zen-router` de Zen AI Team (Hanzo AI). Su función es leer un prompt y predecir, en un solo pase forward, la clase de tarea del prompt y una distribución de enrutamiento sobre un catálogo de modelos de lenguaje, de modo que un gateway pueda seleccionar el modelo más adecuado para responder a cada petición.

Se construye sobre el backbone congelado `zenlm/zen-embedding-0.6B` (arquitectura Zen 3, 0,6B parámetros densos, 28 capas, dimensión oculta 1024) y añade unas cabezas de enrutamiento de aproximadamente 1,2 MB que son lo único que se entrena. El objetivo de latencia declarado es inferior a 50 ms en CPU y 10 ms en Metal con cuantización Q4, lo que lo hace apto para ejecutarse delante de cada petición en dispositivos de borde.

La relevancia actual radica en el enrutamiento entre modelos como mecanismo de control de costes y latencia en sistemas con múltiples proveedores: el modelo aprende mediante SFT y ajuste de recompensa GRPO una política que maximiza calidad menos coste menos latencia, y permite añadir un nuevo modelo enrutable simplemente añadiendo una fila al catálogo de entrenamiento. El estado del proyecto es experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-pooled router sobre backbone causal LM congelado (Zen 3 Architecture, `ZenForCausalLM`), con cabezas de enrutamiento |
| Parametros totales | 0,6B (backbone congelado, 596M) + ~1,2 MB de cabezas de enrutamiento |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | GGUF Q4_K_M y MLX (script `make quantize`); entrenamiento en fp32 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0,0 GB; artefacto de fine-tune completo de Run A reportado como 2,4 GB) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura Zen 3 (`ZenForCausalLM`) como backbone causal con 0,6B parámetros densos, 28 capas y dimensión oculta 1024, servido mediante el backbone congelado `zenlm/zen-embedding-0.6B`. Sobre la última capa oculta agregada (pooled) se aplican tres cabezas: una de clasificación de tarea con la taxonomía de `hanzo-router` (code, reasoning, math, creative, vision, long-context, cheap-chat, general), una de enrutamiento que emite una distribución sobre el catálogo de modelos (dimensionada dinámicamente a partir de `catalog.yaml`, 24-28 clases en las ejecuciones reportadas) y una de características que produce un embedding compacto para adaptación por usuario mediante bandits contextuales. También se entrena un modo generativo con decodificación restringida de una etiqueta de ruta única (`<route model="..." level="fast|balanced|max"/>`) para gateways que solo intercambian texto.

El entrenamiento consta de dos etapas: SFT sobre pares (prompt → tarea, mejor modelo) extraídos de perfiles de evaluación y telemetría de gateway, y ajuste de recompensa con GRPO optimizando la función `quality − λ·cost − μ·latency`. Los pesos publicados provienen de la Run B (backbone congelado), entrenada sobre 5.993 filas locales más un corpus agéntico privado interno de 9,9B tokens y 2,3M muestras, mayoritariamente SFT de identidad sintética e historial de git. En la Run A (fine-tune completo, 1 época, batch 16, secuencia 512, ~17 min en Apple M4 Max) se reportaron en holdout (n=1.091) task_acc 0,824, route_acc 0,961 y top3 0,999, aunque el propio autor advierte que la route_acc apenas supera la línea base de mayoría (94,2%) y que la cabeza solo emite 2 de 24 modelos, por lo que atribuye esa cifra a memorización de etiquetas y no a habilidad de enrutamiento.

## Capacidades

- Clasificación de tarea del prompt en 8 categorías (code, reasoning, math, creative, vision, long-context, cheap-chat, general).
- Enrutamiento de peticiones: distribución sobre un catálogo de 24-28 modelos, decodificada bajo restricciones de SLO del llamante (techo de coste, presupuesto de latencia, suelo de calidad).
- Emisión de un embedding de características compacto para personalización en línea por usuario mediante bandits contextuales sin reentrenar.
- Modo generativo con decodificación restringida de una etiqueta de ruta (`<route .../>`) para gateways solo de texto.
- Personalización online en producción sin reentrenar el modelo.
- Capacidades multilingües limitadas a inglés y chino.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso: es un clasificador y enrutador, no un modelo generativo de propósito general.

## Casos de uso

- Enrutamiento de peticiones en un gateway LLM: con un solo pase forward inferior a 50 ms en CPU, el modelo clasifica cada petición entrante y selecciona el modelo del catálogo más adecuado según los SLO de coste, latencia y calidad del cliente, reduciendo el coste medio frente a enviar todo a un modelo frontera.
- Control de costes en atención al cliente automatizada: la cabeza de ruta puede dirigir consultas simples y conversacionales a modelos baratos (cheap-chat) y reservar modelos de razonamiento para consultas complejas, con un presupuesto de latencia explícito por sesión.
- Personalización por usuario en plataformas SaaS: la cabeza de características produce un embedding compacto que alimenta un bandit contextual para favorecer los modelos con los que cada usuario ha tenido mejores resultados, sin reentrenar el enrutador.
- Orquestación de pipelines de código en CI/CD: la clasificación de tarea distingue peticiones de código y las deriva a modelos especializados, manteniendo las peticiones de matemáticas o razonamiento en la ruta correspondiente.
- Integración en gateways solo de texto: el modo generativo con decodificación restringida devuelve una etiqueta de ruta legible directamente interpretable por el sistema receptor, sin necesidad de exponer la cabeza de clasificación.
- Despliegue en el borde: con 0,6B parámetros cuantizados en Q4 y latencia objetivo de 10 ms en Metal, puede ejecutarse en portátiles con Apple Silicon o equipos de borde para filtrar y enrutar tráfico local sin salida a red.
- Investigación en políticas de enrutamiento: el diseño permite añadir un nuevo modelo enrutable con una sola fila en `catalog.yaml`, lo que facilita experimentos de evaluación de enrutadores frente a un oráculo medido por regret.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la Run A (fine-tune completo, holdout de 1.091 muestras) reportada por el autor; la Run B publicada no incluye métricas finales en la información disponible.

| Metrica | Run A (holdout, n=1.091) | Linea base de mayoria |
|---|---|---|
| task_acc | 0,824 | No disponible |
| route_acc | 0,961 | 0,942 |
| top3 | 0,999 | No disponible |

El autor advierte que la route_acc de Run A apenas supera la línea base de mayoría y que la cabeza solo emite 2 de 24 modelos, por lo que la métrica refleja memorización de etiquetas y no habilidad de enrutamiento real. La distribución de clases de entrenamiento está fuertemente sesgada (94,6% de una sola clase). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el backbone de 0,6B en fp32 ronda los 2,4 GB; en Q4_K_M se reduce aproximadamente a 400-500 MB más overhead de cabezas y contexto.
- GPU recomendadas: entrenamiento reportado en Apple M4 Max con 128 GB de memoria unificada (backend MPS); para inferencia en servidor, cualquier GPU con al menos 4 GB de VRAM es suficiente (A100, H100, RTX 4090, RTX 3090, T4).
- Cabe en GPU de consumo: sí, en tarjetas con 2-4 GB de VRAM o más; también en CPU y en Apple Silicon mediante MLX.
- Opciones de despliegue: Transformers, GGUF Q4_K_M (llama.cpp/Ollama, inferido del formato exportado), MLX; el proyecto declara endpoint compatible y pipeline de text-classification. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: objetivo declarado de <50 ms en CPU y <10 ms en Metal con Q4; no se ofrecen cifras de throughput medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen-router | 0,6B (backbone congelado) + ~1,2 MB cabezas | 32K | Clasificación y enrutamiento sobre catálogo | Apache 2.0 | Hugging Face, estado experimental |
| zenlm/zen-router | No disponible | No disponible | Enrutamiento | No disponible | Hugging Face (modelo base canónico) |
| zenlm/zen-embedding-0.6B | 0,6B | No disponible | Embeddings | Apache 2.0 (según la model card) | Hugging Face |

No se dispone de otros enrutadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: el autor indica explícitamente que los pesos se mantienen por reproducibilidad y no como producto estable.
- Sesgo de etiquetas: el corpus de entrenamiento de Run A está dominado por una única clase (94,6% claude-opus-4-8) y 19 de los 24 modelos del catálogo tienen cero filas; la route_acc publicada de Run A refleja memorización, no generalización.
- Datos privados no redistribuibles: los pesos publicados (Run B) se entrenaron con un corpus agéntico privado interno de 9,9B tokens, mayoritariamente SFT de identidad sintética e historial de git, lo que introduce sesgos de dominio desconocidos.
- Alucinación de rutas: al ser un clasificador, puede emitir distribuciones sobre modelos del catálogo sin evidencia suficiente; conviene aplicar umbrales de confianza y fallback.
- Idiomas: solo inglés y chino; el rendimiento en otras lenguas no está evaluado.
- Catálogo dependiente de configuración: los identificadores de modelos y precios se toman de un catálogo externo (`training/catalog.yaml`) refrescado desde una configuración de gateway; modelos nuevos llevan precios sin verificar.
- La calidad de entrenamiento se fijó como proxy constante 1,0 y la latencia como 0, por lo que la señal de recompensa de coste es fiable pero la de calidad y latencia, no.
- Licencia Apache 2.0: permite uso comercial, pero la naturaleza experimental y los datos de entrenamiento privados aconsejan evaluación propia antes de producción.
- No es un modelo generativo: no debe usarse para generar texto, código ni respuestas a usuarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeekay/zen-router
- Modelo base canónico: https://huggingface.co/zenlm/zen-router
- Repositorio del backbone de embeddings: https://huggingface.co/zenlm/zen-embedding-0.6B
- Colección Zen Router: https://huggingface.co/collections/zenlm/zen-router-model-selection
- Zen LM: https://zenlm.io
- Sitio del autor Zach Kelling: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Paper referenciado en tags (arXiv 2403.12031): https://arxiv.org/abs/2403.12031
