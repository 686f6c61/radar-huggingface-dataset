# Smith42/astroPT_v3.0-pre-alpha-70m

## Resumen

AstroPTv3 70M es un modelo de investigación en fase pre-alpha desarrollado por Smith42 dentro del proyecto abierto UniverseTBD. Se trata de un transformer decoder-only de tipo "large observation model" orientado a astronomía, entrenado de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo correspondientes a un mismo objeto astronómico. El backbone tiene 69,4 millones de parámetros (23 capas, dimensión oculta 512, 8 cabezas de consulta y 2 de clave/valor), y el total asciende a 192,4 millones al incluir los normalising flows y las cabezas de mezcla gaussiana por modalidad.

La relevancia del modelo es fundamentalmente metodológica: propone tratar observaciones astronómicas heterogéneas (59 modalidades, incluyendo Legacy Survey North/South, HSC, espectros DESI y SDSS, galaxies-with-hats RGB, GZ10 y escalares de catálogo) como un único flujo autorregresivo, con tokens continuos modelados mediante normalising flows y cabezas de mezcla gaussiana por modalidad. Esto lo sitúa en la estela de los "large observation models" y de los enfoques multimodales nativos para datos científicos.

No obstante, el propio autor advierte de que es una instantánea de investigación: los pesos, el formato de configuración y el código de carga pueden cambiar sin aviso, y no se ha evaluado en tareas downstream. El checkpoint publicado corresponde al paso 80.000 de entrenamiento y no debe considerarse un modelo terminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo con normalising flows por modalidad y cabezas de mezcla gaussiana |
| Parametros totales | 192.403.456 (69,4 M en el backbone; el resto en flows y cabezas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (tamaño de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo multimodal científico, no orientado a lenguaje natural) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 23 capas con dimensión oculta 512 y atención con 8 cabezas de consulta y 2 de clave/valor (GQA). Sobre esta columna vertebral se añaden, por cada una de las 59 modalidades, un normalising flow que transforma los valores continuos en una representación tokenizable y una cabeza de mezcla gaussiana que modela la distribución de salida. El entrenamiento es autorregresivo sobre secuencias intercaladas de imágenes, espectros y escalares del mismo objeto astronómico.

El entrenamiento cubrió 80.000 pasos con un batch global de 32 × 4096 tokens, lo que supone aproximadamente 2.100 millones de tokens frescos sin padding (10.500 millones contando padding y eco ×4). Se usó un learning rate de 1e-3 con warmup de 2.000 pasos y decaimiento coseno hasta 1e-4, semilla 42 y precisión bfloat16. Los schedules de learning rate y de ruido pre-flow son cosenos sobre los 80.000 pasos completos, por lo que los checkpoints intermedios publicados (cada 10.000 pasos, en ramas `step10000` a `step80000`) son instantáneas a mitad de schedule, no ejecuciones más cortas ya convergidas.

## Capacidades

- Generación autorregresiva de observaciones astronómicas multimodales: imágenes, espectros y valores escalares de catálogo.
- Modelado conjunto de 59 modalidades, incluyendo Legacy Survey North/South, HSC, DESI, SDSS, galaxies-with-hats RGB, GZ10 y escalares de catálogo.
- Generación condicional sobre el contexto de un mismo objeto (no validada en held-out según el autor).
- Modelado de distribuciones continuas mediante normalising flows y mezclas gaussianas, lo que permite muestreo probabilístico de valores continuos.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni de lenguaje natural: el modelo no está orientado a texto conversacional.

## Casos de uso

- Investigación en modelos de observación astronómica: servir como base reproducible para estudiar el paradigma de "large observation models" con tokens continuos, comparando arquitecturas y estrategias de tokenización científica.
- Aumento de datos sintéticos en astronomía: generar espectros o imágenes sintéticas de galaxias para aumentar conjuntos de entrenamiento de clasificadores, siempre que se validen previamente las muestras (el autor señala espectros con picos espurios y sin líneas en el redshift correcto).
- Análisis de representaciones internas: extraer embeddings del backbone para estudiar si las representaciones latentes agrupan objetos por propiedades físicas (tipo morfológico, redshift, masa estelar) sin entrenamiento supervisado.
- Prototipado de pipelines multimodales: integrar imágenes, espectros y escalares de catálogo de un mismo objeto en un único flujo de tokens para experimentar con arquitecturas de fusión temprana.
- Reproducibilidad y educación: dado que publica checkpoints intermedios cada 10.000 pasos con schedules documentados, es útil para estudiar dinámicas de entrenamiento y estabilidad de pérdidas en modelos multimodales científicos.
- Evaluación de técnicas de modelado continuo: comparar normalising flows frente a discretización por bins en la tokenización de espectros y magnitudes, usando este checkpoint como línea base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que "nothing here has been benchmarked for downstream use" y que no se ha ejecutado ninguna evaluación en held-out sobre este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en bfloat16 ocupa aproximadamente 385 MB (192,4 M parámetros × 2 bytes), más overhead de activaciones y de los flujos por modalidad. Cabe holgadamente en cualquier GPU consumer con 8 GB o más.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; para entrenamiento o muestreo por lotes conviene una A100 o H100.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas con 8 GB o más.
- Opciones de despliegue: la carga estándar es vía `transformers` con el paquete `astropt3` instalado desde el repositorio GitHub del autor (commit `b627214`). El muestreo se realiza con `astro/scripts/generate.py --checkpoint <dir>` sobre una copia local descargada con `huggingface_hub.snapshot_download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Estado |
|---|---|---|---|---|---|
| AstroPTv3 70M (este) | 192,4 M totales (69,4 M backbone) | 4096 tokens | 59 (imágenes, espectros, escalares) | CC-BY-SA-4.0 | Pre-alpha, sin benchmarks |
| AstroPT (versiones anteriores del proyecto) | No disponible | No disponible | Astronomía multimodal | No disponible | No disponible |
| Modelos multimodales científicos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría. Se recomienda consultar el repositorio del proyecto UniverseTBD para localizar versiones previas de AstroPT y modelos afines.

## Limitaciones y advertencias

- Modelo en fase pre-alpha: los pesos, el formato de configuración y el código de carga pueden cambiar sin aviso; no es apto para producción.
- Las modalidades RGB son débiles: los muestreos de `galaxies` (galaxies-with-hats RGB) seguían siendo ruido con color de parche a los 74.000 pasos.
- Los muestreos de imágenes Legacy South solo empezaron a parecer galaxias hacia el paso 74.000; son compactas y centradas pero demasiado pequeñas, y algunas muestran bordes duros de parche.
- Los espectros generados tienen un nivel de continuo aproximadamente correcto, pero presentan picos espurios y carecen de líneas en el redshift correcto.
- La generación condicional no está validada: no se ha ejecutado ninguna evaluación en held-out sobre este checkpoint.
- Pérdida inestable en la modalidad `galaxies`: durante el entrenamiento osciló en ráfagas entre aproximadamente −1 y −950 nats por parche; el autor sospecha que el learning rate es demasiado alto para este tamaño.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se documentan sesgos, idiomas ni comportamiento en lenguaje natural porque el modelo no está orientado a esas tareas.
- Riesgo de alucinación: no aplica en el sentido conversacional, pero sí existe riesgo de generar observaciones físicamente implausibles, como los espectros con picos espurios mencionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smith42/astroPT_v3.0-pre-alpha-70m
- Repositorio de código AstroPTv3 (commit `b627214`): https://github.com/Smith42/AstroPTv3/tree/b627214fb1ed069be8f72b6d46c1d665be531e58
- Proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
