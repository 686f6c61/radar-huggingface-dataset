# yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v1

## Resumen

CRISP-Qwen3-4B-Mildly-Bad-v1 es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won en Hugging Face. Forma parte del método CRISP (Contrastive Rewards from Instruction-Steered Policies), presentado en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491), aceptado en ICLR 2027. El modelo se entrena mediante destilación de conocimiento contrastiva: un profesor "moderadamente malo" (Qwen3-14B con un prompt matemático negativo y un ejemplo one-shot que resuelve correctamente pero elige la respuesta equivocada) actúa como referencia negativa frente a un profesor Qwen3-14B estándar.

El objetivo es mejorar el razonamiento matemático de un estudiante de 4B parámetros mediante señales de recompensa contrastivas más informativas que las de un profesor débil o uno excesivamente fuerte. El entrenamiento se realiza sobre el split matemático de OpenThoughts (30k ejemplos) durante 50 pasos con un coeficiente KL β = 0,05. El checkpoint principal corresponde al paso 50, con una precisión media Accuracy@12 del 40,18 % en una batería de benchmarks matemáticos (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre).

Es relevante ahora porque propone una receta de destilación alternativa que no requiere profesores de mayor tamaño ni RLHF completo, y porque publica checkpoints intermedios (cada 10 pasos) que permiten reproducir el análisis de ablaciones del artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B, un transformer decoder-only denso de aproximadamente 4,02B parámetros. El ajuste fino se realiza con destilación de conocimiento contrastiva (CRISP): se compara la política del estudiante frente a dos referencias derivadas de Qwen3-14B, una con el prompt matemático estándar y otra con un prompt negativamente dirigido ("negatively steered") que incluye un ejemplo one-shot que resuelve el problema correctamente pero selecciona la respuesta equivocada (Figura 15 del artículo). La señal de recompensa contrastiva empuja al estudiante a preferir el comportamiento del profesor estándar frente al del profesor "moderadamente malo".

El conjunto de entrenamiento es el split matemático de OpenThoughts (yunjae-won/openthoughts_math_30k_opsd_split, 30.000 ejemplos). Se entrenan 50 pasos con coeficiente KL β = 0,05. El autor publica checkpoints cada 10 pasos (step-10 a step-50); la rama `main` apunta a step-50, que es el checkpoint reportado en la Tabla 8 del artículo. No se especifica en la información disponible si hubo fases adicionales de RLHF, DPO o SFT posterior.

## Capacidades

