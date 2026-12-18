# shawnluxc/OPTD-TAD-LLaDA-8B-LoRA

## Resumen

OPTD-TAD-LLaDA-8B-LoRA es un adaptador LoRA en BF16 publicado por el usuario shawnluxc para el decodificador de K fijo igual a 3 del método OPTD, descrito en el artículo arXiv 2608.02942. No es un modelo completo: se aplica sobre el modelo base de difusión de lenguaje TAD-LLaDA-Speed de 8.000 millones de parámetros (revisión fijada `fa9601b5499342a8ec3b60fdff07c48abad23b90`), cuyos pesos se descargan por separado. El adaptador ocupa 0,3 GB en el repositorio y contiene 167.772.160 parámetros repartidos en 128 pares de tensores BF16.

El objetivo del adaptador es acelerar la generación de texto del modelo de difusión base sin degradar la precisión: según la evaluación del autor con el decodificador K=3, el rendimiento macro apenas varía (47,30 % del base frente a 47,21 % con OPTD) mientras los tokens generados por pasada de modelo (TPF) suben de 6,86 a 7,80. Es relevante porque los modelos de difusión de lenguaje son lentos por naturaleza al requerir múltiples pasos de denoising, y este tipo de adaptadores LoRA de bajo rango permite mejorar el rendimiento de decodificación sin reentrenar el modelo base.

La licencia del adaptador es Apache 2.0, aunque el modelo base mantiene su propia licencia, que debe verificarse por separado antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de lenguaje (diffusion-language-model) sobre base TAD-LLaDA; adaptador LoRA sobre proyecciones q_proj, k_proj, v_proj y up_proj en 32 capas |
| Parametros totales | 167.772.160 parametros en el adaptador (128 pares de tensores BF16); el modelo base es de 8B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptador); el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (nombres compatibles con PEFT en `adapter_model.safetensors`); integridad verificada con `SHA256SUMS` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo de difusión de lenguaje basado en LLaDA (TAD-LLaDA-Speed), que genera texto mediante un proceso iterativo de denoising por bloques en lugar de la decodificación autorregresiva clásica. El decodificador OPTD utiliza bloques activos de 32 tokens (hasta tres simultáneos), un presupuesto de generación de 256 tokens y umbrales de 0,8 para confianza, 0,5 para añadir bloque y 0,5 para progreso de tokens decodificados. El adaptador LoRA tiene rango y alpha de 128, y se fusiona en las proyecciones BF16 del modelo base durante la carga.

El entrenamiento usó un conjunto de 8.192 prompts del pool Tulu 3, con el checkpoint correspondiente a la actualización 4.096 y semilla 14. La función objetivo combina entropía cruzada de acción, un término hinge máximo y KL con el profesor (teacher KL). El adaptador se distribuye con nombres compatibles con PEFT y requiere el paquete de inferencia OPTD (repositorio GitHub de shawnluxc) junto con el modelo base fijado a la revisión indicada, ya que este utiliza código personalizado.

## Capacidades

- Generación de texto mediante decodificación por difusión con el decodificador OPTD de K fijo igual a 3.
- Razonamiento matemático: evaluado en GSM8K y MATH-500.
- Generación de código: evaluado en HumanEval y MBPP.
- Aceleración de la decodificación: mejora el TPF (tokens generados por pasada de modelo) de 6,86 a 7,80 en promedio macro.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Aceleración de inferencia en modelos de difusión de lenguaje: el adaptador permite reducir el número de pasadas de modelo necesarias por token generado (TPF de 6,86 a 7,80) en despliegues que ya usan TAD-LLaDA-Speed con el decodificador K=3, sin reentrenar el modelo base.
- Razonamiento matemático en entornos de investigación: con un 38,20 % en MATH-500 (frente al 34,40 % del base) y un 77,63 % en GSM8K, es adecuado para experimentos que comparan estrategias de decodificación por difusión en tareas matemáticas.
- Generación de código asistida en pipelines de evaluación: el adaptador mantiene un 37,20 % en HumanEval y un 35,80 % en MBPP con mayor TPF, lo que resulta útil para prototipos de generación de código con modelos de difusión.
- Investigación sobre adaptadores LoRA de bajo rango en modelos de difusión: el repositorio incluye la configuración exacta (rango 128, módulos objetivo, objetivo de entrenamiento) y verificación de integridad, lo que facilita reproducir o extender el entrenamiento.
- Evaluación comparativa de decodificadores: al usar el mismo decodificador K=3 para base y OPTD, sirve como punto de referencia controlado para medir el impacto de un adaptador LoRA en la relación precisión/velocidad.
- Integración en entornos offline: el comando de verificación del paquete OPTD funciona sin conexión, lo que permite validar la instalación en entornos aislados antes de lanzar inferencia con el modelo base.

