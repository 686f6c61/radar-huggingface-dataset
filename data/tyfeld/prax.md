# tyfeld/Prax

## Resumen

Prax es un modelo multimodal unificado desarrollado por el usuario tyfeld que aborda cinco tareas generativas de imagen y vídeo en un único pipeline: texto a vídeo, texto a imagen, imagen a vídeo, edición de imagen y edición de vídeo. Genera clips de 121 fotogramas a 832×480 y 24 fps (5 segundos) y se distribuye como un checkpoint conjunto de entrenamiento extremo a extremo (paso 2500) en el repositorio `tyfeld/Prax`, de 20,3 GB.

Su diseño sigue una arquitectura de dos etapas "plan-then-render". Un predictor de plan construido sobre Qwen3.5-4B con una cabeza de flow matching de 16 capas genera un plan visual de 512 dimensiones en un espacio latente nativo de 512; después, un renderizador basado en el DiT de Wan2.2-TI2V-5B y el codificador de texto UMT5-XXL materializa el vídeo o la imagen. El plan de vídeo emplea una disposición dispersa de fotogramas clave 1+2 (198 tokens independientemente de la longitud del clip), lo que desacopla el coste de planificación de la duración.

Es relevante porque unifica generación y edición de vídeo e imagen en un solo modelo con pesos abiertos, evitando mantener pipelines separados para cada tarea. La información pública disponible es escasa: la model card describe arquitectura e inferencia, pero no incluye licencia, idiomas, benchmarks ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas: predictor de plan (Qwen3.5-4B + cabeza flow matching de 16 capas) y renderizador DiT (Wan2.2-TI2V-5B + UMT5-XXL) |
| Parametros totales | No disponible (repo de 20,3 GB con pesos y código; componentes base Qwen3.5-4B y Wan2.2-TI2V-5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de 20,3 GB con código y pesos; se descarga con `hf download`) |

## Arquitectura y entrenamiento

Prax combina dos componentes congelados de terceros con módulos propios entrenados de forma conjunta. El predictor de plan (`prax/models/predictor.py`) parte de Qwen3.5-4B y añade una cabeza de flow matching de 16 capas (`vit_head`) que predice un plan visual de 512 dimensiones en un espacio latente nativo de 512. Para vídeo, el plan sigue una disposición dispersa 1+2 de fotogramas clave con índices `[0, 0, 30, 60, 90, 120]` sobre un clip de 121 fotogramas, lo que produce 3 grupos temporales × 66 tokens espaciales = 198 tokens, independiente de la longitud del clip. En edición, el plan se condiciona sobre el plan del medio fuente mediante un mapa de alineación por token.

