# VisualInference/Molmo3-8B-MLX-8bit

## Resumen

Molmo3-8B es un modelo de visión-lenguaje (VLM) desarrollado por el Allen Institute for AI (Ai2), especializado en comprensión espacial y 3D, y en tareas de grounding como señalar objetos (pointing), generar máscaras de segmentación, mapas de profundidad y cajas 3D. Está construido sobre el decodificador de lenguaje Qwen3-8B y el codificador visual SigLIP 2, ambos bajo licencia Apache 2.0, y cuenta con 8.695 millones de parámetros totales.

Esta ficha concreta, publicada por VisualInference, es una cuantización de 8 bits del modelo original de Ai2 en formato MLX, pensada para ejecutarse en Apple Silicon mediante la librería mlx-vlm. El repositorio ocupa 10,3 GB y los pesos cuantizados pesan 9,6 GiB, lo que permite ejecutar el modelo en Macs con 16 GB de memoria unificada (24 GB para mayor comodidad).

La relevancia de esta build radica en que traslada un VLM de grounding espacial de 8B al ecosistema local de Apple, con velocidades de decodificación de 22,1 tokens por segundo medidas en un Mac mini con M4 Pro. La cuantización solo afecta a las capas lineales y a la cabeza de salida del decodificador; el codificador visual, el conector y las cabezas de pointing y segmentación permanecen en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (decodificador Qwen3-8B + codificador visual SigLIP 2) con cabezas de grounding, pointing y segmentación |
| Parametros totales | 8.695.178.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (capas lineales del decodificador y cabeza de salida); resto en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería mlx-vlm) |

## Arquitectura y entrenamiento

Molmo3-8B combina un codificador visual SigLIP 2 con un decodificador de lenguaje Qwen3-8B. Sobre esa base, Ai2 añade cabezas específicas para tareas espaciales: pointing (coordenadas de puntos sobre objetos), segmentación (máscaras en formato COCO RLE), profundidad, normales y cajas 3D. Esta build MLX cuantiza a 8 bits las capas lineales del decodificador y la cabeza de salida con group size 64, mientras que el codificador de imagen, el conector y las cabezas de pointing y segmentación se mantienen en bf16, siguiendo el diseño del port de Molmo3 en mlx-vlm.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del autor de la cuantización remite a la card original de allenai/Molmo3-8B para esos datos. El soporte de Molmo3 se incorporó a mlx-vlm en la versión 0.8.3 (pull request 2902). El port no admite chunked prefill, reutilización de prefix-cache, decodificación especulativa ni cuantización de KV-cache para este modelo.

## Capacidades

- Generación de texto e imagen-a-texto conversacional.
- Razonamiento multi-paso: la prueba de humo incluye un problema verbal resuelto paso a paso.
- Generación de código: produce funciones Python correctas en la prueba de humo.
- Grounding espacial: pointing con coordenadas de puntos sobre objetos de la imagen.
- Segmentación de objetos: devuelve máscaras en formato COCO RLE.
- Comprensión 3D: profundidad, normales y cajas 3D (decodificadas por el mismo procesador, aunque no verificadas en esta build).
- Capacidades multilingües limitadas: el modelo está etiquetado solo para inglés, aunque en la prueba de humo tradujo frases al español y al chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado explícitamente en la información disponible.

## Casos de uso

- Análisis de imágenes con localización de objetos: usar la cabeza de pointing para obtener coordenadas de elementos concretos en una fotografía, útil en inspección visual o control de calidad.
- Segmentación automática en pipelines de visión: generar máscaras COCO RLE de objetos identificados para tareas de anotación, recorte o edición de imagen.
- Asistencia en robótica o navegación: la comprensión espacial y las cajas 3D permiten estimar posiciones y relaciones entre objetos en escenas reales.
- Prototipado local en Mac: ejecutar un VLM de 8B en un Mac con 16-24 GB de memoria sin depender de la nube, adecuado para desarrollo y experimentación.
- Descripción y respuesta sobre imágenes en aplicaciones de accesibilidad: generar descripciones detalladas de contenido visual con texto y formas.
- Análisis documental con OCR implícito: la prueba de humo muestra lectura de texto en imagen ("MLX 42"), útil para extraer información de capturas o documentos escaneados.
- Educación e investigación: el modelo está pensado para uso académico y educativo según las directrices de Ai2, y su licencia Apache 2.0 facilita la experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de velocidad y memoria de esta build:

