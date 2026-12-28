# vanch007/AuK-Base-MLX-8bit

## Resumen

AuK-Base-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo de síntesis y edición de voz tencent/AuK, publicada por el usuario vanch007 para ejecutarse en Apple Silicon a través del repositorio mlx-AuK. El modelo resuelve dos tareas de audio: generación de voz zero-shot a partir de un audio de referencia (clonación de voz) y edición de habla, es decir, modificar un audio existente indicando el cambio mediante texto.

La ficha técnica del transformer es un Flux2Edit de 1,65 GB en el que solo las capas lineales de los bloques del transformer se almacenan en 8 bits (group size 64), mientras que el resto permanece en bf16. El pipeline completo requiere además un VAE BigGAV-Flow en bf16 y el codificador semántico Qwen2.5-Omni-3B-Thinker-bf16 (7,46 GB), por lo que el consumo total de memoria y datos supera ampliamente el tamaño del repositorio.

Su relevancia es de nicho pero concreta: ofrece una vía de inferencia local en Mac para un modelo de voz de Tencent que originalmente no estaba disponible en MLX, con una pérdida de calidad medible frente al bf16 (error de carácter en chino idéntico, 1,84 %, y una diferencia relativa L2 del 1,6 % por paso de transformer). La advertencia de licencia es importante: aunque los pesos de este repositorio son MIT, el pipeline completo incorpora un componente bajo Qwen Research License (no comercial).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Flux2Edit (difusión/flow matching) + VAE BigGAV-Flow; codificador semántico Qwen2.5-Omni-3B-Thinker |
| Parámetros totales | No disponible (pesos del transformer: 1,65 GB en 8 bit/bf16 mixto) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bit (group size 64) en capas lineales de los bloques del transformer; resto en bf16; VAE en bf16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT para los archivos de este repositorio; el codificador semántico Qwen2.5-Omni-3B-Thinker está bajo Qwen Research License (no comercial) |
| Formato de pesos | safetensors (dit.safetensors, vae.safetensors) en formato MLX |
| Librería | mlx |
| Pipeline | text-to-speech (incluye edición de habla) |
| Muestreo recomendado | 32 pasos, CFG 2.0 |
| Tamaño del repositorio | 3,2 GB |

## Arquitectura y entrenamiento

El modelo base tencent/AuK emplea un transformer de tipo Flux2Edit para la parte generativa de audio, acompañado de un VAE BigGAV-Flow que convierte entre representaciones latentes y forma de onda, y de un codificador semántico Qwen2.5-Omni-3B-Thinker que procesa texto y audio de referencia. Esta combinación permite tanto la síntesis de voz condicionada por un audio de referencia (clonación zero-shot) como la edición de habla guiada por instrucciones textuales.

La conversión a MLX se realizó a partir del modelo bf16 de mlx-community/AuK-bf16. Solo las capas lineales dentro de los bloques del transformer se cuantizaron a 8 bits con group size 64; el resto de tensores se mantienen en bf16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El pipeline emplea muestreo con 32 pasos y CFG 2.0.

Cabe destacar que el 27 de noviembre de 2026 se reemplazaron los archivos publicados anteriormente (dit_8bit.safetensors), que eran inutilizables porque el script de cuantización guardó un modelo con inicialización aleatoria y sin bloques de transformer. Cualquier descarga anterior debe eliminarse.

## Capacidades

- Generación de voz zero-shot a partir de un audio de referencia: clonación de la voz del hablante indicado.
- Edición de habla: modificación de un audio existente según instrucciones en texto.
- Soporte de chino e inglés, con detección y manejo de dígitos árabes en texto chino (aunque con errores frecuentes).
- Procesamiento multimodal de entrada: texto más audio de referencia.
- Control de semilla para reproducibilidad y control de duración de la generación (parámetro gen_seconds).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.
- No se documenta modo de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Clonación de voz para doblaje y audiolibros: el modelo genera voz a partir de un audio de referencia de pocos segundos, lo que permite producir locuciones en la voz del usuario sin entrenamiento adicional, pensado para ejecución local en Apple Silicon.
- Edición de grabaciones de voz: permite corregir o modificar fragmentos de un audio existente mediante instrucciones textuales, útil para posproducción de pódcast o vídeo sin regrabar.
- Prototipado de asistentes de voz en Mac: al ejecutarse en MLX sobre Apple Silicon, sirve para validar interfaces de texto a voz en local sin depender de servicios en la nube.
- Investigación en síntesis de voz: el modelo publicado y los scripts de mlx-AuK permiten reproducir experimentos de clonación zero-shot y edición de habla en entornos de investigación (uso restringido por la licencia del codificador semántico).
- Generación de voces para contenido en chino e inglés: el soporte de ambos idiomas permite crear narraciones para mercados bilingües, con la precaución de escribir los números en palabras en chino.
- Evaluación de cuantización en MLX: sirve como caso de estudio para medir el impacto de la cuantización a 8 bits frente a bf16 en modelos de audio (se reportan diferencias de 1,6 % por paso de transformer).
- Pruebas de accesibilidad en aplicaciones macOS: integración de lectura de texto con voces personalizadas mediante la librería mlx y el CLI incluido.

