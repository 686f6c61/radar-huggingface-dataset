# zijielou/BridgeRemoval

## Resumen

BridgeRemoval es un modelo publicado en Hugging Face por el usuario zijielou, orientado a la eliminación de puentes (bridge removal) en vídeo. Se trata de un modelo de difusión para vídeo construido sobre la arquitectura Wan2.1-Fun-V1.1-1.3B-InP de Alibaba, que el autor reutiliza como base y especializa para una tarea concreta de edición de vídeo: eliminar elementos (puentes) de secuencias de vídeo guiándose por máscaras. El repositorio contiene principalmente pesos derivados (3,1 GB) y un script de inferencia, no una model card descriptiva de arquitectura ni de entrenamiento.

El modelo no incluye información publicada sobre el número de parámetros, la composición del dataset de entrenamiento ni los resultados de benchmarks más allá del conjunto de evaluación propio (BridgeRemoval-Bench). Su relevancia es acotada: es un trabajo de investigación aplicada sobre un modelo base abierto, útil para quienes necesiten un pipeline de inpainting/eliminación de objetos en vídeo, pero sin garantías de producción ni documentación técnica completa.

La ficha siguiente recoge únicamente lo que puede inferirse del repositorio y de la model card; cualquier dato no presente en esa información se marca como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión para vídeo basada en Wan2.1-Fun-V1.1-1.3B-InP (VAE + encoder UMT5-XXL) |
| Parámetros totales | no disponible (modelo base Wan 1.3B; el repo no detalla el recuento exacto) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (depende del modelo base Wan 1.3B) |
| Tipos de cuantización | no disponible (pesos en bf16 según los ficheros del base model) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | .pth (VAE y encoder UMT5) y pesos del modelo base Wan; no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de un modelo de difusión para generación/edición de vídeo: un VAE para codificar y decodificar vídeo, un encoder de texto UMT5-XXL para las condiciones textuales y un UNet/DiT de difusión (el del modelo Wan2.1-Fun-V1.1-1.3B-InP) que opera sobre las representaciones latentes. El autor no describe en la model card la arquitectura interna ni las modificaciones realizadas sobre el modelo base, por lo que se desconoce si añade capas de condicionamiento por máscara o si simplemente reutiliza el pipeline de inpainting del base.

No se proporciona información sobre el número de tokens de vídeo usados en el entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO. La única información operativa es que el usuario debe descargar los pesos VAE, el encoder UMT5 y el tokenizador desde el repositorio oficial de Wan2.1-Fun-V1.1-1.3B-InP y colocarlos en `base_model/`, lo que sugiere que BridgeRemoval es un ajuste sobre ese modelo base más que un modelo entrenado desde cero.

## Capacidades

- Edición de vídeo guiada por máscaras: elimina el elemento indicado (puentes) en secuencias de vídeo, reconstruyendo el fondo.
- Inpainting temporal: al operar sobre vídeo completo, mantiene coherencia entre fotogramas (capacidad heredada del modelo base Wan).
- Condicionamiento por texto: el encoder UMT5-XXL permite prompts textuales, aunque la model card no detalla cómo se usan en la tarea de eliminación.
- Inferencia por lotes sobre un CSV de evaluación (`BridgeRemoval-Bench.csv`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Eliminación de puentes en metraje de stock: el modelo recibe el vídeo original y su máscara y devuelve una versión sin el puente, útil para bancos de imágenes que quieran limpiar escenas.
- Postproducción de vídeo: integración en un pipeline de VFX para borrar estructuras no deseadas sin rotoscopia manual frame a frame.
- Limpieza de datasets de vídeo: eliminar puentes u objetos recurrentes de material de entrenamiento para evitar sesgos en modelos de visión.
- Restauración de archivo: recuperar escenas históricas donde un puente u obstáculo tapa el sujeto principal.
- Evaluación comparativa de métodos de inpainting: usar BridgeRemoval-Bench como benchmark reproducible con su CSV y sus vídeos/máscaras.
- Prototipado de investigación en difusión de vídeo: servir de base para experimentos de condicionamiento por máscara sobre Wan 1.3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio únicamente referencia el conjunto BridgeRemoval-Bench (CSV, vídeos y máscaras) como material de evaluación, sin incluir métricas (PSNR, SSIM, LPIPS, FVD u otras) en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del repo (3,1 GB) y el uso de bf16 en el modelo base Wan 1.3B, se requiere al menos una GPU con memoria suficiente para cargar VAE + encoder UMT5-XXL + UNet de difusión; el encoder UMT5-XXL es el componente más pesado.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; el encoder UMT5-XXL y el proceso de difusión de vídeo suelen requerir GPU de gama alta, pero el autor no lo especifica.
- Opciones de despliegue: el autor solo documenta un script Python (`BridgeRemoval_inference.py`) con PyTorch 2.4.0 y CUDA 12.1; no menciona vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión de vídeo en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BridgeRemoval | no disponible (base Wan 1.3B) | no disponible | Eliminación de puentes en vídeo | no disponible | Hugging Face (repo zijielou) |
| Wan2.1-Fun-V1.1-1.3B-InP | 1,3B | no disponible | Generación/edición de vídeo con inpainting | según repositorio Alibaba PAI | Hugging Face (alibaba-pai) |
| Otros modelos de inpainting de vídeo | no disponible | no disponible | Inpainting de vídeo | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de model card técnica: no se documentan arquitectura, entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para producción.
- Licencia no especificada: no puede confirmarse el uso comercial; además, al derivar de Wan2.1-Fun-V1.1-1.3B-InP, quedará sujeta a la licencia de ese modelo base.
- Riesgo de alucinación visual: como modelo de difusión, puede generar contenido plausible pero inexistente en las regiones enmascaradas.
- Sesgos: no documentados; al entrenar sobre un dataset no descrito (aparentemente centrado en puentes y vídeos de stock), puede fallar en dominios distintos.
- Dependencia de pesos externos: requiere descargar VAE, encoder UMT5 y tokenizador del repositorio de Alibaba, lo que añade pasos manuales y riesgo de incompatibilidad de versiones.
- Sin benchmarks publicados: no hay métricas objetivas de calidad de eliminación ni comparación con alternativas.
- Contexto e idiomas no disponibles: no se puede garantizar el comportamiento en prompts en castellano ni en secuencias de vídeo largas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/zijielou/BridgeRemoval
- Dataset de evaluación: https://huggingface.co/datasets/zijielou/BridgeRemoval-Bench
- CSV de evaluación: https://huggingface.co/datasets/zijielou/BridgeRemoval-Bench/resolve/main/BridgeRemoval-Bench.csv
- Modelo base Wan2.1-Fun-V1.1-1.3B-InP: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-InP/tree/main