| Build | Pesos | Bits por peso | Mac mínimo | Velocidad de decodificación | Memoria pico (prueba de humo) |
|---|---|---|---|---|---|
| Original (fp32) | 32,4 GiB (16,2 GiB en bf16) | 32 | 24 GB en bf16 | no ejecutado aquí | no disponible |
| 4bit | 6,1 GiB | 5,99 | 16 GB (12 GB justo) | 33,7 tok/s | 8,0 GiB |
| 8bit (esta build) | 9,6 GiB | 9,47 | 16 GB (24 GB cómodo) | 22,1 tok/s | 11,5 GiB |

Medido en un Mac mini (M4 Pro, 48 GB), decodificación greedy, mlx-vlm 0.8.3. La pérdida retenida frente al original y las comprobaciones de tareas están pendientes según el autor.

## Requisitos de hardware

- Memoria: 9,6 GiB de pesos; memoria pico medida de 11,5 GiB en la prueba de humo.
- Mac mínimo: 16 GB de memoria unificada (24 GB para mayor comodidad).
- GPU: Apple Silicon (M-series); las pruebas se realizaron en un M4 Pro con 48 GB.
- No está pensado para GPU NVIDIA ni CUDA; el formato es MLX.
- Opciones de despliegue: mlx-vlm >= 0.8.3, con CLI `mlx_vlm.generate` o API Python `mlx_vlm.load` y `generate`.
- Velocidad: 22,1 tokens/s en decodificación greedy en M4 Pro.
- Limitaciones del port: sin chunked prefill, sin reutilización de prefix-cache, sin decodificación especulativa ni cuantización de KV-cache.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-8B-MLX-8bit (esta build) | 8,7B | no disponible | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Molmo3-8B-MLX-4bit | 8,7B | no disponible | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Molmo3-8B (original Ai2) | 8,7B | no disponible | fp32/bf16 | Apache 2.0 | Hugging Face |
| Molmo3-4B-MLX-4bit | 4B (aprox.) | no disponible | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para contrastar con otros VLM de tamaño similar.

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado solo para inglés; el multilingüismo observado en la prueba de humo no está garantizado.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero al entrenarse con datasets de terceros puede heredar sesgos de esos datos.
- Alucinación: riesgo inherente a los VLM; las descripciones o respuestas sobre imágenes pueden contener errores no verificados.
- Licencia: Apache 2.0, pero Ai2 advierte que el modelo se entrenó con datasets de terceros, algunos solo para uso académico y no comercial, y está destinado a investigación y educación según sus Responsible Use Guidelines. Conviene revisar la card original antes de usos comerciales.
- Port MLX: no soporta chunked prefill, prefix-cache, decodificación especulativa ni cuantización de KV-cache; las salidas 3D (profundidad, normales, cajas 3D) no fueron verificadas en esta build.
- Caché: es necesario usar una caché nueva para cada prompt multimodal.
- Rendimiento: las métricas de velocidad y memoria provienen de una única máquina (M4 Pro); pueden variar en otros equipos.
- Pérdida retenida y comprobaciones de tareas pendientes según el autor, por lo que la fidelidad frente al original no está cuantificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Molmo3-8B-MLX-8bit
- Modelo base original: https://huggingface.co/allenai/Molmo3-8B
- Build 4bit: https://huggingface.co/VisualInference/Molmo3-8B-MLX-4bit
- Build 4B 4bit: https://huggingface.co/VisualInference/Molmo3-4B-MLX-4bit
- Librería mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
