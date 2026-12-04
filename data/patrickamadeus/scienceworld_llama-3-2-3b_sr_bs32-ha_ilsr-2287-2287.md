# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2287.2287

## Resumen

El modelo `scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2287.2287` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint de investigación, no de un modelo listo para producción: el autor indica explícitamente que son "weights only" (solo pesos) correspondientes al paso 2.287 de un schedule de entrenamiento de 2.287 pasos, es decir, el checkpoint final de una ejecución concreta. El nombre del repositorio sugiere un entrenamiento orientado al entorno ScienceWorld (un benchmark de razonamiento científico y ejecución de tareas en un mundo simulado), con arm "SR" y batch size 32.

La relevancia de este modelo es limitada y muy específica: se publica como artefacto reproducible de un experimento de investigación, con el objetivo de que otros puedan inspeccionar los pesos resultantes de una configuración concreta. No incluye model card descriptiva, no documenta datos de entrenamiento, hiperparámetros ni resultados de evaluación, y no declara idiomas soportados. Cualquier uso más allá de la reproducción del experimento debe considerarse no validado.

Arquitectónicamente hereda todo del Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso de aproximadamente 3.606 millones de parámetros (3,6B), con licencia Llama 3.2 y pesos en formato safetensors. El repositorio ocupa 7,2 GB, lo que es coherente con pesos en precisión completa (fp32 o bf16 con copias adicionales del estado de entrenamiento parcial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 (3,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base, no documentada en este repo) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Llama 3.2 3B Instruct, por lo que su arquitectura subyacente es la de un transformer decoder-only denso con atención causal estándar, normalización RMSNorm y activaciones SwiGLU, tal como define Meta para la familia Llama 3.2. No se documenta ninguna modificación arquitectónica en este repositorio; el checkpoint contiene únicamente los pesos del modelo, sin cambios estructurales declarados.

Respecto al entrenamiento, la información disponible es mínima y procede del nombre del repositorio y del README: se trata del paso 2.287 de un schedule de 2.287 pasos, con batch size 32 ("bs32"), arm "SR" y la etiqueta "hA". El identificador de ejecución es `srrswAsrr` y la rama de código es `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El autor indica que la carpeta `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero no se detalla en la información proporcionada el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. No hay innovaciones técnicas documentadas más allá del propio proceso de ajuste fino.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Llama 3.2 3B Instruct, aunque no se ha validado su rendimiento tras el ajuste fino.
- Razonamiento científico y ejecución de tareas en entornos simulados: el nombre del repositorio apunta a un entrenamiento orientado a ScienceWorld, un benchmark de tareas científicas interactivas, pero no se documenta el resultado de dicho entrenamiento.
- Soporte de tool calling / function calling: no disponible de forma explícita en este repositorio; dependería de lo heredado del base.
- Soporte de agentes y razonamiento multi-paso: potencialmente relevante por el dominio ScienceWorld, pero sin evidencia publicada.
- Capacidades multilingües: no disponibles; el base soporta varios idiomas, pero este ajuste no documenta ninguno.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite a otros investigadores cargar los pesos exactos del paso 2.287 y comparar resultados con la configuración documentada en `resume/`, lo que facilita la verificación de hallazgos en el dominio ScienceWorld.
- Estudio de dinámicas de ajuste fino: al ser un checkpoint final de un schedule corto (2.287 pasos) con batch 32, sirve para analizar cómo evoluciona un modelo pequeño tras un ajuste específico de dominio.
- Evaluación de transferencia en tareas científicas: se puede usar como punto de partida para medir si el ajuste en ScienceWorld mejora o degrada capacidades generales del Llama 3.2 3B Instruct.
- Base para nuevos ajustes: al compartir arquitectura con Llama 3.2 3B, puede servir como inicialización para experimentos posteriores con técnicas como LoRA o DPO.
- Análisis de robustez y sesgos: útil para estudiar si un ajuste de dominio introduce sesgos o degradaciones en comparación con el modelo base.
- Docencia y formación: permite ilustrar en un curso o taller el ciclo completo de un ajuste fino reproducible, desde la configuración hasta los pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3,6B parámetros, en fp16 requiere aproximadamente 7,2 GB de VRAM solo para pesos; en cuantización de 8 bits, unos 3,6 GB; en 4 bits, unos 1,8 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: para fp16, una GPU con al menos 8-10 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, A10, L4). Para cuantizaciones de 4 bits, cabe en GPUs consumer con 4-6 GB (GTX 1650, RTX 3050).
- Cabe en GPU consumer: sí, especialmente en cuantizaciones de 4 u 8 bits; en fp16 requiere una GPU de gama media-alta con 8 GB o más.
- Opciones de despliegue: el repositorio solo publica safetensors, por lo que se puede cargar con `transformers` (PyTorch) y, si se convierte, con llama.cpp u Ollama. No hay GGUF publicado. vLLM y TGI son compatibles con la arquitectura Llama, pero no se ha validado este checkpoint concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2287.2287 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint de investigación, sin evaluación publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k tokens (según model card de Meta) | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, con evaluación publicada por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32k tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y benchmarks publicados |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | MIT | Hugging Face | Alternativa con licencia permisiva y evaluación publicada |

La comparación con el modelo base es la más directa: este checkpoint es un ajuste del Llama 3.2 3B Instruct, por lo que comparte arquitectura y licencia, pero carece de la documentación y evaluación del original. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de benchmarks publicados para este ajuste.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card descriptiva, ni datos de entrenamiento, ni evaluación. Cualquier uso en producción es desaconsejable sin una validación propia.
- Riesgo de alucinación: al ser un ajuste de dominio sin evaluación, el riesgo de alucinación es desconocido y potencialmente mayor que el del base en tareas generales.
- Sesgos conocidos: no documentados; se heredan los del Llama 3.2 3B Instruct, pero no se ha analizado su modificación tras el ajuste.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el ajuste ha alterado la ventana de contexto o el soporte multilingüe del base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; es necesario revisar los términos antes de cualquier despliegue.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad. El autor indica que solo se publican pesos, no el estado del optimizador, lo que limita la reproducibilidad exacta del entrenamiento sin la configuración de `resume/`.
- Fecha de creación futura: el repositorio figura creado el 2026-12-03, lo que puede indicar un error de metadatos o una fecha programada; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.2287.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del autor: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
