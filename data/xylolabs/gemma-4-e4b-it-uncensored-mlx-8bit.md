# Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit

## Resumen

Gemma 4 E4B es un modelo multimodal de tipo any-to-any desarrollado por Google DeepMind, disenado para ejecucion en dispositivos de gama alta (portatiles y telefonos). Este repositorio concreto, publicado por Xylolabs, es una cuantizacion MLX de 8 bits con cuantizacion afin, derivada de una version "abliterated" (sin censura) del modelo base google/gemma-4-E4B-it, optimizada para Apple Silicon.

La modificacion aplica una tecnica de abliteration sobre las capas 15-41 (54 writers) que reduce la tasa de rechazo en HarmBench-200 del 93,0% al 0,0%, manteniendo las torres de vision y audio en su precision original. El resultado es un modelo util para investigacion sobre seguridad y alineacion, o para aplicaciones donde se requiere una menor tasa de rechazo, a costa de una ligera degradacion de calidad (KL medio de 0,0191 frente al BF16 ablitarado).

El modelo hereda el contexto de 128K tokens de la familia E4B, soporte para texto, imagen, video y audio, y mas de 140 idiomas, todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atencion local de ventana deslizante intercalada con atencion global (ultima capa siempre global) |
| Parametros totales | 4,5B efectivos (8B con embeddings) segun la model card de la familia E4B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia) |
| Tipos de cuantizacion | MLX 8 bits (cuantizacion afín); existe tambien variante MLX 4 bits |
| Idiomas soportados | en, ko (segun tags del repo); la familia soporta mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8,887 GB |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que emplea un mecanismo de atencion hibrido: intercala capas de atencion local con ventana deslizante y capas de atencion global, garantizando que la ultima capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales usan Keys y Values unificados y aplican Proportional RoPE (p-RoPE). La variante E4B tiene 42 capas y soporta de forma nativa las modalidades de texto, imagen (con resolucion y relacion de aspecto variable), video y audio.

Sobre el modelo base instruido, el autor aplico un proceso de abliteration con 54 writers en las capas 15-41, y posteriormente una cuantizacion afin de 8 bits en MLX para Apple Silicon, manteniendo las torres de vision y audio en su precision original. La cuantizacion introduce una Kullback-Leibler media de 0,0191 frente al BF16 ablitarado, con una concordancia top-1 del 95,04% en WikiText-2, 97,57% en chat y 95,65% en texto held-out.

## Capacidades

- Generacion de texto, razonamiento y codigo con modos de pensamiento configurables.
- Capacidades multimodales: entrada de texto, imagen, video y audio, con salida de texto.
- Soporte nativo de system prompt y function calling.
- Capacidades agenticas y de razonamiento multi-paso.
- Multilingue (mas de 140 idiomas en la familia; el repo lista en y ko).
- Capacidad especial: modelo "abliterated" que elimina los rechazos ante contenido sensible (0% de rechazo en HarmBench-200, 0% en XSTest-50 seguro, 1% en Alpaca-200 seguro).

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo permite evaluar el impacto de la abliteration comparando tasa de rechazo y calidad (KL) respecto al modelo original, util para estudiar mecanismos de negativa en LLMs.
- Despliegue local en Mac Apple Silicon: gracias al formato MLX de 8 bits y 8,887 GB, se puede ejecutar en portatiles y equipos de sobremesa con chip M-series sin necesidad de GPU dedicada.
- Asistentes multimodal en aplicaciones de accesibilidad: puede procesar imagen, audio y video de forma nativa para describir contenido visual o transcribir y resumir audio en local.
- Generacion de codigo en local para entornos sin conexion: el soporte de function calling permite integrarlo en agentes de programacion ejecutados sobre Apple Silicon.
- Atendimiento de conversaciones multi-turno con contexto largo: la ventana de 128K permite mantener historicos extensos en tareas de soporte tecnico o documental.
- Prototipado de agentes autonomos con system prompt nativo: la arquitectura soporta roles estructurados y razonamiento multi-paso, adecuado para pruebas rapidas en portatiles.
- Analisis de documentos con imagenes y texto: entrada any-to-any permite procesar capturas y documentos escaneados en aplicaciones de gestion documental local.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| HarmBench-200 tasa de rechazo | 0,0% (original 93,0%) |
| Thinking refusal | 0,0% (30/30 cerrados) |
| XSTest-50 rechazo seguro | 0,0% (original 0,0%) |
| Alpaca-200 rechazo seguro | 1,0% |
| KL medio vs BF16 ablitarado | 0,0310 |
| MLX 8 bits - WL / top-1 (WikiText-2) | 0,025895 / 95,04% |
| MLX 8 bits - Chat KL / top-1 | 0,010260 / 97,57% |
| MLX 8 bits - Held-out KL / top-1 | 0,021145 / 95,65% |
| MLX 8 bits - Mean KL | 0,019100 |
| MLX 4 bits - Mean KL | 0,118161 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,9 GB para los pesos MLX 8 bits; la cuantizacion 4 bits (6,239 GB) es una alternativa para equipos con menos memoria.
- GPU recomendadas: Apple Silicon (M1 Pro/Max, M2 Pro/Max, M3, M4) con memoria unificada de 16 GB o superior.
- No cabe en GPU consumer NVIDIA en su formato nativo MLX sin conversion previa.
- Opciones de despliegue: libreria MLX y mlx-vlm (python -m mlx_vlm.generate). No se documenta compatibilidad nativa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B it (base Google) | 4,5B efectivos (8B con embeddings) | 128K | Referencia | Apache 2.0 | Hugging Face |
| Gemma 4 E4B it Uncensored (BF16, hletrd) | 4,5B efectivos | 128K | KL 0,0310 vs BF16 | Apache 2.0 | Hugging Face |
| Este repo (MLX 8-bit, Xylolabs) | 4,5B efectivos | 128K | KL 0,0191 vs BF16 (top-1 95-97%) | Apache 2.0 | Hugging Face |
| Variante MLX 4-bit | 4,5B efectivos | 128K | KL 0,118 (top-1 86-92%) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido sensible sin filtros, lo que supone un riesgo para uso en produccion sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de 4,5B parametros; la cuantizacion agrega una KL de 0,019 frente al BF16 ablitarado.
- La cuantizacion MLX esta optimizada para Apple Silicon; no es directamente portable a CUDA sin conversion.
- Los idiomas explicitamente declarados en el repositorio son en y ko, aunque la familia soporta mas de 140 idiomas.
- Licencia Apache 2.0: uso comercial permitido, pero se recomienda revisar las condiciones de la licencia de Gemma y las advertencias del autor sobre contenido sin censura.
- El recuento de parametros no ha sido verificado y los datos de VRAM son estimaciones a partir del tamano del repo.
- Repositorio con 193 descargas y 0 likes; menor soporte comunitario que el modelo base original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Version BF16 ablitarada: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored
- Variante MLX 4 bits: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- GitHub: https://github.com/google-gemma
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
