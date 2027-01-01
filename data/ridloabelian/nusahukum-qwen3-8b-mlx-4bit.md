# ridloabelian/nusahukum-qwen3-8b-mlx-4bit

## Resumen

NusaHukum-8B v1.0 (MLX 4-bit) es la version cuantizada para Apple Silicon de un modelo de lenguaje especializado en legislacion indonesia y en la deteccion de citas legales falsas ("anti-fake-pasal"). Lo publica el autor independiente ridloabelian dentro del ecosistema NusaStack, y se obtiene fusionando Qwen/Qwen3-8B con el adaptador PEFT LoRA `ridloabelian/nusahukum-qwen3-8b-lora` (`merge_and_unload`) y convirtiendo el resultado a MLX 4-bit mediante `mlx_lm.convert`.

El modelo parte de la arquitectura Qwen3 de 8.000 millones de parametros, con soporte de conversacion y generacion de texto en indonesio e ingles, y se distribuye en safetensors con cuantizacion afina de 4 bits (`q-bits=4`, `q-group-size=64`), lo que reduce el peso del repositorio a 4,6 GB y permite ejecutarlo en Mac con memoria unificada. Su relevancia radica en que cubre un nicho poco atendido (derecho positivo indonesio) con un formato de despliegue local especifico para el hardware de Apple, y viene acompanado de un conjunto de evaluacion propio (`nusahukum-bench`) y de un informe tecnico en arXiv.

