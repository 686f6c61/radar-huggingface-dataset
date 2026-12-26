# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit

## Resumen
NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit es una cuantización en 3 bits de formato MLX del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, un modelo de mezcla de expertos de 422,1 mil millones de parámetros totales y 24,1 mil millones activos con capacidad de entrada de texto e imagen. La familia NemoChonk corresponde a la versión Flash Preview del modelo Mistral 5, entrenada junto con NVIDIA a través de la Nemotron Coalition, y está orientada a cargas agénticas y de código en producción.

La versión publicada por Xylolabs aplica abliteración y eliminación de restricciones de contenido, y la empaqueta para memoria unificada de Apple Silicon: concretamente cabe en 256 GB de memoria de Apple Silicon, con un tamaño de 198,48 GB en disco. La etiqueta del repositorio indica 422B-A24B en el identificador, y la información de la model card lista 422,1B totales y 24,1B activos.

La relevancia de esta ficha radica en que demuestra una viabilidad reciente de ejecutar localmente en Apple Silicon un modelo de cerca de medio billón de parámetros en configuración MoE, empleando cuantización 3-bit calibrada, con una ventana de contexto declarada de 1 millón de tokens y más de 40 idiomas en el etiquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Mistral 5 Flash Preview, con codificador visual para entrada multimodality |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 3-bit affine calibrado (group_size=64) en expertos enrutados; 8-bit (group_size=64) en proyecciones de texto no enrutadas; pesos de visión en BF16 |
| Idiomas soportados | 42 idiomas etiquetados: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (librería mlx), con tokenizer tekken.json |

## Arquitectura y entrenamiento
La arquitectura es una mezcla de expertos de tipo transformer, con 422,1B parámetros totales y 24,1B activos por token, lo que permite un cómputo efectivo de aproximadamente un orden de magnitud inferior al total. La model card indica que Mistral 5 Flash Preview fue preentrenada conjuntamente con NVIDIA a través de la Nemotron Coalition. Incluye un codificador visual; la cuantización de Xylolabs mantiene las proyecciones de visión en BF16 mientras cuantiza los expertos enrutados a 3-bit affine con `group_size=64` y las proyecciones de texto no enrutadas a 8-bit, con `group_size=64`.

El modelo base emplea una arquitectura de razonamiento con tres niveles de esfuerzo declarados (low, high y max), que permiten intercambiar tiempo de respuesta por precisión por petición, y un tokenizador `n4-v6` con vocabulario aproximado de 262k. Sobre el modelo base, Xylolabs aplica abliteración y produce una variante marcada como "uncensored" y "abliterated". El detalle exacto de tokens de entrenamiento, composición del dataset, técnicas de RLHF/DPO o innovaciones de atención no aparece en la información proporcionada y debe tratarse como no disponible.

## Capacidades
- Generación de texto y razonamiento con niveles de esfuerzo `low`, `high` y `max`, configurables por petición.
- Código y cargas agénticas: el autor declara fortaleza específica en "agentic and coding workloads", incluyendo uso de herramientas multi-paso y tareas de largo horizonte.
- Entrada multimodal texto + imagen, salida de texto (pipeline `image-text-to-text`).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extensas.
- Etiquetado multilingüe en 42 idiomas, incluyendo idiomas con escrituras no latinas y recursos más bajos (por ejemplo, ta, te, kn, ml, mr, gu, ur, or).
- Variante "uncensored" con abliteración aplicada sobre el modelo base, que busca reducir la tasa de rechazos y restricciones de contenido.
- Soporte de ejecución en Apple Silicon via `mlx`; la model card incluye un loader personalizado `mlx_mistral_large5.py` porque el soporte nativo de `mistral_large5` en `mlx-lm` sigue pendiente.
- No se documentan en la información disponible capacidades de audio, vídeo o generación de imagen.

