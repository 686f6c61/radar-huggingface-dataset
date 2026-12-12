# Roblox/mpeg-diffusion

## Resumen

MPEG Diffusion es un método de generación de vídeo texto-a-vídeo desarrollado por Roblox Corporation que introduce un esquema de resolución mixta en diffusion transformers (DiT) para vídeo. En lugar de procesar todos los tokens a resolución completa, el modelo genera tokens de alta resolución únicamente en la región del sujeto principal y tokens de baja resolución en el resto del fotograma, reduciendo el coste computacional del denoising sin sacrificar detalle en el objeto de interés.

El repositorio publica pesos entrenados para dos tamaños construidos sobre los modelos base Wan 2.1: una variante de 14B que genera a 704x1280 (con una pista de baja resolución de 352x640) y una variante de 1.3B que genera a 480x832 (con baja resolución de 240x416). La selección de la región de alta resolución la realiza una cabeza ligera de detección de objetos durante el proceso de denoising, y un mezclador latente fusiona ambas pistas antes de la decodificación VAE.

Es relevante porque aborda uno de los cuellos de botella principales de los modelos de vídeo: el coste cuadrático de la atención sobre tokens de alta resolución. Al mantener la resolución completa solo donde importa (el sujeto), el método permite generar vídeo de alta resolución con una fracción del coste de un DiT de resolución uniforme, manteniendo la compatibilidad con el ecosistema Wan 2.1. Los pesos se distribuyen bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) de vídeo con resolución mixta, construido sobre Wan 2.1 |
| Parametros totales | Dos variantes: 14B y 1.3B (heredados de Wan2.1-T2V-14B y Wan2.1-T2V-1.3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generación de vídeo, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (Copyright 2026 Roblox Corporation) |
| Formato de pesos | safetensors (dit.safetensors, head.safetensors, mixer.safetensors) más config.json y train_config.json |

Resoluciones de generación:

| Variante | Modelo base | Resolución alta | Resolución baja |
|---|---|---|---|
| 14B | Wan-AI/Wan2.1-T2V-14B | 704x1280 | 352x640 |
| 1.3B | Wan-AI/Wan2.1-T2V-1.3B | 480x832 | 240x416 |

## Arquitectura y entrenamiento

MPEG Diffusion parte de un diffusion transformer de vídeo Wan 2.1 y lo modifica para operar con dos pistas de resolución simultáneas. Durante el denoising, una cabeza de predicción ligera (head.safetensors) identifica la región del sujeto y la marca como bloques de alta resolución; el resto del fotograma se procesa en baja resolución. Para que ambas pistas se comuniquen, se emplean mapas de proyección K/V por bloque que permiten la atención cruzada entre resoluciones. Finalmente, un mezclador latente (mixer.safetensors) fusiona las dos pistas en un único latente a resolución completa antes de la decodificación con el VAE.

El método se apoya en el trabajo "Phase-Aligned RoPE for Mixed-Resolution Diffusion Transformer" (ECCV 2026) para la arquitectura del redimensionador latente aprendido 2x de Wan y los checkpoints `wan_lt_up.pt` y `wan_lt_down.pt`. El entrenamiento se realizó sobre el framework DiffSynth-Studio adaptado en el paquete `mpeg_diffusion`. La extracción y segmentación de sujetos para la supervisión emplea un pipeline con Qwen2.5-7B-Instruct, Grounding DINO y SAM 2. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de vídeo texto-a-vídeo con resolución mixta (alta resolución en el sujeto, baja en el fondo).
- Detección automática de la región del sujeto mediante cabeza de predicción durante el denoising.
- Atención cruzada entre pistas de resolución mediante mapas K/V por bloque.
- Fusión de pistas latentes antes de la decodificación VAE.
- Salida de vídeo junto con máscara de la región de alta resolución (la API devuelve `video, mask`).
- Control de semilla para reproducibilidad (`seed=0`).
- Compatibilidad con pesos locales de Wan 2.1 mediante el parámetro `wan_dir`.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode (no aplica a un modelo de vídeo).

## Casos de uso

- Generación de vídeo publicitario con sujeto destacado: el modelo concentra la alta resolución en el producto o persona protagonista mientras el fondo se genera a menor resolución, reduciendo coste frente a un DiT de resolución uniforme.
- Previsualización de vídeo para pipelines de creación de contenido: la variante 1.3B a 480x832 permite iterar rápidamente sobre prompts antes de lanzar la generación final con la variante 14B a 704x1280.
- Producción de clips para plataformas sociales: la salida 704x1280 de la variante 14B encaja en formatos verticales de alta resolución con el sujeto nítido.
- Investigación en eficiencia de diffusion transformers: el código y los pesos permiten reproducir y extender el esquema de resolución mixta sobre Wan 2.1.
- Segmentación y enmascarado asistido: la máscara devuelta por la pipeline puede reutilizarse en tareas posteriores de composición o edición.
- Generación de vídeo con control de coste en clústeres limitados: la variante 1.3B ofrece un punto de entrada con requisitos de VRAM menores que la 14B.
- Integración en herramientas de creación para entornos tipo Roblox: generación de clips de referencia o assets visuales a partir de descripciones textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, la variante 1.3B parte de Wan2.1-T2V-1.3B y la 14B de Wan2.1-T2V-14B; los requisitos heredan los de esos modelos base más la sobrecarga de la cabeza y el mezclador.
- GPU recomendadas: no disponible en la información proporcionada. Para la variante 14B se requiere previsiblemente hardware de centro de datos (A100/H100) por el tamaño del DiT; la 1.3B podría caber en GPUs de consumo de gama alta, aunque no se confirma.
- ¿Cabe en consumer GPU?: no confirmado. La variante 1.3B es la candidata, pero no se aportan cifras.
- Opciones de despliegue: pipeline propio `MPEGPipeline.from_pretrained` del paquete `mpeg_diffusion` (GitHub Roblox/MPEG-Diffusion). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a diffusion de vídeo).
- Latencia y throughput: no disponibles.
- El repositorio ocupa 53.1 GB e incluye ambas variantes; se recomienda descargar solo una carpeta (`--include "14b/*"` o `--include "1.3b/*"`).

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Enfoque | Licencia |
|---|---|---|---|---|
| MPEG Diffusion 14B | 14B | 704x1280 (mixta) | Resolución mixta sobre Wan 2.1 | Apache 2.0 |
| MPEG Diffusion 1.3B | 1.3B | 480x832 (mixta) | Resolución mixta sobre Wan 2.1 | Apache 2.0 |
| Wan2.1-T2V-14B | 14B | resolución uniforme | DiT de vídeo base | ver página de Wan-AI |
| Wan2.1-T2V-1.3B | 1.3B | resolución uniforme | DiT de vídeo base | ver página de Wan-AI |

