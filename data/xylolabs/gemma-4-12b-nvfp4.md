# Xylolabs/gemma-4-12B-NVFP4

## Resumen

gemma-4-12B-NVFP4 es una version cuantizada en formato NVFP4 (4 bits, punto flotante nativo de NVIDIA) del modelo multimodal google/gemma-4-12B, desarrollado por Google DeepMind y redistribuido por Xylolabs. El modelo base pertenece a la familia Gemma 4 y adopta una arquitectura "unified" (denominada gemma4_unified) sin encoders externos: integra directamente la comprension de texto, imagen, video y audio en un unico modelo, generando salida de texto.

La cuantizacion reduce el repositorio a 11,7 GB, lo que permite ejecutar un modelo de 12B con capacidades multimodales en una unica GPU NVIDIA de gama alta (el autor lo prueba en una H200) o en equipos de consumo con cuantizaciones adicionales. La ficha se centra en la variante NVFP4 producida por Xylolabs, no en el modelo original de Google.

Es relevante ahora porque combina ventana de contexto larga (hasta 128K tokens en los modelos pequenos de la familia, segun la model card del modelo base), soporte nativo de audio y vision, y un formato de cuantizacion pensado para aceleracion en hardware Blackwell/Hopper mediante vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (multimodal unificada, sin encoders externos; atencion hibrida segun la model card del modelo base) |
| Parametros totales | 12B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 128K tokens en modelos pequenos de la familia; el ejemplo de despliegue de Xylolabs usa max-model-len 32768 |
| Tipos de cuantizacion | NVFP4 W4A16 y W4A4 (via ModelOpt); el repositorio tambien incluye pesos en 8 bits segun tags |
| Idiomas soportados | no disponible en la ficha; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B pertenece a la familia Gemma 4 de Google DeepMind, con arquitectura multimodal unificada que procesa texto, imagen, video y audio de forma nativa. La model card del modelo base menciona atencion hibrida y soporte nativo de modo de razonamiento configurable (thinking mode), asi como soporte del rol system. No se dispone de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La variante de Xylolabs es una cuantizacion post-entrenamiento en NVFP4 realizada con ModelOpt (quantization modelopt_fp4 en vLLM). Se publican dos configuraciones: W4A16 (pesos 4 bits, activaciones 16 bits) y W4A4 (pesos y activaciones 4 bits, requiere GPU Blackwell). El autor indica que W4A4 se ha medido en PyTorch pero aun no en vLLM. Tras una revision del 22 de diciembre de 2026 se actualizaron config.json y hf_quant_config.json para corregir problemas de carga en vLLM.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (etiquetas think segun la model card del modelo base).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variable (pipeline image-text-to-text).
- Comprension de video y audio nativa en el modelo base (Gemma 4 12B).
- Generacion de codigo y tareas de programacion.
- Soporte nativo de function calling y cargas agenticas segun la model card del modelo base.
- Soporte del rol system nativo para conversaciones estructuradas.
- Multilingue: mas de 140 idiomas declarados en el modelo base.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).

## Casos de uso

- Atencion al cliente multimodal: procesar capturas de pantalla o imagenes enviadas por usuarios junto con texto, aprovechando la ventana de contexto ampliada para conversaciones multi-turno.
- Generacion de codigo asistida: integrar el modelo en editores o pipelines de CI/CD mediante function calling para tareas de revision y autocompletado de codigo.
- Analisis de documentos con imagenes: extraer informacion de facturas, formularios o imagenes escaneadas con el pipeline image-text-to-text y salida estructurada.
- Agentes autonomos con herramientas: construir flujos de varios pasos usando el soporte de rol system y function calling del modelo base.
- Transcripcion y analisis de audio: el modelo base 12B admite audio nativo, lo que permite resumir reuniones o notas de voz sin un encoder separado.
- Despliegue en una unica GPU H200/H100 con vLLM: el formato NVFP4 reduce el peso a 11,7 GB, lo que facilita servir el modelo con alta concurrencia.
- Prototipado en estaciones de trabajo con GPU Blackwell: la variante W4A4 ofrece una opcion de mayor rendimiento aunque, segun el autor, aun no esta validada en vLLM.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs miden la fidelidad frente al modelo BF16 de referencia en una H200 sobre 80 fragmentos de WikiText-2, 39 de chat sintetico y 40 de prosa reservada (512 tokens).

| Variante | Tamano | KL WikiText-2 | KL Chat | KL reservado | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 11,71 GB | 0,03792 | 0,02317 | 0,03841 | 0,03317 | 93,30% |
| Xylolabs NVFP4 (W4A4) | 11,71 GB | 0,09286 | 0,06175 | 0,10161 | 0,08541 | 89,78% |

La perplejidad en vLLM con la variante W4A16 en una H200 es 9,6 en WikiText-2 (BF16: 9,4) y 9,7 en texto reservado (BF16: 9,6). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 11,7 GB; sumando capas KV y overhead, se recomienda una GPU con al menos 24-32 GB para contexto largo, aunque a 32768 tokens de contexto podria necesitar mas.
- GPU recomendadas: NVIDIA H200 (medido por el autor con vLLM 0.35.0); para W4A4 se requiere GPU Blackwell.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) a contextos moderados, aunque no esta verificado por el autor.
- Opciones de despliegue: vLLM 0.35.0 con --quantization modelopt_fp4; el repositorio usa transformers y safetensors. No se menciona soporte GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- Importante: si se descargo el repositorio antes del 22 de diciembre de 2026 hay que obtener los nuevos config.json y hf_quant_config.json o vLLM no podra cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia |
|---|---:|---|---|---|
| Xylolabs/gemma-4-12B-NVFP4 | 12B | hasta 128K | NVFP4 (W4A16, W4A4) | Apache-2.0 |
| google/gemma-4-12B | 12B | hasta 128K | BF16 original | Apache-2.0 |
| Otros modelos de la familia Gemma 4 (E2B, E4B, 26B A4B, 31B) | diversos | 128K-256K | disponibles en BF16 | Apache-2.0 |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: los errores de cuantizacion introducen divergencia frente al modelo BF16, con un KL medio de 0,033 para W4A16 y 0,085 para W4A4.
- La variante W4A4 requiere GPU Blackwell y no esta validada aun en vLLM (solo en PyTorch).
- Riesgo de alucinacion propio de los modelos de lenguaje; no se publican evaluaciones especificas de seguridad en la ficha.
- No se indican sesgos conocidos en la informacion disponible.
- La licencia es Apache-2.0, igual que el modelo base, pero conviene revisar las condiciones de uso de Gemma 4 publicadas por Google (enlace ai.google.dev/gemma/docs/gemma_4_license).
- Antes del 22 de diciembre de 2026 los archivos de configuracion no funcionaban en vLLM; versiones antiguas del repositorio pueden fallar al cargar.
- El recuento de parametros no esta verificado y no debe inferirse VRAM a partir del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Technical Report: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: https://huggingface.co/Xylolabs/gemma-4-12B-NVFP4/blob/main/BENCHMARKS.md
