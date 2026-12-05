# netprojects/Cosmos3-Edge-mlx-6bit

## Resumen

Cosmos3-Edge-mlx-6bit es una conversión a formato MLX del razonador multimodal de Cosmos3-Edge, publicado originalmente por NVIDIA. Lo distribuye NetProjects (Internet Projects Ltd), que no tiene vinculación con NVIDIA. El modelo acepta texto, imágenes y vídeo como entrada y produce texto, con un modo de razonamiento opcional (thinking). Esta build cuantiza el modelo de lenguaje a 6 bits (afín, grupo 64) y mantiene la torre de visión SigLIP2 y el proyector en bf16, dando un tamaño total de 2,6 GB.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo visión-lenguaje-vídeo de NVIDIA en Apple Silicon mediante MLX, sin necesidad de GPU dedicada; por otro, ofrece un punto de comparación cuantificado frente al modelo original. Sobre 19 prompts de paridad (texto, imagen única, múltiples imágenes y vídeo) la build de 6 bits reproduce el siguiente token de NVIDIA en un 97,7 % de los casos, con una KL media de 0,007 sobre el top 64 de tokens.

El modelo base tiene 2.435.616.496 parámetros (dato real de los safetensors) y una arquitectura de decoder de 28 capas con visión SigLIP2 de 27 capas. La licencia es OpenMDW-1.1, la misma del checkpoint original de NVIDIA, e incluye los documentos de sesgos, explicabilidad, privacidad y seguridad sin modificar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder multimodal (28 capas, hidden 2048, 16 cabezas query / 8 key-value, MLP ReLU², vocabulario 131.072) + torre de visión SigLIP2 (27 capas, patch 16) + proyector 2×2 |
| Parámetros totales | 2.435.616.496 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; probado con éxito en needle test hasta 8K tokens y con prompts de 16K y 32K en pruebas de memoria |
| Tipos de cuantización | 6 bits afín, grupo 64 (modelo de lenguaje); bf16 (torre de visión y proyector) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo de lenguaje es un decoder de 28 capas con dimensión oculta 2048, 16 cabezas de consulta y 8 de clave-valor, activación ReLU² en el MLP y vocabulario de 131.072 tokens. Usa RoPE 3D intercalado (M-RoPE) con secciones 24/20/20 y theta 1e8, siguiendo la implementación de NVIDIA. La torre de visión es de estilo SigLIP2, con 27 capas y patch de 16 píxeles, procesando a resolución nativa: la rejilla de posición aprendida de 16×16 se redimensiona por imagen o fotograma con el mismo filtro bilineal antialiasing del original, y la atención se mantiene dentro de cada imagen o fotograma. Un merger de parches 2×2 proyecta las características visuales al modelo de lenguaje.

El vídeo se procesa fotograma a fotograma con las marcas de tiempo de NVIDIA entre ellos, y las posiciones siguen la función `get_rope_index` del código original. Esta build contiene únicamente el razonador: los tensores del generador de vídeo que también incluye el checkpoint de Cosmos3-Edge no forman parte de esta conversión (están en las builds Omni del mismo autor). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card no lo detalla.

La innovación técnica destacable es la propia conversión: cuantización afín de 6 bits con grupo 64 sobre el modelo de lenguaje, preservando bf16 en visión, y un pipeline de paridad reproducible (`parity.py`, `bench.py`, `convert.py`) que permite verificar que la build se comporta como el modelo de NVIDIA en transformers 5.22.2.

## Capacidades

- Generación de texto a partir de texto, imágenes y vídeo (pipeline image-text-to-text).
- Razonamiento multimodal con modo thinking activado por defecto, desactivable con `--no-think` o `enable_thinking: false`.
- Comprensión de vídeo con muestreo de fotogramas configurable (`--fps`) y marcas de tiempo entre fotogramas.
- Soporte de múltiples imágenes en una misma petición.
- Servidor compatible con OpenAI (`/v1/chat/completions`) con partes `text`, `image_url` y `video_url`, y streaming.
- Devuelve el texto de razonamiento como `reasoning_content` en la respuesta del servidor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Descripción y análisis de imágenes en local en Apple Silicon: el modelo acepta una imagen y un prompt de texto y devuelve una descripción; con 2,6 GB y MLX se ejecuta en un MacBook sin GPU dedicada, útil para prototipado y herramientas de escritorio.
- Preguntas y respuestas sobre vídeo: con `--fps 4` y el prompt adecuado, el modelo resume qué ocurre en un clip; encaja en aplicaciones de análisis de contenido grabado, moderación o indexación de archivos audiovisuales.
- Asistente visual con razonamiento explícito: el modo thinking por defecto permite obtener la cadena de razonamiento (expuesta como `reasoning_content`) para tareas de inspección, depuración de respuestas o auditoría de decisiones del modelo.
- Servicio compatible con OpenAI para integración en aplicaciones existentes: el servidor MLX expone `/v1/chat/completions` con streaming, de modo que un cliente que ya hable con la API de OpenAI puede apuntar a este endpoint sin cambios de código.
- Evaluación comparativa de cuantizaciones: investigadores pueden reproducir el pipeline de paridad (`parity.py`, `bench.py`) contra el modelo de NVIDIA en transformers y medir el impacto de 6 bits frente a 8 bits y bf16 en sus propios prompts.
- Procesamiento de documentos con varias imágenes: el soporte de múltiples imágenes por petición permite pasar páginas o capturas y obtener una respuesta agregada, por ejemplo para extracción de información de formularios o comparación de figuras.
- Desarrollo y pruebas en portátil antes de desplegar en servidor: la build de 6 bits cabe en memoria unificada modesta y permite iterar sobre prompts y preprocesado sin consumir recursos de GPU en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en un MacBook Pro M5 Max (128 GB) el 7 de noviembre de 2026, con thinking desactivado, decodificación greedy y puntuación de respuesta exacta. CV-Bench usa una muestra del 25 % (cada cuarto ítem).

