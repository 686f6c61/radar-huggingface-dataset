# xv0y5ncu/gemma-4-12B-it-GLQ-trellis-3inst-4bpw

## Resumen

`xv0y5ncu/gemma-4-12B-it-GLQ-trellis-3inst-4bpw` es una cuantizacion GLQ de 4,0 bits por peso del modelo multimodal `google/gemma-4-12B-it` de Google, publicada por el usuario `xv0y5ncu`. El checkpoint reduce el peso del decodificador de texto de aproximadamente 23,9 GB en bfloat16 a 7,73 GiB cargados en vLLM, manteniendo los codificadores de vision y audio en su formato nativo. El pipeline declarado es `any-to-any` (entrada imagen-texto, salida de texto) y la libreria es `transformers`.

La relevancia practica esta en la relacion tamano-precision: con 4,0 bpw uniformes y un SQNR medio de pesos de 22,34 dB sobre 328 capas cuantizadas, el modelo cabe en GPUs de consumo de 24-32 GB donde la version bf16 no entra. El metodo combina cuantizacion con codigo de trellis (QTIP TCQ, variante `3inst`), transformada de Hadamard aleatorizada (RHT) y LDLQ, con decodificacion en el kernel CUDA fusionado sin apilamiento de residuos.

El repo ocupa 7,6 GB, los metadatos del Hub declaran 3.788.867.632 parametros de pesos completos, y la licencia declarada es Apache 2.0 con enlace a la licencia de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + torres de vision y audio); tipo `gemma4_unified` |
| Parametros totales | 3.788.867.632 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `max_model_len=4096` |
| Tipos de cuantizacion | GLQ 4,0 bpw uniforme (trellis TCQ `3inst` + RHT + LDLQ); KV cache opcional E8 (`e8_relaxed:2`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (trellis en layout de fragmento MMA para kernels 3INST) |
| Tamano del repo | 7,6 GB |
| Peso cargado en vLLM | 7,73 GiB (referencia bf16: ~23,9 GB) |
| SQNR medio de pesos | 22,34 dB sobre 328 capas cuantizadas |
| Calibracion | 128 muestras x 2048 tokens (WikiText-2) |
| Requisitos de software | `glq >= 0.8.0`, `transformers >= 5.13.1, < 5.15`, vLLM (probado con 0.25.1 y 0.27.1) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, un modelo multimodal de tipo `gemma4_unified` con pipeline `any-to-any`: procesa texto, imagen y audio, y genera texto. La cuantizacion GLQ se aplica unicamente al decodificador de texto; las torres de vision y audio se conservan en su formato original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica del checkpoint es el esquema de cuantizacion: codigo de trellis QTIP en la variante `3inst`, transformada de Hadamard aleatorizada y LDLQ, a una tasa nativa de trellis de 4,0 bpw en una sola pasada de decodificacion (sin apilamiento de residuos). Los pesos permanecen comprimidos en memoria y se decodifican al vuelo mediante kernels CUDA fusionados que consumen el trellis en layout de fragmento MMA. El autor indica que la ventaja de tamano frente a precision es mayor en el rango de 2-4 bpw, y que el checkpoint requiere `glq >= 0.8.0` por ese layout. Ademas, GLQ incluye una KV cache cuantizada E8 (aproximadamente 4 veces menor que fp16, casi identica a 4 bits) que se activa en tiempo de servicio con variables de entorno.

## Capacidades

- Generacion de texto y razonamiento conversacional en modo instruct (`-it`), con soporte de plantilla de chat via `apply_chat_template`.
- Entrada multimodal: imagen y audio (pipeline `any-to-any`), aunque la cuantizacion solo afecta al decodificador de texto.
- Servicio como endpoint compatible con OpenAI mediante `vllm serve`, lo que habilita su uso desde agentes de codigo como pi-code y opencode.
- Modo de razonamiento con etiquetas think: la model card menciona una evaluacion AIME-2026 con `thinking` (no medida todavia).
- Contexto extensible en la misma VRAM mediante la KV cache E8 opcional.
- Capacidades de tool calling y agentes: no se documentan de forma explicita en la informacion disponible; el soporte depende del modelo base y del runtime.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el checkpoint carga en 7,73 GiB, por lo que cabe en tarjetas de 24-32 GB donde la version bf16 (~23,9 GB) no entra; util para prototipado y desarrollo en una sola RTX 4090 o similar.
- Servidor de codigo asistido por agentes: `vllm serve` expone un endpoint OpenAI-compatible que pi-code y opencode consumen directamente, permitiendo autocompletado y edicion de codigo en local sin salida a la nube.
- Procesamiento de documentos con imagen: al conservar las torres de vision nativas, el modelo puede recibir capturas o escaneos y responder preguntas sobre ellos, con el decodificador cuantizado reduciendo el coste de memoria.
- Transcripcion y analisis de audio con respuesta textual: la torre de audio permanece en formato nativo y el modelo puede integrarse en pipelines de notas de reunion o resumen de grabaciones.
- Atencion al cliente con contexto largo: combinando el decodificador a 4 bpw con la KV cache E8 (aproximadamente 4 veces menor que fp16) se pueden mantener conversaciones multi-turno con ventanas mas largas en la misma VRAM.
- Evaluacion comparativa de cuantizacion: util como brazo cuantizado frente a bf16 en estudios de degradacion de precision, dado que el autor publica SQNR por capa y calibracion reproducible (128 x 2048 tokens de WikiText-2).
- Despliegue en entornos con restricciones de memoria (edge con GPU, estaciones de trabajo compartidas) donde el throughput no es critico pero si lo es el footprint.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno de medida |
|---|---|---|
| Peso cargado en vLLM | 7,73 GiB | RTX PRO 6000 Blackwell (sm_120), vLLM 0.25.1 |
| Referencia bf16 | ~23,9 GB | no medida en el mismo equipo |
| Decode, batch 1 | 83,4 tok/s | RTX PRO 6000 Blackwell, vLLM 0.25.1 |
| SQNR medio de pesos | 22,34 dB (328 capas) | medido en este checkpoint |
| AIME-2026 (avg@8, thinking) | no medida todavia | - |
| WikiText-2 perplexity | no medida todavia | - |
| MMLU-Pro | no medida todavia | - |

El autor advierte que estas cifras no constituyen un delta de cuantizacion: no hay brazo bf16 emparejado en el mismo equipo, por lo que la tabla solo describe el comportamiento de este checkpoint. La velocidad de decodificacion depende de la GPU y la ventaja de GLQ proviene de mover 4 veces menos bytes de pesos, por lo que es mayor en tarjetas limitadas por ancho de banda de 24-32 GB y aproximadamente equivalente en una Blackwell de 96 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,73 GiB de pesos cargados en vLLM, mas activaciones y KV cache. Con KV cache E8 (4 veces menor que fp16) el margen para contexto largo aumenta.
- GPUs recomendadas: RTX PRO 6000 Blackwell (medida por el autor); por footprint, cabe en GPUs de 24-32 GB como RTX 4090, RTX 3090 o A6000. No se han publicado medidas en H100 ni A100.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas con la KV cache configurada de forma conservadora.
- Opciones de despliegue: vLLM (recomendado, con plugin GLQ registrado automaticamente), Transformers con `glq.hf_integration` y `AutoModelForImageTextToText`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 83,4 tok/s en decode batch 1 sobre RTX PRO 6000 Blackwell; no hay datos de batching mayor ni de otras GPUs.
- Requisito de script: al ejecutar vLLM como script es obligatorio el guard `if __name__ == "__main__":` por el metodo de arranque `spawn` de multiprocessing.
- Compatibilidad: fijar `transformers` por debajo de 5.15; la 5.15.0 mueve gemma-4 a configuracion por capa y rompe la carga en vLLM (afecta tambien al bf16 original).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xv0y5ncu/gemma-4-12B-it-GLQ-trellis-3inst-4bpw` | 3.788.867.632 (pesos) | no disponible | GLQ 4,0 bpw | Apache 2.0 | Hugging Face, 43 descargas |
| `google/gemma-4-12B-it` (bf16) | no disponible | no disponible | bf16 (~23,9 GB) | Gemma 4 (enlace en la model card) | Hugging Face |
| Otras cuantizaciones de gemma-4-12B-it (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | segun autor | no disponible en la informacion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a tamano y licencia.

## Limitaciones y advertencias

- No hay mediciones de perplexity (WikiText-2), MMLU-Pro ni AIME-2026 en este checkpoint; el impacto real de la cuantizacion sobre la calidad no esta cuantificado.
- No existe brazo bf16 emparejado en el mismo equipo, por lo que las cifras de rendimiento no son comparables como delta.
- El checkpoint depende de versiones concretas de software: `glq >= 0.8.0` y `transformers < 5.15`; versiones posteriores de transformers rompen la carga en vLLM.
- Solo se cuantiza el decodificador de texto; las torres de vision y audio mantienen su formato nativo y su coste de memoria no se reduce.
- El ejemplo de vLLM desactiva imagen, video y audio (`limit_mm_per_prompt` a 0) para servicio solo-texto; el uso multimodal completo requiere configuracion adicional no documentada en la model card.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia de Gemma 4 de Google: conviene verificar los terminos aplicables al modelo base antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son heredados del modelo base.
- Idiomas soportados no declarados.
- El checkpoint tiene 43 descargas y 0 likes, con actualizacion posterior a la creacion; el soporte de la comunidad es minimo.
- La KV cache E8 se activa mediante variables de entorno y su documentacion aparece truncada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-12B-it-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper QTIP (referencia arXiv en tags): https://arxiv.org/abs/2406.11235
- Referencia arXiv adicional en tags: https://arxiv.org/abs/2607.02770
