# optimum-intel-internal-testing/tiny-random-wan2.2-ti2v

## Resumen

`optimum-intel-internal-testing/tiny-random-wan2.2-ti2v` es un pipeline de difusion de video de juguete (tiny random) publicado por la organizacion `optimum-intel-internal-testing` con fines de prueba interna. No es un modelo entrenado: se genera a partir de las configuraciones, el tokenizador y el planificador del modelo real [Wan-AI/Wan2.2-TI2V-5B-Diffusers](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers), reduciendo los tamanos de las capas y sustituyendo los pesos por pesos aleatorios reescalados.

Su proposito es servir como fixture reproducible para validar exportadores y runtimes (por ejemplo, herramientas de optimizacion de Intel) sobre la misma arquitectura que debe soportar un modelo Wan2.2-TI2V real: `WanTransformer3DModel` con un timestep por token latente (`expand_timesteps`) y normalizacion RMS de q/k entre cabezas, el autoencoder residual `AutoencoderKLWan` (48 canales latentes, patchificacion 2x2, compresion espacial 16x y temporal 4x), el codificador de texto `UMT5EncoderModel` con su tokenizador UMT5 y el `UniPCMultistepScheduler` con sigmas de flujo.

Es relevante unicamente en el contexto de ingenieria de software: permite comparar dos runtimes sobre el mismo grafo de computo sin descargar los pesos del modelo original. El presupuesto total declarado es de 16 millones de parametros y 64 MB, y el repositorio ocupa 0,1 GB. No debe usarse para generar video con calidad real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion de video: `WanTransformer3DModel` (transformer 3D con `expand_timesteps` y RMS q/k norm) + `AutoencoderKLWan` + `UMT5EncoderModel` + `UniPCMultistepScheduler` |
| Parametros totales | Presupuesto declarado de 16 000 000 parametros en los tres modelos juntos; recuento de parametros no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el codificador UMT5 usa vocabulario de 256 384 tokens; longitud maxima no indicada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El pipeline replica la topologia del modelo Wan2.2-TI2V-5B pero con dimensiones reducidas: el transformer usa `num_attention_heads=2`, `attention_head_dim=24`, `ffn_dim=64`, `freq_dim=32`, `num_layers=2` y `text_dim=32`; el codificador de texto UMT5 usa `d_model=32`, `d_kv=8`, `d_ff=64`, `num_layers=2`, `num_decoder_layers=2` y `num_heads=4`; y el VAE usa `base_dim=16`, `decoder_base_dim=16` y `num_res_blocks=1`. El VAE mantiene los 48 canales latentes, la patchificacion 2x2 y la compresion de 16x espacial y 4x temporal del modelo original.

No ha habido entrenamiento: los pesos se inicializan de forma aleatoria con una escala `std = scale / sqrt(fan_in)` (donde `scale` es `emb` para embeddings y `gain` para el resto), ganancias de normalizacion `norm * (1 + 0,1 * noise)` y sesgos `0,1 * noise`. La combinacion de escalas elegida es `norm=3.0, gain=1.0, emb=1.0` con semilla 0, generada con diffusers 0.41.0, transformers 5.15.1 y torch 2.11.0+cpu. Las escalas se seleccionan de forma iterativa hasta que los videos decodificados de dos prompts distintos son finitos, no constantes y diferentes entre si, de modo que comparar dos runtimes sobre el modelo tenga sentido.

## Capacidades

- Generacion de video a partir de texto (texto-a-video) y de imagen (imagen-a-video) mediante el pipeline `WanPipeline` de diffusers, con prompts positivos y negativos.
- Generacion condicionada por guiado (`guidance_scale`) y por numero de pasos de inferencia (`num_inference_steps`).
- Control de resolucion y duracion mediante `height`, `width` y `num_frames`.
- Codificacion de texto con tokenizador UMT5 y vocabulario de 256 384 tokens.
- Reproducibilidad mediante generador de torch con semilla fija.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente: es un pipeline de difusion, no un modelo de lenguaje conversacional.
- No dispone de capacidades de audio ni de vision mas alla de la condicion de imagen del pipeline.

