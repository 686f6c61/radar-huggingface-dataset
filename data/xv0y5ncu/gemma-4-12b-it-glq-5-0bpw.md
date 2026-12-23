# xv0y5ncu/Gemma-4-12B-it-GLQ-5.0bpw

## Resumen

Gemma-4-12B-it-GLQ-5.0bpw es una version cuantizada del modelo instructivo multimodal google/gemma-4-12B-it, publicada por el usuario xv0y5ncu mediante la tecnica GLQ (Golay-Leech-Quant). La cuantizacion aplica un codebook de retícula E8 con transformada de Hadamard aleatorizada y precision mixta por capa (4-8 bits por peso, objetivo medio de 5,0 bpw) sobre 328 capas del decodificador de texto, manteniendo los torres de vision y audio en bf16.

El resultado reduce el peso en disco a unos 8,8 GB (frente a los aproximadamente 24 GiB en bf16 en GPU), lo que permite ejecutar un modelo de 12B en GPUs de 24-32 GB donde la version bf16 no cabe. El modelo conserva el pipeline image-text-to-text del original y la plantilla de chat con modo de razonamiento (etiquetas think), pero la cuantizacion solo cubre el decodificador de texto.

Es relevante ahora porque demuestra que una cuantizacion de retícula estructurada a 5,0 bpw puede mantener fidelidad cercana al bf16 (SQNR medio de 25,5 dB) con soporte nativo en Transformers y vLLM 0.23.0+, abriendo la inferencia de modelos multimodales de 12B a hardware de gama profesional media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified), decodificador de texto cuantizado con torres de vision y audio en bf16 |
| Parametros totales | 4.710.959.152 (pesos completos segun metadatos del Hub); el nombre comercial indica 12B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GLQ con codebook de retícula E8 (65 536 entradas), precision mixta por capa 4-8 bpw, objetivo medio 5,0 bpw, 328 capas cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base; revisar tambien la licencia de Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it es un transformer multimodal con arquitectura gemma4_unified que procesa texto e imagenes (pipeline image-text-to-text) y esta ajustado por instrucciones con una plantilla de chat que incluye modo de razonamiento (etiquetas think). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base.

La innovacion de esta ficha es la cuantizacion GLQ: utiliza un codebook de retícula E8 de 65 536 entradas combinado con una transformada de Hadamard aleatorizada y LDLQ, con estructura block-diagonal sin relleno a potencia de dos. La precision se asigna por capa en el rango 4-8 bpw para alcanzar una media de 5,0 bpw sobre 328 capas. La fidelidad media medida es de 25,5 dB de SQNR. Las torres de vision y audio no se cuantizan y permanecen en bf16, de modo que en vLLM el modelo se sirve solo para texto pasando `limit_mm_per_prompt={"image": 0, "video": 0, "audio": 0}`. Las dimensiones heterogeneas de cabeza de atencion se gestionan de forma nativa (vLLM selecciona automaticamente su backend Triton).

## Capacidades

- Generacion de texto conversacional e instrucciones en modo chat, con soporte de modo de razonamiento (etiquetas think) mediante `apply_chat_template`.
- Razonamiento y matematicas: evaluado en MMLU-Pro y AIME-2024 en modo thinking.
- Capacidad multimodal del modelo base (image-text-to-text, torres de vision y audio en bf16), aunque en vLLM la cuantizacion solo permite servir texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 12B en GPUs de 24-32 GB: la cuantizacion GLQ 5.0 bpw ocupa unos 6,9 GiB de pesos en GPU frente a unos 24 GiB en bf16, lo que permite ejecutar el modelo en tarjetas donde la version bf16 no cabe.
- Servicio de chat con alta concurrencia: los aproximadamente 17 GiB liberados se pueden dedicar a cache KV, aumentando el numero de peticiones simultaneas o la longitud de contexto efectiva en un servidor vLLM.
- Razonamiento matematico en produccion con presupuesto de memoria ajustado: el modelo mantiene el modo thinking con resultados de MMLU-Pro y AIME-2024 cercanos al bf16 en las evaluaciones publicadas, adecuado para pipelines de resolucion de problemas con GPU de gama media.
- Evaluacion e investigacion de tecnicas de cuantizacion: sirve como referencia reproducible para comparar GLQ frente a otras cuantizaciones (GPTQ, AWQ, GGUF) sobre el mismo modelo base con el mismo harness.
- Integracion en aplicaciones Transformers: se carga directamente con `AutoConfig` y `from_pretrained` tras registrar `glq.hf_integration`, lo que facilita su uso en scripts de investigacion y notebooks sin infraestructura de servido.
- Servido con vLLM 0.23.0+ en modo texto: con `quantization="glq"` y `limit_mm_per_prompt` a cero se obtiene un endpoint compatible con la API de chat de vLLM para casos de uso puramente textuales.
- Prototipado de asistentes conversacionales con plantilla de chat y modo thinking: el uso de `apply_chat_template` garantiza el formato correcto de las etiquetas think en cada turno.

