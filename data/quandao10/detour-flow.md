# quandao10/detour-flow

## Resumen

Semantic Detour Flow (Detour) es una familia de modelos de difusión en espacio de píxeles desarrollada por quandao10, publicada junto al artículo "Semantic Detour Flow: Pixel Diffusion that Decides Semantics First" (arXiv:2611.38522). Su propuesta técnica es un flujo en espacio de píxeles cuyo estado ruidoso atraviesa una representación congelada de DINOv2 en niveles altos de ruido y cede el control a los píxeles en niveles bajos, de modo que una única red se entrena con una sola pérdida de velocidad y aprende semántica cerca del ruido y detalle fino cerca de los datos. En inferencia solo se ejecuta el generador: no hay codificador ni decodificador, y el muestreo es una EDO ordinaria en píxeles hasta RGB.

El repositorio publica únicamente los pesos EMA2 que reproducen los resultados del artículo: tres checkpoints de ImageNet 256×256 (Detour-XL/16, 849M parámetros), tres de ImageNet 512×512 (Detour-XL/32, 849M) y un checkpoint de texto-a-imagen de 3.3B (Detour-T2I, etapa C, 200k iteraciones). Los modelos de ImageNet son condicionales por clase sobre las 1000 clases de ImageNet; el modelo T2I se entrenó con unos 31M de pares imagen-texto públicos.

