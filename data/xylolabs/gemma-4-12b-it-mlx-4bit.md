# Xylolabs/gemma-4-12B-it-MLX-4bit

## Resumen
`Xylolabs/gemma-4-12B-it-MLX-4bit` es una cuantizacion a 4 bits en formato MLX del modelo `google/gemma-4-12B-it` de Google DeepMind, preparada por Xylolabs. Se distribuye como pesos safetensors con la libreria `mlx` y el identificador de arquitectura `gemma4_unified`, pensada para ejecutarse con mlx-lm en Apple Silicon. El repositorio ocupa 6,9 GB y el autor indica que el archivo es un 45 % mas pequeno que los pesos de 8 bits.

El modelo base pertenece a la familia Gemma 4, presentada por Google como multimodal (texto, imagen y audio nativos en el tamano 12B) y con ventanas de contexto de 128K a 256K segun el tamano. La variante 12B se posiciona como modelos para ejecucion local en dispositivos de consumo, con soporte nativo de prompt de sistema y modos de razonamiento configurables.

Su relevancia practica es que ofrece una version reducida a menos de 4,5 bits por peso de un modelo de 12B orientado a instrucciones, con tablas de fidelidad frente a MLX BF16 (divergencia KL y acuerdo Top-1) publicadas por el propio cuantizador, lo que permite evaluar el coste de calidad de la cuantizacion en lugar de asumirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer unificada multimodal (`gemma4_unified`), sin encoder separado segun la model card del base |
| Parametros totales | 12B en el modelo base; recuento del repo sin verificar (el autor advierte de no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K en el modelo base (la model card del base menciona 128K para los modelos pequenos y 256K para los medianos) |
| Tipos de cuantizacion | 4-bit (menos de 4,5 bits por peso); el autor publica tambien 3-bit, 6-bit y 8-bit |
| Idiomas soportados | mas de 140 en la familia Gemma 4 segun la model card del base; el repo indicado por HF no los lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento
La arquitectura corresponde a Gemma 4, que en su model card se describe como una familia con variantes densas y de mezcla de expertos. El modelo 12B es un caso denso de 12.000 millones de parametros, disenado para ejecucion local, con multimodalidad nativa de texto, imagen y audio sin encoders independientes (enfoque que Google denomina encoder-free). La familia incorpora soporte nativo del rol `system` y modos de razonamiento configurables, y el modelo base mantiene soporte multilingue en mas de 140 idiomas. La model card cita una ventana de contexto de hasta 256K tokens para los modelos medianos.

Sobre el entrenamiento del base no se proporcionan en la informacion disponible datos de volumen de tokens, composicion del dataset ni si se aplicaron RLHF, DPO u otras tecnicas de alineamiento; la model card solo indica que existen variantes preentrenadas y ajustadas a instrucciones, referenciando el informe tecnico en arXiv:2607.02770. El trabajo de Xylolabs se limita a conversion y cuantizacion de los pesos, con una cuantizacion por debajo de 4,5 bits por peso en los ficheros de 3 y 4 bits, y publica metricas de deriva respecto a MLX BF16 sobre WikiText-2 en bruto, datos dentro de la plantilla de chat y texto reservado (held-out).

## Capacidades
- Generacion de texto conversacional en modo instrucciones y soporte nativo del rol `system`.
- Modos de razonamiento (thinking) configurables segun la descripcion de la familia Gemma 4.
- Entrada multimodal en el modelo base: texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio nativo en los tamanos E2B, E4B y 12B; la salida es texto.
- Capacidades de programacion mejoradas y function calling nativo segun la model card del base.
- Soporte de agentes y razonamiento multi-paso mediante function calling nativo.
- Multilingue: mas de 140 idiomas en el modelo base.
- Razonamiento matematico: no hay datos especificos publicados en la informacion disponible.

## Casos de uso
- Asistente local en un Mac con Apple Silicon: ejecucion con `mlx_lm.generate` y `mlx_lm.chat` directamente sobre los pesos cuantizados, sin GPU dedicada, aprovechando `mlx` y el bajo impacto de memoria del formato de 4 bits.
- Chat conversacional multi-turno en aplicaciones de escritorio: la ventana del modelo base permite mantener historiales extensos y el soporte nativo del rol `system` simplifica la inyeccion de instrucciones de comportamiento persistentes.
- Prototipado de agentes con function calling en local: el modelo base declara soporte nativo de llamadas a funciones y mejora en capacidades agénticas, lo que permite construir bucles de herramienta y razonamiento multi-paso sin depender de API externas.
- Evaluacion comparativa de cuantizaciones: el autor publica tablas de divergencia KL y acuerdo Top-1 frente a BF16 para 3, 6 y 8 bits, de modo que un equipo puede elegir el equilibrio memoria-calidad con datos de deriva medidos.
- Asistencia de programacion en local: el modelo base cita mejoras en benchmarks de codigo y function calling, adecuado para asistentes de edicion que corren en el propio portatil.
- Procesamiento de documentos con imagen: al ser el modelo base multimodal con resolucion y relacion de aspecto variables, puede recibir capturas, escaneos o diagramas junto con texto y responder en formato de texto.
- Transcripcion y analisis de audio local: el tamano 12B incluye audio nativo segun la model card, lo que permite flujos de resumen de reuniones en dispositivos sin enviar el audio a la nube (siempre que el runtime MLX exponga las entradas de audio, dato no confirmado en la informacion disponible).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente a MLX BF16:

| Cuantizacion | Tamano (GB) | Mean KL | WikiText-2 KL | Chat KL | Held-out KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,071 | 2,0230 | 2,3458 | 1,7088 | 2,0144 | 53,6 % |
| Xylolabs MLX 4-bit | 6,896 | 0,8527 | 1,1451 | 0,6886 | 0,7244 | 70,3 % |
| Xylolabs MLX 6-bit | 9,676 | 0,2952 | 0,3891 | 0,1940 | 0,3024 | 85,1 % |
| Xylolabs MLX 8-bit | 12,652 | 0,2192 | 0,2916 | 0,1795 | 0,1867 | 87,5 % |

Interpretacion: en 4 bits, la divergencia KL media es 0,8527 y el acuerdo Top-1 con BF16 es 70,3 %, frente a 87,5 % en 8 bits. El autor indica que los ficheros de 3 y 4 bits usan menos de 4,5 bits por peso y remite a `BENCHMARKS.md` para los archivos de otros publicadores.

## Requisitos de hardware
- Memoria: el repo ocupa 6,9 GB, lo que orienta el requisito de memoria unificada o RAM minima hacia ese orden de magnitud mas el espacio de la cache KV, que depende de la longitud de contexto usada. No se dispone de una medicion oficial de VRAM.
- Plataforma: los pesos estan en formato MLX y requieren Apple Silicon con `mlx-lm`; el quickstart del autor fija `mlx-lm==0.32.2`.
- GPU recomendadas: no disponibles en la informacion proporcionada; el formato MLX no esta pensado para GPU NVIDIA, por lo que A100, H100 o RTX 4090 no son el objetivo de este repositorio.
- Ejecucion en GPU de consumo: no disponible; el destino declarado es un Mac con memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`); para otros runtimes como vLLM, llama.cpp, Ollama o TGI no hay informacion de soporte en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-4bit | 12B (base) | 256K (base) | safetensors MLX, 4-bit (<4,5 bpp), 6,896 GB | Apache 2.0 | Mean KL 0,8527; Top-1 70,3 % frente a BF16 |
| Xylolabs/gemma-4-12B-it-MLX-3bit | 12B (base) | 256K (base) | safetensors MLX, 3-bit, 5,071 GB | Apache 2.0 | Mean KL 2,0230; Top-1 53,6 % |
| Xylolabs/gemma-4-12B-it-MLX-8bit | 12B (base) | 256K (base) | safetensors MLX, 8-bit, 12,652 GB | Apache 2.0 | Mean KL 0,2192; Top-1 87,5 % |
| google/gemma-4-12B-it | 12B | 256K (base) | pesos originales del modelo base | Apache 2.0 | referencia BF16 para las metricas anteriores |

La comparativa principal es entre cuantizaciones del mismo modelo base; frente a otros modelos de 12B de terceros no hay datos en la informacion disponible.

## Limitaciones y advertencias
- La cuantizacion a 4 bits introduce deriva medible: 0,8527 de KL media y 70,3 % de acuerdo Top-1 con BF16, lo que supone que aproximadamente un 30 % de las predicciones de siguiente token difieren de la referencia.
- El repositorio solo esta en formato MLX: no sirve para GPU NVIDIA ni para despliegues con vLLM, TGI o llama.cpp sin una conversion adicional.
- La API de MLX que expone las entradas de audio y vision del modelo base no esta documentada en la informacion disponible; no se debe asumir que la multimodalidad funciona sin verificar el runtime.
- El recuento de parametros del repositorio figura como no verificado por el propio autor, que advierte de no inferir tamano de pesos ni VRAM a partir de el.
- La model card del base no detalla datos de entrenamiento ni de alineamiento, por lo que los sesgos conocidos no estan documentados en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion agresiva puede agravarlo.
- Existe una tension de licencias: el modelo base procede de Google, cuya ficha enlaza a la licencia de Gemma 4, mientras que este repositorio y el modelo base aparecen etiquetados como Apache 2.0; conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El autor requiere `mlx-lm==0.32.2` en el quickstart, version concreta que ha de fijarse para reproducir su comportamiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guia del autor (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-4bit/
- `BENCHMARKS.md` del autor: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit/blob/main/BENCHMARKS.md
- `LICENSE`: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit/blob/main/LICENSE
- `NOTICE`: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit/blob/main/NOTICE
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
