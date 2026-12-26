# ProjectZoomie/Qwen3.5-9B-Zoomie

## Resumen

Qwen3.5-9B-Zoomie es un paquete de pesos cuantizados del modelo base Qwen/Qwen3.5-9B, publicado por el usuario ProjectZoomie en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión a formatos propietarios nativos de Zoomie (ficheros `model.zoomie`) generados a partir del checkpoint oficial de Qwen en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. El repositorio ocupa 28,7 GB e incluye varias variantes de cuantización y un borrador para decodificación especulativa.

La relevancia de este repositorio reside en que empaqueta Qwen3.5-9B en cuantizaciones NVFP4 de baja precisión (6,46 GiB y 5,36 GiB) junto con un drafter DFlash de 0,92 GiB, lo que facilita el despliegue en entornos con memoria reducida siempre que se utilice la herramienta Zoomie. El modelo base es un transformer de 9B parámetros con licencia Apache 2.0; los detalles de arquitectura, longitud de contexto y datos de entrenamiento del modelo base no figuran en la información disponible en este repositorio.

El paquete se publicó el 20 de diciembre de 2026 y se actualizó el 25 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta. Su uso está orientado a la inferencia con la herramienta Zoomie (repositorio en GitHub) y no incluye pesos en safetensors convencionales, pese a que la etiqueta de formato del repositorio menciona safetensors y compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen/Qwen3.5-9B; detalles de arquitectura del base no disponibles) |
| Parametros totales | 9B (según el nombre del modelo base; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y NVFP4-Compact; además, borrador DFlash para decodificación especulativa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario Zoomie (`model.zoomie` y `drafter.zoomie`); etiquetas del repo: safetensors, compressed-tensors |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor, sino una redistribución cuantizada de Qwen/Qwen3.5-9B. La arquitectura, el número de capas, el mecanismo de atención y los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) pertenecen al modelo base y no se detallan en la información proporcionada; por tanto, deben consultarse en la model card original de Qwen/Qwen3.5-9B. El modelo base se cita en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`.

La innovación aportada por este repositorio es el empaquetado en formato Zoomie, con dos variantes de cuantización NVFP4 (6,46 GiB y 5,36 GiB) y un drafter DFlash (0,92 GiB) para decodificación especulativa, que permite que un modelo pequeño proponga varios tokens a la vez y el modelo principal los verifique, acelerando la generación. Cada carpeta de variante incluye un `model.zoomie`, un registro del checkpoint de origen sin pesos, la receta de cuantización, una tarjeta con la comprobación del modelo y un `build.toml` que define la construcción con `[model] pack` y la ruta de la carpeta.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas de Qwen3.5-9B, no detalladas en la información disponible.
- Generación de código y matemáticas: presumibles por la familia Qwen, pero no documentadas en este repositorio.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no listados).
- Decodificación especulativa mediante el drafter DFlash incluido.
- Memoria reducida mediante cuantización NVFP4 y NVFP4-Compact.

## Casos de uso

- Despliegue en servidores con VRAM limitada: las variantes NVFP4 (6,46 GiB) y NVFP4-Compact (5,36 GiB) reducen la huella de memoria frente a pesos de 9B en FP16, permitiendo servir el modelo en GPU de gama media.
- Inferencia en estación de trabajo con GPU consumer: con 6 a 7 GiB de VRAM disponible para pesos, un equipo con RTX 4070/4080/4090 puede cargar una variante NVFP4, siempre que Zoomie soporte el hardware.
- Aceleración de la generación con decodificación especulativa: el drafter DFlash de 0,92 GiB propone tokens candidatos que el modelo principal verifica, reduciendo la latencia en tareas de generación larga.
- Experimentación en investigación sobre cuantización NVFP4: el repositorio documenta las recetas y el `build.toml` de cada variante, sirviendo como referencia reproducible para probar cuantización de baja precisión en modelos de 9B.
- Integración en pipelines de generación con Zoomie: los ficheros `model.zoomie` y `drafter.zoomie` se cargan directamente desde la herramienta Zoomie, por lo que el caso natural es cualquier flujo de inferencia construido sobre ese runtime.
- Evaluación comparativa de variantes: disponer de NVFP4 y NVFP4-Compact permite medir el compromiso entre tamaño (6,46 GiB frente a 5,36 GiB) y calidad de salida en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos: 6,46 GiB (variante NVFP4), 5,36 GiB (NVFP4-Compact) y 0,92 GiB adicionales para el drafter DFlash.
- VRAM total recomendada: al menos 8-10 GiB considerando pesos, drafter y memoria de contexto/KV cache; el valor exacto no está disponible.
- GPU recomendadas: no especificadas por el autor; por tamaño de pesos cabe en GPU consumer con 8-12 GiB (por ejemplo, RTX 4070, RTX 4080, RTX 4090) y en GPU de datacenter (A100, H100) si Zoomie soporta la arquitectura.
- Opciones de despliegue: exclusivamente Zoomie, según la documentación del repo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el drafter DFlash está pensado para reducir la latencia mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Zoomie | 9B | no disponible | NVFP4, NVFP4-Compact + drafter DFlash | Apache 2.0 | Hugging Face (ProjectZoomie) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Pesos originales (no especificados) | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas de 9B cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base Qwen/Qwen3.5-9B, del que este repositorio es una cuantización en formato Zoomie; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización a NVFP4: la precisión de salida puede degradarse respecto al modelo base en tareas sensibles (razonamiento matemático, código), aunque no hay datos de calidad publicados.
- Solo utilizable con la herramienta Zoomie: los pesos están en formato propietario `model.zoomie`, no en safetensors ni GGUF estándar, lo que limita su uso en runtimes habituales como vLLM, llama.cpp u Ollama.
- La etiqueta del repositorio incluye safetensors y compressed-tensors, pero la model card describe únicamente ficheros Zoomie; conviene verificar el contenido real antes de integrarlo.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero deben respetarse las condiciones de atribución y los avisos de la licencia original de Qwen.
- Sesgos y riesgo de alucinación: no documentados en este repositorio; deben asumirse los del modelo base Qwen3.5-9B.
- Sin datos de benchmarks, idiomas ni contexto: no es posible validar su calidad frente al modelo base sin evaluaciones propias.
- Sin descargas ni likes en el momento de la consulta: proyecto de autor individual sin validación comunitaria visible.
- El tamaño total del repo (28,7 GB) es mayor que la suma de los pesos cuantizados, probablemente por copias o registros adicionales; conviene revisar el uso de disco antes de clonarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ProjectZoomie/Qwen3.5-9B-Zoomie
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Zoomie (GitHub): https://github.com/dillon-blake/Zoomie
- Variante NVFP4: https://huggingface.co/ProjectZoomie/Qwen3.5-9B-Zoomie/tree/main/nvfp4
- Variante NVFP4-Compact: https://huggingface.co/ProjectZoomie/Qwen3.5-9B-Zoomie/tree/main/nvfp4-compact
- Drafter DFlash: https://huggingface.co/ProjectZoomie/Qwen3.5-9B-Zoomie/tree/main/dflash
