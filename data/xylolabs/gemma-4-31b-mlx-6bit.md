# Xylolabs/gemma-4-31B-MLX-6bit

## Resumen

gemma-4-31B-MLX-6bit es una cuantizacion en 6 bits del modelo google/gemma-4-31B, publicada por Xylolabs en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base lo desarrolla Google DeepMind y forma parte de la familia Gemma 4, una coleccion de modelos multimodales de pesos abiertos que procesan texto e imagen (y audio en las variantes E2B, E4B y 12B) y generan texto. La version 31B es el modelo denso de mayor tamano de la familia y esta orientada a despliegue en estaciones de trabajo y GPUs de consumo alto.

El modelo resuelve tareas de generacion de texto, razonamiento con modos de pensamiento configurables, codigo, matematicas y comprension de imagenes, con una ventana de contexto de hasta 256K tokens y soporte de mas de 140 idiomas. Emplea una atencion hibrida que intercala atencion local de ventana deslizante con atencion global completa, con Keys y Values unificadas en las capas globales y Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos.

Esta ficha concreta es relevante porque ofrece los pesos del modelo en 6 bits (25,88 GB) con una degradacion medida muy baja respecto a la referencia BF16 en GPU: divergencia KL de 0,004053 en WikiText-2 con un 97,15% de coincidencia top-1, y 0,002018 de KL en chat con un 98,24% de top-1. Eso permite ejecutar un modelo de 30.697 millones de parametros en equipos Apple con memoria unificada, manteniendo una fidelidad cercana al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + atencion global completa, Keys y Values unificadas en capas globales, p-RoPE) |
| Parametros totales | 30.697.345.280 (30,7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 256K tokens (modelos medianos de la familia Gemma 4) |
| Tipos de cuantizacion | 6 bits (esta version); el autor publica tambien 8 bits, 4 bits y 3 bits |
| Idiomas soportados | mas de 140 idiomas (familia Gemma 4); lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx), repo de 25,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30,7B parametros con una atencion hibrida: las capas alternan atencion local de ventana deslizante con atencion global completa, garantizando que la ultima capa sea siempre global. Para reducir el coste de memoria en contextos largos, las capas globales usan Keys y Values unificadas y aplican Proportional RoPE (p-RoPE). El modelo es multimodal de entrada (texto e imagen, con soporte de relacion de aspecto y resolucion variables) y genera solo texto; las variantes E2B, E4B y 12B anaden audio de forma nativa. La familia incorpora modos de pensamiento configurables y soporte nativo del rol `system`.

No se dispone de datos detallados sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base en la informacion proporcionada. Esta publicacion concreta es una conversion y cuantizacion a 6 bits realizada por Xylolabs sobre los pesos de google/gemma-4-31B (revision `5bbc2fb1c1b2`), con metricas de fidelidad calculadas frente a una referencia BF16 en GPU completa. La cuantizacion preserva la arquitectura y el comportamiento del original; la innovacion de esta ficha es la metodologia de evaluacion de la perdida por cuantizacion (KL, top-1 y verificacion de respuestas).

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Generacion y comprension de codigo, con mejoras notables en benchmarks de programacion segun la familia.
- Matematicas y razonamiento multi-paso.
- Vision: entrada de imagenes con soporte de relacion de aspecto y resolucion variables.
- Soporte nativo de function calling y tool calling, orientado a flujos agenticos.
- Capacidades agenticas y razonamiento multi-paso para agentes autonomos.
- Multilingue: mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Contexto largo de hasta 256K tokens para documentos extensos y conversaciones multi-turno.
- No incluye audio en esta variante de 31B (el audio es nativo solo en E2B, E4B y 12B).

## Casos de uso

