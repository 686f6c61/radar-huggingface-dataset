# xocialize/SenseNova-U1.5-8B-MoT-LoRAs

## Resumen

SenseNova-U1.5-8B-MoT-LoRAs es un conjunto de adaptadores LoRA publicados por SenseTime / SenseNova para el modelo base SenseNova-U1.5-8B-MoT. Se trata de LoRAs de destilación de 8 pasos, de aproximadamente 0,4B de parámetros con rango 128, que actúan exclusivamente sobre el flujo de generación. El repositorio analizado, `xocialize/SenseNova-U1.5-8B-MoT-LoRAs`, no es el original: es un espejo literal ("durability mirror") del repositorio oficial, mantenido para garantizar la disponibilidad a largo plazo del runtime `sensenova-u1-swift`, que fusiona los adaptadores en tiempo de carga.

El problema que resuelve este artefacto es la reducción drástica del número de pasos de inferencia: en lugar de decenas de pasos de muestreo, la destilación permite generar en 8 pasos, lo que rebaja la latencia de forma sustancial en pipelines de generación. El repositorio incluye dos versiones del adaptador (V1 y V2), siendo V2 la recomendada por el autor original por su mejor equilibrio de color, contraste más natural y menor sobreexpresión de nitidez, manteniendo el mismo conjunto de 882 tensores, formas y valor alfa que V1.

Es relevante ahora porque el ecosistema de runtimes ligeros (MLX, MLX-Swift) necesita artefactos estables y verificables; este espejo proporciona hashes y commits de referencia para reproducibilidad. No se dispone de información sobre arquitectura interna del modelo base, contexto, idiomas ni datos de entrenamiento en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base SenseNova-U1.5-8B-MoT; arquitectura del base no disponible |
| Parámetros totales | ~0,4B en el adaptador LoRA; 8B en el modelo base |
| Parámetros activos | no disponible (no se confirma que el base sea MoE pese al sufijo "MoT") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit y 4-bit (artefactos MLX precompilados con LoRA fusionada); otros no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`SenseNova-U1.5-8B-MoT-LoRA-8step.safetensors`, `SenseNova-U1.5-8B-MoT-LoRA-8step-V2.safetensors`); artefactos MLX en 8-bit y 4-bit |
| Rango del adaptador | 128 |
| Número de tensores | 882 (idéntico en V1 y V2) |
| Pasos de inferencia | 8 (destilación) |
| Ámbito del adaptador | solo flujo de generación |
| Tamaño del repo | 1,6 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de destilación, no un modelo completo. Los pesos se aplican sobre el modelo base SenseNova-U1.5-8B-MoT y, según la model card, el adaptador afecta únicamente al flujo de generación, lo que sugiere una arquitectura base con flujos separados (posiblemente generación de imagen o vídeo, dado el lenguaje sobre "color balance", "contrast" y "oversharpening" en la descripción de V2). No se especifica en la información disponible si el base es un transformer denso, un MoE o una arquitectura híbrida; el sufijo "MoT" no se documenta.

El entrenamiento corresponde a una destilación de 8 pasos: el modelo base original requiere más pasos de muestreo y el LoRA aproxima su comportamiento en 8 pasos. No se dispone de datos sobre el número de tokens, la composición del dataset, ni si se emplearon RLHF o DPO. La innovación técnica destacable es la reducción de pasos por destilación y la existencia de artefactos pre-fusionados en MLX (8-bit y 4-bit) que evitan el coste de fusión en tiempo de ejecución, además del soporte de "merge-at-load" en el runtime `sensenova-u1-swift`.

## Capacidades

- Generación en 8 pasos: el adaptador reduce el número de pasos de muestreo necesarios, con el consiguiente ahorro de latencia.
- Aplicación selectiva al flujo de generación: no altera otros componentes del modelo base según la documentación.
- Compatibilidad con MLX y MLX-Swift mediante artefactos pre-fusionados en 4-bit y 8-bit.
- Dos variantes de adaptador (V1 y V2) intercambiables: mismo conjunto de 882 tensores, mismas formas y mismo alfa.
- Mejora cualitativa en V2: mejor balance de color, contraste más natural y menor sobreexpresión de nitidez respecto a V1.
- Verificabilidad: hash sha256 publicado para V2, lo que permite validar la integridad de la descarga.
- Capacidades del modelo base (texto, razonamiento, código, tool calling, agentes, multilingüismo, visión): no disponibles en la información proporcionada.

## Casos de uso

