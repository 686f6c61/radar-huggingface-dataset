# YeyingLab/Wizard

## Resumen

Wizard es un modelo generativo de vídeo desarrollado por YeyingLab (Yuzhe Wu, Zijun Lin y Yeying Jin) que se presenta como un "modelo de mundo" controlable para la generación de gameplay en tiempo real. Parte del modelo base Wan2.2-TI2V-5B de Alibaba y lo convierte en un generador de vídeo causal capaz de transformar un proxy visual —geometría de escena renderizada, esqueletos articulados de personajes y, opcionalmente, coordenadas de mundo por píxel— en fotogramas de vídeo de un videojuego. El modelo separa explícitamente el estado del juego (lo que ocurre) del renderizado (cómo se ve), lo que permite un control preciso de cámara y movimiento.

La relevancia de Wizard radica en su enfoque de inferencia en dos pasos: el estudiante DMD liberado genera vídeo con solo dos pasos de denoising manteniendo coherencia temporal, algo poco habitual en modelos de vídeo de difusión, que suelen requerir decenas de pasos. Esto lo sitúa en la categoría de modelos de mundo interactivos y generación de vídeo en tiempo real, con aplicaciones en prototipado de videojuegos, simulación y herramientas de creación de contenido.

El repositorio publicado contiene únicamente el generador de vídeo (el checkpoint recomendado `causal_dmd/ema_step400.safetensors`, de 20 GB). Los agentes que construyen y manipulan el proxy —rigging, retargeting de movimiento, simulación de combate y la interfaz interactiva— no forman parte de la liberación de código. La licencia es de solo investigación (`wizard-research-only`), lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de vídeo causal con streaming y caché KV, construido sobre Wan2.2-TI2V-5B |
| Parametros totales | no disponible (modelo base Wan2.2-TI2V-5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generación de vídeo por chunks con memoria de mundo) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no aplica (modelo de vídeo, no de texto) |
| Licencia | wizard-research-only (solo investigación) |
| Formato de pesos | safetensors (`weights/causal_dmd/ema_step400.safetensors`) |

## Arquitectura y entrenamiento

Wizard es un DiT (Diffusion Transformer) de vídeo causal con streaming mediante caché KV. El control se ejerce a través de un vídeo proxy que se concatena con los latentes de vídeo: ese proxy codifica geometría de escena con niveles de certeza (píxeles exactos, aproximados o desconocidos), esqueletos articulados de personajes y, opcionalmente, coordenadas de mundo por píxel que proporcionan memoria espacial y permiten re-renderizar desde nuevos puntos de vista. Las imágenes de referencia de personajes se enlazan mediante máscaras adaptativas derivadas del esqueleto, de modo que cada referencia atiende solo a su región de personaje correspondiente y se reduce la fuga de apariencia entre personajes.

El entrenamiento sigue una cadena de cuatro etapas: (1) un profesor bidireccional entrenado 35.000 pasos, con 30 pasos de muestreo y CFG 3; (2) un profesor causal de 11.000 pasos; (3) destilación por consistencia sobre el estudiante causal (10.000 pasos); y (4) destilación DMD sobre rollouts del propio estudiante, con teacher forcing y auto-aumentación de historial. El checkpoint recomendado es el paso 400 de una ejecución DMD de 500 pasos, seleccionado frente a los pasos 300, 350, 450 y 500 por nitidez, costuras entre chunks, identidad de personaje y consistencia en revisitas. El muestreo recomendado usa los modos `causal` o `world` con dos niveles de consistencia (1000, 500) y CFG 1.

## Capacidades

- Generación de vídeo image-to-video condicionada por un proxy visual de geometría y esqueletos.
- Control preciso de cámara y movimiento de personajes mediante el proxy.
- Generación consciente de geometría: sigue la geometría conocida y sintetiza las regiones marcadas como desconocidas.
- Enlace de referencias por personaje con máscaras adaptativas para evitar mezcla de apariencias.
- Memoria espacial anclada al mundo mediante coordenadas por píxel y mantenimiento opcional del mundo en línea (con MapAnything).
- Inferencia causal en streaming por chunks con caché KV.
- Generación en dos pasos de denoising (estudiante DMD) para baja latencia.
- Modos de muestreo `causal`, `world` y `bidirectional` (este último solo en el profesor de la etapa 1, a 30 pasos).
- No incluye soporte de tool calling, agentes de texto ni capacidades multilingües: es un modelo de vídeo.

## Casos de uso

