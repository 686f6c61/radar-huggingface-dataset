# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit es una cuantización en 2 bits para MLX del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, publicado por Xylolabs. El modelo original es un mixture-of-experts de la familia Mistral 5 Flash Preview, desarrollado por Mistral AI en pretraining conjunto con NVIDIA a través de la Nemotron Coalition, y posteriormente modificado por Xylolabs para eliminar los mecanismos de rechazo (variante uncensored/abliterated).

La arquitectura es de mezcla de expertos con 422,1B parámetros totales y 24,1B activos, con una ventana de contexto de 1M tokens y capacidad de entrada multimodal (texto e imagen). Esta variante concreta redistribuye la precisión de forma heterogénea: los expertos enrutados usan 2 bits, las capas de atención y FFN usan 4 bits, y embeddings, cabeza de salida y latente usan 8 bits, alcanzando 2,38 bits por peso y un total de 125,39 GB.

Es relevante porque permite ejecutar un modelo de clase frontier en Apple Silicon de 128 GB de memoria unificada, algo imposible con los pesos en precisión alta. La contrapartida es una divergencia de calidad medible frente al modelo de referencia no cuantizado (KL medio de 0,31756 y 81,19% de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer, familia Mistral Large 5 / NemoChonk); soporte MLX mediante cargador propio |
| Parametros totales | 422,1B (422.1B segun model card del modelo base) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2-bit en expertos enrutados (group_size=128), 4-bit en atencion y FFN, 8-bit en embeddings, cabeza y latente; 2,38 bits por peso efectivos |
| Idiomas soportados | Lista declarada en tags: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or (mas de 40) |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other` en el repo) |
| Formato de pesos | safetensors (MLX), tokenizador `tekken.json` (n4-v6, ~262k vocabulario) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de la familia Mistral 5 Flash Preview, con 422,1B parámetros totales y 24,1B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. La model card del modelo original destaca un entrenamiento conjunto con NVIDIA dentro de la Nemotron Coalition y un tokenizador n4-v6 de unos 262k tokens de vocabulario. Se ofrecen tres niveles de esfuerzo de razonamiento (low, high y max, con high por defecto) para intercambiar latencia por precisión por petición.

Esta versión de Xylolabs es una cuantización post-entrenamiento, no un reentrenamiento: los pesos provienen del modelo abliterated (sin mecanismos de rechazo) y se comprimen con asignación de precisión mixta. El repositorio incluye un cargador Metal independiente (`mlx_mistral_large5.py`) porque el soporte upstream de `mistral_large5` en `mlx-lm` está pendiente en la fecha del repositorio. La medición de calidad se realizó frente a la referencia nativa `mistralai/NemoChonk-Flash-422B-A24B-Preview` en WikiText-2, Mistral v15 chat y texto reservado, con 160 secuencias de 512 tokens, incluyendo el desplazamiento introducido por la abliteración.

## Capacidades

- Generación de texto y razonamiento multi-paso con tres modos de esfuerzo de razonamiento (low, high, max).
- Entrada multimodal texto e imagen, salida de solo texto (pipeline `image-text-to-text`), si bien los pesos de esta variante MLX se anuncian como solo texto.
- Codificación con especial énfasis declarado en cargas de trabajo agénticas y de generación de código.
- Uso de herramientas y multi-step tool use, incluidos flujos agenticos de horizonte largo.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extensas.
- Multilingüe, con más de 40 idiomas etiquetados (europeos, asiáticos, árabe, persa, drupa/índicas como hindi, bengalí, tamil, telugu, canarés, malabar, maratí, guyaratí, urdu, oriya).
- Comportamiento abliterated: el modelo ha sido modificado para reducir los rechazos ante solicitudes que normalmente se piden por política de contenido.
- No se declaran capacidades de audio, vídeo ni generación de imagen.

## Casos de uso

- Asistente de codificación en local sobre Apple Silicon: con 125,39 GB de pesos encaja en un Mac de 128 GB de memoria unificada, permitiendo copiloto de código sin enviar documentación propietaria a un servicio externo.
- Agentes autónomos de horizonte largo: la ventana de 1M tokens permite mantener en contexto trazas extensas de herramientas y resultados intermedios en un único pase.
- Análisis de repositorios completos: indexar y razonar sobre bases de código grandes que no cabrían en contextos de 128k, usando los modos de razonamiento alto o máximo para revisiones exhaustivas.
- Análisis documental multimodal: procesamiento de PDF escaneados, capturas y diagramas combinados con texto, extrayendo conclusiones con salida textual.
- Investigación y experimentación en seguridad de modelos: la naturaleza abliterated permite estudiar el impacto de retirar afinado de rechazo sobre calidad y divergencia (el propio autor reporta 7/7 aciertos en la verificación de respuestas pese al desplazamiento).
- Despliegue offline en entornos con requisitos de confidencialidad: el formato MLX se ejecuta en estaciones macOS sin dependencias de CUDA ni conectividad con APIs externas.
- Evaluación de la eficiencia de cuantizaciones 2-bit: útil como referencia práctica de conversión de pesos frontier a precisión ultra-baja con asignación mixta.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo de referencia nativo (no benchmarks de tarea como MMLU o HumanEval, que no figuran en la información disponible):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 125,39 GB | 2,38 | 0,31756 | 0,44349 | 0,16039 | 0,34881 | 81,19% | 7/7 |

No se han publicado resultados de benchmarks de tarea en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 116,78 GiB de residencia efectiva según el autor, sobre un total de pesos de 125,39 GB; requiere 128 GB de memoria en Apple Silicon.
- GPU recomendadas para el modelo base en precisión nativa: 8xH100, 4xH200, 2xB200 o 2xB300 (datos de la model card de Mistral 5 Flash Preview). Esa configuración no aplica directamente a esta variante MLX.
- Cabe en GPU de consumo: no en tarjetas NVIDIA estándar (RTX 4090 con 24 GB queda muy lejos de los ~117 GiB requeridos). Su destino son equipos Mac con 128 GB de memoria unificada (por ejemplo configuraciones M3/M4 Max o Ultra con esa cifra).
- Opciones de despliegue: MLX (`mlx` y `mlx-lm`), con cargador Metal propio incluido en el repo (`mlx_mistral_large5.py`), tokenizador vía `mistral-common` y descarga con `huggingface-hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles. La ventana de 1M tokens y los 24,1B parámetros activos implican, aun así, un coste de prefill elevado para contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit (objeto de la ficha) | 422,1B | 24,1B | 1M | 81,19% top-1 frente a referencia; KL 0,31756 | mistral-5-ecosystem-open-weight-license | HF, 321 descargas, 0 likes |
| mistralai/NemoChonk-Flash-422B-A24B-Preview / NemoChonk-Flash-422B-A24B-Preview (referencia nativa) | 422,1B | 24,1B | 1M | Referencia; requiere 8xH100 o 4xH200 | Mistral 5 Ecosystem Open-Weight License | HF, licencia pública |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored (base abliterated, sin cuantizar) | 422,1B | 24,1B | 1M | Sin datos de cuantización; mayor fidelidad esperada | Heredada del modelo base | HF, repo público |
| Modelos frontier open-weight comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Pérdida de calidad medible frente al modelo nativo: KL medio de 0,31756 y 81,19% de acuerdo top-1; el mayor impacto se concentra en WikiText-2 (KL 0,44349) y texto reservado (0,34881), más que en chat (0,16039).
- La cuantización de 2 bits en los expertos enrutados y de 4 bits en atención/FFN puede degradar el razonamiento matemático y la generación de código en tareas sensibles a la precisión numérica, aunque no existan números publicados.
- El modelo es abliterated: la eliminación del afinado de rechazo puede incrementar la probabilidad de salidas sensibles, sesgadas o inadecuadas, y empeorar la calibración de la seguridad. Requiere filtrado y moderación en producción.
- Riesgo de alucinación estándar en modelos de gran escala, no mitigado de forma específica por la cuantización.
- El cargador depende de `mlx_mistral_large5.py` incluido en el repositorio, ya que el soporte de `mistral_large5` en `mlx-lm` upstream está pendiente; conviene fijar la versión del commit para reproducibilidad.
- La model card del modelo base advierte de que no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Licencia `other` con nombre `mistral-5-ecosystem-open-weight-license` y archivo `LICENSE.md`: es obligatorio revisar los términos antes de uso comercial. No se proporcionan detalles adicionales en la información disponible.
- Restringido de facto a Apple Silicon con 128 GB de memoria unificada: no hay soporte publicado para NVIDIA, AMD ni despliegues en cloud estándar.
- Los pesos de esta variante se anuncian como solo texto, pese a que el pipeline declarado sea `image-text-to-text`; no hay pruebas publicadas de que la entrada de imagen funcione en esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit
- Modelo base sin cuantizar: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Guía de ejecución del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored-mlx-2bit/
- Biblioteca MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de benchmarks del repositorio: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit/blob/main/BENCHMARKS.md
- Gráfica de divergencia KL media: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit/blob/main/LICENSE.md