La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; los apartados sin informacion se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizada en MLX 4-bit; detalles internos de la arquitectura base no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; tamano del repo: 4,6 GB) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit afinado (`q-bits=4`, `q-group-size=64`); existe variante GGUF `Q4_K_M` en otro repositorio |
| Idiomas soportados | Indonesia (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors MLX (4-bit) |
| Modelo base | Qwen/Qwen3-8B (Apache-2.0) |
| Adaptador fusionado | ridloabelian/nusahukum-qwen3-8b-lora |
| Libreria | mlx-lm |
| Pipeline | text-generation |
| Descargas / likes | 61 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-17 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de 4 bits de NusaHukum-8B v1.0, que a su vez es Qwen/Qwen3-8B con un adaptador PEFT LoRA fusionado. La conversion se realizo con `mlx_lm.convert` aplicando cuantizacion afinada de 4 bits con grupo de 64. Al tratarse de un artefacto derivado, no se publican en la model card detalles del preentrenamiento de Qwen3-8B, del numero de tokens del ajuste LoRA, de la composicion del dataset de entrenamiento ni de si se emplearon tecnicas de alineacion como RLHF o DPO.

La model card unicamente indica que el ajuste LoRA persigue una especializacion en legislacion indonesia y en la verificacion de citas normativas, y que el conjunto de evaluacion asociado (`ridloabelian/nusahukum-bench`) forma parte de NusaBench 1.0, descrito en el informe tecnico arXiv:2612.31735. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Generacion de texto conversacional y de una sola respuesta en indonesio e ingles.
- Especializacion en derecho positivo indonesio: explicacion de obligaciones y derechos recogidos en normas (por ejemplo, notificacion de brechas de datos personales bajo la UU PDP n.º 27 de 2022).
- Deteccion o discusion de citas legales falsas ("anti-fake-pasal"), segun la descripcion del autor.
- Soporte de conversaciones multiturno mediante la interfaz de chat de `mlx-lm`.
- Capacidad de seguir instrucciones heredada de Qwen3-8B.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, uso de agentes y modo de pensamiento: no documentadas de forma especifica en la informacion disponible.

## Casos de uso

- Asistencia juridica preliminar en indonesio: responder consultas sobre obligaciones normativas concretas (por ejemplo, plazos de notificacion de brechas de datos personales) con texto explicativo, usando la cuantizacion 4-bit para ejecutarlo en local en un Mac.
- Verificacion de citas legales en documentos: contrastar articulos y numeros de norma citados en borradores y senalar posibles referencias inexistentes o incorrectas.
- Prototipado de chatbots legales en entornos de desarrollo: el formato MLX permite iterar rapidamente en Apple Silicon sin depender de GPU externa, con un peso de solo 4,6 GB.
- Generacion de resumenes de normativa en indonesio para uso interno: resumir articulos o secciones de leyes y remitirlos como borrador para revision humana.
- Integracion en flujos de trabajo documentales locales: procesar expedientes o contratos en indonesio sin enviar datos a servicios en la nube, gracias a la ejecucion local con `mlx-lm`.
- Evaluacion de modelos legales con `nusahukum-bench`: utilizar el modelo junto con el dataset de benchmark del autor para comparar variantes de cuantizacion o la version GGUF.
- Despliegue en demos interactivas: el espacio `nusahukum-playground` y `mlx_lm.chat` permiten probar el comportamiento en conversacion antes de integrarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un archivo de prueba de humo (`mlx_smoke_test.txt`) y checksums de integridad (`checksums.sha256`), sin cifras de evaluacion.

## Requisitos de hardware

- Memoria minima estimada: aproximadamente 6 GB de memoria unificada en Apple Silicon, segun la model card; se recomienda un Mac con 16 GB o mas para contextos largos.
- GPU recomendadas: chip Apple Silicon (M1, M2, M3 o M4 y variantes Pro/Max/Ultra), requisito indicado por las etiquetas `mlx` y `apple-silicon`.
- GPU NVIDIA (A100, H100, RTX 4090) u otras: no compatible de forma nativa con MLX; para CUDA existe la variante GGUF `Q4_K_M` del mismo modelo.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`); para otros entornos, la variante GGUF con Ollama o llama.cpp.
- Latencia y throughput: no disponibles.
- Tamano de pesos: 4,6 GB en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato principal | Licencia | Especializacion |
|---|---|---|---|---|---|
| nusahukum-qwen3-8b-mlx-4bit | No disponible (base Qwen3-8B) | No disponible | MLX 4-bit safetensors | Apache-2.0 | Derecho indonesio |
| Qwen/Qwen3-8B | 8B (segun denominacion) | No disponible | Safetensors PyTorch | Apache-2.0 | Generalista |
| ridloabelian/nusahukum-qwen3-8b-gguf | No disponible | No disponible | GGUF Q4_K_M | Apache-2.0 | Derecho indonesio, multiplataforma |
| ridloabelian/nusahukum-qwen3-8b-lora | No disponible | No disponible | Adaptador PEFT | Apache-2.0 | Derecho indonesio, para fusionar |

La comparacion de rendimiento cuantitativo entre estas variantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantizacion de 4 bits: puede perder precision respecto al modelo base de 8 bits, aunque no se publican metricas de dicha perdida.
- Riesgo de alucinacion en citas legales: aunque el ajuste esta orientado a reducir falsas referencias ("anti-fake-pasal"), no hay evaluacion publicada que garantice la exactitud de las citas; todo contenido juridico debe verificarse con la fuente oficial.
- Especializacion limitada al ordenamiento juridico indonesio; su utilidad sobre otras jurisdicciones no esta documentada.
- Idiomas soportados solo indonesio e ingles; el castellano no figura entre los idiomas declarados.
- Ejecucion restringida a Apple Silicon mediante MLX; para GPU NVIDIA o CPU es necesario emplear la variante GGUF.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones de Qwen3-8B y del adaptador LoRA.
- No se documenta la longitud de contexto soportada, lo que dificulta dimensionar casos de uso con documentos extensos.
- Versionado en fase v1.0 con fecha de creacion en 2026 y actualizacion reciente; el ecosistema puede estar en evolucion.

## Enlaces

- Modelo: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-lora
- Variante GGUF: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusahukum-bench
- Space de demo: https://huggingface.co/spaces/ridloabelian/nusahukum-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Informe tecnico: https://arxiv.org/abs/2612.31735
- Google Scholar del autor: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- ORCID del autor: https://orcid.org/0009-0004-6302-5608