- Generación de imágenes o contenido visual de baja latencia: el adaptador de 8 pasos permite reducir el tiempo por petición en servicios interactivos donde el usuario espera respuesta casi inmediata; encaja en el flujo de generación del modelo base.
- Prototipado en Apple Silicon: los artefactos MLX pre-fusionados en 4-bit y 8-bit permiten ejecutar el modelo en equipos con memoria unificada sin GPU dedicada, usando el runtime `sensenova-u1-swift`.
- Pipelines de generación por lotes: al requerir solo 8 pasos, el coste por elemento cae y mejora el throughput agregado en trabajos por lotes nocturnos o de renderizado.
- Evaluación comparativa de adaptadores: disponer de V1 y V2 con el mismo conjunto de claves y alfa permite hacer A/B testing de calidad visual (color, contraste, nitidez) sin cambiar el resto del pipeline.
- Reproducibilidad de investigación: el espejo con commits y hash permite reconstruir exactamente el entorno experimental en publicaciones o auditorías internas.
- Despliegue con garantía de suministro: organizaciones que no pueden depender de un único repositorio upstream pueden usar este espejo como fuente estable para sus builds de CI, verificando el sha256 de V2.
- Integración en aplicaciones Swift nativas: el tag `mlx-swift` y el runtime asociado indican un camino de integración en apps macOS/iOS que necesiten generación local sin servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el adaptador LoRA ocupa ~0,4B parámetros y el repo pesa 1,6 GB, por lo que el requisito dominante es el del modelo base de 8B.
- Para el base de 8B en 8-bit, una estimación razonable de memoria es del orden de 8-10 GB, y en 4-bit del orden de 5-7 GB; estas cifras son estimaciones por tamaño, no datos publicados.
- GPU recomendadas: no disponibles en la información proporcionada. Para el base de 8B, GPUs de 16-24 GB (RTX 4090, A10, L4) serían suficientes en cuantizaciones bajas; A100/H100 solo necesarias para lotes grandes o precisión completa.
- Cabe en GPU de consumo: sí, previsiblemente en 4-bit y 8-bit, aunque no se confirma en la documentación.
- Opciones de despliegue: MLX y MLX-Swift mediante los artefactos `mlx-community/SenseNova-U1.5-8B-MoT-8step-8bit` y `-4bit`; runtime `sensenova-u1-swift` con fusión en carga. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles; la reducción a 8 pasos es el principal mecanismo de mejora, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.5-8B-MoT-LoRAs (este) | ~0,4B LoRA sobre base de 8B | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (espejo y upstream) |
| SenseNova-U1.5-8B-MoT (base) | 8B | no disponible | sin benchmarks en esta información | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para identificar alternativas de la misma categoría (LoRAs de destilación de pocos pasos) ni sus métricas, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial del original; la autoría y el mantenimiento corresponden a SenseTime / SenseNova. Cualquier corrección o actualización debe buscarse en el repositorio upstream.
- El adaptador modifica solo el flujo de generación; no debe esperarse que mejore otras capacidades del modelo base.
- La destilación a 8 pasos puede implicar una pérdida de calidad frente al muestreo completo; no se publican métricas que cuantifiquen esa diferencia.
- V1 y V2 no son idénticos en salida: V2 corrige balance de color, contraste y sobreexpresión de nitidez. Mezclar versiones en un mismo pipeline puede producir inconsistencias visuales.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe; no hay base para afirmar nada al respecto.
- La licencia Apache-2.0 del adaptador no garantiza por sí sola los derechos sobre el modelo base; debe verificarse la licencia del base SenseNova-U1.5-8B-MoT antes de uso comercial.
- El soporte se limita al ecosistema MLX/MLX-Swift según la información disponible; no se confirma compatibilidad con otros runtimes.
- El hash sha256 solo se publica para V2; para V1 debe confiarse en el commit upstream indicado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria nula.

## Enlaces

- Repositorio espejo: https://huggingface.co/xocialize/SenseNova-U1.5-8B-MoT-LoRAs
- Repositorio upstream: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT-LoRAs
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT
- Commit V1: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT-LoRAs/commit/e909f4636d119d65fe4cba8770c19daff2ac102e
- Commit V2: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT-LoRAs/commit/f33b8fe0216e6f10e5aed58ebbfdd05f02826732
- Artefacto MLX 8-bit: https://huggingface.co/mlx-community/SenseNova-U1.5-8B-MoT-8step-8bit
- Artefacto MLX 4-bit: https://huggingface.co/mlx-community/SenseNova-U1.5-8B-MoT-8step-4bit
- Runtime: https://github.com/xocialize/sensenova-u1-swift
