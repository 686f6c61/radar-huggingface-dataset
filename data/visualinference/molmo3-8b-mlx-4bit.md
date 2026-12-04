# VisualInference/Molmo3-8B-MLX-4bit

## Resumen

Molmo3-8B es un modelo de visión-lenguaje (VLM) desarrollado por el Allen Institute for AI (Ai2), construido sobre el decodificador de lenguaje Qwen3-8B y el codificador visual SigLIP 2, ambos bajo licencia Apache 2.0. Su especialidad es la comprensión espacial y 3D: además de describir imágenes, es capaz de señalar objetos con coordenadas (pointing), generar máscaras de segmentación en formato COCO RLE y producir salidas tridimensionales como mapas de profundidad, normales y cajas 3D.

La ficha que nos ocupa, VisualInference/Molmo3-8B-MLX-4bit, no es el modelo original sino una cuantización a 4 bits en formato MLX, pensada para ejecutarse en Apple Silicon mediante la librería mlx-vlm. El build reduce los pesos de los 32,4 GiB del checkpoint original en fp32 (16,2 GiB en bf16) a 6,1 GiB, lo que permite su despliegue en Macs con 16 GB de memoria unificada. El decodificador se cuantiza a 4 bits con tamaño de grupo 64, mientras que el codificador de imagen, el conector y las cabezas de pointing y segmentación permanecen en bf16.

