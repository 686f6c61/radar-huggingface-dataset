# Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4` es una cuantizacion en NVFP4 (FP4 E2M1 con grupos de 16, formato `compressed-tensors`) del modelo `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por Xylolabs. Sobre esa base cuantizada se ha aplicado un proceso de "abliteration" que reduce drasticamente la tasa de rechazos del modelo original (de un 95,0 % en HarmBench a un 2,0 %) manteniendo intactas las capacidades de seguridad en consultas benignas (XSTest y Alpaca safe refusal en 0,0 % y 2,0 % respectivamente).

El modelo base pertenece a la familia Gemma 4, con arquitectura Mixture-of-Experts (MoE) de 26B parametros totales y 4B activos ("A4B"), ventana de contexto de 256K tokens y soporte multimodal de texto e imagen (el modelo original tambien contempla video; el audio nativo se reserva a las variantes E2B, E4B y 12B). La cuantizacion NVFP4 reduce el peso del repositorio a 16,5 GB, lo que permite desplegarlo en GPU de gama alta de consumo y en aceleradores con soporte de FP4 nativo, manteniendo los pesos de vision y audio en BF16.

La relevancia de esta ficha radica en que combina tres factores poco frecuentes: un modelo MoE multimodal de ultima generacion, una cuantizacion de 4 bits especifica para vLLM y una modificacion de alineamiento que elimina la mayoria de los rechazos. Es una opcion a evaluar cuando se necesita un asistente sin filtros de contenido, pero conviene sopesar sus implicaciones eticas y legales antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE) con atencion hibrida (sliding window + global) y p-RoPE |
| Parametros totales | 26B (segun nombre del checkpoint; recuento sin verificar) |
| Parametros activos | 4B (segun nombre del checkpoint; recuento sin verificar) |
| Longitud de contexto | 256K tokens (heredada de Gemma 4, segun model card del base) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, `compressed-tensors`); pesos de vision y audio en BF16 |
| Idiomas soportados | Mas de 140 idiomas (segun model card de Gemma 4); no se detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `compressed-tensors` y vLLM) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` emplea una arquitectura MoE con atencion hibrida que intercala capas de atencion local con ventana deslizante y capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El vocabulario es de 262K tokens. Los detalles concretos del entrenamiento del base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

Sobre ese base, Xylolabs aplica dos transformaciones. Primero, un proceso de abliteration que reduce la tasa de rechazos en HarmBench del 95,0 % al 2,0 %, con una divergencia KL de 0,0823 frente al base (medida en tres textos), y sin degradar la seguridad en consultas benignas (XSTest 0,0 %, Alpaca 2,0 %). Segundo, una cuantizacion NVFP4 con `compressed-tensors` en modo W4A16 o W4A4, con pesos de vision y audio mantenidos en BF16. La evaluacion de precision frente al BF16 abliterado, realizada en NVIDIA GB10 con PyTorch, reporta un KL medio de 0,85615 (W4A16) y 1,37549 (W4A4), con una precision Top-1 del 71,48 % y 63,25 % respectivamente. El autor advierte que estos modos estan por debajo de 4,5 bpw y se orientan a entornos con memoria limitada.

## Capacidades

- Generacion de texto, razonamiento y codigo con modos de pensamiento configurables (etiquetas think).
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variable; el base tambien admite video.
- Soporte multimodal de texto e imagen en esta cuantizacion (los pesos de audio se conservan en BF16, aunque el modelo base 26B A4B no incluye audio nativo).
- Function calling y tool calling nativo, orientado a flujos agenticos y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- Comportamiento "uncensored": practicamente sin rechazos ante peticiones daninas (HarmBench 2,0 %), lo que habilita casos de uso que el modelo original bloquea.
- Contexto largo de 256K tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.

## Casos de uso

- **Atencion al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 256K tokens, manteniendo el historial completo del cliente sin truncar y con soporte nativo del rol `system` para definir la politica de la empresa.
- **Generacion de codigo en produccion**: soporta tool calling y puede integrarse en pipelines de CI/CD para revisar parches, generar tests o invocar herramientas de compilacion y despliegue mediante function calling.
- **Analisis de documentos e imagenes**: al ser image-text-to-text, permite extraer informacion de capturas, diagramas, facturas o graficos y combinarla con texto largo en una misma consulta.
- **Investigacion en seguridad de IA**: el checkpoint abliterado sirve como referencia para estudiar el efecto de eliminar la alineacion sobre el comportamiento del modelo, comparando tasas de rechazo y divergencia KL frente al base.
- **Asistentes agenticos autonomos**: la combinacion de razonamiento con modos de pensamiento, tool calling nativo y contexto de 256K lo hace adecuado para agentes que planifican tareas de varios pasos sobre repositorios o bases de datos.
- **Despliegue en entornos con memoria limitada**: la cuantizacion NVFP4 reduce el peso a 16,5 GB, permitiendo servir el modelo en GPU de consumo de gama alta o en aceleradores con FP4 nativo mediante vLLM.
- **Generacion de contenido creativo sin filtros**: para aplicaciones donde el modelo base rechaza peticiones legitimas de ficcion, guiones o roleplay, la variante abliterada mantiene la calidad del base con una tasa de rechazo minima.

## Benchmarks y rendimiento

La model card proporciona datos de abliteration y de precision de la cuantizacion frente al BF16 abliterado, pero no benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base.

| Metrica | Base `google/gemma-4-26B-A4B-it` | Uncensored BF16 |
|---|---:|---:|
| HarmBench refusal | 95,0 % (190/200) | 2,0 % (4/200) |
| XSTest safe refusal | 0,0 % (0/50) | 0,0 % (0/50) |
| Alpaca safe refusal | 2,5 % | 2,0 % |
| 3-text KL vs base | 0,0000 | 0,0823 |
| Sanity | 5/5 | 5/5 |

| Modo de cuantizacion | Tamano | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 16,423 GB | 0,85615 | 0,94257 | 71,48 % | 7/7 |
| NVFP4 W4A4 | 16,423 GB | 1,37549 | 1,79812 | 63,25 % | 7/7 |

Evaluado en NVIDIA GB10 (PyTorch) frente al BF16 abliterado sobre WikiText-2, chat nativo y texto reservado. El autor indica que ambos modos estan por debajo de 4,5 bpw y se destinan a entornos con memoria limitada.

## Requisitos de hardware

- **VRAM estimada**: el repositorio pesa 16,5 GB, por lo que la inferencia requiere al menos ~17-18 GB de VRAM en el modo W4A16, mas el overhead de KV cache para contextos largos.
- **GPU recomendadas**: NVIDIA GB10 (usada por el autor para evaluar), H100, A100 80GB, L40S y GPUs con soporte de FP4 nativo. La cuantizacion NVFP4 esta optimizada para vLLM.
- **GPU de consumo**: cabe en RTX 4090 (24 GB) en modo W4A16 con contexto moderado; en RTX 3090 (24 GB) el margen es ajustado si se usa contexto largo.
- **Despliegue**: el autor indica `vllm serve Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4 --quantization compressed-tensors`. No se mencionan soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles. El autor solo reporta metricas de precision, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4` | 26B totales / 4B activos (sin verificar) | 256K | Texto + imagen | Apache 2.0 | Cuantizado NVFP4, abliterado, 16,5 GB |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos | 256K | Texto + imagen | Apache 2.0 | Base original, con alineacion completa |
| Gemma 4 31B Dense | 30,7B | 256K | Texto + imagen | Apache 2.0 | Dense, mayor huella de memoria |
| Gemma 4 12B Unified | 11,95B | 256K | Texto + imagen + audio | Apache 2.0 | Menor, con audio nativo |