- Asistente de codigo en local: el modelo puede autocompletar, explicar y refactorizar codigo en un portatil o estacion Apple Silicon con 32 GB o mas de memoria unificada, gracias a los 25,88 GB del checkpoint en 6 bits y a su soporte de tool calling para integrarse con editores y terminales.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (hasta 256K tokens) para mantener el historial completo de la sesion y consultar documentacion de producto sin truncar.
- Analisis de documentos e imagenes: al aceptar entrada de imagen con resolucion variable, puede extraer informacion de capturas, diagramas y formularios combinados con texto en un mismo prompt.
- Agentes autonomos de investigacion: su soporte nativo de function calling y razonamiento multi-paso permite encadenar busquedas, llamadas a APIs y sintesis de resultados en pipelines agenticos.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores, con la ventaja de ejecutarse en infraestructura propia sin enviar codigo a terceros.
- Razonamiento matematico y analisis tecnico: util para resolver problemas de varios pasos con el modo de pensamiento activado, verificando calculos y justificando cada paso.
- Procesamiento multilingue: traduccion, resumen y atencion en mas de 140 idiomas, adecuado para equipos con documentacion en varios idiomas.
- Prototipado rapido en Mac: al estar en formato MLX, permite experimentar con un modelo de 31B en un Mac Studio o MacBook Pro de gama alta sin GPU dedicada.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) del modelo base. Si incluye metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GPU completa:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Verificacion de respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta ficha) | 25,88 GB | 0,004053 | 97,15% | 0,002018 | 98,24% | 0,003243 | 97,22% | 7/7 |
| MLX 8-bit | 32,60 GB | 0,002090 | 97,67% | 0,001199 | 98,45% | 0,001777 | 97,94% | no disponible |
| MLX 4-bit | 17,73 GB | 0,031661 | 93,23% | 0,021049 | 94,20% | 0,032489 | 92,84% | no disponible |
| MLX 3-bit | 15,194 GB | 0,104080 | 87,33% | 0,056169 | 90,75% | 0,114637 | 87,53% | 7/7 |

La version de 6 bits ofrece un equilibrio claro: reduce el tamano un 20,6% respecto a 8 bits con una perdida de fidelidad moderada, y mejora sustancialmente la de 4 bits (KL de 0,004 frente a 0,032 en WikiText-2).

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 26 GB solo para los pesos en 6 bits; con cache KV para contexto largo se recomienda al menos 32 GB de memoria unificada y 48-64 GB para aprovechar ventanas de 128K-256K tokens.
- Hardware objetivo: equipos Apple Silicon con MLX (Mac Studio, MacBook Pro con M3/M4 Max o Ultra). El formato no esta pensado para GPUs NVIDIA directamente.
- GPU dedicadas: no aplica a esta version MLX; para NVIDIA habria que usar los pesos originales de google/gemma-4-31B en safetensors BF16 (unos 61 GB) o cuantizaciones GGUF/AWQ de terceros.
- Cabe en GPU de consumo: en el ecosistema Apple, si, en equipos con 32 GB o mas de memoria unificada; en NVIDIA consumer (RTX 4090 de 24 GB) no cabria en 6 bits sin offloading.
- Opciones de despliegue: runtime MLX (mlx-lm) en macOS; para otros entornos, los pesos del modelo base con vLLM, TGI o llama.cpp (estos ultimos requeririan conversion a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Fidelidad/tamano |
|---|---:|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-6bit | 30,7B | 256K | MLX safetensors 6-bit | apache-2.0 | 25,88 GB, KL WikiText-2 0,004053 |
| Xylolabs/gemma-4-31B-MLX-8bit | 30,7B | 256K | MLX safetensors 8-bit | apache-2.0 | 32,60 GB, KL 0,002090 |
| Xylolabs/gemma-4-31B-MLX-4bit | 30,7B | 256K | MLX safetensors 4-bit | apache-2.0 | 17,73 GB, KL 0,031661 |
| google/gemma-4-31B (base) | 30,7B | 256K | safetensors BF16 | apache-2.0 | referencia BF16, sin perdida de cuantizacion |

Frente a alternativas de otros fabricantes del mismo rango (por ejemplo, modelos densos de 30-35B en formato GGUF o AWQ), no se dispone de datos comparativos de benchmarks en la informacion proporcionada; la comparativa se limita a las variantes de cuantizacion del mismo modelo.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede producir afirmaciones plausibles pero falsas, especialmente en tareas factuales sin verificacion externa.
- Sesgos: no se documentan en la informacion disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento, que tampoco se detallan.
- Perdida por cuantizacion: la version de 6 bits no es identica al original; la coincidencia top-1 es del 97-98%, por lo que en tareas de alta precision conviene validar con la version de 8 bits o el modelo base.
- Contexto e idioma: aunque la familia soporta 256K tokens y mas de 140 idiomas, no se especifica el rendimiento por idioma ni el comportamiento en contextos muy largos para esta cuantizacion concreta.
- Licencia: apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base google/gemma-4-31B y las condiciones de la familia Gemma 4 en la documentacion oficial.
- Plataforma: el formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a CUDA sin reconversion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta cuantizacion.
- Idiomas soportados: la lista concreta no esta disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-3bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