## Casos de uso
- Ejecución local de un modelo de frontera en equipos Apple Silicon: la cuantización MLX-3bit reduce los pesos a 198,48 GB, lo que permite cargar el modelo en máquinas con 256 GB de memoria unificada sin GPU dedicada, útil para investigación y prototipado confidencial en local.
- Agente de código en entorno de escritorio: el modelo soporta uso de herramientas multi-paso y tareas de largo horizonte; combinado con un contexto de 1M tokens, puede mantener sesiones de refactorización de repositorios completos donde se cargan fragmentos extensos de código y se encadenan llamadas a herramientas de compilación o búsqueda.
- Copiloto de programación con documentación extensa: la ventana de 1M tokens permite incluir manuales completos, ADR y ficheros de configuración de un proyecto, reduciendo la fragmentación artificial del contexto en tareas de migración de APIs.
- Análisis de documentos largos: informes financieros, expedientes o tesis de varias decenas de miles de palabras pueden procesarse en una sola pasada, manteniendo trazabilidad línea por línea cuando se combina con citas controladas por el programador.
- Flujos multimodales texto-imagen: la entrada acepta imágenes además de texto, lo que permite tareas como descripción de capturas de pantalla de aplicaciones, resumen de diagramas o extracción guiada de datos de figuras en documentación técnica, siempre con revisión humana.
- Atención al cliente automatizada multilingüe: el etiquetado de 42 idiomas permite atender conversaciones en varios idiomas sin modelos separados; el ajuste `reasoning_effort="low"` reduce coste de latencia en peticiones sencillas.
- Investigación en evaluación de alineamiento y redes de seguridad: la variante abliterada permite estudiar la robustez de métricas de seguridad frente a modelos sin restricciones, además de comparar divergencia KL frente al modelo base nativo.

## Benchmarks y rendimiento
La model card publica métricas de calidad de la cuantización frente al modelo nativo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, medidas sobre WikiText-2, Mistral v15 chat y texto retenido (160×512 tokens), incluyendo el desplazamiento inducido por la abliteración.

| Variante | Tamaño | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 198,48 GB | 3,76 | 0,06852 | 0,09234 | 0,03420 | 0,07902 | 91,23% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: 256 GB de memoria de Apple Silicon según la model card; el tamaño en disco del repositorio es de 198,48 GB (3,76 bits por parámetro efectivo).
- Requisito de memoria del modelo base sin cuantizar (según la ficha del modelo original): 8×H100, 4×H200, 2×B200 o 2×B300.
- Encaje en GPU de consumo: la cuantización MLX-3bit está diseñada para Apple Silicon; no se documenta su ejecución en RTX 4090 ni en GPUs de consumo NVIDIA.
- Opciones de despliegue: `mlx` con `mlx-lm` en Apple Silicon; la model card incluye un cargador independiente `mlx_mistral_large5.py` y el tokenizador `tekken.json`; se referencia `ml-experiments/mlx` (repositorio `ml-explore/mlx`) y la guía en modelzoo.xylolabs.com.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit | 422,1B (total), 198,48 GB en disco | 24,1B | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored (base) | 422,1B | 24,1B | 1M tokens | no disponible en la info | Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (referencia nativa) | 422,1B | 24,1B | 1M tokens | licencia de la familia Mistral 5 (no detallada) | Hugging Face |

Los tres comparten arquitectura y tamaño; la diferencia clave es el formato (MLX-3bit frente a pesos sin cuantizar o BF16) y la abliteración. No se han encontrado en la información proporcionada datos de benchmarks comparativos frente a otros modelos de frontera open-weight.

## Limitaciones y advertencias
- La variante está marcada como "uncensored" y "abliterated": el comportamiento de seguridad se ha modificado respecto del modelo base. Esto puede aumentar la probabilidad de respuestas no filtradas o inapropiadas en dominios sensibles y debe tenerse en cuenta en aplicaciones de cara al público.
- El propio autor advierte que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- La cuantización 3-bit introduce degradación medible: el KL medio reportado es 0,06852 frente al modelo nativo, con distintas desviaciones por corpus (0,03420 en chat, 0,09234 en WikiText-2, 0,07902 en texto retenido). La inspección de respuestas codiciosas se limita a 7/7 comprobaciones.
- El sufijo A24B en el identificador del repositorio no coincide exactamente con los 24,1B activos declarados en la ficha base; conviene no asumir valores exactos derivados del nombre.
- El soporte de `mistral_large5` en `mlx-lm` sigue pendiente; el uso depende de un cargador incluido en el propio repositorio y de `mistral-common` y `huggingface-hub`, lo que añade fragilidad ante cambios de API.
- La licencia `mistral-5-ecosystem-open-weight-license` no es una licencia estándar abierta; sus términos, obligaciones de atribución y restricciones comerciales deben revisarse en `LICENSE.md` antes de desplegar en producción.
- La cuantización está orientada a Apple Silicon; no hay evidencia en la información disponible de rendimiento comparable en GPUs NVIDIA de consumidor ni de soporte en vLLM o llama.cpp.
- No se dispone de evaluación publicada de sesgos, tasas de alucinación ni de rendimiento en tareas estándar; el idioma de despliegue ideal y la calidad por idioma no están cuantificados.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo de referencia nativo (mencionado en la ficha): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored-mlx-3bit/
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit/resolve/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit/resolve/main/LICENSE.md