El interés de esta versión es práctico: lleva un VLM de grounding espacial de 8.695 millones de parámetros al terreno del hardware de consumo de Apple, con una velocidad de decodificación de 33,7 tokens por segundo y un pico de memoria de 8,0 GiB en pruebas de humo. No obstante, el soporte está limitado a inglés, no dispone de benchmarks publicados para esta cuantización concreta y depende de una versión reciente de mlx-vlm (0.8.3 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: decodificador Qwen3-8B + codificador visual SigLIP 2, con cabezas de grounding, pointing y segmentación |
| Parametros totales | 8.695.178.240 (8,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (grupo 64) en capas lineales del decodificador y cabeza de salida; bf16 en codificador de imagen, conector y cabezas de grounding |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6,1 GiB |

## Arquitectura y entrenamiento

El modelo base Molmo3-8B combina un decodificador de lenguaje Qwen3-8B con un codificador visual SigLIP 2, ambos componentes de código abierto bajo Apache 2.0. Sobre esa base, Ai2 añade cabezas específicas para tareas espaciales: pointing (coordenadas de objetos), segmentación (máscaras COCO RLE), profundidad, normales de superficie y cajas 3D. El pipeline declarado es image-text-to-text.

Esta ficha concreta es una cuantización, no un reentrenamiento. El autor aplica cuantización de 4 bits con grupo de 64 a las capas lineales del decodificador y a la cabeza de salida, y mantiene el codificador de imagen, el conector y las cabezas de pointing y segmentación en bf16, siguiendo el diseño del port de Molmo3 en mlx-vlm. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card remite a la ficha de allenai/Molmo3-8B para esos detalles.

## Capacidades

- Generación de texto conversacional e instructivo en inglés.
- Razonamiento multi-paso: resuelve problemas verbales aritméticos mostrando el cálculo intermedio.
- Generación de código: produce funciones completas (por ejemplo, fusión de intervalos) en formato Python.
- Comprensión de imágenes: descripción de contenido visual, incluyendo texto y formas geométricas.
- Grounding espacial: pointing con coordenadas precisas de objetos en la imagen.
- Segmentación: devuelve máscaras en formato COCO RLE para objetos indicados.
- Salidas 3D: profundidad, normales y cajas 3D (soportadas por el procesador, aunque no verificadas en este build).
- Capacidad multilingüe limitada: en pruebas de humo genera texto en español y chino, pero el modelo está declarado solo para inglés.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistencia visual en escritorio para usuarios de Mac: el build de 6,1 GiB cabe en un Mac de 16 GB y permite describir imágenes localmente sin conexión, útil para privacidad de datos.
- Anotación semiautomática de datasets: el pointing y la segmentación con máscaras COCO RLE aceleran el etiquetado de objetos en imágenes para entrenar otros modelos.
- Robótica e interacción física: las coordenadas de pointing y las cajas 3D permiten localizar objetos para tareas de manipulación o navegación asistida.
- Análisis de documentos e interfaces: la descripción de texto y formas en imágenes sirve para extraer estructura de capturas de pantalla o diagramas.
- Prototipado de investigación en visión espacial: al ser Apache 2.0 y ejecutable en hardware de consumo, facilita experimentos académicos sin clúster de GPU.
- Educación y demostraciones: el razonamiento aritmético paso a paso y la generación de código lo hacen adecuado para entornos de enseñanza en local.
- Verificación de calidad visual en pipelines ligeros: la velocidad de 33,7 tok/s permite integrar descripciones automáticas en flujos de revisión de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la pérdida en held-out frente al modelo original y las comprobaciones de tareas están pendientes ("coming") y que no se reclaman otras cifras.

Los únicos datos medidos son de rendimiento de inferencia en un Mac mini (M4 Pro, 48 GB), decodificación greedy con mlx-vlm 0.8.3:

| Build | Pesos | Bits por peso | Mac mínimo | Velocidad de decodificación | Memoria pico |
|---|---|---|---|---|---|
| Original (fp32) | 32,4 GiB (16,2 GiB en bf16) | 32 | 24 GB en bf16 | no ejecutado | no disponible |
| 4 bits (esta ficha) | 6,1 GiB | 5,99 | 16 GB (12 GB ajustado) | 33,7 tok/s | 8,0 GiB |
| 8 bits | 9,6 GiB | 9,47 | 16 GB (24 GB cómodo) | 22,1 tok/s | 11,5 GiB |

## Requisitos de hardware

- VRAM/memoria unificada: 8,0 GiB de pico en pruebas de humo; el autor indica que funciona en Macs de 16 GB y de forma ajustada en 12 GB.
- GPU recomendadas: Apple Silicon (probado en M4 Pro con 48 GB); no se documenta soporte para GPU NVIDIA en este formato MLX.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 16 GB o superior; no aplica a GPU dedicadas por el formato MLX.
- Opciones de despliegue: mlx-vlm 0.8.3 o superior (requerido para soporte de Molmo3); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33,7 tok/s en decodificación greedy sobre M4 Pro; el port no soporta chunked prefill, reutilización de prefix-cache, decodificación especulativa ni cuantización de KV-cache.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-8B-MLX-4bit (esta ficha) | 8,7 mil millones | no disponible | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Molmo3-8B-MLX-8bit | 8,7 mil millones | no disponible | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Molmo3-4B-MLX-4bit | no disponible (modelo menor) | no disponible | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| allenai/Molmo3-8B (original) | 8,7 mil millones | no disponible | safetensors fp32/bf16 | Apache 2.0 | Hugging Face |

La comparación se limita a la familia Molmo3 porque la información proporcionada no incluye datos de benchmarks ni de otros modelos de la misma categoría que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El modelo está declarado solo para inglés; las pruebas multilingües son anecdóticas y no garantizan calidad en otros idiomas.
- La cuantización a 4 bits puede degradar la precisión en tareas de grounding y segmentación; el autor no ha publicado pérdida en held-out ni verificaciones de tareas para este build.
- Las salidas 3D (profundidad, normales, cajas 3D) se decodifican con el procesador pero no fueron comprobadas en este repositorio.
- El port de mlx-vlm no soporta chunked prefill, reutilización de prefix-cache, decodificación especulativa ni cuantización de KV-cache, lo que limita el rendimiento en cargas largas.
- Es necesario usar una caché nueva para cada prompt multimodal; reutilizarla produce resultados incorrectos.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en descripciones de imágenes ambiguas o de baja resolución.
- Aunque la licencia es Apache 2.0, Ai2 advierte que el modelo se entrenó con datasets de terceros, algunos solo para investigación académica y no comercial, y que su uso previsto es investigación y educación bajo sus Responsible Use Guidelines; conviene revisar la ficha original antes de un uso comercial.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no es adecuado para pipelines de automatización que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Molmo3-8B-MLX-4bit
- Modelo base: https://huggingface.co/allenai/Molmo3-8B
- Build de 8 bits: https://huggingface.co/VisualInference/Molmo3-8B-MLX-8bit
- Build de 4 bits del modelo menor: https://huggingface.co/VisualInference/Molmo3-4B-MLX-4bit
- Librería mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