## Benchmarks y rendimiento

Evaluación publicada por el autor con 20 prompts de clonación zero-shot (10 en inglés, 10 en chino) de Seed-TTS-Eval, misma semilla, transcritos con Qwen3-ASR 1.7B:

| Métrica | bf16 | 8 bit |
|---|---|---|
| Word error rate en inglés | 0,00 % | 0,00 % |
| Character error rate en chino | 1,84 % | 1,84 % |
| Real-time factor (un Mac, indicativo) | 5,2 | 3,9 |

Otros datos: un paso de transformer difiere de los pesos fuente en un 1,6 % (L2 relativa). El autor advierte de que veinte clips son una muestra pequeña, que no se compararon la similitud de hablante ni las tareas de edición, y que las cifras de velocidad de la tarjeta anterior no se midieron con este código.

## Requisitos de hardware

- Repositorio del modelo: 3,2 GB en disco; dit.safetensors ocupa 1,65 GB.
- Componente adicional obligatorio: Qwen2.5-Omni-3B-Thinker-bf16 (7,46 GB), que eleva el consumo total de pesos muy por encima del tamaño del repositorio y determina el requisito de memoria.
- Entorno objetivo: Apple Silicon con MLX; no se documentan GPU NVIDIA ni CUDA.
- VRAM/unified memory estimada: no disponible de forma exacta; por el tamaño de los pesos (transformer 1,65 GB, VAE bf16 y codificador de 7,46 GB) se necesita memoria unificada holgada, aunque el autor no publica una cifra concreta.
- Opciones de despliegue: repositorio mlx-AuK (librería mlx); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: real-time factor de 5,2 en bf16 y 3,9 en 8 bit en un Mac no especificado (indicativo y medido con 32 pasos y CFG 2.0).

## Comparativa con modelos similares

| Modelo | Tipo/relación | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/AuK-Base-MLX-8bit | Cuantización 8 bit en MLX de tencent/AuK | No disponible (dit 1,65 GB) | No disponible | MIT en este repo; Qwen Research License en el codificador | Hugging Face, WhatsApp MLX |
| tencent/AuK | Modelo base original | No disponible | No disponible | No disponible | Hugging Face |
| mlx-community/AuK-bf16 | Conversión bf16 de referencia en MLX | No disponible | No disponible | No disponible | Hugging Face |
| Qwen2.5-Omni-3B-Thinker | Codificador semántico requerido por el pipeline | 3B | No disponible | Qwen Research License (no comercial) | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables de clonación de voz con datos cuantitativos para una comparativa de rendimiento directa.

## Limitaciones y advertencias

- Estado anterior defectuoso: los archivos dit_8bit.safetensors publicados antes del 27 de noviembre de 2026 eran inutilizables (modelo inicializado aleatoriamente, sin bloques de transformer). Es necesario descargar la versión actual.
- Restricción de licencia: aunque los archivos de este repositorio son MIT, el pipeline requiere Qwen2.5-Omni-3B-Thinker, bajo Qwen Research License (no comercial), por lo que el uso completo queda limitado a investigación.
- Idiomas limitados a chino e inglés; no se documenta soporte para castellano.
- Los dígitos árabes dentro de texto en chino se leen mal a menudo; conviene escribir los números con letras.
- Evaluación muy reducida: 20 prompts, sin comparación de similitud de hablante ni de las tareas de edición; la diferencia frente a bf16 es de 1,6 % de L2 relativa por paso.
- Riesgo de alucinación y artefactos de voz no cuantificado en la información disponible.
- No se documentan sesgos conocidos ni restricciones específicas de uso responsable más allá de la licencia.
- Requiere Apple Silicon; no hay soporte documentado para otros aceleradores.
- Las cifras de real-time factor son indicativas y proceden de un único Mac no especificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/AuK-Base-MLX-8bit
- Repositorio de código: https://github.com/vanch007/mlx-AuK
- Modelo base: https://huggingface.co/tencent/AuK
- Conversión bf16 en MLX: https://huggingface.co/mlx-community/AuK-bf16
- Codificador semántico requerido: https://huggingface.co/mlx-community/Qwen2.5-Omni-3B-Thinker-bf16
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
