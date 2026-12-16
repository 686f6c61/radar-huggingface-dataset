# NoizAI/AuraWorld

## Resumen

AuraWorld es un conjunto de adaptadores LoRA (rango 128) publicados por NoizAI en colaboración con la Hong Kong University of Science and Technology y la Shanghai Film Academy. Los adaptadores se aplican sobre el transformer MiniMax-H3 Ref2VA en precisión BF16 (distribuido a través de Comfy-Org/MiniMax-H3) para convertir una única imagen de referencia en un mundo 3D ejecutable: un agente planifica movimientos de cámara e interacciones, renderiza animaciones proxy que ilustran cómo debe desarrollarse cada tarea y compara los vídeos generados con esas animaciones para revisar prompts y referencias cuando un clip falla una acción.

El proyecto se presenta como un "agent harness" para la evolución automática de código a mundo ("self-evolving code to world"): los pares aceptados entrenan un LoRA específico para ese mundo y el renderizador adaptado genera nuevos ejemplos para las tareas que aún resultan difíciles. Se publican cuatro checkpoints, uno por mundo de demostración (Open Plan Living Area, Cloud Café, Rust Landing Site y Glacial Harbor), con un ejemplo de inferencia que produce un vídeo de ocho segundos en GPU NVIDIA.

Es relevante ahora porque propone un bucle de auto-mejora cerrado sobre un modelo de generación de vídeo condicionado por referencia, con adaptadores de bajo rango que permiten especializar el renderizador por escenario sin reentrenar el transformer base. El repositorio ocupa 4,8 GB y la licencia es la MiniMax H3 Community License Agreement, con restricciones territoriales y política de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 128 sobre transformer MiniMax-H3 Ref2VA (difusión vídeo+audio condicionada por referencia) |
| Parametros totales | No disponible (el LoRA es un adaptador; el transformer base MiniMax-H3 Ref2VA BF16 no declara su número de parámetros en la información disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints publicados son safetensors; el transformer base se distribuye en BF16, el VAE de vídeo en FP16 y el VAE de audio en FP32) |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (código fuente de AuraWorld bajo MIT) |
| Formato de pesos | safetensors (LoRA); el modelo base usa safetensors para transformer, text encoder y VAE |

## Arquitectura y entrenamiento

AuraWorld no es un modelo autónomo, sino un harness de agentes que orquesta un pipeline de generación de vídeo. El componente generativo es el transformer MiniMax-H3 Ref2VA en BF16, acompañado de un text encoder Qwen3-VL-32B-Instruct (BF16), un VAE de vídeo FP16 y un VAE de audio FP32. Sobre ese transformer se aplican adaptadores LoRA de rango 128, uno por mundo, que especializan el renderizador para un escenario concreto.

