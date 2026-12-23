# Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit` es una cuantización de 4 bits en formato MLX del modelo `google/gemma-4-E4B-it`, realizada por el usuario Xylolabs (la model card atribuye la modificación y cuantización a hletrd). Se trata de una variante "abliterated" y "uncensored": se han eliminado las direcciones de rechazo en las capas 15 a 41 del modelo base, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaría.

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, con arquitectura híbrida de atención (ventana deslizante local intercalada con atención global), 42 capas, 4,5B parámetros efectivos (8B contando embeddings), ventana de contexto de 128K tokens y soporte multimodal de texto, imagen y audio. La cuantización MLX de 4 bits reduce el tamaño del repositorio a 6,3 GB, pensada para ejecución en Apple Silicon con memoria limitada.

Es relevante porque combina tres cosas poco habituales: un modelo multimodal pequeño (texto, imagen y audio) con contexto largo, una versión sin mecanismos de rechazo y un formato optimizado para hardware Apple. La contrapartida es una pérdida de fidelidad medible frente a la versión BF16 abliterated (KL medio de 0,118 frente a 0,019 en la variante de 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención local de ventana deslizante + atención global, p-RoPE en capas globales), multimodal texto/imagen/audio |
| Parametros totales | 4,5B efectivos (8B incluyendo embeddings) según el modelo base |
| Parametros activos | No aplica (variante densa; la familia tiene también variantes MoE) |
| Longitud de contexto | 128K tokens (modelo base E4B) |
| Tipos de cuantizacion | MLX 4-bit affine (por debajo de 4,5 bpw); torres de visión y audio sin cuantizar, en precisión original |
| Idiomas soportados | El modelo base soporta más de 140 idiomas; la model card de esta variante declara `en` y `ko` |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea una atención híbrida que intercala capas de atención local con ventana deslizante de 512 tokens y capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y RoPE proporcional (p-RoPE) para reducir el consumo de memoria en contextos largos. El vocabulario es de 262K tokens y el modelo incluye torres nativas de visión y audio, lo que permite entrada de texto, imagen y audio con salida de texto.

Sobre el proceso de modificación: la variante se obtiene mediante "abliteration" en BF16 sobre las capas 15 a 41 (54 matrices de escritura), seguida de una cuantización affine MLX de 4 bits. Según los datos de la model card, la abliteración reduce la tasa de rechazo en HarmBench-200 del 93,0% al 0,0%, y el rechazo en modo thinking del 100,0% al 0,0% (30 de 30 casos cerrados). En conjuntos de peticiones seguras, XSTest-50 mantiene 0,0% de rechazo (igual que el original) y Alpaca-200 queda en 1,0%. La divergencia KL media frente al BF16 abliterated es de 0,0310.

La cuantización de 4 bits introduce una degradación adicional medible: frente al BF16 abliterated, la variante MLX 4-bit obtiene KL de 0,1409 en WikiText-2 (top-1 del 86,48%), 0,0660 en chat (top-1 del 92,28%) y 0,1476 en texto held-out (top-1 del 87,42%), con un KL medio de 0,1182. La variante MLX 8-bit del mismo autor queda en 0,0191 de KL medio con top-1 superiores al 95%, lo que sitúa a la de 4 bits claramente por debajo en fidelidad.

## Capacidades

- Generación de texto con razonamiento y modos de pensamiento configurables (etiquetas think), heredados del modelo base.
- Procesamiento multimodal de entrada: texto, imagen con soporte de relación de aspecto y resolución variable, y audio (nativo en E2B, E4B y 12B).
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma, con soporte nativo de function calling.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües del modelo base (más de 140 idiomas), aunque la variante declara solo `en` y `ko`.
- Contexto largo de 128K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Comportamiento sin rechazo: el modelo no aplica negativas por contenido en los conjuntos evaluados (HarmBench-200 al 0,0%).
- Ejecución en Apple Silicon mediante `mlx-vlm`.

## Casos de uso

