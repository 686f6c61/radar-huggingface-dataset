# stdlogits/drowse-web-olmicro-275m-base

## Resumen

Drowse-web-olmicro-275m-base es un modelo de lenguaje de tipo base (completion sin instrucciones) derivado de allenai/olmicro-275m-base, publicado por stdlogits para su uso en drowse.ai, una aplicación que ejecuta el modelo en el dispositivo del usuario mediante WebGPU. El modelo está pensado para generar texto y, sobre todo, para ser leído y dirigido durante la generación: el repositorio incluye pesos, tokenizador y un paquete de geometría (estadísticas neutras y variedades de conceptos por defecto para cada contexto).

Con 275.493.760 parámetros, el modelo cabe holgadamente en GPU de consumo y en navegador. Se distribuye en pesos de media precisión (float16) con cómputo en float32, y soporta dos longitudes de contexto: 2048 y 4096 tokens. Su relevancia actual radica en dos factores: la tendencia a ejecutar modelos pequeños directamente en el navegador con WebGPU y el interés creciente en interpretabilidad y control de la generación (steering) sin infraestructura de servidor.

El repositorio pesa aproximadamente 0,6 GB e incluye artefactos de navegador con revisiones inmutables y verificación por SHA-256. El autor publica por separado las "lentes" R y S del modelo en el repositorio stdlogits/drowse-web-olmicro-275m-base-instruments.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de allenai/olmicro-275m-base; la model card no detalla más) |
| Parámetros totales | 275.493.760 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantización | float16 (pesos) con cómputo en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-artifact-licenses (ver LICENSES.md; licencia aplicada por componente) |
| Formato de pesos | safetensors con código personalizado (custom_code) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre el número de capas, dimensiones, mecanismos de atención ni datos de entrenamiento. Se sabe que el modelo parte de allenai/olmicro-275m-base y que el checkpoint original se convierte a pesos float16 mediante el script `browser-runtime/convert_f16_artifacts.py` del repositorio stdlogits/drowse.ai.

La innovación destacable no está en el entrenamiento del modelo sino en el artefacto que lo acompaña: un paquete de geometría con estadísticas neutras y variedades de conceptos (manifolds) por defecto, ajustadas con el motor melatonin (el motor WebGPU de drowse), que permiten leer y dirigir la generación en el navegador. Las lentes R y S se distribuyen en un repositorio separado. No se documentan pasos de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en modo completion (modelo base, sin afinado de instrucciones documentado).
- Lectura y control de la generación: el paquete de geometría permite inspeccionar y dirigir el proceso de generación mediante estadísticas neutras y variedades de conceptos.
- Ejecución en el dispositivo del navegador mediante WebGPU, con el motor melatonin.
- Dos ventanas de contexto configurables (2048 y 4096 tokens).
- Verificación de integridad de los artefactos mediante SHA-256 y revisiones inmutables del repositorio.
- Las lentes R y S permiten interpretar el comportamiento interno del modelo (repositorio de instrumentos separado).
- Soporte de tool calling, agentes, visión, audio o modo razonamiento: no documentado.

## Casos de uso

- Generación de texto en el navegador sin servidor: la aplicación drowse.ai descarga los pesos y ejecuta la inferencia con WebGPU en el dispositivo del usuario, lo que elimina la necesidad de infraestructura de GPU y mantiene los datos en local.
- Investigación en interpretabilidad: el paquete de geometría y las lentes R y S permiten analizar representaciones internas y experimentar con técnicas de lectura del modelo sin montar un entorno de ejecución completo.
- Control de la generación (steering): las variedades de conceptos por defecto permiten dirigir el texto generado hacia o lejos de determinados conceptos, útil para estudios de alineación, sesgo y control fino.
- Experimentos reproducibles: cada descarga está fijada a una revisión inmutable y verificada con SHA-256, lo que facilita reproducir resultados obtenidos por otros investigadores.
- Prototipado educativo: un modelo de 275 millones de parámetros que se ejecuta en un navegador es adecuado para demostraciones docentes sobre transformers, cuantización en float16 y ejecución en WebGPU.
- Validación de pipelines de artefactos: el script de conversión y los manifiestos con digests permiten probar cadenas de conversión de checkpoints a artefactos de navegador y su verificación de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 0,55 GB solo para los pesos en float16 (275,5 millones de parámetros × 2 bytes), más memoria para activaciones y caché KV; con contexto de 4096 tokens, el total esperado se mantiene en el rango de 1-2 GB.
- GPU recomendadas: cualquier GPU compatible con WebGPU para la ejecución en navegador; en servidor, GPU modestas del tipo T4, L4 o incluso GPU de consumo son más que suficientes por el tamaño del modelo.
- GPU de consumo: cabe sin problemas en RTX 3060, RTX 4060, RTX 4090 o GPUs de portátil con 4 GB o más; también en GPUs integradas con soporte WebGPU, aunque el rendimiento será menor.
- Despliegue: el motor oficial es melatonin (WebGPU, en el navegador). Los pesos safetensors con custom_code no son directamente compatibles con vLLM, llama.cpp u Ollama sin conversión adicional; no se documentan guías de conversión a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drowse-web-olmicro-275m-base | 275,5 M | 2048 y 4096 tokens | no disponible | other / mixed-artifact-licenses | Hugging Face + aplicación drowse.ai |
| allenai/olmicro-275m-base | 275 M (aprox.) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos base < 500M | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base (completion): no está afinado para seguir instrucciones, por lo que se espera un rendimiento pobre como asistente conversacional directo.
- La model card no detalla datos de entrenamiento ni evaluación de sesgos; se debe asumir que hereda los sesgos del corpus de allenai/olmicro-275m-base.
- Riesgo de alucinación: como cualquier modelo de lenguaje pequeño, tenderá a producir texto plausible pero incorrecto; con 275 millones de parámetros la precisión factual será limitada.
- Idiomas: no se documentan los idiomas soportados; no asumir multilingüismo.
- Licencia por componente (mixed-artifact-licenses): es obligatorio revisar LICENSES.md antes de cualquier uso comercial, ya que los pesos y los artefactos de geometría pueden tener condiciones distintas.
- Ejecución: está pensada para el motor melatonin sobre WebGPU; usarla con otros motores requiere conversión y no está garantizada.
- Artefactos de navegador: no descargar manualmente los ficheros; la aplicación drowse.ai fija las revisiones y verifica los SHA-256, lo que evita discrepancias de versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-275m-base
- LICENSES.md: https://huggingface.co/stdlogits/drowse-web-olmicro-275m-base/blob/main/LICENSES.md
- Repositorio de instrumentos (lentes R y S): https://huggingface.co/stdlogits/drowse-web-olmicro-275m-base-instruments
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base/tree/04437a6ce781aa9fbd3063f74d372cf7e1999c06
- Aplicación drowse.ai: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