## Benchmarks y rendimiento

Evaluacion emparejada frente al modelo base en bf16 sobre vLLM 0.23.0 (una RTX PRO 6000), modo thinking, mismo harness (mismos items con shuffle fijo y mismo muestreo). Son pass@1 de una sola muestra con n pequeno, por lo que son indicativos y no estimaciones ajustadas.

| Benchmark | n | bf16 | GLQ 5.0 bpw |
|---|---|---|---|
| MMLU-Pro (thinking, 16k) | 60 | 78,3% (47/60) | 81,7% (49/60) |
| AIME-2024 (thinking, 32k) | 30 | 93,3% (28/30) | 83,3% (25/30) |

- MMLU-Pro: diferencia de +2 items para GLQ, dentro del ruido entre ejecuciones a n=60; no se mide diferencia de calidad en este subconjunto.
- AIME-2024: bf16 va 3 items por delante; no es estadisticamente significativo a n=30 con una sola muestra (IC 95% por proporcion de aproximadamente ±17 puntos). El autor no reclama paridad ni ausencia de perdida de calidad en este benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 6,9 GiB de pesos en GPU con GLQ 5.0 bpw, frente a unos 24 GiB en bf16; a esto hay que sumar la cache KV en bf16 y los activaciones.
- GPU recomendadas: RTX PRO 6000 (medida en la evaluacion del autor); el modelo cabe en GPUs de 24-32 GB, donde bf16 no entra.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas (por ejemplo RTX 3090, RTX 4090) segun el tamano de pesos indicado; no se han publicado medidas especificas en esas tarjetas.
- Opciones de despliegue: Hugging Face Transformers (con `glq.hf_integration` y `transformers>=5.13.1,<5.15`) y vLLM 0.23.0+ con `quantization="glq"`; en vLLM solo texto mediante `limit_mm_per_prompt={"image": 0, "video": 0, "audio": 0}`.
- Latencia y throughput: aproximadamente 187 tok/s en decodificacion agregada con el batch de MMLU-Pro y aproximadamente 160 tok/s con el batch de AIME, medidos en una RTX PRO 6000 con vLLM 0.23.0, cache KV en bf16 y decodificacion por lotes. En GPUs grandes bf16 decodifica mas rapido; la ventaja de GLQ es la huella de memoria.
- Nota de compatibilidad: fijar transformers por debajo de 5.15, ya que 5.15.0 movio gemma-4 a una configuracion por capa y `config.head_dim` falla antes de cargar los pesos; verificado en 5.14.1 con vLLM 0.27.1.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Peso en GPU | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-12B-it-GLQ-5.0bpw (esta ficha) | 4.710.959.152 (metadatos Hub; nombre comercial 12B) | GLQ 5,0 bpw (E8, 4-8 bpw) | ~6,9 GiB | no disponible | Apache 2.0 | Hugging Face, Transformers, vLLM 0.23.0+ |
| google/gemma-4-12B-it (bf16) | 12B (base) | bf16 | ~24 GiB | no disponible | Apache 2.0 (Gemma 4) | Hugging Face, Transformers, vLLM |
| Otras cuantizaciones de Gemma-4-12B-it (GPTQ, AWQ, GGUF) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los sesgos del modelo base google/gemma-4-12B-it.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta cuantizacion.
- La cuantizacion solo cubre el decodificador de texto; las torres de vision y audio permanecen en bf16 y no se cuantizan, por lo que en vLLM el servido debe ser solo texto con `limit_mm_per_prompt` a cero.
- Los benchmarks publicados son de una sola muestra con n muy pequeno (60 y 30 items), con intervalos de confianza amplios; no permiten afirmar paridad con bf16 en AIME-2024.
- Restriccion de version: transformers debe fijarse por debajo de 5.15 por un fallo de `config.head_dim` con la configuracion por capa de gemma-4; el fallo no es especifico de GLQ y afecta tambien a bf16.
- Al ejecutar vLLM como script es obligatorio el guard `if __name__ == "__main__"` por el metodo de multiprocesamiento "spawn" tras inicializar CUDA.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, pero se recomienda revisar y cumplir la licencia original de Gemma 4 en https://ai.google.dev/gemma/docs/gemma_4_license.
- En GPUs grandes, bf16 decodifica mas rapido que GLQ; la ventaja de esta cuantizacion es la huella de memoria, no la velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/Gemma-4-12B-it-GLQ-5.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
