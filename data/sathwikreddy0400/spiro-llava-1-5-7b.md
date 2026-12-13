# sathwikreddy0400/SPIRO-LLaVA-1.5-7B

## Resumen

SPIRO-LLaVA-1.5-7B es un adaptador LoRA sobre el modelo vision-lenguaje LLaVA-1.5-7B, desarrollado por Sathwik Reddy y colaboradores, que aplica una técnica de aprendizaje por refuerzo (RL) guiada por sondas (probes) para reducir la alucinación en la descripción detallada de imágenes. El adaptador se entrena con el método SPIRO, presentado en el artículo *Probe-Guided Reinforcement Learning for Vision-Language Models*, y su principal innovación es que la señal de recompensa del RL proviene exclusivamente de pequeñas cabezas MLP entrenadas sobre los estados ocultos del modelo base congelado, sin necesidad de un modelo juez, un detector de objetos ni anotaciones de referencia durante la fase de RL.

El modelo base LLaVA-1.5-7B es un transformer multimodal de 7 mil millones de parámetros que combina un codificador visual (CLIP ViT-L/14) con el modelo de lenguaje Vicuna-7B, y está diseñado para tareas de imagen-a-texto. El adaptador LoRA modifica únicamente las proyecciones de query, key, value y output del modelo de lenguaje (rango 16, alpha 32), dejando intacto el codificador visual. El repositorio incluye además el checkpoint de recompensa (`reward_probe.pt`) utilizado durante el entrenamiento.

La relevancia de este modelo radica en su enfoque de alineación eficiente: demuestra que es posible reducir la alucinación en modelos vision-lenguaje mediante RL con recompensas derivadas de sondas internas, lo que abarata considerablemente el coste de alineación frente a métodos que dependen de modelos juez de gran tamaño. El adaptador está pensado para inglés y para la tarea específica de descripción detallada de imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLaVA-1.5: CLIP ViT-L/14 + Vicuna-7B) con adaptador LoRA |
| Parámetros totales | 7B (modelo base); adaptador LoRA de rango 16 sobre proyecciones q, k, v y o |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; el base admite cuantización estándar de transformers) |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + `reward_probe.pt` (checkpoint de recompensa) |

## Arquitectura y entrenamiento

El modelo base LLaVA-1.5-7B es un transformer multimodal que proyecta las características visuales de un codificador CLIP ViT-L/14 al espacio de embeddings del modelo de lenguaje Vicuna-7B. El adaptador SPIRO es un LoRA de rango 16 y alpha 32 aplicado a las proyecciones de query, key, value y output del modelo de lenguaje; el codificador visual permanece congelado. El repositorio incluye también `reward_probe.pt`, que contiene las sondas de claim, objeto y alucinación (cabezas MLP sobre la capa 24), su calibración y los parámetros de recompensa.

El entrenamiento con RL se realiza mediante GRPO (TRL 0.29, 300 pasos). Cada paso procesa 4 imágenes y muestrea 8 descripciones por imagen (temperatura 1.0, top-p 0.95), con un presupuesto de 200 tokens por completion, tasa de aprendizaje 2e-5 y coeficiente KL de 0.04. Cada ejecución ve 1.200 imágenes sin etiquetar de COCO train2014 y usa semilla 42. La recompensa se calcula a partir de tres sondas MLP entrenadas offline sobre 8.000 descripciones muestreadas del modelo base para 1.000 imágenes de COCO train2014: la sonda de claim (si el span nombra por primera vez una categoría de objeto COCO), la sonda de objeto (si ese objeto está ausente en la imagen, con etiquetas de las anotaciones COCO) y la sonda de alucinación (si un juez GPT-5.1 marcó el span como alucinado). La fórmula de recompensa combina estos términos con parámetros τ = 0.1, θ = 0.5, λ = 0.1 y τ_r = 0.35, y compara cada descripción solo con las demás muestreadas para la misma imagen, todas recortadas a la misma longitud.

## Capacidades