- Prototipado rápido de videojuegos: a partir de un proxy renderizado con la geometría y los esqueletos del nivel, Wizard genera gameplay visual para validar estética, cámara y movimiento antes de producir assets definitivos.
- Previsualización de animaciones y cinemáticas: el equipo de animación define esqueletos y movimiento, y el modelo sintetiza el aspecto final del personaje con su referencia de apariencia.
- Simulación de combate y mecánicas: los proxies de simulación de combate (fuera del release, pero disponibles como casos listos en el dataset) permiten generar secuencias de gameplay reproducibles para análisis de diseño.
- Investigación en modelos de mundo: el modo `world` con memoria espacial y revisitas permite estudiar consistencia de escena y re-renderizado desde nuevas cámaras en entornos sintéticos.
- Generación de datos sintéticos de vídeo para entrenar otros modelos de percepción o de control, usando los proxies como etiquetas geométricas exactas.
- Herramientas de creación de contenido interactivo: la inferencia causal en streaming con dos pasos hace viable integrar el generador en un bucle interactivo para demos y experiencias en tiempo real.
- Docencia y divulgación sobre generación de vídeo: los casos listos del repositorio de dataset permiten reproducir la inferencia sin necesidad de construir los agentes de proxy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de métricas cuantitativas (FVD, PSNR, SSIM u otras); la selección del checkpoint se describe cualitativamente por nitidez, costuras entre chunks, identidad de personaje y consistencia en revisitas.

## Requisitos de hardware

- GPU NVIDIA con CUDA. El release oficial se probó en GPUs H200 con Python 3.12 y PyTorch 2.11 (CUDA 12.8).
- VRAM estimada: no disponible explícitamente; el repositorio ocupa 20 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos en precisión completa, más el coste de los latentes de vídeo y el proxy.
- GPUs recomendadas: H200 (configuración probada). Para A100 (80 GB) o H100 (80 GB) no hay confirmación oficial en la información disponible.
- GPU de consumo (RTX 4090, 24 GB): no confirmado; los 20 GB de pesos dejan margen escaso para activaciones y latentes, y no se documenta cuantización.
- Opciones de despliegue: el repositorio de código oficial de YeyingLab/Wizard con los modos `causal` y `world`; para el LoRA LTX-2.5 anterior se usa el subdirectorio `ltx/` del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Requisitos adicionales: `ffmpeg` en el PATH y MapAnything para el mantenimiento del mundo en línea.
- Latencia y throughput: no disponibles de forma numérica; la inferencia en dos pasos con caché KV está diseñada para baja latencia en streaming.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wizard (este) | DiT de vídeo causal con control por proxy | no disponible (base 5B) | streaming por chunks, 2 pasos | wizard-research-only | Hugging Face, 20 GB |
| Wan2.2-TI2V-5B | DiT image-to-video | 5B | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base) |
| LoRA LTX-2.5 de Wizard | LoRA sobre LTX-2 | no disponible | no disponible | LTX-2.x Community License | Dataset de YeyingLab, pipeline distinto |

La comparación con otros modelos de mundo interactivos (por ejemplo, generadores de gameplay condicionados por acción) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia `wizard-research-only`: restringe el uso a investigación; no se permite uso comercial sin consultar `LICENSE.md`.
- El release cubre solo el generador de vídeo; sin los agentes de proxy (rigging, retargeting, simulación de combate, front-end interactivo) no se puede reproducir el pipeline completo, salvo con los proxies listos del repositorio de dataset.
- Dependencia de un proxy de calidad: la fidelidad del resultado está acotada por la geometría y los esqueletos de entrada; errores en el proxy se propagan al vídeo.
- Riesgo de artefactos en costuras entre chunks y de deriva de identidad de personaje en secuencias largas, aunque la selección del checkpoint se hizo precisamente para mitigarlos.
- El LoRA LTX-2.5 anterior usa un pipeline distinto, no se carga con los comandos de Wizard y está bajo otra licencia (LTX-2.x Community License).
- No hay datos publicados de sesgos, tasas de alucinación visual ni evaluación cuantitativa; la validación es cualitativa.
- Requisitos de hardware elevados (probado en H200) y sin cuantizaciones documentadas, lo que limita el despliegue en GPUs de consumo.
- Modelo de vídeo: no procesa texto ni soporta tool calling, agentes de texto ni multilingüismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YeyingLab/Wizard
- Página del proyecto: https://wyzardwu.github.io/wizard/
- Repositorio de código: https://github.com/YeyingLab/Wizard
- Paper (arXiv): https://arxiv.org/abs/2610.40339
- Dataset y checkpoints legacy: https://huggingface.co/datasets/YeyingLab/wizard
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Licencia: https://huggingface.co/YeyingLab/Wizard/blob/main/LICENSE.md
- Guía de inferencia oficial: https://github.com/YeyingLab/Wizard/blob/main/docs/inference.md
