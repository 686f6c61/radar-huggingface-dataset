# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, a su vez una version "abliterated" (con los mecanismos de rechazo eliminados mediante tecnicas de abliteration en dos pasadas) de mistralai/NemoChonk-Nano-95B-A7B-Preview. El modelo base es un Mixture-of-Experts de Mistral AI y NVIDIA (familia Mistral 5 Nano Preview, primera colaboracion de la Nemotron Coalition) con 95.2B parametros totales y 6.7B activos, ventana de contexto de 1M tokens y entrada multimodal texto+imagen.

La relevancia de esta ficha concreta radica en que ofrece una ruta de ejecucion local en hardware Apple Silicon con un peso de repositorio de 56.7 GB, manteniendo los expertos enrutados en MXFP4 nativo (group_size=32) bit-exacto, las proyecciones de texto no enrutadas en 8-bit affine calibrado (group_size=64) y los pesos de vision en BF16. El autor reporta una divergencia KL media de 0.04443 frente al modelo nativo sin cuantizar, con un Top-1 del 91.50% en las comprobaciones greedy.

Al tratarse de una variante "uncensored", el modelo elimina los filtros de rechazo del modelo original, lo que lo hace adecuado para investigacion sobre alineacion y seguridad, pero no para despliegues de produccion sujetos a politicas de contenido restrictivas. El soporte de `mistral_large5` en `mlx-lm` sigue pendiente, por lo que el repositorio incluye un loader Metal independiente (`mlx_mistral_large5.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) multimodal texto+imagen, familia Mistral 5 Nano Preview |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 4-bit (expertos enrutados en MXFP4 nativo, group_size=32; proyecciones de texto no enrutadas en 8-bit affine, group_size=64; vision en BF16) |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (MLX), tokenizer `tekken.json` |
| Tamano del repositorio | 56.7 GB |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada texto e imagen, salida texto |
| Reasoning effort | Low / High / Max (por defecto High) |
| Libreria | mlx |
| Modelo base | hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored (commit b53157c9e7) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de Mistral AI, coentrenado con NVIDIA a traves de la Nemotron Coalition. La arquitectura sigue el patron de transformer disperso con 95.2B parametros totales y 6.7B activos por token, lo que reduce el coste de inferencia a niveles de un modelo denso de ~7B manteniendo capacidad de frontera. El tokenizer es `n4-v6`, con un vocabulario de aproximadamente 262k tokens. La ventana de contexto alcanza 1M tokens, pensada para documentos largos y sesiones agenticas extendidas.

Sobre el modelo base se aplico un proceso de "abliteration" en dos pasadas para eliminar los mecanismos de rechazo (refusal), generando la variante Uncensored. Posteriormente, Xylolabs realizo la cuantizacion MLX 4-bit: los expertos enrutados permanecen en MXFP4 nativo bit-exacto, las proyecciones de texto no enrutadas se cuantizan a 8-bit affine con calibracion, y los pesos de vision se mantienen en BF16. El autor reporta una divergencia KL media de 0.04443 respecto al modelo nativo sin cuantizar, medida sobre WikiText-2, Mistral v15 chat y texto held-out (160x512 tokens), con un Top-1 del 91.50% en comprobaciones greedy y 7/7 en answer check.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de frontera con solo 6.7B parametros activos.
- Entrada multimodal: acepta texto e imagen, produce texto.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extensas.
- Reasoning effort configurable por peticion: Low (rapido), High (equilibrado, por defecto) y Max (razonamiento mas exhaustivo para tareas complejas).
- Soporte de tool calling y function calling, segun las guias de prompting del modelo base para flujos agenticos.
- Capacidades multilingues en aproximadamente 50 idiomas.
- Generacion de codigo, segun los benchmarks de FrontierCode 2.0-AA y Terminal-Bench 4.1.
- Modo "uncensored": los mecanismos de rechazo han sido eliminados mediante abliteration en dos pasadas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: la variante uncensored permite estudiar el comportamiento del modelo sin filtros de rechazo, util para analizar sesgos, robustez y mecanismos de refusal en entornos controlados de laboratorio.
- Ejecucion local en Apple Silicon: gracias al formato MLX 4-bit y al loader Metal incluido, el modelo puede ejecutarse en Macs con Apple Silicon para desarrollo y prototipado sin depender de GPUs NVIDIA.
- Atencion al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentos de referencia largos sin truncar contexto.
- Generacion de codigo en produccion: el soporte de tool calling y los resultados en Terminal-Bench 4.1 (32.8) lo hacen adecuado para pipelines de CI/CD y asistentes de programacion integrados.
- Procesamiento de documentos largos: analisis de contratos, informes o expedientes de cientos de miles de tokens con entrada de imagenes (escaneos, capturas) y salida de texto estructurado.
- Flujos agenticos multi-paso: con reasoning effort en Max y definicion explicita de herramientas, el modelo puede descomponer tareas complejas en pasos y llamar a funciones externas.
- Traduccion y resumen multilingue: cobertura de aproximadamente 50 idiomas con contexto largo, adecuado para resumir y traducir documentacion tecnica extensa.
- Copilotos de vision: interpretacion de imagenes combinada con razonamiento textual para asistencia en tareas de analisis visual.

## Benchmarks y rendimiento

Resultados del modelo base (Mistral 5 Nano Preview, reasoning effort Max) en Artificial Analysis Intelligence Index v5.0.2, segun la model card:

| Benchmark | Mistral 5 Nano Preview (Max) 95.2B/6.7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35.7 | 30.7 | 24.7 | 28.2 |
| AA-Briefcase v1.1 | 54.6 | 51.4 | 49.4 | 53.2 |
| AutomationBench-AA | 70.2 | 45.6 | 57.9 | 55.9 |
| GDP.pdf | 23.6 | 25.2 | 15.6 | 15.6 |
| FrontierCode 2.0-AA | 28.2 | 25.4 | 16.1 | 27.1 |
| Terminal-Bench 4.1 | 32.8 | 13.6 | 21.2 | 24.2 |
| Terminal-Bench-Science 0.1 | 18.1 | 5.7 | 5.0 | no disponible |

Calidad de la cuantizacion MLX-4bit frente al modelo nativo sin cuantizar (segun el autor, incluyendo el desplazamiento por abliteration):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56.62 GB | 4.52 | 0.04443 | 0.04176 | 0.03956 | 0.05198 | 91.50% | 7/7 |

No se han publicado resultados de benchmarks especificos para la variante Uncensored en la informacion disponible; los datos anteriores corresponden al modelo base y a la evaluacion de fidelidad de la cuantizacion.

## Requisitos de hardware

- El modelo base requiere 1x H100 o 1x H200 en FP8 segun la model card de Mistral.
- Esta variante MLX-4bit ocupa 56.7 GB en disco; la VRAM/unified memory necesaria para inferencia es no disponible de forma explicita, pero el tamano del repositorio da una cota inferior.
- Disenado para Apple Silicon con Metal; el repositorio incluye un loader independiente (`mlx_mistral_large5.py`) porque el soporte de `mistral_large5` en `mlx-lm` sigue pendiente.
- No cabe en GPUs consumer de gama media; se requiere hardware Apple Silicon con memoria unificada suficiente (no se especifica el minimo exacto).
- Opciones de despliegue: MLX (libreria nativa), con el loader Metal incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit | 95.2B / 6.7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MLX 4-bit) | Variante uncensored cuantizada para Apple Silicon |
| Mistral 5 Nano Preview (base) | 95.2B / 6.7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Modelo oficial con filtros de rechazo |
| Inkling 2 Small | 594B / 17B | no disponible | no disponible | no disponible | Comparado en AA Index v5.0.2 (30.7) |
| Qwen4 35B A3B | 35B / 3B | no disponible | no disponible | no disponible | Comparado en AA Index v5.0.2 (24.7) |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | no disponible | no disponible | Comparado en AA Index v5.0.2 (28.2) |

## Limitaciones y advertencias

- La variante "uncensored" elimina los mecanismos de rechazo del modelo base; puede generar contenido que el modelo original rechazaria. No es adecuada para despliegues de produccion con politicas de contenido restrictivas.
- La cuantizacion introduce una divergencia medible (Mean KL 0.04443, Top-1 91.50%) respecto al modelo nativo; en tareas sensibles a precision puede haber degradacion.
- El soporte de `mistral_large5` en `mlx-lm` esta pendiente; el uso depende de un loader Metal incluido en el repositorio, lo que anade riesgo de mantenimiento.
- El modelo base no esta disenado para diagnostico medico, asesoria legal ni decisiones de alto riesgo sin revision humana.
- No se dispone de informacion sobre sesgos conocidos especificos ni sobre el efecto de la abliteration en el rendimiento fuera de los benchmarks reportados.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse en el archivo LICENSE.md del repositorio.
- El repositorio tiene solo 8 descargas y 0 likes; la variante es muy reciente (creada en diciembre de 2026) y carece de validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original de Mistral: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en la model card)
- BENCHMARKS.md: incluido en el repositorio del modelo
- Organizacion Mistral en Hugging Face: https://huggingface.co/mistralai