Es relevante ahora porque propone una alternativa a la difusión latente clásica: mantiene la generación en píxeles pero inyecta semántica mediante un codificador congelado solo durante el entrenamiento, lo que simplifica el pipeline de inferencia y evita el coste de un VAE. Los resultados reportados (FID-50k de 1.43 en ImageNet 256 con CFG + AutoGuidance, GenEval 0.90 en T2I 512) sitúan la propuesta en la primera línea de la generación de imágenes, aunque el repositorio es un artefacto de investigación y no una pipeline lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujo de difusión en espacio de píxeles con representación DINOv2 congelada en la ruta de entrenamiento (Detour Flow); red tipo JiT (Detour-XL/16, Detour-XL/32, Detour-T2I) |
| Parametros totales | 849M (Detour-XL/16 y Detour-XL/32); 3.3B (Detour-T2I) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (solo checkpoints PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no disponible (las etiquetas de idioma no están declaradas; el modelo T2I se entrenó con pares imagen-texto públicos) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pth` (EMA2 únicamente); no es pipeline de `diffusers` |

## Arquitectura y entrenamiento

Detour es un flujo de coincidencia (flow matching) en espacio de píxeles. La innovación central es la "ruta de desvío": el estado ruidoso pasa por una representación congelada de DINOv2 cuando el nivel de ruido es alto y transiciona a píxeles cuando el ruido es bajo. Una sola red se entrena con una única pérdida de velocidad sobre esa trayectoria, de forma que aprende semántica cerca del ruido y detalle fino cerca de los datos. El codificador DINOv2 solo construye los objetivos de entrenamiento; en inferencia no se ejecuta ni el codificador ni ningún decodificador, y el muestreo es una EDO en píxeles directamente hacia RGB.

Los checkpoints de ImageNet usan la arquitectura Detour-XL/16 (parche 16, 256×256) y Detour-XL/32 (parche 32, 512×512), ambos de 849M parámetros, entrenados durante 200/320 y 160/280 épocas respectivamente. El modelo de texto-a-imagen (Detour-T2I, 3.3B) corresponde a la etapa C tras 200k iteraciones y se entrenó sobre unos 31M de pares imagen-texto públicos (13M de ellos, según la model card, de una fuente que el texto cortado no permite identificar). Los ficheros publicados contienen solo los pesos EMA2 (EMA 0.9996 en ImageNet, 0.9995 en T2I); no se publican el estado del optimizador, los pesos online ni EMA1, por lo que no es posible reanudar el entrenamiento. La guía combina CFG con AutoGuidance sobre una ventana temporal, usando el checkpoint de la época 20 de la misma ejecución como modelo débil.

## Capacidades

- Generación de imágenes condicional por clase sobre las 1000 clases de ImageNet (256×256 y 512×512).
- Generación texto-a-imagen en 512×512 y 1024×1024 con el modelo Detour-T2I de 3.3B.
- Muestreo en espacio de píxeles sin VAE: una EDO directa a RGB con sampler Euler (ImageNet, 100 pasos) o Heun (T2I, 30 pasos).
- Guiado configurable: CFG puro o CFG + AutoGuidance con ventana temporal y modelo débil (checkpoint de época 20).
- Control fino de la rejilla temporal (`t = u⁴` en ImageNet, `t = u²` en T2I) y de `noise_scale`.
- No dispone de tool calling, modo agente, razonamiento multi-paso ni capacidades de audio o vídeo.
- El modelo T2I no declara idiomas soportados; el modelo de ImageNet no procesa texto.

## Casos de uso

- Reproducción de resultados de investigación: los scripts del repositorio (`scripts/imagenet/eval.sh`, `recipe.sh`) reproducen FID-50k e IS con la receta publicada, lo que permite verificar las cifras del artículo y servir de base para experimentos comparativos.
- Estudio de difusión en espacio de píxeles: el checkpoint permite analizar el efecto del "desvío semántico" frente a difusión latente con VAE, sustituyendo la representación DINOv2 por otras o variando la ventana de ruido.
- Generación condicional de imágenes de ImageNet para aumento de datos sintéticos en tareas de clasificación, con control exacto de la clase generada (1000 clases) y resoluciones de 256 y 512.
- Investigación sobre guiado: la combinación CFG + AutoGuidance con un checkpoint débil de la misma ejecución es un caso de estudio reproducible para métodos de guiado sin clasificador.
- Evaluación de métricas generativas: los checkpoints y la receta permiten calcular FID, IS, GenEval y DPG-Bench en un entorno controlado para comparar con otros modelos de difusión.
- Base para ajuste fino o destilación: al ser pesos PyTorch con `args` y `epoch`/`iter` conservados para reconstruir la arquitectura, se pueden cargar en el código de entrenamiento para experimentos de adaptación (no para reanudar el entrenamiento original).
- Demostración interactiva de texto-a-imagen: el Space `quandao10/detour-flow-demo` expone el modelo T2I para pruebas cualitativas de prompts.

## Benchmarks y rendimiento

ImageNet, condicional por clase, FID-50k frente a las estadísticas de entrenamiento. El guiado es CFG más AutoGuidance sobre una ventana, con el checkpoint de época 20 de la misma ejecución como modelo débil.

| Modelo | Resolución | Épocas | Unguided | CFG only | CFG + AutoGuidance |
|---|---|---|---|---|---|
| Detour-XL/16 | 256×256 | 200 | 3.69 | 2.27 | 1.43 |
| Detour-XL/16 | 256×256 | 320 | — | — | 1.3525 (IS 267.2) |
| Detour-XL/32 | 512×512 | 160 | 4.19 | 2.54 | 1.59 |
| Detour-XL/32 | 512×512 | 280 | — | — | 1.3541 (IS 297.4) |

Texto-a-imagen, 3.3B, desde `t2i/checkpoint-it200000.pth`:

| Resolución | GenEval overall | DPG-Bench overall |
|---|---|---|
| 512×512 | 0.90 | 87.8 |
| 1024×1024 | 0.88 | 87.4 |

Ajustes que reproducen las cifras:

| | ImageNet 256 | ImageNet 512 | T2I 512 | T2I 1024 |
|---|---|---|---|---|
| checkpoint | XL/16 ep200 | XL/32 ep160 | stage C 200k | stage C 200k |
| pesos | EMA2, 0.9996 | EMA2, 0.9996 | EMA2, 0.9995 | EMA2, 0.9995 |
| sampler | Euler, 100 pasos | Euler, 100 pasos | Heun, 30 pasos | Heun, 30 pasos |
| rejilla temporal | power, `t = u⁴` | power, `t = u⁴` | power, `t = u²` | power, `t = u²` |
| guiado | CFG 1.75 + AG 2.0 | CFG 2.0 + AG 2.0 | CFG 14 | CFG 6 |
| ventana de guiado | `[0.05, 0.9]` | `[0.05, 0.75]` | ruta completa | ruta completa |
| `--noise_scale` | 1.0 | 2.0 | 1.0 | 1.0 |

Notas de la model card: la época 320 a 256 usa CFG 1.625; la época 280 a 512 usa la ventana `[0.05, 0.9]` en lugar de 0.75. La época 320 a 512 es peor que la 280 (FID-10k unguided 6.5579 frente a 6.1962), por eso se publica la 280.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño de fichero, los checkpoints de 849M ocupan 3.36–3.41 GB en disco y el T2I de 3.3B ocupa 13.27 GB, por lo que la VRAM mínima para cargar los pesos en precisión de entrenamiento ronda esas cifras más el estado de activaciones del sampler.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un checkpoint de 849M cabe en GPUs de consumo con 8–12 GB; el T2I de 3.3B requiere del orden de 16 GB o más, lo que apunta a RTX 4090 (24 GB) o GPUs de centro de datos (A100, H100).
- Cabe en GPU de consumo: no confirmado; los modelos de 849M son los candidatos claros, el T2I de 3.3B es dudoso en GPUs de menos de 16 GB.
- Opciones de despliegue: no hay pipeline de `diffusers`, `vLLM`, `llama.cpp` ni `Ollama`. El uso previsto es clonar `https://github.com/quandao10/detour-flow`, instalar `requirements.txt` y ejecutar los scripts de muestreo y evaluación. La descarga se hace con `huggingface-hub` (`hf download quandao10/detour-flow`).
- Latencia y throughput: no disponibles. La receta usa 100 pasos Euler (ImageNet) y 30 pasos Heun (T2I), lo que da una idea del coste por muestra, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la información disponible. Como referencia de la misma categoría (difusión en espacio de píxeles o flujos de coincidencia para ImageNet), la model card no incluye cifras de JiT, SiT, DiT ni de modelos T2I como SDXL o Flux, por lo que no es posible construir una tabla comparativa con datos verificables. Los únicos puntos de comparación internos son los propios checkpoints de Detour entre resoluciones y épocas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Detour-XL/16 (256) | 849M | no aplica | FID-50k 1.43 (CFG+AG) | MIT | Pesos en HF |
| Detour-XL/32 (512) | 849M | no aplica | FID-50k 1.59 (CFG+AG) | MIT | Pesos en HF |
| Detour-T2I | 3.3B | no aplica | GenEval 0.90 / DPG-Bench 87.8 (512) | MIT | Pesos en HF |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefactos de investigación: la model card indica explícitamente que son pesos para reproducir y construir sobre el artículo, no un producto listo para producción.
- Los modelos de ImageNet son condicionales sobre las 1000 clases de ImageNet y no generan nada fuera de ellas.
- El modelo T2I se entrenó con unos 31M de pares imagen-texto públicos; la model card está cortada en la descripción de la composición del corpus, por lo que no se detalla el filtrado ni las salvaguardas.
- No se publican el optimizador, los pesos online ni EMA1: no se puede reanudar el entrenamiento, solo muestrear y evaluar.
- Los ficheros son checkpoints PyTorch para el código de entrenamiento, no una pipeline de `diffusers`; la integración requiere clonar el repositorio y usar sus scripts.
- La receta de guiado es sensible a los hiperparámetros: la ventana de AutoGuidance y la escala CFG cambian entre checkpoints y resoluciones (por ejemplo, `noise_scale` 2.0 en ImageNet 512), y usar los valores por defecto de otra resolución degrada el resultado.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo ni tasas de alucinación en la información disponible; al tratarse de un modelo de imagen, el riesgo se traduce en fidelidad prompt-imagen y sesgos del corpus de entrenamiento, no cuantificados.
- Idiomas: no declarados; el modelo T2I no especifica cobertura lingüística de los prompts.
- Licencia MIT: permite uso comercial, pero al ser un artefacto de investigación sin garantías ni evaluación de seguridad, el uso en producción exige auditoría propia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy temprana y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/quandao10/detour-flow
- Artículo: https://arxiv.org/abs/2611.38522
- Artículo adicional citado en las etiquetas: https://arxiv.org/abs/2511.13720
- Código: https://github.com/quandao10/detour-flow
- Mapa de checkpoints: https://github.com/quandao10/detour-flow/blob/main/CHECKPOINTS.md
- Demo (text-to-image): https://huggingface.co/spaces/quandao10/detour-flow-demo
- Página del proyecto: https://quandao10.github.io/blog/2026/semantic-detour-flow/
- Corpus de entrenamiento T2I: https://huggingface.co/datasets/quandao10/t2i-pretrain-mix
