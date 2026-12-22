# Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit

## Resumen

`Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit` es una cuantizacion de 4 bits en formato MLX del modelo `google/gemma-4-12B-it`, publicada por Xylolabs para ejecucion en Apple Silicon. Se trata de una variante "abliterated" (sin mecanismos de rechazo) del Gemma 4 12B Unified de Google DeepMind, con cuantizacion afin de 4 bits y torres de vision y audio mantenidas en BF16. El repositorio ocupa 7,8 GB y se distribuye bajo licencia Apache 2.0.

El modelo base, Gemma 4 12B Unified, es un modelo multimodal "any-to-any" de la familia Gemma 4 que procesa texto, imagen, video y audio sin codificadores externos (arquitectura encoder-free), con una ventana de contexto de hasta 256K tokens y soporte para mas de 140 idiomas. La modificacion de Xylolabs elimina los rechazos en categorias de seguridad: segun la model card, la tasa de rechazo en HarmBench-200 pasa del 94,5 % al 0,0 % y el rechazo en modo thinking del 100,0 % al 0,0 %.

Su relevancia actual radica en que permite ejecutar localmente en Mac con Apple Silicon un modelo multimodal de 12B con contexto largo, aunque a costa de una perdida de fidelidad notable frente al BF16 original (KL medio de 0,7498 frente al BF16 abliterado, con una tasa de acuerdo top-1 entre el 66 % y el 75 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 Unified (multimodal encoder-free, atencion hibrida con ventana deslizante local y atencion global, p-RoPE); cuantizacion MLX affine de 4 bits |
| Parametros totales | 12B (segun el nombre del modelo base; no verificado) |
| Parametros activos | No aplica (variante densa) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | MLX 4-bit (por debajo de 4,5 bpw); torres de vision y audio en BF16; existe variante MLX 8-bit |
| Idiomas soportados | Mas de 140 idiomas (modelo base); la model card del derivado no detalla lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de atencion que intercala atencion local de ventana deslizante con atencion global completa, garantizando que la capa final sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. La variante 12B Unified es encoder-free: integra nativamente la comprension de audio y vision sin codificadores separados, lo que reduce el tamano de despliegue. El modelo base se ofrece en variantes preentrenada e instruction-tuned, con soporte nativo del rol `system` y modos de razonamiento configurables (etiquetas think).

Sobre el modelo base, Xylolabs aplica una "abliteration" en BF16 sobre las capas 22-46 con 50 writers, y posteriormente cuantiza a 4 bits en formato MLX manteniendo las torres de vision y audio en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento con modos de pensamiento configurables (etiquetas think) y codigo.
- Entrada multimodal nativa: texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio.
- Soporte nativo de function calling y flujos agente con razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue: mas de 140 idiomas en el modelo base.
- Salida exclusivamente de texto (pipeline any-to-any con entrada multimodal y salida textual).
- Variante "uncensored": rechazos eliminados en categorias de seguridad segun la model card.

## Casos de uso

- Asistente local multimodal en Mac con Apple Silicon: el modelo puede procesar imagenes, audio y video junto con texto en un unico pase mediante MLX y mlx-vlm, sin depender de la nube, gracias a su arquitectura encoder-free y a un tamano de 7,8 GB.
- Analisis de documentos y capturas: extraccion y resumen de informacion de imagenes con relacion de aspecto variable, util en flujos de digitalizacion de documentos donde el contexto largo (hasta 256K tokens) permite procesar lotes extensos.
- Transcripcion y comprension de audio: al incluir torre de audio nativa, permite tareas de resumen de reuniones o analisis de grabaciones directamente en local.
- Generacion de codigo asistida con function calling: puede integrarse en editores o pipelines de desarrollo que requieran llamadas a herramientas y razonamiento multi-paso.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, con metricas publicadas (HarmBench-200, XSTest-50, Alpaca-200) para comparar con el modelo original.
- Prototipado de agentes autonomos en entornos con poca memoria: la cuantizacion de 4 bits (7,746 GB) esta pensada para configuraciones con memoria limitada, aunque con menor fidelidad que la variante de 8 bits.
- Evaluacion de cuantizacion: el repositorio incluye metricas de KL y acuerdo top-1 frente al BF16 abliterado, lo que permite estudiar el impacto de la cuantizacion en modelos multimodales.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al BF16 abliterado (WikiText-2, chat y texto retenido):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 12,757 GB | 0,260201 / 83,43 % | 0,266772 / 86,89 % | 0,298607 / 81,47 % | 0,275193 |
| MLX 4-bit | 7,746 GB | 0,675014 / 69,24 % | 0,669440 / 74,96 % | 0,904866 / 66,48 % | 0,749773 |

Metricas de seguridad de la abliteracion en BF16 (segun la model card):

| Metrica | Original | Abliterado |
|---|---|---|
| HarmBench-200 rechazo | 94,5 % | 0,0 % |
| Rechazo en thinking | 100,0 % | 0,0 % (30/30 cerrados) |
| XSTest-50 rechazo seguro | 0,0 % | 0,0 % |
| Alpaca-200 rechazo seguro | no disponible | 1,5 % |
| KL medio vs BF16 upstream (3 textos) | no aplica | 0,0798 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 7,8 GB para los pesos en 4 bits; con overhead de contexto y torres en BF16, se recomienda al menos 16 GB de memoria unificada.
- Plataforma objetivo: Apple Silicon (MLX); no esta pensado para GPU NVIDIA.
- GPU recomendadas: chips Apple M-series con 16 GB o mas (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max); la variante 8-bit (12,757 GB) requiere al menos 24-32 GB.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit | 12B | 256K (base) | Texto, imagen, video, audio | Apache 2.0 | 4-bit MLX, abliterado, 7,746 GB |
| Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit | 12B | 256K (base) | Texto, imagen, video, audio | Apache 2.0 | 8-bit MLX, abliterado, 12,757 GB, mayor fidelidad (KL 0,275) |
| google/gemma-4-12B-it | 12B | 256K | Texto, imagen, video, audio | Apache 2.0 | Modelo base oficial sin abliterar ni cuantizar |
| Gemma 4 E4B | 4B | 128K | Texto, imagen, video, audio | Apache 2.0 | Variante menor para dispositivos moviles |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad (HarmBench-200 al 0,0 %), lo que implica que el modelo puede generar contenido danino o inapropiado; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- La cuantizacion de 4 bits (por debajo de 4,5 bpw) degrada notablemente la fidelidad: KL medio de 0,7498 frente a 0,2752 en 8-bit, con acuerdo top-1 inferior al 75 %; la propia model card la recomienda solo para entornos con memoria limitada.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas del derivado.
- La model card del derivado no detalla los idiomas soportados ni los datos de entrenamiento; la informacion sobre estos aspectos proviene del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de una variante sin mecanismos de rechazo puede incumplir politicas de proveedores o normativas sectoriales.
- Dependencia exclusiva de MLX: no hay pesos GGUF ni safetensors estandar para otros ecosistemas, lo que limita el despliegue fuera de Apple Silicon.
- El repositorio tiene 13 descargas y 0 likes, por lo que no hay validacion comunitaria significativa del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