| Build | Tamaño | Mismo siguiente token que NVIDIA | RealWorldQA (765) | CV-Bench (25 %) |
|---|---|---|---|---|
| MLX 8 bits (recomendada) | 3,1 GB | 98,4 % | 69,2 | 87,0 |
| MLX 6 bits (esta build) | 2,6 GB | 97,7 % | 68,6 | 87,3 |
| bf16 (pesos originales) | 4,9 GB | 98,7 % | 68,9 | 87,2 |
| Puntuaciones publicadas por NVIDIA | — | — | 70,5 | 85,3 (conjunto completo) |

La paridad se mide sobre 19 prompts (texto, imagen única, múltiples imágenes y vídeo) con 48 tokens forzados por prompt; la KL media sobre el top 64 es 0,002 para 8 bits y 0,007 para 6 bits. El autor advierte que NVIDIA no publica sus ajustes de evaluación, por lo que estas cifras muestran que el port se comporta como el modelo, no que reproduzcan la configuración de NVIDIA.

## Requisitos de hardware

- VRAM/memoria: el repo pesa 2,6 GB; con la build de 8 bits, un prompt de 16K tokens alcanzó un pico de 5,5 GB y uno de 32K, 7,3 GB. Para 6 bits se espera un consumo algo menor, aunque no se publica cifra exacta.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor midió en un MacBook Pro M5 Max de 128 GB. No se soportan GPU NVIDIA ni AMD mediante esta build (es MLX).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; el límite de memoria por defecto es 24 GB (`COSMOS_MEMORY_LIMIT_GB`) y la caché de MLX está limitada a 2 GB (`COSMOS_CACHE_LIMIT_GB`), limpiándose tras cada petición.
- Opciones de despliegue: MLX con el repositorio `internet-projects/cosmos3-edge-mlx` (scripts `generate` y `server`); servidor compatible con OpenAI en el puerto indicado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la información proporcionada.
- Dependencias: Python 3.12, transformers 5.22.2 o superior para el procesador de NVIDIA, PyAV para decodificar vídeo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RealWorldQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-mlx-6bit | 2.435.616.496 | No disponible (probado hasta 8K en needle test) | 68,6 | OpenMDW-1.1 | Hugging Face, MLX |
| Cosmos3-Edge-mlx-8bit | 2.435.616.496 | Igual | 69,2 | OpenMDW-1.1 | Hugging Face, MLX |
| Cosmos3-Edge bf16 (original) | 2.435.616.496 | Igual | 68,9 (medido por el autor); 70,5 (publicado por NVIDIA) | OpenMDW-1.1 | Hugging Face, transformers |

Las tres variantes comparten arquitectura y licencia; la diferencia está en el tamaño (2,6 / 3,1 / 4,9 GB), la fidelidad de paridad (97,7 % / 98,4 % / 98,7 %) y el consumo de memoria. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo razonador: los tensores del generador de vídeo del checkpoint original no están incluidos; para generación hay que usar las builds Omni del mismo autor.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas con los que se entrenó el modelo base.
- Riesgo de alucinación inherente a los modelos generativos; no se publican tasas de error ni evaluaciones de fidelidad factual.
- Sesgos: la model card remite a `BIAS.md` de NVIDIA, incluido sin modificar, pero no se resume su contenido; conviene revisarlo antes de usar en producción.
- Licencia OpenMDW-1.1: es una licencia con condiciones; hay que leer el texto completo (`LICENSE` y `NOTICE`) para confirmar los términos de uso comercial antes de desplegar.
- El modelo no está afiliado a NVIDIA; el mantenimiento y los posibles fallos de la conversión corresponden a NetProjects.
- La cuantización a 6 bits introduce una divergencia media de KL de 0,007 frente al original; en tareas sensibles a tokens exactos conviene usar la build de 8 bits o bf16.
- El preprocesado depende de transformers 5.22.2 o superior y de PyAV para vídeo; versiones distintas pueden alterar el redimensionado y el muestreo de fotogramas.
- No hay información sobre tool calling, agentes multi-paso ni uso en producción a escala; las pruebas publicadas son de paridad y benchmarks acotados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Cosmos3-Edge-mlx-6bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Build de 8 bits: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-8bit
- Build Omni 8 bits (generador de vídeo): https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-8bit
- Build Omni bf16 (generador de vídeo): https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-bf16
- Repositorio de código: https://github.com/internet-projects/cosmos3-edge-mlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