## Benchmarks y rendimiento

Evaluación del autor con decodificador K=3 fijo (hasta tres bloques activos de 32 tokens, presupuesto de 256 tokens):

| Tarea | Precisión base | Precisión OPTD | TPF base | TPF OPTD |
|---|---:|---:|---:|---:|
| GSM8K | 77,79 % | 77,63 % | 9,74 | 10,62 |
| MATH-500 | 34,40 % | 38,20 % | 6,66 | 7,56 |
| HumanEval | 37,80 % | 37,20 % | 7,18 | 8,77 |
| MBPP | 39,20 % | 35,80 % | 3,87 | 4,25 |
| **Media macro** | **47,30 %** | **47,21 %** | **6,86** | **7,80** |

TPF mide tokens no especiales generados por pasada de modelo (ratio de tokens totales entre pasadas totales). La comparación es de una sola semilla y usa el mismo decodificador para ambos modelos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador suma 0,3 GB en BF16 sobre el modelo base de 8B, que en BF16 requiere aproximadamente 16 GB de VRAM solo para pesos.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base (8B en BF16) se necesitan GPUs con al menos 16-24 GB de VRAM, como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no confirmado; el modelo base en BF16 de 8B es ajustado para GPUs de consumo de 24 GB (RTX 3090/4090) y no cabe en GPUs de 16 GB o menos sin cuantización del base.
- Opciones de despliegue: paquete de inferencia OPTD (`python -m optd --adapter ...`), que carga el adaptador y el modelo base con código personalizado en la revisión fijada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el único dato de rendimiento es el TPF (7,80 en promedio macro con OPTD frente a 6,86 del base).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPTD-TAD-LLaDA-8B-LoRA (este) | Adaptador de 167,8M sobre base 8B | No disponible | Media macro 47,21 % (GSM8K 77,63 %, MATH-500 38,20 %, HumanEval 37,20 %, MBPP 35,80 %) | Apache 2.0 (adaptador) | Hugging Face, requiere paquete OPTD y base fijado |
| TAD-LLaDA-Speed (base) | 8B | No disponible | Media macro 47,30 % (GSM8K 77,79 %, MATH-500 34,40 %, HumanEval 37,80 %, MBPP 39,20 %) | Propia del base (verificar) | Hugging Face |
| Otros modelos de difusión de lenguaje de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre alternativas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador no es autónomo: requiere el paquete de inferencia OPTD del repositorio GitHub de shawnluxc y el modelo base TAD-LLaDA-Speed en la revisión fijada `fa9601b5499342a8ec3b60fdff07c48abad23b90`, cuyos pesos se descargan por separado.
- La evaluación procede de una sola semilla; la variabilidad entre semillas no está cuantificada.
- El adaptador empeora ligeramente MBPP (39,20 % a 35,80 %) y HumanEval (37,80 % a 37,20 %) pese a mejorar el TPF, por lo que en tareas de código la ganancia de velocidad puede compensarse con pérdida de precisión.
- El modelo base es un modelo de difusión de lenguaje con código personalizado, lo que limita su integración con frameworks estándar de inferencia (vLLM, TGI, llama.cpp) y con herramientas de cuantización habituales.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinación.
- La licencia Apache 2.0 cubre únicamente el adaptador; el modelo base conserva su propia licencia, que debe revisarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere baja validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shawnluxc/OPTD-TAD-LLaDA-8B-LoRA
- Modelo base: https://huggingface.co/Zhouhhy/TAD-LLaDA-Insturct-Speed
- Revisión fijada del base: https://huggingface.co/Zhouhhy/TAD-LLaDA-Insturct-Speed/tree/fa9601b5499342a8ec3b60fdff07c48abad23b90
- Artículo arXiv: https://arxiv.org/abs/2608.02942
- Repositorio OPTD: https://github.com/shawnluxc/OPTD
- Guía rápida de inferencia: https://github.com/shawnluxc/OPTD#quickstart
