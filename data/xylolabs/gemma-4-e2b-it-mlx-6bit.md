# Xylolabs/gemma-4-E2B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-E2B-it-MLX-6bit` es una version cuantizada a 6 bits, en formato MLX, del modelo `google/gemma-4-E2B-it` de Google DeepMind. El modelo base pertenece a la familia Gemma 4, una familia de modelos abiertos multimodales que procesan texto e imagen (y audio en las variantes E2B, E4B y 12B) y generan texto. La variante E2B es la mas pequena de la familia y esta disenada para ejecucion local en portatiles y dispositivos moviles.

Esta publicacion concreta es un trabajo de conversion y cuantizacion de Xylolabs, orientado al ecosistema MLX de Apple (Apple Silicon). El repositorio ocupa 3,9 GB y se distribuye bajo licencia Apache 2.0. Su relevancia practica radica en que permite ejecutar un modelo multimodal de la familia Gemma 4 con una perdida de fidelidad medida y documentada frente a la referencia BF16, lo que facilita la evaluacion de compromisos entre tamano y calidad antes de desplegar en produccion.

La model card incluye metricas de divergencia KL y acuerdo top-1 frente a BF16 para las variantes de 4, 6 y 8 bits del mismo autor, lo que permite comparar directamente el coste de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion local de ventana deslizante intercalada con atencion global completa (la ultima capa siempre es global); capas globales con Keys y Values unificados y Proportional RoPE (p-RoPE). Dense o MoE segun variante de la familia; no se especifica para E2B en la informacion disponible |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4; los medianos soportan 256K) |
| Tipos de cuantizacion | 6 bits (esta publicacion); el mismo autor publica variantes de 4 y 8 bits |
| Idiomas soportados | mas de 140 idiomas segun la familia Gemma 4; la ficha del repo no detalla la lista |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con un mecanismo de atencion hibrido: alterna atencion local de ventana deslizante con atencion global completa, garantizando que la capa final sea global. Las capas globales usan Keys y Values unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. La familia Gemma 4 incluye variantes densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto, imagen (con relacion de aspecto y resolucion variables), video y audio nativo en E2B, E4B y 12B.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de la familia menciona que los modelos estan disenados como razonadores con modos de pensamiento configurables, soporte nativo de function calling y soporte nativo del rol `system` en el prompt.

Esta publicacion concreta es una cuantizacion post-entrenamiento a 6 bits realizada por Xylolabs sobre los pesos BF16 de `google/gemma-4-E2B-it` (revision `4adf15748de9`). El autor documenta metricas de fidelidad frente a la referencia BF16: WikiText-2 KL de 0,015259 con 95,86 % de acuerdo top-1, Chat KL de 0,013337 con 96,27 % de acuerdo top-1, y Held-out KL de 0,014224 con 95,51 % de acuerdo top-1, ademas de una comprobacion de respuestas de 6/7.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal de imagen con soporte de relacion de aspecto y resolucion variables, y de video; audio nativo en las variantes E2B, E4B y 12B de la familia.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma.
- Soporte nativo de function calling para agentes autonomos.
- Soporte nativo del rol `system` en el prompt, lo que permite conversaciones mas estructuradas y controlables.
- Capacidades multilingues en mas de 140 idiomas.
- Razonamiento multi-paso y flujos agenticos.
- Ejecucion local en portatiles y dispositivos moviles gracias al diseno optimizado para on-device de los modelos pequenos.

## Casos de uso

- Asistente conversacional local en portatil: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite mantener historiales largos y documentos de referencia en memoria sin depender de la nube.
- Analisis de imagenes en el dispositivo: al ser un modelo image-text-to-text, puede describir capturas, extraer texto de imagenes o responder preguntas sobre documentos escaneados en local, util en entornos con requisitos de privacidad.
- Agentes autonomos con function calling: el soporte nativo de tool calling y del rol `system` permite construir agentes que invocan APIs externas y encadenan pasos de razonamiento en flujos multi-paso.
- Generacion de codigo asistida en el editor: el modelo puede completar y explicar codigo en local, integrándose en herramientas de desarrollo para Apple Silicon mediante MLX.
- Clasificacion y resumen de documentos largos: con 128K tokens de contexto y el mecanismo de atencion hibrida, es adecuado para resumir informes extensos o extraer informacion estructurada de contratos.
- Prototipado rapido de aplicaciones multimodales: al ocupar 3,9 GB en disco y ejecutarse con `mlx_lm`, permite iterar sobre prompts y flujos de vision-lenguaje en un Mac sin infraestructura GPU dedicada.
- Atencion al cliente automatizada en entornos con datos sensibles: la ejecucion local evita enviar conversaciones a servicios externos, y el soporte multilingue cubre usuarios en mas de 140 idiomas.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos publicados por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,89 GB | 0,015259 | 95,86 % | 0,013337 | 96,27 % | 0,014224 | 95,51 % | 6/7 |
| Xylolabs MLX 8-bit | 4,92 GB | 0,011198 | 96,35 % | 0,007131 | 97,20 % | 0,008520 | 96,82 % | no disponible |
| Xylolabs MLX 4-bit | 3,16 GB | 0,074310 | 89,26 % | 0,062272 | 91,67 % | 0,071292 | 89,96 % | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 3,9 GB en disco, lo que da una cota inferior aproximada del peso de los parametros en memoria; el autor advierte de que el recuento de parametros del repo no esta verificado y no debe inferirse de los pesos.
- GPU recomendadas: al estar en formato MLX, el despliegue natural es en Apple Silicon (chips de la serie M). No hay datos publicados sobre GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para alojar 3,9 GB de pesos mas la cache KV para contextos largos; el modelo base esta disenado para ejecucion en portatiles.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/gemma-4-E2B-it-MLX-6bit --prompt "Hello"`), y el Model Zoo de Xylolabs. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-6bit | no disponible | 128K | MLX, 6 bits | apache-2.0 | 3,89 GB; KL WikiText-2 0,015259; top-1 95,86 % |
| Xylolabs/gemma-4-E2B-it-MLX-8bit | no disponible | 128K | MLX, 8 bits | apache-2.0 | 4,92 GB; KL WikiText-2 0,011198; top-1 96,35 % |
| Xylolabs/gemma-4-E2B-it-MLX-4bit | no disponible | 128K | MLX, 4 bits | apache-2.0 | 3,16 GB; KL WikiText-2 0,074310; top-1 89,26 % |
| google/gemma-4-E2B-it (BF16) | no disponible | 128K | safetensors | apache-2.0 | Referencia sin cuantizar |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce perdida de fidelidad frente a BF16: el acuerdo top-1 baja al 95,86 % en WikiText-2 y al 95,51 % en held-out, y la comprobacion de respuestas es de 6/7.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse el tamano real del modelo ni los requisitos de VRAM a partir del tamano de los pesos.
- El modelo esta en formato MLX, por lo que el despliegue fuera de Apple Silicon no esta soportado de forma nativa segun la informacion disponible.
- No se han publicado benchmarks de tareas estandar, por lo que no hay evidencia publicada del rendimiento en razonamiento, codigo o matematicas de esta variante cuantizada.
- Riesgo de alucinacion: no hay datos especificos para esta cuantizacion; aplican las limitaciones generales de los modelos de lenguaje.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La lista completa de idiomas soportados no esta detallada en la ficha del repositorio; solo se indica el dato de familia de mas de 140 idiomas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y avisos correspondientes; consultar el archivo LICENSE del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind: https://deepmind.google/models/gemma/