El renderizador (`prax/models/renderer.py`) usa el DiT de Wan2.2-TI2V-5B con el codificador de texto UMT5-XXL. El plan predicho se proyecta en claves de atención cruzada con RoPE temporal alineado a los fotogramas clave (`plan_time_rope`) y se muestrea con UniPC multistep con un desplazamiento de flujo dinámico dependiente del número de tokens, `α(N) = clip(1 + 0.65 log₂(N/256), 1, 8)` (aproximadamente 4,62 para un clip de 121 fotogramas a 832×480). Las fuentes de imagen entran como tokens de referencia y las de vídeo mediante una ruta fuente por posición. El checkpoint publicado corresponde al paso 2500 de entrenamiento conjunto extremo a extremo del modelo de 121 fotogramas. No se especifican número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto: 121 fotogramas, 832×480, 24 fps (5 segundos).
- Generación de imagen a partir de texto.
- Generación de vídeo a partir de una imagen de primer fotograma.
- Edición de imagen guiada por instrucción en lenguaje natural.
- Edición de vídeo guiada por instrucción, con ruta fuente por posición.
- Planificación visual explícita mediante un plan latente de 512 dimensiones, con control del muestreo temporal mediante el parámetro `rho` (0,0 maximiza movimiento; 0,3 favorece consistencia y calidad de imagen).
- Guiado de tres ramas en edición: `v = v_u + s_src (v_s − v_u) + s_instr (v_f − v_s)`, con valores por defecto de 1,5 para fuente y 4,0 para instrucción.
- Inferencia por API de Python (`PraxPipeline`) y por línea de comandos (`scripts/generate.py`, `scripts/edit.py`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Generación rápida de clips para prototipado creativo: el pipeline `text_to_video` produce clips de 5 segundos a 832×480 y 24 fps con una sola llamada, útil para previsualizar ideas de guion o storyboards antes de una producción mayor.
- Creación de imágenes de producto o ilustraciones: `text_to_image` con 66 tokens de plan y 20 pasos de renderizado permite generar imágenes fijas coherentes con la misma pila de modelos, sin mantener un pipeline de difusión separado.
- Animación de imágenes fijas: `image_to_video` condiciona el primer fotograma y aplica una instrucción de movimiento ("la cámara hace zoom"), adecuado para animar fotografías, portadas o ilustraciones existentes.
- Edición de imagen por instrucción: `edit_image` transforma una imagen fuente (por ejemplo, a estilo acuarela) con guiado de tres ramas que preserva la estructura de la fuente mediante `s_src = 1,5`.
- Limpieza y retoque de vídeo: `edit_video` permite eliminar subtítulos o elementos no deseados en clips de hasta 121 fotogramas, con una ruta fuente por posición que mantiene la coherencia temporal.
- Investigación en modelos generativos unificados: el código de `prax/models/` (predictor, renderizador, flow matching, shim de Qwen3.5) sirve como base reproducible para estudiar planificación latente y condicionamiento por RoPE temporal en generación de vídeo.
- Generación de material para redes sociales: clips verticales u horizontales de 5 segundos generados por lotes mediante el script de línea de comandos con semillas fijas para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno probado por el autor: Python 3.10, PyTorch 2.6 (CUDA 12.4), transformers 5.15, diffusers 0.39, sobre una única NVIDIA H20 de 96 GB o superior.
- VRAM estimada: no disponible de forma explícita; el autor indica 96 GB+ en H20, por lo que no cabe en GPUs de consumo con la configuración por defecto.
- GPU recomendadas: NVIDIA H20 (96 GB) como referencia probada; GPUs de centro de datos con 80-96 GB de VRAM son el objetivo razonable, aunque no se documentan pruebas en A100 ni H100.
- No se documenta soporte para cuantización ni despliegue en GPUs de consumo (RTX 4090, etc.).
- Opciones de despliegue: pipeline propio de Python (`PraxPipeline.from_pretrained`) y scripts de línea de comandos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los valores por defecto son 20 pasos en el predictor y 20-30 pasos en el renderizador según la tarea.
- Requiere descargar dos modelos base adicionales desde Hugging Face: `Qwen/Qwen3.5-4B` y `Wan-AI/Wan2.2-TI2V-5B-Diffusers`, o bien rutas locales mediante `--qwen_path` y `--wan_path`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prax (tyfeld) | No disponible (base Qwen3.5-4B + Wan2.2-TI2V-5B) | No disponible | T2V, T2I, I2V, edición de imagen y vídeo | No disponible | Hugging Face (`tyfeld/Prax`) |
| Wan2.2-TI2V-5B | 5B (DiT) | No disponible | T2V, I2V | No disponible en la informacion proporcionada | Hugging Face (`Wan-AI/Wan2.2-TI2V-5B-Diffusers`) |
| Qwen3.5-4B | 4B | No disponible | LLM multimodal (componente del predictor) | No disponible en la informacion proporcionada | Hugging Face (`Qwen/Qwen3.5-4B`) |

No se dispone de datos de benchmarks ni de licencias de los modelos comparables en la información proporcionada, por lo que la comparación se limita a componentes y cobertura de tareas.

## Limitaciones y advertencias

- La información pública es muy escasa: no hay licencia declarada, lo que impide confirmar si el uso comercial está permitido.
- No se documentan idiomas soportados; el codificador de texto es UMT5-XXL, pero no se especifica cobertura multilingüe verificada.
- No hay benchmarks publicados, por lo que no se puede evaluar la calidad frente a alternativas.
- El modelo está entrenado para clips de 121 fotogramas a 832×480 y 24 fps; no se documenta comportamiento fuera de esa configuración.
- El despliegue requiere una GPU de 96 GB o superior según las pruebas del autor, lo que excluye GPUs de consumo en la configuración por defecto.
- Depende de dos modelos base externos (`Qwen/Qwen3.5-4B` y `Wan-AI/Wan2.2-TI2V-5B-Diffusers`) cuyas licencias y condiciones deben verificarse por separado.
- Riesgo de alucinación visual y de artefactos temporal en vídeo: no se documentan métricas de fidelidad ni evaluaciones humanas.
- El checkpoint corresponde al paso 2500 de un entrenamiento conjunto; no se especifica si es el estado final o intermedio.
- No se documentan sesgos conocidos.
- Requiere `transformers >= 5.x` para el modelado de Qwen3.5, lo que puede limitar la compatibilidad con entornos existentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tyfeld/Prax
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base de vídeo: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