Los modelos base Wan 2.1 son la referencia directa; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Los pesos de Wan 2.1 no están incluidos en el repositorio; es necesario descargarlos por separado desde las páginas de Wan-AI.
- El método depende de una cabeza de detección de sujeto: si el sujeto no se detecta correctamente, la asignación de alta resolución puede ser subóptima.
- No se documentan sesgos específicos, pero al heredar los modelos base Wan 2.1 arrastra los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación visual y de artefactos en regiones de baja resolución, especialmente en fondos con detalle fino.
- No se especifican idiomas soportados para los prompts; no disponible.
- La licencia Apache 2.0 cubre los pesos de Roblox, pero el código y modelos de terceros (Wan 2.1, DiffSynth-Studio, Qwen2.5, Grounding DINO, SAM 2) mantienen sus licencias originales según NOTICE; verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 12 likes en el momento de la consulta; es un lanzamiento reciente (noviembre de 2026) sin validación comunitaria amplia.
- No se aportan métricas de calidad objetivas (FVD, CLIP score, etc.) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Roblox/mpeg-diffusion
- Paper (arXiv): https://arxiv.org/abs/2611.12069
- Paper HTML: https://arxiv.org/html/2611.12069v1
- Project page: https://dennismenn.github.io/mpeg-diffusion/
- Código (GitHub): https://github.com/Roblox/MPEG-Diffusion
- Paper Phase-Aligned RoPE (ECCV 2026): https://arxiv.org/abs/2511.19778
- Wan 2.1 (GitHub): https://github.com/Wan-Video/Wan2.1
- Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Grounding DINO: https://github.com/IDEA-Research/GroundingDINO
- SAM 2: https://github.com/facebookresearch/sam2
