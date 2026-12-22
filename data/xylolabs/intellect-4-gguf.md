# Xylolabs/INTELLECT-4-GGUF

## Resumen

INTELLECT-4-GGUF es la version cuantizada en formato GGUF del modelo INTELLECT-4 de Prime Intellect, un Mixture-of-Experts (MoE) de 284.000 millones de parametros totales y 13.000 millones activos, post-entrenado a partir de DeepSeek-V4-Flash-Base para tareas agenticas de largo horizonte. Esta distribucion concreta la publica Xylolabs, que convierte los tensores MXFP8 del release original a Q8_0 para su uso con `llama.cpp` upstream, manteniendo sin cambios los tensores BF16 y F32.

La relevancia del modelo radica en su enfoque nativo como recursive language model (RLM): opera escribiendo Python en un kernel persistente, invoca herramientas desde codigo, compacta su propio contexto para superar la ventana disponible y delega subtareas a sub-agentes. Con una longitud de contexto de 1 millon de tokens y tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`), esta orientado a flujos de trabajo agenticos sostenidos mas que a generacion de texto aislada.

La cuantizacion Q8_0 ocupa 305,07 GB repartidos en 8 ficheros y presenta una divergencia KL media de 0,005275 respecto al MXFP8 original, con un 97,50% de acuerdo top-1, lo que la convierte en una opcion de alta fidelidad para desplegar el modelo en infraestructura con memoria suficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (DeepSeek-V4-Flash), etiqueta `deepseek_v4` en GGUF |
| Parametros totales | 284.334.567.511 (~284B) |
| Parametros activos | 13B |
| Longitud de contexto | 1M tokens (ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0 (esta distribucion); el modelo base se publica en MXFP8 y BF16; existen tambien NVFP4 y Strata de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | MIT (identica al modelo base) |
| Formato de pesos | GGUF en 8 particiones (`INTELLECT-4-Q8_0-00001-of-00008.gguf` y siguientes) |

## Arquitectura y entrenamiento

INTELLECT-4 es un transformer con arquitectura Mixture-of-Experts derivada de DeepSeek-V4-Flash-Base, con 284B parametros totales y 13B activos por token. Prime Intellect lo post-entreno para trabajo agentico de largo horizonte, con entrenamiento realizado mediante las herramientas `prime-rl` y `verifiers` del propio laboratorio. El modelo se distribuye en precision MXFP8, y la conversion a GGUF de Xylolabs transforma los tensores MXFP8 (expertos enrutados, expertos compartidos y proyecciones de atencion) a Q8_0, copiando los tensores BF16 y F32 sin modificar.

El rasgo tecnico diferencial es su condicionamiento nativo como recursive language model: el modelo actua escribiendo codigo Python en un kernel persistente, llama a herramientas desde ese codigo, compacta su propio contexto cuando excede la ventana y delega subtareas a sub-agentes. Dispone de tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y utiliza un renderer personalizado del repositorio `renderers` de Prime Intellect en lugar de una plantilla Jinja. La evaluacion de la cuantizacion se ha realizado frente al MXFP8 upstream sobre WikiText-2, chat y texto reservado, con 8.176 tokens predichos por split.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Escritura y ejecucion de codigo Python en un kernel persistente como mecanismo principal de accion.
- Llamada a herramientas (tool calling) desde codigo, no solo mediante function calling estructurado.
- Comportamiento agentico multi-paso con delegacion de subtareas a sub-agentes.
- Compactacion autonoma de contexto para operar mas alla de la ventana de 1M tokens.
- Modo de razonamiento recursivo (RLM) nativo, pensado para el harness Prime Agent.
- Capacidad multilingue: no disponible (no se documentan idiomas en la informacion proporcionada).
- Modalidad exclusivamente textual: sin vision ni audio.

## Casos de uso

- Automatizacion de tareas de ingenieria de software de largo horizonte: el modelo puede escribir scripts en un kernel persistente, ejecutar comandos, inspeccionar resultados y corregir errores en iteraciones sucesivas, aprovechando sus 13B parametros activos para mantener coste de inferencia contenido frente a un modelo denso de 284B.
- Orquestacion de agentes con sub-agentes: gracias a la delegacion nativa, se puede usar como planificador central que reparte subtareas entre agentes especializados en pipelines de investigacion o procesamiento documental.
- Analisis de repositorios y bases de codigo extensas: la ventana de 1M tokens permite cargar contextos muy grandes, y la compactacion de contexto propia evita perder hilo en sesiones que superan ese limite.
- Pipelines de CI/CD con correccion automatica: integrado via `llama-server` con `--jinja`, el modelo puede recibir logs de fallo, proponer parches y validarlos ejecutando tests dentro de su kernel.
- Asistentes de investigacion de largo plazo: sesiones que acumulan muchas fuentes y necesitan resumir, compactar y consultar informacion de forma iterativa sin reiniciar el contexto.
- Despliegue on-premise con requisitos de licencia permisiva: la licencia MIT permite uso comercial sin restricciones, adecuado para entornos corporativos que no aceptan licencias con clausulas adicionales.
- Evaluacion de cuantizaciones y benchmarking interno: al incluir metricas KL y acuerdo top-1 frente al MXFP8, sirve como referencia reproducible para equipos que comparan formatos de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo documenta metricas de fidelidad de la cuantizacion frente al modelo MXFP8 original:

| Metrica | Valor |
|---|---|
| Tamano Q8_0 | 305,07 GB (284,1 GiB) en 8 partes |
| Wiki KL | 0,008043 |
| Chat KL | 0,003424 |
| Held-out KL | 0,004359 |
| Mean KL | 0,005275 |
| Mean Top-1 | 97,50% |

La evaluacion se realizo con 8.176 tokens predichos por split sobre WikiText-2, chat y texto reservado. La model card del modelo base menciona una puntuacion global de 54,3% (43,2% en codigo y 62,0% en trabajo de conocimiento) en su harness nativo, pero no se detallan los benchmarks individuales en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 284 GiB solo para pesos, mas la cache KV; con 1M tokens de contexto la cache KV puede ser muy grande, por lo que en la practica se recomienda limitar `-c` a valores como 32.768.
- GPU recomendadas: configuraciones multi-GPU de centro de datos (H100, A100 80GB, B200) agregando memoria suficiente para superar los 284 GiB; no cabe en una unica GPU comercial.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) con offload completo. Como alternativa, la model card sugiere `-ot exps=CPU` para mantener los expertos enrutados en RAM del sistema y descargar solo el resto a GPU.
- Opciones de despliegue: `llama.cpp` / `llama-server` con build igual o posterior a `80d05b1` (2026-12-19), ya que los ficheros usan la arquitectura `deepseek4`. Se recomienda `--jinja` y renderer personalizado de Prime Intellect.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Descarga: `hf download Xylolabs/INTELLECT-4-GGUF --include "INTELLECT-4-Q8_0-*"` (305,1 GB de repositorio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| INTELLECT-4-GGUF (Xylolabs) | 284B totales / 13B activos | 1M tokens | MIT | GGUF Q8_0 | Cuantizacion de INTELLECT-4 para `llama.cpp` |
| INTELLECT-4 (Prime Intellect) | 284B / 13B | 1M tokens | MIT | MXFP8, BF16 | Modelo base, harness Prime Agent |
| DeepSeek-V4-Flash-Base | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva INTELLECT-4 |
| Xylolabs INTELLECT-4 NVFP4 | 284B / 13B | 1M tokens | MIT | NVFP4 | Misma cuantizacion en otro formato |
| Xylolabs INTELLECT-4 Strata | 284B / 13B | 1M tokens | MIT | Strata | Misma cuantizacion en otro formato |

No se dispone de datos de rendimiento comparativo detallados entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente textual: no soporta vision, audio ni otras modalidades.
- No se documentan los idiomas soportados; no hay garantia de calidad multilingue fuera del ingles.
- El modelo esta disenado para su harness nativo (Prime Agent) y utiliza un renderer personalizado sin plantilla Jinja estandar, lo que puede degradar el comportamiento en harnesses genericos.
- Requiere builds recientes de `llama.cpp` (posteriores a `80d05b1`) por el uso de la arquitectura `deepseek4`; versiones antiguas no cargaran los ficheros.
- El requisito de memoria (284 GiB para pesos en Q8_0) limita el despliegue a infraestructura de centro de datos o configuraciones con offload parcial a CPU, con la penalizacion de latencia que ello implica.
- La cuantizacion Q8_0 introduce una divergencia pequena pero no nula frente al MXFP8 original (Mean KL 0,005275, Top-1 97,50%); para tareas sensibles a la fidelidad numerica conviene validar frente al modelo base.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion proporcionada.
- La licencia MIT es permisiva y permite uso comercial sin restricciones adicionales, pero se recomienda revisar `NOTICE` para conocer los cambios introducidos por la conversion.
- El modelo base es DeepSeek-V4-Flash-Base; las limitaciones y sesgos heredados de ese modelo no se detallan en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-GGUF
- Modelo base INTELLECT-4: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Version BF16: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Variante NVFP4 de Xylolabs: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4
- Variante Strata de Xylolabs: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model
- Informe tecnico: https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog: https://www.primeintellect.ai/blog/intellect-4
- Repositorio prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- Repositorio verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Harness Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- Renderers: https://github.com/PrimeIntellect-ai/renderers
- Repositorio de cuantizaciones Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/INTELLECT-4-GGUF/blob/main/BENCHMARKS.md
- Datos brutos de precision: https://huggingface.co/Xylolabs/INTELLECT-4-GGUF/blob/main/accuracy-by-size.csv