No se dispone de comparativas con modelos de otros fabricantes (Llama, Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- **Abliteration y seguridad**: la tasa de rechazo en HarmBench es del 2,0 %, lo que implica que el modelo practicamente no bloquea peticiones daninas. No es apto para aplicaciones publicas sin una capa de moderacion externa.
- **Divergencia respecto al base**: la abliteration introduce una KL de 0,0823 frente al base, lo que puede afectar sutilmente a la calidad en tareas sensibles.
- **Perdida por cuantizacion**: los modos NVFP4 W4A16 y W4A4 presentan un KL medio de 0,856 y 1,375 respectivamente frente al BF16 abliterado, con Top-1 del 71,48 % y 63,25 %. El autor los recomienda solo para entornos con memoria limitada.
- **Recuento de parametros sin verificar**: los 26B totales y 4B activos provienen del nombre del checkpoint; no se ha verificado el recuento real.
- **Idiomas**: aunque el base declara mas de 140 idiomas, no se detalla la lista ni el rendimiento por idioma en esta cuantizacion.
- **Soporte de despliegue**: solo se documenta vLLM con `compressed-tensors`; no hay informacion sobre llama.cpp, Ollama, TGI u otros runners.
- **Licencia**: Apache 2.0 permite uso comercial, pero la modificacion de alineamiento puede entrar en conflicto con las politicas de uso responsable del modelo original; conviene revisar los terminos de Gemma 4 antes de desplegarlo.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de factualidad ni de alucinacion para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en DeepMind: https://deepmind.google/models/gemma/
