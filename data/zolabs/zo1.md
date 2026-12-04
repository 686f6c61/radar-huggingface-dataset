# zolabs/zo1

## Resumen

zo1 es un modelo desarrollado por zolabs y publicado en Hugging Face bajo el identificador `zolabs/zo1`. Por sus etiquetas (biology, single-cell, perturbation-response) y el paper asociado (arXiv:2612.04139), está orientado a la modelización computacional en biología, concretamente a la predicción de respuestas celulares a perturbaciones en datos de célula única (single-cell). No es un modelo de lenguaje generalista, sino una herramienta de dominio científico.

El repositorio ocupa 2,5 GB y se distribuye con licencia Apache 2.0, aunque el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. No se especifican en la información disponible la arquitectura, el número de parámetros, la longitud de contexto ni los idiomas soportados.

La relevancia de este modelo radica en su aplicación a la biología computacional: predecir cómo responde una célula a una perturbación genética o química es un problema central en genómica funcional y descubrimiento de fármacos. Al estar etiquetado como modelo de respuesta a perturbaciones en célula única, encaja en la línea de trabajo de modelos fundacionales para transcriptómica. No obstante, la ausencia de métricas, arquitectura declarada y documentación pública en la información proporcionada limita seriamente su evaluación objetiva.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio biológico, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamaño del repo: 2,5 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo en los datos proporcionados. Por el etiquetado (single-cell, perturbation-response) y el paper asociado (arXiv:2612.04139), se infiere que el modelo se entrena sobre datos de expresión génica a nivel de célula única y que su tarea es predecir la respuesta transcripcional a perturbaciones (por ejemplo, knockout génico o tratamiento con compuestos). No obstante, esta inferencia no viene confirmada por la información disponible.

Tampoco se especifican el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El tamaño del repositorio (2,5 GB) es compatible con un modelo de tamaño moderado o con pesos en precisión completa de un modelo pequeño, pero no permite determinar el número de parámetros sin información adicional.

## Capacidades

- Predicción de respuesta a perturbaciones en datos de célula única (según etiquetas del repositorio).
- Modelización de datos biológicos a nivel transcriptómico (inferido del etiquetado).
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta capacidad multilingüe (no es un modelo de lenguaje).
- No consta modo thinking, visión ni audio.
- Capacidades concretas de inferencia, formatos de entrada y salida: no disponibles.

## Casos de uso

- Predicción de efectos de knockout génico: dado un perfil de expresión de célula única, estimar la respuesta transcripcional a la eliminación de un gen, útil en genómica funcional y validación de dianas.
- Selección de compuestos en descubrimiento de fármacos: predecir la respuesta celular a tratamientos químicos para priorizar candidatos antes de validación experimental.
- Análisis de experimentos de perturbación a gran escala (tipo Perturb-seq): usar el modelo para imputar o completar respuestas no observadas en paneles de perturbaciones.
- Integración y análisis de datos de célula única: apoyar tareas de anotación o comparación de estados celulares en pipelines de transcriptómica.
- Investigación en biología de sistemas: modelizar relaciones gen-perturbación-respuesta para generar hipótesis mecanísticas.
- Reproducción y extensión de resultados del paper asociado: servir como base para experimentos de benchmarking en predicción de respuestas a perturbaciones.

En todos los casos, el uso práctico requiere acceso previo al repositorio gated y validación empírica, dado que no se publican métricas en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repo (2,5 GB) sugiere que los pesos caben en GPUs de consumo con 8-12 GB de VRAM en precisión completa, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño del repo, pero no confirmada.
- Opciones de despliegue: no disponible (no consta pipeline ni formato de pesos; no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni métricas que permitan establecer una comparación rigurosa con alternativas de la misma categoría (modelos fundacionales para célula única o predicción de perturbaciones).

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar la reproducibilidad y el uso automatizado.
- Documentación escasa: no se publican arquitectura, parámetros, contexto ni métricas, lo que impide una evaluación técnica rigurosa.
- Modelo de dominio específico: no es un modelo de lenguaje; no debe emplearse para tareas de generación de texto, código o conversación.
- Riesgo de generalización limitada: al no conocerse la composición del dataset de entrenamiento, no puede evaluarse su comportamiento fuera de la distribución de los datos de célula única usados.
- Sesgos biológicos: los datos de célula única suelen estar sesgados hacia tejidos, líneas celulares y poblaciones sobrerrepresentadas; el modelo puede heredar estos sesgos.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse que las condiciones del acceso gated no añadan restricciones adicionales.
- Validación experimental necesaria: cualquier predicción biológica debe contrastarse con datos de laboratorio antes de usarse en decisiones de investigación o clínicas.

## Enlaces

- Hugging Face: https://huggingface.co/zolabs/zo1
- Paper: arXiv:2612.04139 (referenciado en las etiquetas del repositorio; enlace directo no disponible en la información proporcionada)
