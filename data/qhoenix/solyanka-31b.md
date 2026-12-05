# qhoenix/solyanka-31b

## Resumen

solyanka-31b es un modelo de lenguaje de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) publicado por el usuario qhoenix en Hugging Face. Se trata de un fine-tune del modelo MachinePulseAI/karpo-decision-31B, etiquetado con el tag "gemma4" y clasificado por su autor como "decision-model" y "reax", lo que sugiere una especialización en tareas de toma de decisiones o razonamiento estructurado sobre una base de la familia Gemma.

El modelo se distribuye en formato safetensors con un repositorio de 62,6 GB, lo que es coherente con pesos en precisión de 16 bits para 31,3 mil millones de parámetros. La licencia declarada es Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face antes de la descarga.

La relevancia de esta ficha es limitada por la escasez de documentación publicada: no hay model card descriptiva, ni pipeline declarado, ni idiomas especificados, ni resultados de benchmarks. Cualquier evaluación en producción debería partir de una validación empírica propia, dado que la información disponible se reduce a metadatos del repositorio y al recuento real de parámetros de los tensores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tag "gemma4" sugiere base de la familia Gemma; no confirmado) |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo más allá del tag "gemma4" asociado al repositorio, que apunta a una base de la familia Gemma, y del modelo base declarado (MachinePulseAI/karpo-decision-31B). No se especifica si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni se detalla el número de capas, dimensión oculta o mecanismo de atención.

Tampoco hay datos sobre el proceso de entrenamiento: número de tokens, composición del dataset de fine-tuning, uso de RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas destacables (decodificación especulativa, atención lineal, etc.). El recuento real de parámetros (31,27 mil millones) y el tamaño del repositorio (62,6 GB) son los únicos datos verificables, y son consistentes con pesos en bf16/fp16.

## Capacidades

- Generación de texto: capacidad esperable por el tamaño y la base declarada, pero no documentada explícitamente.
- Razonamiento y toma de decisiones: el autor etiqueta el modelo como "decision-model", lo que sugiere un ajuste orientado a tareas de decisión, sin especificar el formato de entrada/salida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dado que no hay documentación funcional, los casos siguientes son propuestas de evaluación razonables para un modelo denso de ~31B ajustado para decisiones, y deben validarse empíricamente antes de adoptarlos:

- Clasificación y enrutamiento de decisiones: usar el ajuste "decision-model" para tareas de selección entre alternativas (triaje de tickets, enrutamiento de consultas), validando primero el formato de prompt esperado mediante pruebas controladas.
- Asistencia a la decisión en dominios acotados: generar recomendaciones estructuradas con justificación a partir de contexto aportado, siempre con revisión humana dado el riesgo de alucinación no caracterizado.
- Generación de texto de dominio general: sustituir modelos de ~30B en pipelines existentes, aprovechando el tamaño manejable en una sola GPU de 80 GB en bf16.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, puede servir como base para ajustes específicos del dominio del equipo, previa verificación de la licencia del modelo base original.
- Evaluación comparativa interna: incluirlo como candidato en suites de evaluación propias frente a otros modelos de ~30B, dado que no hay benchmarks públicos que permitan preseleccionarlo.
- Prototipado de investigación: experimentar con el efecto del fine-tuning sobre la base karpo-decision-31B comparando comportamientos entre ambos checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 63 GB solo para pesos, más overhead de KV cache; se recomienda GPU de 80 GB (A100 80GB, H100 80GB) para contexto moderado.
- VRAM estimada con cuantización de 8 bits: en torno a 32-35 GB, viable en A100 40GB o en configuraciones multi-GPU consumer.
- VRAM estimada con cuantización de 4 bits (si se generan pesos GGUF/AWQ, no publicados): en torno a 18-20 GB, lo que permitiría su uso en una RTX 4090 (24 GB) con contexto limitado.
- GPU recomendadas: A100 80GB o H100 para precisión completa; RTX 4090 / RTX 3090 solo con cuantización agresiva y contextos cortos.
- Opciones de despliegue: vLLM o TGI para safetensors en servidor; llama.cpp u Ollama requerirían convertir los pesos a GGUF, conversión no publicada por el autor.
- Latencia y throughput: no disponibles; deben medirse en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qhoenix/solyanka-31b | 31,27B | no disponible | Apache 2.0 | Gated en HF | Sin benchmarks ni model card |
| MachinePulseAI/karpo-decision-31B (modelo base) | no disponible en esta información | no disponible | no disponible | HF | Base directa del fine-tune |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma license | Abierto en HF | Alternativa de tamaño similar con benchmarks públicos |
| Modelos densos de ~30B de otras familias | ~30B | variable | variable | variable | Comparación pendiente de datos públicos del modelo |

La comparativa es necesariamente incompleta: sin benchmarks ni model card, no es posible situar solyanka-31b frente a alternativas en calidad. La referencia a Gemma 2 27B es orientativa por el tag "gemma4", no una equivalencia confirmada.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos, idiomas ni formato de prompt, lo que dificulta un uso responsable.
- Riesgo de alucinación no caracterizado: al no haber evaluación publicada, no puede acotarse la fiabilidad en tareas factuales.
- Licencia: se declara Apache 2.0, pero el modelo es un fine-tune de MachinePulseAI/karpo-decision-31B; conviene verificar que la licencia del modelo base permita la redistribución y el uso comercial con esta licencia.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para despliegues automatizados y CI/CD.
- Idiomas y contexto desconocidos: no puede asumirse soporte multilingüe ni una ventana de contexto concreta; debe medirse.
- Sin cuantizaciones oficiales: el uso en GPU consumer exige conversión propia a GGUF/AWQ, con el riesgo de degradación asociado.
- Fecha de creación futura en los metadatos (2026-12-05): conviene tratar los metadatos con cautela y verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/qhoenix/solyanka-31b
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Paper, blog, repositorio o demo: no disponible
