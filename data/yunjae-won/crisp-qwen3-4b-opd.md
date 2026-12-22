# yunjae-won/CRISP-Qwen3-4B-OPD

## Resumen

CRISP-Qwen3-4B-OPD es un ajuste fino del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won como parte del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo aplica destilación de conocimiento mediante el método OPD (on-policy distillation) para mejorar el razonamiento matemático del estudiante Qwen3-4B, utilizando como referencia la diferencia de log-probabilidades por token entre Qwen3-14B (profesor) y Qwen3-4B (estudiante) como señal de recompensa.

El resultado es un modelo de 4.022 millones de parámetros orientado a tareas matemáticas, entrenado sobre un subconjunto de OpenThoughts math (30.000 muestras) durante 100 pasos con coeficiente KL igual a 1. El checkpoint publicado en `main` corresponde al paso 90, que alcanza un Accuracy@12 medio del 26,64 % en un conjunto de cinco benchmarks matemáticos (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre). Es relevante para investigadores interesados en destilación contrastiva y en la mejora de modelos pequeños de razonamiento mediante profesores más capaces.

El modelo se distribuye en formato safetensors con librería transformers, aunque la licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-4B, un modelo denso de aproximadamente 4.000 millones de parámetros. El ajuste se realizó mediante destilación on-policy (OPD) con una señal de recompensa definida como la diferencia de log-probabilidades por token entre Qwen3-14B (numerador) y Qwen3-4B (denominador), ambos evaluados con el prompt matemático estándar. Este esquema contrastivo busca aprovechar profesores que pueden fallar, pero que proporcionan información de gradiente más útil que un profesor solo.

El entrenamiento utilizó el split de OpenThoughts math (30.000 muestras, `yunjae-won/openthoughts_math_30k_opsd_split`), con coeficiente KL β = 1 y 100 pasos de entrenamiento. Se publican checkpoints cada 10 pasos (de `step-10` a `step-100`), y la rama `main` apunta a `step-90`, el checkpoint reportado en la Tabla 3 del artículo asociado (ICLR 2027). No se detallan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en formato instruct (pipeline `text-generation`, tag `conversational`).
- Razonamiento matemático: es la capacidad principal entrenada, evaluada en AMC23, AIME24, AIME25 y HMMT25.
- Razonamiento multi-paso: el modo thinking está disponible en el modelo base, aunque la evaluación reportada se realizó con el thinking desactivado.
- Generación de código y conocimiento general: capacidades heredadas de Qwen3-4B, no verificadas específicamente en esta ficha.
- Soporte multilingüe: no disponible (no declarado en la información proporcionada).
- Tool calling / function calling: no disponible (no declarado).
- Capacidades de agente: no disponible (no declarado).
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigación en destilación de conocimiento: el modelo sirve como referencia reproducible para estudiar métodos OPD y destilación contrastiva con profesores imperfectos, gracias a los checkpoints intermedios cada 10 pasos.
- Evaluación comparativa de modelos pequeños de razonamiento matemático: permite medir el impacto de la destilación sobre Qwen3-4B en benchmarks como AIME o AMC, usando el protocolo Accuracy@12 documentado.
- Generación de soluciones matemáticas paso a paso en entornos educativos: el modelo produce cadenas de razonamiento en problemas de competición, útil para prototipos de tutores matemáticos.
- Fine-tuning posterior como base para dominios específicos: al estar en formato safetensors y ser compatible con transformers, puede servir como punto de partida para ajustes adicionales en tareas cuantitativas.
- Experimentación con decodificación y sampling: el protocolo de evaluación (temperatura 1.0, top-p 1.0, 12 muestras, hasta 16.384 tokens nuevos) ofrece una configuración de referencia para estudiar el comportamiento del modelo bajo muestreo estocástico.
- Integración en pipelines de investigación con TGI: el tag `text-generation-inference` y `endpoints_compatible` facilitan el despliegue en infraestructura de inferencia estándar para experimentos reproducibles.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Accuracy@12 medio (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 26,64 % | Checkpoint step-90, thinking desactivado, temperatura 1.0, top-p 1.0, 12 muestras, hasta 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para los pesos (4.022 millones de parámetros), más overhead de KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala con 12 muestras y hasta 16.384 tokens nuevos por problema; RTX 4090 o RTX 3090 para inferencia interactiva en precisión completa.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16, y en tarjetas de 8 GB con cuantización de 8 o 4 bits (estimación).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM y llama.cpp/GGUF si se generan conversiones (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-OPD | 4.022 M | no disponible | Accuracy@12 medio 26,64 % (step-90) | no disponible | Hugging Face |
| Qwen3-4B (base) | ~4.000 M | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Qwen3-14B (profesor) | ~14.000 M | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de rendimiento de las alternativas para contrastar directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo hereda los sesgos de Qwen3-4B y del dataset OpenThoughts math.
- Riesgo de alucinación: presente, como en cualquier modelo generativo de 4.000 millones de parámetros; especialmente en problemas matemáticos fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados; el entrenamiento se centró en matemáticas en inglés presumiblemente, pero no se confirma.
- Restricciones de licencia: la licencia no está declarada en la información disponible, por lo que no se puede garantizar el uso comercial sin consultar al autor o al modelo base.
- Caveat para producción: el modelo está orientado a investigación en destilación; el rendimiento reportado (26,64 % de Accuracy@12) es moderado y se midió con thinking desactivado y 12 muestras por problema, lo que implica un coste computacional elevado en evaluación.
- El checkpoint `main` apunta a `step-90`, no al paso final (`step-100`); debe verificarse la rama o tag antes de desplegar.
- No se proporcionan pesos cuantizados ni versiones GGUF en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-OPD
- Checkpoint step-90: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-OPD/tree/step-90
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Artículo (arXiv): https://arxiv.org/abs/2612.15491