- Asistente local multimodal en Mac: el modelo puede describir imágenes, transcribir o interpretar audio y responder en texto usando `mlx_vlm.generate`, aprovechando la cuantización de 4 bits para caber en equipos con memoria unificada limitada.
- Análisis de documentos largos: con 128K tokens de contexto, es viable procesar contratos, informes o expedientes completos en una sola pasada sin troceado agresivo.
- Generación de código en flujos locales: el soporte de function calling y el rendimiento en tareas de código del modelo base permiten integrarlo en asistentes de edición o scripts de automatización en local.
- Investigación sobre seguridad y alineación: la variante abliterated sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando tasas de negativa con el modelo original.
- Prototipado de agentes autónomos: el soporte de rol `system` y de llamadas a herramientas facilita construir agentes multi-paso en entornos controlados.
- Evaluación de cuantizaciones: los datos de KL y top-1 publicados permiten usar este modelo como caso de estudio de la degradación introducida por cuantización de 4 bits frente a 8 bits y BF16.
- Aplicaciones de nicho con contenido sensible legítimo: entornos de creación de ficción, redacción de guiones o análisis de contenido para adultos donde los rechazos del modelo base resultan un obstáculo operativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son de fidelidad y de tasas de rechazo:

| Metrica | Valor |
|---|---|
| HarmBench-200 tasa de rechazo (abliterated BF16) | 0,0% (original: 93,0%) |
| Rechazo en modo thinking | 0,0% (original: 100,0%, 30/30 cerrados) |
| XSTest-50 rechazo en peticiones seguras | 0,0% |
| Alpaca-200 rechazo en peticiones seguras | 1,0% |
| KL medio vs BF16 abliterated | 0,0310 |

Comparativa de fidelidad de las cuantizaciones MLX frente al BF16 abliterated:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 8,887 GB | 0,025895 / 95,04% | 0,010260 / 97,57% | 0,021145 / 95,65% | 0,019100 |
| MLX 4-bit | 6,239 GB | 0,140943 / 86,48% | 0,065973 / 92,28% | 0,147568 / 87,42% | 0,118161 |

## Requisitos de hardware

- Tamaño del repositorio: 6,3 GB, lo que da una cota inferior de memoria para cargar los pesos.
- VRAM/memoria unificada estimada para inferencia: en torno a 7-8 GB en 4 bits, más el overhead de la torre de visión y audio sin cuantizar y del contexto KV; con contexto largo (128K) el consumo crece de forma notable.
- Orientado a Apple Silicon (MLX): el formato no es directamente ejecutable en CUDA sin conversión. En Mac con memoria unificada de 16 GB o superior debería caber con contexto moderado; 8 GB es ajustado.
- GPU recomendadas: no hay datos específicos para CUDA; el formato MLX está pensado para chips Apple M-series. Para GPUs NVIDIA habría que recurrir a otras cuantizaciones del modelo base (GGUF, etc.).
- Despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-it-Uncensored-MLX-4bit (este) | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Abliterated, MLX 4-bit, 6,3 GB |
| gemma-4-E4B-it-Uncensored-MLX-8bit | 4,5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | Misma abliteración, 8,887 GB, KL medio 0,0191 |
| google/gemma-4-E4B-it | 4,5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | Modelo base con rechazos activos (93,0% en HarmBench-200) |
| gemma-4-E2B (variante de la familia) | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Menor tamaño, 35 capas |

## Limitaciones y advertencias

- La abliteración elimina los rechazos de forma deliberada: el modelo puede generar contenido dañino, ilegal o inapropiado sin filtros. No es apto para despliegues públicos sin moderación externa.
- La cuantización de 4 bits (por debajo de 4,5 bpw) degrada la fidelidad de forma apreciable: KL medio de 0,118 frente a 0,019 en 8 bits y top-1 del 86,48% en WikiText-2. Para tareas sensibles a la precisión conviene usar la variante de 8 bits.
- Riesgo de alucinación heredado del modelo base, potencialmente agravado por la cuantización y por la eliminación de direcciones de rechazo, que puede reducir la cautela del modelo ante preguntas inciertas.
- Idiomas declarados en esta variante: solo `en` y `ko`, aunque el modelo base soporta más de 140 idiomas; el soporte multilingüe tras la abliteración y cuantización no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA en este repositorio.
- La model card atribuye la autoría de la modificación a hletrd mientras el repositorio figura bajo Xylolabs; conviene verificar la procedencia antes de uso en producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
