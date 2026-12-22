# Toddsanchez/Taco

## Resumen

Taco es un modelo publicado en Hugging Face por el usuario Toddsanchez, presentado como un ajuste fino (finetune) del modelo base AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF. El repositorio se creó el 22 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes, con un tamaño de repositorio de 0,0 GB, lo que indica que no contiene pesos publicados.

La model card es la plantilla por defecto de Hugging Face sin rellenar: todos los apartados de descripción, uso, entrenamiento y evaluación figuran como "[More Information Needed]". Los únicos metadatos reales son el dataset declarado (WhitzardAgent/CyberSecurity-1M), el idioma (inglés), la licencia (apple-amlr) y la referencia al modelo base.

Por su nombre y por el dataset asociado, el modelo parece orientado a tareas de ciberseguridad, pero no hay documentación técnica que lo confirme. Su relevancia práctica es muy limitada: sin pesos, sin ficha técnica y sin benchmarks, no es evaluable para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del modelo base sugiere un transformer de 30B, sin confirmar) |
| Parametros totales | no disponible (el nombre del modelo base indica 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base se distribuye en GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | apple-amlr |
| Formato de pesos | no disponible (el repositorio no contiene archivos; el modelo base es GGUF) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura de Taco. El campo `base_model` apunta a AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF, un modelo de 30.000 millones de parámetros en formato GGUF, lo que sugiere que Taco sería un ajuste fino sobre esa base, pero la model card no describe ni la arquitectura ni el procedimiento de ajuste.

El único dato de entrenamiento es el dataset declarado, WhitzardAgent/CyberSecurity-1M, que por su nombre indica un corpus de ciberseguridad de aproximadamente un millón de ejemplos. Se desconoce el número de tokens, la composición del dataset, si hubo RLHF o DPO, y cualquier innovación técnica. La métrica declarada en los metadatos es `hack/test_metric`, que no corresponde a ningún benchmark estándar conocido.

## Capacidades

- Generación de texto en inglés: única capacidad inferible de los metadatos de idioma.
- Ciberseguridad: el dataset declarado (CyberSecurity-1M) sugiere especialización en este dominio, sin confirmación documental.
- Razonamiento, código, matemáticas, visión: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de razonamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

No es posible proponer casos de uso concretos y realistas porque el repositorio no contiene pesos descargables (tamaño 0,0 GB), la model card está sin rellenar y no hay documentación de capacidades. Los únicos escenarios plausibles, condicionados a que el autor publique los pesos y la ficha técnica, serían:

- Análisis de informes de seguridad: si el ajuste sobre CyberSecurity-1M es efectivo, el modelo podría resumir y clasificar incidentes descritos en inglés.
- Asistencia en tareas de reconocimiento de vulnerabilidades: generación de explicaciones sobre CVEs o configuraciones inseguras, siempre con revisión humana.
- Clasificación de tráfico o logs de seguridad: etiquetado de eventos en inglés si el ajuste cubre ese tipo de datos.
- Generación de documentación técnica de seguridad: redacción de guías y procedimientos en inglés.
- Formación y concienciación: respuestas sobre conceptos de ciberseguridad en inglés.
- Investigación sobre ajuste fino en dominios especializados: comparar el efecto del dataset CyberSecurity-1M frente al modelo base.

En todos los casos, la viabilidad depende de que se publiquen los pesos, hoy ausentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica declarada es `hack/test_metric`, sin valor ni descripción, por lo que no es interpretable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Si se confirma el tamaño de 30B del modelo base, en GGUF Q4 requeriría aproximadamente 18-20 GB de VRAM, y en Q8 unos 32 GB, pero son estimaciones basadas únicamente en el nombre del modelo base.
- GPU recomendadas: no disponible. Para un modelo de 30B en cuantización baja serían necesarias GPU con 24 GB o más (RTX 4090, A6000) o varias GPU en paralelo; en FP16, A100 80 GB o H100.
- Cabe en GPU de consumo: probablemente solo en cuantizaciones agresivas (Q4) sobre GPU de 24 GB, sin confirmar.
- Opciones de despliegue: no disponible. El modelo base es GGUF, por lo que llama.cpp u Ollama serían los candidatos naturales si se publican pesos en ese formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No hay información suficiente sobre Taco (sin pesos, sin arquitectura documentada, sin benchmarks) para compararlo con alternativas. El único punto de referencia es su modelo base, AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF, del que tampoco se aportan datos comparativos en la información disponible.

## Limitaciones y advertencias

- Repositorio vacío: tamaño de 0,0 GB; no hay pesos descargables, por lo que el modelo no puede ejecutarse.
- Model card sin rellenar: todos los apartados técnicos figuran como "[More Information Needed]"; no hay documentación de uso, entrenamiento ni evaluación.
- Licencia apple-amlr: es una licencia específica de Apple cuyo texto no se detalla en la información disponible; deben revisarse sus restricciones antes de cualquier uso comercial.
- Riesgo de alucinación: no evaluable sin benchmarks ni documentación.
- Sesgos conocidos: no disponible.
- Dominio declarado de ciberseguridad: un modelo ajustado en este ámbito puede producir contenido sensible o incorrecto en tareas ofensivas; requiere supervisión humana.
- Idioma: solo inglés según los metadatos; no hay soporte documentado de castellano.
- Métrica `hack/test_metric` en los metadatos: no corresponde a ningún benchmark estándar y sugiere que la configuración del repositorio no está depurada.
- Sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Toddsanchez/Taco
- Modelo base: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Dataset declarado: https://huggingface.co/datasets/WhitzardAgent/CyberSecurity-1M
- Paper citado en los metadatos (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- DOI declarado: https://doi.org/10.57967/hf/12668
