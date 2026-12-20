# Xylolabs/INTELLECT-4-NVFP4

## Resumen

INTELLECT-4-NVFP4 es una cuantización en formato NVFP4 del modelo INTELLECT-4 de Prime Intellect, publicada por Xylolabs. Se trata de un empaquetado de pesos que reduce el tamaño del repositorio de 296,30 GB (MXFP8) a 166,44 GB repartidos en 44 shards, manteniendo sin cambios la atención, los expertos compartidos, los routers, los embeddings y la cabeza de salida. La cuantización se aplica únicamente a las 43 capas de expertos MoE enrutados (256 expertos por capa) con bloques de 16 elementos y escalas unificadas para `w1`/`w3`.

El modelo base, INTELLECT-4, es un Mixture-of-Experts de 284.000 millones de parámetros totales y 13.000 millones activos, post-entrenado a partir de DeepSeek-V4-Flash-Base para tareas agénticas de largo horizonte. Su rasgo diferencial es que se entrena de forma nativa como modelo de lenguaje recursivo (RLM): actúa escribiendo Python en un kernel persistente, invoca herramientas desde código, compacta su propio contexto y delega subtareas a sub-agentes. Soporta una ventana de contexto de 1 millón de tokens y tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`).

La relevancia de esta ficha concreta radica en que permite desplegar un MoE de 284B en un nodo de dos GPU Hopper o Blackwell con 141 GB cada una (mínimo 176 GB de VRAM total), algo inviable con los pesos MXFP8 o BF16 originales. La licencia MIT facilita el uso comercial, aunque la cuantización introduce una degradación medible que conviene cuantificar antes de llevarla a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts basada en DeepSeek-V4-Flash (`deepseek_v4` en transformers) |
| Parametros totales | 284B (modelo base INTELLECT-4) |
| Parametros activos | 13B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), bloques de 16 con escalas unificadas `w1`/`w3`; pesos originales del base en MXFP8 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (44 shards, 166,44 GB), etiqueta `modelopt`; compatible con `transformers` y vLLM (`modelopt_fp4`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts derivado de DeepSeek-V4-Flash-Base, con 284B parámetros totales y 13B activos por token. El post-entrenamiento de INTELLECT-4 se realizó con `prime-rl` y `verifiers` (repositorios de Prime Intellect) orientado a trabajo agéntico de largo horizonte. El modelo se entrena de forma nativa como RLM: en lugar de emitir únicamente texto, escribe Python en un kernel persistente desde el que llama a herramientas, compacta su contexto para superar la ventana y delega subtareas a sub-agentes. Dispone de tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y un renderer propio del repositorio `renderers`, sin plantilla Jinja de chat.

La cuantización de Xylolabs afecta exclusivamente a las 43 capas de expertos MoE enrutados, con 256 expertos por capa, aplicando NVFP4 en bloques de 16 y escalas unificadas para las proyecciones `w1`/`w3`. El resto de componentes (atención, expertos compartidos, routers, embeddings y cabeza de salida) permanece en su precisión original. Se ofrecen dos variantes: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits), ambas con el mismo tamaño de 166,44 GB.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo configurables (`low`, `high`, `max`).
- Ejecución de código Python en un kernel persistente como mecanismo principal de acción (modelo de lenguaje recursivo).
- Llamada a herramientas desde código (tool calling) y orquestación de sub-agentes para delegar subtareas.
- Compactación autónoma de contexto para operar más allá de la ventana nominal de 1M tokens.
- Trabajo agéntico de largo horizonte, con puntuaciones reportadas de 54,3% global, 43,2% en programación y 62,0% en trabajo de conocimiento en el harness nativo.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información proporcionada).
- Modalidad únicamente textual: sin visión ni audio.
- Requiere un renderer personalizado del repositorio `renderers`; no usa plantilla Jinja estándar.

## Casos de uso

- Agentes autónomos de programación: el modelo puede escribir y ejecutar Python en un kernel persistente, invocar herramientas desde ese código y compactar su contexto, lo que lo hace adecuado para tareas de ingeniería que abarcan muchos pasos y archivos.
- Pipelines de CI/CD con corrección automática: con 1M tokens de contexto y capacidad de tool calling, puede analizar logs extensos, localizar la causa de un fallo y proponer o aplicar un parche dentro del mismo bucle agéntico.
- Investigación y análisis documental de gran volumen: la ventana de 1M tokens permite cargar repositorios completos, expedientes o corpus técnicos y razonar sobre ellos sin troceado agresivo.
- Orquestación multi-agente: el modelo puede actuar como planificador que delega subtareas a sub-agentes, útil en sistemas donde se reparte el trabajo entre especialistas.
- Asistentes de desarrollo en IDE o CLI: integrado en un harness tipo Prime Agent, puede gestionar sesiones largas de refactorización con compactación de contexto automática.
- Evaluación comparativa de cuantizaciones: al publicarse junto a métricas de divergencia KL frente al modelo original, sirve como referencia para decidir entre W4A16 y W4A4 en despliegues con restricciones de VRAM.
- Servicio de inferencia en nodos de dos GPU: con vLLM y `--quantization modelopt_fp4` y `--tensor-parallel-size 2`, permite servir el modelo en infraestructura de 2x 141 GB, reduciendo el coste frente a los pesos MXFP8.

## Benchmarks y rendimiento

Las métricas publicadas corresponden a la fidelidad de la cuantización frente al modelo upstream `PrimeIntellect/INTELLECT-4` (commit `443d0b7be99c`), medidas en GPU NVIDIA CUDA sobre WikiText-2, chat y texto reservado, con 8.176 tokens predichos por partición:

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held-out KL | Mean KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 166,44 GB | 0,060188 | 0,014937 | 0,020830 | 0,031985 | 93,97% |
| Xylolabs NVFP4 (W4A4) | 166,44 GB | 0,165349 | 0,028501 | 0,037891 | 0,077247 | 90,86% |

Para el modelo base INTELLECT-4 se reporta una puntuación global de 54,3%, 43,2% en programación y 62,0% en trabajo de conocimiento en su harness nativo (Prime Agent). La model card menciona una comparativa frente a GLM-5.3 Flash, DeepSeek-V4-Flash-0731, Inkling 2 y Beam 1.0, pero el desglose completo no está incluido en la información disponible.

## Requisitos de hardware

- VRAM mínima: 176 GB totales, distribuidos en 2 GPU Hopper o Blackwell de 141 GB cada una.
- GPU recomendadas: H100/H200 (Hopper) o B200 (Blackwell) en configuración de 2 unidades; no cabe en GPU de consumo (RTX 4090, 24 GB) ni en una única GPU de 80 GB.
- Despliegue: vLLM con `--tensor-parallel-size 2 --quantization modelopt_fp4 --trust-remote-code`; también compatible con `transformers` (etiqueta `modelopt`).
- Almacenamiento: 166,44 GB de pesos en 44 shards safetensors, más espacio temporal para carga.
- Latencia y throughput: no disponible en la información proporcionada.
- Nota: el recuento de parámetros del repositorio no está verificado; las cifras de VRAM se derivan del tamaño de pesos publicado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / tamano | Notas |
|---|---|---|---|---|---|
| INTELLECT-4-NVFP4 (Xylolabs) | 284B totales, 13B activos | 1M | MIT | NVFP4, 166,44 GB | Cuantización de INTELLECT-4; Mean KL 0,031985 (W4A16) |
| INTELLECT-4 (PrimeIntellect, MXFP8) | 284B totales, 13B activos | 1M | MIT | MXFP8, 296,30 GB | Referencia de fidelidad; requiere más VRAM |
| DeepSeek-V4-Flash-0731 | no disponible | no disponible | no disponible | no disponible | Modelo base de INTELLECT-4 según la model card |
| GLM-5.3 Flash | no disponible | no disponible | no disponible | no disponible | Comparado en la evaluación del modelo base |
| Inkling 2 / Beam 1.0 | no disponible | no disponible | no disponible | no disponible | Comparados en la evaluación del modelo base |

Los datos de parámetros, contexto y licencia de los modelos alternativos no están incluidos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce degradación medible: la variante W4A4 multiplica por más de dos la divergencia KL media respecto a W4A16 (0,077247 frente a 0,031985) y baja el acuerdo Top-1 de 93,97% a 90,86%. Para tareas sensibles conviene validar W4A16 primero.
- Solo se cuantizan los expertos MoE enrutados; el resto de capas mantiene la precisión original, por lo que el ahorro de memoria es parcial y no escala linealmente con el número de bits.
- El modelo base es de modalidad exclusivamente textual: no hay visión ni audio.
- No se especifican idiomas soportados; el comportamiento multilingüe no está documentado.
- Requiere `--trust-remote-code` en vLLM y un renderer personalizado del repositorio `renderers`; no funciona con plantillas Jinja estándar, lo que complica la integración en stacks convencionales.
- El modelo está orientado a un harness específico (Prime Agent) y sus benchmarks se midieron en ese entorno; el rendimiento puede diferir en otros harnesses.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo agéntico que ejecuta código, los errores pueden propagarse a acciones reales.
- Licencia MIT en el empaquetado de cuantización (Copyright 2026 Jiyong Youn y Xylolabs Inc.) y en el modelo base; conviene revisar `LICENSE` y `NOTICE` del repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin verificación independiente de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Variante BF16 del base: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Modelo base de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Variante Strata de Xylolabs: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model
- Informe técnico: https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog de INTELLECT-4: https://www.primeintellect.ai/blog/intellect-4
- Repositorio prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- Repositorio verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Harness Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- Renderers: https://github.com/PrimeIntellect-ai/renderers
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