- Generación de texto conversacional en inglés (idiomas no confirmados en la model card).
- Razonamiento matemático de varios pasos, entrenado específicamente sobre problemas de competición (AMC, AIME, HMMT).
- Modo "thinking" del Qwen3 base: la evaluación del autor desactiva el thinking, pero el modelo base lo soporta.
- Generación de código y conocimiento general heredados de Qwen3-4B (no evaluados específicamente en la model card).
- Soporte de tool calling y function calling heredado del modelo base Qwen3 (no verificado en esta ficha).
- Capacidades multilingües heredadas de Qwen3-4B (no confirmadas en la información disponible).
- No se documentan capacidades de visión, audio ni agentes multi-paso específicas para este finetune.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado para producir razonamientos paso a paso en problemas tipo AMC/AIME/HMMT. Su Accuracy@12 del 40,18 % con 12 muestras por problema lo hace adecuado para pipelines de "self-consistency" o majority voting en entornos educativos o de evaluación.
- Generación de soluciones matemáticas con verificación posterior: al ser un modelo de 4B, puede desplegarse en GPU de consumo y combinarse con un verificador simbólico (SymPy) para filtrar respuestas, aprovechando la diversidad de 12 muestras.
- Investigación en destilación de conocimiento: el modelo y sus checkpoints intermedios (step-10 a step-50) sirven como referencia reproducible para estudiar el efecto de profesores "moderadamente malos" frente a profesores estándar en destilación contrastiva.
- Asistente de estudio de matemáticas en local: con 4B parámetros y cuantización a 4 bits (no publicada por el autor, pero factible con herramientas estándar), puede ejecutarse en una RTX 4090 o incluso en GPU de 16 GB para tutoring interactivo sin conexión.
- Base para experimentos de RLHF/DPO posteriores: al ser un finetune ligero (50 pasos) sobre Qwen3-4B, puede utilizarse como punto de partida para aplicar preferencias o RL adicional en dominios matemáticos.
- Evaluación comparativa de métodos de destilación: integrable en benchmarks de reproducción del artículo CRISP para comparar contra otros checkpoints de la colección (Mildly Bad v1, etc.).
- Generación de datos sintéticos matemáticos: el modelo puede producir soluciones candidatas para aumentar datasets de entrenamiento, siempre que se filtre por exactitud.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| Media Accuracy@12 (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | Accuracy@12 | 40,18 % (step-50) |

Condiciones de evaluación reportadas por el autor: thinking desactivado, 12 completions por problema, temperatura 1,0, top-p 1,0, sin top-k, límite de 16.384 tokens nuevos. No se publican resultados desglosados por benchmark ni comparaciones numéricas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para los pesos (4,02B × 2 bytes) más KV cache; con contexto de 16.384 tokens el consumo puede superar los 12-16 GB según batch.
- VRAM estimada en cuantización de 4 bits (no publicada por el autor, estimación basada en el tamaño): aproximadamente 2,5-3 GB de pesos, alcanzable en GPU de 8 GB con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 para serving de alto throughput; RTX 4090 (24 GB) para inferencia y evaluación; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en BF16 con batch pequeño, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp u Ollama no están declarados explícitamente, pero son compatibles con el formato safetensors/Qwen3 tras conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Mildly-Bad-v1 | 4,02B | no disponible | 40,18 % Accuracy@12 (media matemática) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible en esta ficha | no disponible | Apache 2.0 (según el modelo base) | Hugging Face (ampliamente usado) |
| Qwen3-14B (profesor) | ~14B | no disponible en esta ficha | no disponible | Apache 2.0 (según el modelo base) | Hugging Face |

Nota: la licencia del finetune no está declarada en la model card, aunque el modelo base Qwen3-4B se distribuye bajo Apache 2.0. No se dispone de resultados comparativos directos con otros finetunes matemáticos de 4B en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada en la model card: antes de uso comercial es necesario verificar la licencia del modelo base Qwen3-4B y confirmar que el finetune la respeta.
- Idiomas no especificados: el entrenamiento se realiza sobre un dataset matemático en inglés (OpenThoughts), por lo que el rendimiento en castellano u otros idiomas puede degradarse respecto al modelo base.
- Riesgo de alucinación matemática: aunque el modelo está entrenado para razonar, un 40,18 % de Accuracy@12 implica que la mayoría de las muestras no aciertan; en producción conviene usar verificación externa (SymPy, majority voting) y no confiar en una única generación.
- Entrenamiento muy corto (50 pasos): el finetune es ligero y puede no haber corregido sesgos del modelo base; los checkpoints intermedios (step-10 a step-50) muestran la evolución, pero no se reportan métricas por paso en la información disponible.
- Evaluación limitada a benchmarks matemáticos: no hay evaluación de código, conocimiento general, tool calling ni seguridad, por lo que su comportamiento fuera del dominio matemático es incierto.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente (creado el 22 de diciembre de 2026) sin validación comunitaria; el tamaño del repo (40,2 GB) sugiere múltiples checkpoints y pesos en varios formatos, lo que puede complicar el despliegue.
- El modo thinking está desactivado en la evaluación reportada; activarlo puede cambiar el rendimiento y el consumo de tokens de forma no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v1
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v1/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Artículo: https://arxiv.org/abs/2612.15491
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
