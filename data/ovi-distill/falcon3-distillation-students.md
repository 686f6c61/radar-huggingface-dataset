# ovi-distill/falcon3-distillation-students

## Resumen

`ovi-distill/falcon3-distillation-students` es un repositorio de artefactos de investigación publicado por el proyecto ovi-distill, orientado al estudio de destilación on-policy de modelos de lenguaje. No es un modelo único, sino una colección de decenas de ejecuciones de entrenamiento donde estudiantes basados en `tiiuae/Falcon3-1B-Instruct` se destilan a partir del profesor `tiiuae/Falcon3-7B-Instruct` usando distintos algoritmos (GKD con divergencia KL top-k, OVI denso con diferentes valores de eta y regularizadores) y tasas de aprendizaje.

El propósito declarado por el autor es permitir la reevaluación de los experimentos, no el uso en producción: la model card indica explícitamente que los pesos "no están ajustados para ningún uso". Cada carpeta del repositorio corresponde a una ejecución concreta nombrada como `<grupo>__<celda>__s<semilla>`, y el estudiante final se encuentra en `global_step_<N>/actor/huggingface/` en formato Hugging Face (con LoRA fusionado cuando se aplicó).

Su relevancia es metodológica: ofrece un conjunto reproducible de estudiantes destilados de 1B parámetros frente a un profesor de 7B, con múltiples configuraciones de hiperparámetros y semillas, útil para investigar técnicas de destilación on-policy. El repositorio ocupa 280,5 GB e incluye también estados de entrenamiento, críticos aprendidos (`q_head.pt`, `value_critic.pt`) y shards de FSDP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Falcon3-1B-Instruct) |
| Parametros totales | Aproximadamente 1B (estudiante); profesor de referencia: 7B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en float32 o bfloat16 segun la ejecucion |
| Idiomas soportados | No disponible |
| Licencia | Falcon LLM License (license: other, license_name: falcon-llm-license) |
| Formato de pesos | safetensors (formato Hugging Face); incluye archivos de estado de entrenamiento `.pt` |

## Arquitectura y entrenamiento

Los estudiantes son variantes de `tiiuae/Falcon3-1B-Instruct`, un transformer decoder-only denso de aproximadamente 1B parámetros. El profesor es `tiiuae/Falcon3-7B-Instruct`. El entrenamiento se realiza mediante destilación on-policy con dos familias de algoritmos: `gkd_fkl_topk` (destilación guiada con divergencia KL forward restringida a los top-128 tokens) y `ovi_dense` (destilación OVI densa con distintos valores de eta, incluyendo variantes con regularizador RKL y configuraciones "tail").

Las ejecuciones se agrupan en tres conjuntos (`F2pilot`, `FAL_lr__code` y `FAL_lr__ifeval`), con barridos de tasa de aprendizaje (desde 3e-6 hasta 1e-3) y múltiples semillas (s0, s1, s2) para evaluar estabilidad. Algunas ejecuciones emplean LoRA, cuyos adaptadores se fusionan antes de exportar el estudiante. Los pesos escritos por el entrenamiento están en float32; muchas ejecuciones se convirtieron posteriormente a bfloat16 tras su evaluación, por lo que `config.json` indica bfloat16 en ambos casos y el dtype real debe leerse de la cabecera de los safetensors.

## Capacidades

- Generación de texto autoregresiva heredada de Falcon3-1B-Instruct.
- Razonamiento y generación de código según la capacidad base del estudiante, aunque no se documenta una evaluación específica en el repositorio.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- El propósito del repositorio es la reevaluación de experimentos de destilación, no el despliegue funcional.

## Casos de uso

- Reevaluación de experimentos de destilación: cargar cada estudiante con `AutoModelForCausalLM.from_pretrained("ovi-distill/<repo>", subfolder="<run>/global_step_<N>/actor/huggingface")` y reproducir las métricas del proyecto ovi-distill para comparar algoritmos (GKD frente a OVI denso).
- Estudio de sensibilidad a hiperparámetros: el barrido de tasas de aprendizaje (3e-6 a 1e-3) y semillas permite analizar la estabilidad del entrenamiento y la varianza entre ejecuciones.
- Investigación en destilación on-policy: los críticos aprendidos (`q_head.pt`, `value_critic.pt`) y los estados de entrenamiento permiten inspeccionar la dinámica interna del proceso de destilación.
- Reproducción de pipelines de entrenamiento distribuido: los ficheros `fsdp_config.json` y los shards de FSDP documentan la configuración de entrenamiento y pueden servir de referencia para montar experimentos equivalentes.
- Análisis de precisión numérica: la mezcla de pesos en float32 y bfloat16 permite estudiar el impacto de la precisión en la evaluación de estudiantes destilados.
- Base para experimentos propios de destilación: los estudiantes de 1B destilados de un profesor de 7B pueden servir como punto de partida para investigaciones que comparen técnicas de compresión de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 1B parámetros en bfloat16 requiere aproximadamente 2 GB de pesos; en float32, unos 4 GB. El overhead de activaciones y KV cache depende de la longitud de contexto, que no está documentada.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para el estudiante de 1B; para el profesor de 7B se necesitan aproximadamente 14-16 GB en bfloat16.
- Cabe en GPU de consumo: sí, el estudiante de 1B cabe en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: al estar en formato Hugging Face con `transformers`, puede servirse con vLLM, TGI o llama.cpp tras conversión a GGUF. No se documentan configuraciones específicas de despliegue.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 280,5 GB, por lo que conviene descargar únicamente las subcarpetas de las ejecuciones de interés.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ovi-distill/falcon3-distillation-students (estudiante) | ~1B | No disponible | Falcon LLM License | Hugging Face (artefacto de investigación) |
| tiiuae/Falcon3-1B-Instruct | ~1B | No disponible | Falcon LLM License | Hugging Face |
| tiiuae/Falcon3-7B-Instruct (profesor) | ~7B | No disponible | Falcon LLM License | Hugging Face |

La comparativa relevante es frente a su modelo base `Falcon3-1B-Instruct`: los estudiantes destilados buscan aproximar el comportamiento del profesor de 7B con el coste computacional de un modelo de 1B. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La model card declara explícitamente que los pesos son artefactos de investigación y "no están ajustados para ningún uso"; no deben emplearse en producción.
- El repositorio contiene decenas de ejecuciones con hiperparámetros muy distintos; no existe un "modelo principal" claramente identificado y la calidad varía entre ejecuciones.
- El dtype real de los pesos debe leerse de la cabecera de los safetensors, ya que `config.json` indica bfloat16 tanto para pesos en float32 como en bfloat16.
- La licencia Falcon LLM License impone condiciones específicas para uso comercial; es necesario revisar los términos en el enlace oficial antes de cualquier uso.
- Algunas ejecuciones incluyen shards de FSDP incompletos y archivos de estado de entrenamiento que no son necesarios para la inferencia.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática; al heredar de Falcon3-1B-Instruct, aplican las limitaciones de ese modelo base.
- El tamaño del repositorio (280,5 GB) y la ausencia de un pipeline definido complican su uso directo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ovi-distill/falcon3-distillation-students
- Términos y condiciones de la licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Modelo base estudiante: https://huggingface.co/tiiuae/Falcon3-1B-Instruct
- Modelo profesor: https://huggingface.co/tiiuae/Falcon3-7B-Instruct
