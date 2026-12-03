# quandao10/detour-flow

## Resumen

Detour Flow es una familia de modelos de difusión en espacio de píxeles desarrollada por quandao10, presentada en el artículo "Semantic Detour Flow: Pixel Diffusion that Decides Semantics First". Su innovación central consiste en que el estado ruidoso atraviesa una representación congelada de DINOv2 en niveles altos de ruido y transiciona hacia píxeles en niveles bajos, de modo que una única red se entrena con una sola pérdida de velocidad sobre esa trayectoria. Así, el modelo aprende semántica cerca del ruido y detalle fino cerca de los datos.

El repositorio publica los pesos que respaldan los resultados principales del paper: tres checkpoints de ImageNet a 256×256 y 512×512 (Detour-XL, 849M parámetros) y un checkpoint de texto-a-imagen (Detour-T2I, 3.3B parámetros). En inferencia solo se ejecuta el generador, sin encoder ni decoder, mediante una EDO en espacio de píxeles que produce RGB directamente; el encoder DINOv2 solo construye los objetivos de entrenamiento.

Es relevante ahora porque demuestra que la difusión en espacio de píxeles puede competir con los enfoques latentes en calidad (FID de 1,35 en ImageNet 256 y 512) y en seguimiento de instrucciones (GenEval 0,90, DPG-Bench 87,8 en texto-a-imagen), eliminando la necesidad de un autoencoder en el pipeline de muestreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching en espacio de píxeles con trayectoria híbrida (representación DINOv2 congelada a ruido alto, píxeles a ruido bajo); transformer tipo JiT (Detour-XL/16, XL/32) y Detour-T2I |
| Parametros totales | 849M (Detour-XL/16 y XL/32); 3.3B (Detour-T2I) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no hay ventana de contexto textual especificada) |
| Tipos de cuantizacion | No disponible (solo se publican checkpoints PyTorch en precisión completa) |
| Idiomas soportados | No disponible (el modelo texto-a-imagen no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pth` (solo pesos EMA2); no compatible con `diffusers` |
| Resoluciones | 256×256 y 512×512 (ImageNet); 512×512 y 1024×1024 (texto-a-imagen) |
| Tamano del repositorio | 33,6 GB (7 archivos) |

## Arquitectura y entrenamiento

Detour Flow es un flow matching en espacio de píxeles cuya trayectoria pasa por una representación semántica intermedia. En la zona de ruido alto, el estado ruidoso se proyecta a través de un DINOv2 congelado; en la zona de ruido bajo, la trayectoria se resuelve directamente en píxeles. Una sola red se entrena con una única pérdida de velocidad sobre ese camino, de forma que la semántica se decide primero y el detalle fino se genera después. En muestreo se resuelve una EDO ordinaria en píxeles hasta RGB: el encoder solo construye los objetivos de entrenamiento y no forma parte de la inferencia, por lo que no hay encoder ni decoder en producción.

Los checkpoints de ImageNet son condicionales por clase sobre las 1000 clases de ImageNet y se entrenaron a 200 y 320 épocas (256×256, Detour-XL/16) y a 160 y 280 épocas (512×512, Detour-XL/32). El modelo texto-a-imagen (Detour-T2I, 3.3B) se entrenó en la etapa C durante 200k iteraciones sobre aproximadamente 31M de pares imagen-texto públicos, de los cuales 13M son sintéticos (el texto de la model card se corta en ese punto). El repositorio solo publica los pesos EMA2 (el estado del optimizador, los pesos online y EMA1 no se publican), por lo que los archivos sirven para muestreo y evaluación, pero no para reanudar el entrenamiento. La guía combina CFG con AutoGuidance sobre una ventana temporal, usando como modelo débil el checkpoint de la época 20 del mismo entrenamiento.

## Capacidades

- Generación de imágenes condicional por clase en ImageNet (1000 clases, 256×256 y 512×512).
- Generación de imágenes texto-a-imagen a 512×512 y 1024×1024 con el modelo Detour-T2I de 3.3B.
- Seguimiento de instrucciones textuales complejas: GenEval 0,90 y DPG-Bench 87,8 a 512×512.
- Muestreo en espacio de píxeles sin autoencoder (sin VAE en inferencia).
- Control de calidad mediante CFG y AutoGuidance con ventana temporal configurable.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No dispone de modo thinking, visión de entrada, audio ni otras modalidades.
- Capacidades multilingües: no disponibles (no se declara soporte por idioma).

## Casos de uso

- Reproducción de resultados de investigación: los checkpoints y los scripts del repositorio permiten recalcular FID-50k e IS con la receta publicada (CFG 1,75 + AutoGuidance 2,0, Euler 100 pasos en ImageNet 256), lo que sirve para validar o extender el paper.
- Estudio de difusión en espacio de píxeles: al no requerir VAE en inferencia, el modelo es adecuado para experimentos que comparan difusión latente frente a difusión en píxeles con el mismo presupuesto de cómputo.
- Investigación sobre guiado: la combinación CFG + AutoGuidance con ventana temporal y checkpoint débil de la época 20 permite analizar el efecto del guiado en la fidelidad y la diversidad.
- Generación texto-a-imagen controlada en prototipos: el Detour-T2I de 3.3B puede emplearse en demostraciones de seguimiento de prompts compuestos (GenEval 0,90) dentro de entornos de investigación.
- Generación condicional por clase para aumento de datos sintéticos en experimentos de visión: las 1000 clases de ImageNet permiten generar muestras etiquetadas para estudiar sesgos de datasets o técnicas de destilación.
- Base para destilación y aceleración de samplers: al ser un flow con EDO en píxeles, es un punto de partida para investigar destilación de pocos pasos y comparar con modelos latentes.
- Referencia para evaluación comparativa de FID/IS: los checkpoints de 256 y 512 con números publicados permiten usarse como línea base en estudios de generación condicional.

## Benchmarks y rendimiento

ImageNet, condicional por clase, FID-50k frente a estadísticas de entrenamiento:

| Modelo | Resolución | Épocas | Sin guiado | Solo CFG | CFG + AutoGuidance |
|---|---|---|---|---|---|
| Detour-XL/16 | 256×256 | 200 | 3,69 | 2,27 | 1,43 |
| Detour-XL/16 | 256×256 | 320 | — | — | 1,3525 (IS 267,2) |
| Detour-XL/32 | 512×512 | 160 | 4,19 | 2,54 | 1,59 |
| Detour-XL/32 | 512×512 | 280 | — | — | 1,3541 (IS 297,4) |

Texto-a-imagen, Detour-T2I 3.3B (checkpoint etapa C, 200k iteraciones):

| Resolución | GenEval overall | DPG-Bench overall |
|---|---|---|
| 512×512 | 0,90 | 87,8 |
| 1024×1024 | 0,88 | 87,4 |

Dato adicional de la model card: en 512×512, la época 320 es peor que la 280 (FID-10k sin guiado 6,5579 frente a 6,1962), motivo por el que se publica la 280.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints de 849M ocupan 3,36-3,41 GB en precisión completa; el de 3.3B ocupa 13,27 GB. El pico de memoria durante el muestreo es mayor que el tamaño del archivo (activaciones y pasos de la EDO), aunque no se publica una cifra exacta.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, los modelos de 849M caben en GPUs de consumo con suficiente VRAM; el de 3.3B requiere GPUs de mayor capacidad.
- Cabe en GPU de consumo: probablemente los checkpoints de 849M en tarjetas con 12-24 GB; no confirmado para el de 3.3B.
- Opciones de despliegue: no hay pipeline `diffusers`; se usa el código del repositorio `quandao10/detour-flow` con scripts de evaluación y muestreo (`scripts/imagenet/eval.sh`, `recipe.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: no disponibles. La receta usa Euler con 100 pasos en ImageNet y Heun con 30 pasos en texto-a-imagen, lo que da una idea del coste relativo, pero no se publican tiempos.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información proporcionada. Los benchmarks del paper se presentan como resultados propios (FID, IS, GenEval, DPG-Bench) sin tabla comparativa frente a alternativas. Como referencia de categoría, los modelos de difusión en espacio latente con autoencoder (por ejemplo, familias tipo Stable Diffusion o DiT latente) y los modelos de difusión en píxeles son los comparables naturales, pero no hay datos en la información disponible para establecer una tabla con parámetros, contexto y licencia de cada uno.

## Limitaciones y advertencias

- Los checkpoints de ImageNet son condicionales por clase sobre las 1000 clases de ImageNet y no generan nada fuera de ellas.
- El modelo texto-a-imagen se entrenó con unos 31M de pares imagen-texto públicos, 13M de ellos sintéticos (dato cortado en la model card); esto puede introducir sesgos y artefactos de los datos sintéticos.
- Solo se publican los pesos EMA2: no se puede reanudar el entrenamiento desde estos archivos.
- No es un pipeline `diffusers`; requiere el código del repositorio y scripts propios, lo que limita su integración directa en producción.
- Riesgo de alucinación visual y de fidelidad limitada en prompts complejos fuera de la distribución de entrenamiento; los benchmarks GenEval y DPG-Bench son indicativos, no garantías.
- No se declaran idiomas soportados ni evaluación multilingüe del modelo texto-a-imagen.
- Licencia MIT: permite uso comercial, pero los autores describen los artefactos como material de investigación para reproducir y construir sobre el paper; conviene revisar las condiciones de los datos de entrenamiento antes de un uso comercial.
- No se publican datos de sesgo, safety filtering ni evaluación de contenido dañino.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica adopción muy temprana y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/quandao10/detour-flow
- Paper: https://arxiv.org/abs/2611.38522
- Paper secundario referenciado en tags: https://arxiv.org/abs/2511.13720
- Código: https://github.com/quandao10/detour-flow
- Demo texto-a-imagen: https://huggingface.co/spaces/quandao10/detour-flow-demo
- Página del proyecto: https://quandao10.github.io/blog/2026/semantic-detour-flow/
- Dataset de entrenamiento: https://huggingface.co/datasets/quandao10/t2i-pretrain-mix
- Mapa de checkpoints: https://github.com/quandao10/detour-flow/blob/main/CHECKPOINTS.md