- Generación de descripciones detalladas de imágenes en inglés, con reducción de alucinaciones respecto al modelo base.
- Comprensión imagen-texto (image-text-to-text) mediante el pipeline de LLaVA-1.5.
- Razonamiento visual básico heredado del modelo base LLaVA-1.5-7B.
- No soporta tool calling ni function calling de forma nativa (no documentado).
- No está diseñado específicamente para agentes ni razonamiento multi-paso (no documentado).
- Capacidades multilingües limitadas al inglés (entrenado y evaluado solo en inglés).
- Capacidad especial: reducción de alucinación en descripciones detalladas mediante alineación con RL guiada por sondas.

## Casos de uso

- Descripción automática de imágenes para accesibilidad: el adaptador genera descripciones detalladas en inglés con menor tasa de objetos inexistentes, adecuado para alt-text de imágenes en sitios web y aplicaciones.
- Etiquetado y catalogación de imágenes en comercio electrónico: permite generar descripciones de producto a partir de fotos reduciendo la mención de atributos u objetos ausentes, lo que mejora la calidad del catálogo.
- Moderación y verificación de contenido visual: la reducción de alucinaciones ayuda a que las descripciones automáticas de imágenes sean más fieles al contenido real, útil en pipelines de revisión.
- Generación de metadatos para bases de datos de imágenes: el modelo produce descripciones detalladas que pueden indexarse para búsqueda semántica, con menor riesgo de introducir objetos falsos en los metadatos.
- Investigación en alineación de modelos vision-lenguaje: el adaptador y el checkpoint de recompensa permiten reproducir y extender el método SPIRO para estudiar RL con recompensas internas.
- Asistencia a personas con discapacidad visual: descripción de escenas en inglés con menor probabilidad de alucinar objetos, aunque con las limitaciones propias de un modelo de 7B.
- Prototipado de sistemas imagen-a-texto en investigación: al ser un adaptador LoRA ligero (0,1 GB), se puede cargar sobre el base para experimentar con bajo coste de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base LLaVA-1.5-7B en bfloat16 requiere aproximadamente 14-16 GB de VRAM; el adaptador LoRA añade una sobrecarga mínima (repo de 0,1 GB).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización del modelo base (no documentada para este adaptador).
- Opciones de despliegue: transformers + PEFT (probado con `transformers==5.5.0` y `peft==0.18.1`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPIRO-LLaVA-1.5-7B | 7B + LoRA r16 | No disponible | RL guiada por sondas para reducir alucinación | Llama 2 Community | Hugging Face (42 descargas) |
| LLaVA-1.5-7B (base) | 7B | No disponible | Modelo vision-lenguaje estándar | Llama 2 Community | Hugging Face |
| LLaVA-1.6 (NeXT) 7B | 7B | No disponible | Mejora de resolución y datos | Llama 2 Community | Hugging Face |

La comparación directa con benchmarks no está disponible en la información proporcionada. El adaptador se distingue del base por su objetivo específico de reducción de alucinación mediante RL, no por mejoras generales de capacidad.

## Limitaciones y advertencias

- El adaptador reduce las alucinaciones en descripciones detalladas, pero no las elimina por completo.
- Entrenado y evaluado únicamente en inglés y para la tarea de descripción de imágenes; no se garantiza su comportamiento en otros idiomas o tareas.
- El prompt de entrenamiento y evaluación es específico: "Describe this image in detail."; otros prompts pueden degradar el comportamiento.
- Riesgo de sesgos heredados del modelo base LLaVA-1.5-7B y de los datos COCO.
- La licencia Llama 2 Community License impone restricciones para uso comercial (requiere cumplir sus términos, incluida la política de uso aceptable).
- El adaptador depende del modelo base `llava-hf/llava-1.5-7b-hf`; no es un modelo autónomo.
- No se documentan resultados de benchmarks ni evaluaciones independientes en la información disponible.
- El checkpoint de recompensa (`reward_probe.pt`) requiere el código del repositorio para cargarse.

## Enlaces

- Hugging Face: https://huggingface.co/sathwikreddy0400/SPIRO-LLaVA-1.5-7B
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Código del método SPIRO: https://github.com/vishnusathwikreddy/SPIRO
- Artículo (arXiv preprint): *Probe-Guided Reinforcement Learning for Vision-Language Models*, Reddy et al., 2026 (sin enlace directo disponible en la información proporcionada)