## Casos de uso

- Validacion de exportadores y runtimes: el modelo sirve para comprobar que una herramienta de exportacion (por ejemplo, a ONNX o a un runtime de Intel) soporta `WanTransformer3DModel` con `expand_timesteps`, RMS q/k norm, el VAE residual y el scheduler de flujo sin descargar los pesos del modelo de 5B.
- Pruebas de integracion en CI: al ocupar 0,1 GB y requerir solo CPU (`torch 2.11.0+cpu`), se puede ejecutar en pipelines de integracion continua para detectar regresiones en diffusers o transformers en minutos.
- Comparacion de rendimiento entre backends: los dos prompts de referencia ("A cat walks on the grass, realistic" y "Red fireworks over a dark city at night") con `height=64`, `width=96`, `num_frames=9`, `num_inference_steps=3` y `guidance_scale=5.0` permiten medir latencia y verificar que las salidas son finitas y distintas entre si.
- Pruebas de cuantizacion y compresion: al ser un modelo diminuto con la misma arquitectura, se puede usar para validar flujos de cuantizacion (por ejemplo, INT8/INT4) antes de aplicarlos al modelo real.
- Verificacion de compatibilidad de versiones: sirve para comprobar que una version nueva de diffusers o transformers carga correctamente `model_index.json`, configuraciones de scheduler, text encoder, tokenizer, transformer y VAE.
- Desarrollo de pruebas unitarias de pipelines de video: permite escribir tests que cubran el camino completo de inferencia (tokenizacion, codificacion de texto, difusion, decodificacion VAE) sin coste de GPU ni de descarga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El presupuesto declarado es de 16 millones de parametros y 64 MB en pesos, y el script de generacion se ejecuto en CPU (`torch 2.11.0+cpu`), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, y el modelo esta pensado para ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con al menos unos pocos GB de VRAM; tambien en CPU.
- Opciones de despliegue: diffusers (`WanPipeline`), con soporte de exportacion a ONNX u otros formatos mediante herramientas de optimizacion; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random-wan2.2-ti2v | Presupuesto de 16 M (no verificado) | No disponible | Sin benchmarks; salidas aleatorias | Apache-2.0 | Hugging Face, 0 descargas |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | 5B (segun el nombre del modelo) | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otros pipelines tiny random de diffusers | No disponible | No disponible | Sin benchmarks | No disponible | Hugging Face |

La comparativa relevante es con el modelo fuente `Wan-AI/Wan2.2-TI2V-5B-Diffusers`: comparten arquitectura y configuraciones, pero el tiny random sustituye los pesos por valores aleatorios y reduce las dimensiones, por lo que no produce video con calidad util. Frente a otros fixtures `tiny-random` de diffusers, la diferencia es que este conserva las particularidades de Wan2.2 (timestep por token latente, RMS q/k norm, VAE residual de 48 canales, UMT5 y scheduler de flujo).

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son aleatorios y los videos generados no tienen calidad ni contenido semantico real. Solo sirven para pruebas de software.
- No debe usarse en produccion ni para generar contenido para usuarios finales.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- No se han publicado datos sobre sesgos, alucinacion, idiomas soportados ni limitaciones de contexto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo carece de utilidad practica fuera de pruebas.
- El repositorio es de una organizacion de test interno (`optimum-intel-internal-testing`), con 0 descargas y 0 likes; no hay garantia de mantenimiento ni de soporte.
- El codigo de generacion depende de versiones concretas (diffusers 0.41.0, transformers 5.15.1, torch 2.11.0+cpu) y de un comportamiento especifico de transformers 5 respecto a `tie_word_embeddings` en UMT5, por lo que puede requerir ajustes con otras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/optimum-intel-internal-testing/tiny-random-wan2.2-ti2v
- Modelo fuente: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