El entrenamiento es iterativo y auto-evolutivo: un agente planifica movimientos de cámara e interacciones, renderiza animaciones proxy simples que muestran cómo debería desarrollarse cada tarea, genera vídeos con el modelo y los compara con las animaciones proxy. Cuando un clip no ejecuta la acción esperada, el agente revisa prompts y referencias; los pares aceptados (prompt/referencia y vídeo resultante) se usan para entrenar el LoRA de ese mundo. El renderizador adaptado genera después nuevos ejemplos para las tareas que aún le resultan difíciles, cerrando el bucle. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de vídeo condicionada por una única imagen de referencia (Ref2VA: referencia a vídeo y audio).
- Generación de audio asociada al vídeo mediante el VAE de audio de MiniMax-H3.
- Planificación de trayectorias de cámara e interacciones por parte de un agente.
- Renderizado de animaciones proxy para verificar visualmente el desarrollo esperado de una tarea.
- Bucle de auto-mejora: comparación de vídeos generados con animaciones proxy, revisión de prompts y referencias, y entrenamiento de LoRA con los pares aceptados.
- Especialización por mundo mediante adaptadores LoRA independientes (cuatro checkpoints publicados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Prototipado rápido de escenarios 3D interactivos: a partir de una imagen de referencia de una estancia o paisaje, el harness genera un vídeo de ocho segundos con movimiento de cámara coherente, útil para validar la dirección de arte antes de construir el entorno real.
- Generación de vídeo con audio sincronizado para demostraciones de producto: el pipeline Ref2VA produce vídeo y audio en una sola pasada, lo que permite crear clips de presentación de espacios (por ejemplo, el ejemplo Cloud Café) sin postproducción de sonido.
- Investigación en world models: el bucle de auto-mejora con animaciones proxy como referencia de supervisión ofrece un marco reproducible para estudiar cómo un agente corrige prompts y referencias cuando el vídeo generado no cumple la acción solicitada.
- Especialización de renderizadores por dominio: entrenar un LoRA de rango 128 para un escenario concreto (vivienda, cafetería, paisaje) y reutilizar el transformer base para otros mundos, reduciendo el coste frente a fine-tuning completo.
- Evaluación cualitativa de modelos de vídeo: comparar la trayectoria de cámara del vídeo generado con el proxy de referencia (`assets/proxies/cloud-cafe.mp4`) y la apariencia con la imagen de referencia (`assets/references/cloud-cafe.png`) proporciona un protocolo de inspección visual reproducible.
- Automatización de tareas de renderizado en pipelines de CI: el script `scripts/render_example.py` permite lanzar renders de ejemplo desde línea de comandos en GPU NVIDIA, integrable en flujos de verificación de regresiones visuales.
- Docencia y divulgación: los cuatro mundos de demostración con checkpoints separados facilitan explicar conceptos de LoRA, difusión condicionada por referencia y agentes de planificación sobre un caso concreto y acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio de adaptadores ocupa 4,8 GB; el transformer base MiniMax-H3 Ref2VA se distribuye en BF16, el text encoder Qwen3-VL-32B-Instruct en BF16 y los VAE en FP16 y FP32, por lo que el requisito conjunto de memoria es sustancialmente mayor que el de los LoRA.
- GPU recomendadas: no disponible. La model card indica que el ejemplo de inferencia se ejecuta en una GPU NVIDIA, sin especificar modelo.
- Cabe en GPU de consumo: no disponible. No se confirma compatibilidad con GPUs de consumo en la información proporcionada.
- Opciones de despliegue: el flujo documentado usa `hf download` para obtener los pesos y `python scripts/render_example.py <mundo>` desde el repositorio de AuraWorld. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AuraWorld (NoizAI) | LoRA rango 128 sobre MiniMax-H3 Ref2VA | No disponible | No disponible | Sin benchmarks publicados | MiniMax H3 Community License Agreement | Hugging Face (NoizAI/AuraWorld) y GitHub (NoizAI/AuraWorld) |
| MiniMax-H3 Ref2VA (Comfy-Org/MiniMax-H3) | Transformer de difusión vídeo+audio condicionado por referencia | No disponible | No disponible | No disponible | MiniMax H3 Community License Agreement | Hugging Face (Comfy-Org/MiniMax-H3) |
| Qwen3-VL-32B-Instruct | Modelo de lenguaje y visión usado como text encoder | 32B | No disponible | No disponible | No disponible | Hugging Face (Qwen/Qwen3-VL-32B-Instruct) |

No se dispone de datos de benchmarks ni de parámetros del transformer base en la información proporcionada, por lo que la comparativa se limita a tipo de modelo, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible de forma explícita; el propio diseño del harness asume que el modelo puede fallar acciones solicitadas y necesita revisión de prompts y referencias.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: los cuatro LoRA están sujetos a la MiniMax H3 Community License Agreement, que incluye restricciones territoriales y una política de uso aceptable (Exhibit A); es obligatorio revisar ambos apartados antes de cualquier uso comercial o distribución. El código fuente de AuraWorld se publica bajo MIT, pero la licencia de los pesos es distinta.
- Los checkpoints son adaptadores específicos para cuatro mundos de demostración; no se garantiza su generalización a escenarios fuera de esos dominios.
- El ejemplo de inferencia genera un vídeo de ocho segundos; no se documentan duraciones mayores ni resolución en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-16, lo que indica un lanzamiento muy reciente sin validación comunitaria extensa.
- El paper asociado figura como "arXiv coming soon"; no hay publicación revisada por pares disponible.
- No se especifican requisitos de VRAM ni GPUs validadas, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NoizAI/AuraWorld
- Modelo base en Hugging Face: https://huggingface.co/Comfy-Org/MiniMax-H3
- Repositorio GitHub: https://github.com/NoizAI/AuraWorld
- Página del proyecto: https://auraworld-project.github.io/
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Text encoder Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: arXiv "coming soon" (sin enlace disponible)
