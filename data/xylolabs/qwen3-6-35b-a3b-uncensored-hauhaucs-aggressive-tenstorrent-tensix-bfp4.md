# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Este repositorio contiene una cuantizacion en formato BFP4 (block floating point de 4 bits) del modelo Qwen3.6-35B-A3B, en su variante fine-tuneada sin censura HauhauCS Aggressive, adaptada especificamente para su ejecucion en aceleradores Tenstorrent Tensix (NPUs) mediante la pila de software tt-metal/ttnn. El modelo original es un transformer de tipo mixture-of-experts desarrollado por Alibaba Qwen, con aproximadamente 34.660 millones de parametros totales, del cual HauhauCS elimino los mecanismos de rechazo para producir una version "uncensored". Xylolabs se encarga aqui de la conversion al formato propietario de Tenstorrent.

La relevancia de esta publicacion es fundamentalmente practica: no se trata de un modelo nuevo, sino de un artefacto de despliegue que permite ejecutar un modelo de 35B en hardware Tensix con un peso de tan solo 20,99 GB, frente a los 69,32 GB del checkpoint de referencia en BF16. La cuantizacion se realizo con GPTQ y una busqueda de exponente por bloque, manteniendo en bf16 el LM head, los embeddings, las normas y la compuerta del experto compartido, mientras que las proyecciones de atencion, las capas Gated DeltaNet y los expertos enrutados se almacenan en bfloat4_b.

El modelo es solo de texto: la fuente GGUF no incluye torre de vision ni capa MTP, por lo que debe cargarse con `AutoModelForCausalLM`. La licencia declarada es Apache 2.0, aunque conviene revisar las condiciones del fine-tune original antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas de atencion y Gated DeltaNet (qwen3_5_moe) |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) para proyecciones y expertos; bf16 para LM head, embeddings, normas y compuerta del experto compartido |
| Idiomas soportados | no disponible (la evaluacion cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e indice de shards) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos con 40 capas de expertos enrutados y una combinacion de capas de atencion clasica (10 capas, con proyecciones q, k, v, o) y capas Gated DeltaNet (30 capas, con proyecciones q, k, v, z, a, b y output). Esta hibridacion entre atencion y mecanismos de estado recurrente es la innovacion arquitectonica principal del linaje Qwen3.5/3.6. El fine-tune de HauhauCS elimino los rechazos del modelo original, pero no se documenta en la informacion disponible el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO en ese proceso.

La contribucion tecnica de esta ficha es la cuantizacion: se aplico GPTQ con busqueda de exponente por bloque sobre las proyecciones de atencion, las capas Gated DeltaNet y los expertos enrutados (gate, up, down y experto compartido), todas en bfloat4_b. Los pesos provienen del archivo GGUF `Q8_K_P` del fine-tune (revision `f12a584f`, sha256 `d5efc2a1...`), dequantizado y remapeado a los nombres y el layout de tensores del modelo base, ya que no existe una release BF16 de este fine-tune. El resultado se empaqueta para tt-metal/ttnn y se verifica mediante round-trip a DRAM del dispositivo con los scripts `pack_tensix.py` y `verify_grid.py`.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones en formato chat mediante plantilla de mensajes.
- Razonamiento de multiples pasos y concatenacion de turnos conversacionales.
- Generacion de codigo y matematicas (capacidad heredada del modelo base Qwen3.6, no verificada en esta cuantizacion).
- Sin ajuste de rechazo: el modelo no rehusa peticiones por diseno del fine-tune.
- Ejecucion en aceleradores Tenstorrent Tensix mediante ttnn, con soporte de bfloat4_b y bfloat8_b.
- Compatibilidad con la API de transformers (`AutoModelForCausalLM`, `apply_chat_template`).
- Capacidades multilingues: no documentadas; la evaluacion solo cubre ingles y coreano.
- Sin vision: no incluye torre de vision aunque el tag de pipeline mencione image-text-to-text.
- Sin capa MTP (multi-token prediction) en esta release.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Permite servir un modelo de ~35B en NPUs Tensix con 20,99 GB de pesos, reduciendo la huella de memoria frente al BF16 de referencia (69,32 GB) y aprovechando la pila tt-metal.
- Investigacion en cuantizacion de bajo bit: util como referencia para estudiar el impacto de BFP4 con GPTQ y busqueda de exponente por bloque en modelos MoE hibridos, comparando la KL media frente a Q4_K_M.
- Generacion de texto sin restricciones en entornos controlados: para experimentacion con contenido que el modelo base rechazaria, siempre con salvaguardas propias y en contextos de investigacion.
- Prototipado de asistentes conversacionales multi-turno: la plantilla de chat y la API de transformers permiten integrarlo rapidamente en pipelines de generacion.
- Evaluacion comparativa de backends: sirve para contrastar el rendimiento de tt-metal/ttnn frente a llama.cpp en el mismo modelo, usando las metricas de KL y top-1 publicadas.
- Fine-tuning o destilacion posteriores: al estar en safetensors y mapeado a los nombres del modelo base, puede servir como punto de partida o referencia de pesos cuantizados.
- Pruebas de regresion de kernels: los scripts de empaquetado y verificacion permiten validar la fidelidad numerica de kernels Tensix en produccion.

## Benchmarks y rendimiento

| Modelo | Tamano (GB) | KL media vs referencia | Top-1 (%) |
|---|---:|---:|---:|
| Referencia: Q8_K_P de la fuente, dequantizado a BF16 | 69,32 | 0 | 100 |
| Este modelo (BFP4) | 20,991 | 0,04970 | 89,90 |
| Q4_K_M (llama.cpp, sin importance matrix) | 21,167 | 0,04213 | 90,69 |
| Q4_K_M propio de HauhauCS (con importance matrix) | 21,167 | 0,02706 | 92,48 |

Las metricas de KL y top-1 se calculan sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). El modelo BFP4 presenta una KL media 1,18 veces superior a la del Q4_K_M sin importance matrix, con un tamano ligeramente inferior. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 20,99 GB de pesos en BFP4; el checkpoint de referencia en BF16 ocupa 69,32 GB.
- Hardware objetivo: aceleradores Tenstorrent Tensix (NPUs) con la pila tt-metal y ttnn; el empaquetado se verifica contra DRAM del dispositivo.
- GPU consumer: no es el objetivo de esta release; la carga en GPU requeriria convertir los pesos BFP4, ya que el formato bfloat4_b es especifico de ttnn.
- Despliegue: transformers con `AutoModelForCausalLM` y `device_map="auto"` para carga en CPU/GPU; en Tensix, mediante `tensix-runner` v0.1.0 y los kernels de `tensix-kernels` v0.1.0.
- Herramientas de cuantizacion y verificacion: `tensix-bfp-gptq` v0.1.0, `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BFP4 Tensix) | ~34,7B | no disponible | BFP4 + bf16 parcial | Apache 2.0 | Hugging Face, requiere Tensix |
| Qwen3.6-35B-A3B (base) | ~34,7B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| HauhauCS Qwen3.6-35B-A3B Uncensored Aggressive | ~34,7B | no disponible | GGUF (Q8_K_P, Q4_K_M) | Apache 2.0 | Hugging Face |
| Q4_K_M de llama.cpp (referencia de comparacion) | ~34,7B | no disponible | 4 bits K-quant | Apache 2.0 | Generado localmente |

La comparativa directa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada; las unicas alternativas documentadas son las variantes del mismo modelo base y sus cuantizaciones.

## Limitaciones y advertencias

- Modelo sin censura: el fine-tune elimina los rechazos del modelo base y no tiene ajuste de rechazo; es imprescindible anadir salvaguardas propias antes de cualquier despliegue publico.
- Solo texto: no incluye torre de vision ni capa MTP, pese al tag image-text-to-text del repositorio.
- Formato propietario: los pesos BFP4 estan pensados para Tensix; no son directamente utilizables en GPU o CPU sin conversion.
- Perdida de fidelidad: la KL media de 0,04970 frente a la referencia implica una degradacion medible respecto a BF16 y ligeramente superior a Q4_K_M sin importance matrix.
- Riesgo de alucinacion: no evaluado en la informacion disponible; inherente a los modelos generativos.
- Idiomas: no se documentan los idiomas soportados; la evaluacion solo cubre ingles y coreano.
- Contexto: la longitud de contexto no esta especificada en esta release.
- Licencia: Apache 2.0 declarada, pero conviene verificar las condiciones del fine-tune original de HauhauCS para uso comercial.
- Estado de validacion: la model card indica que la comprobacion de respuestas ("answer check") esta pendiente sobre estos pesos.
- Sesgos: no documentados en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo fuente (fine-tune): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Release de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/releases/tag/v0.1.0
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels/releases/tag/v0.1.0
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner/releases/tag/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4/blob/main/LICENSE
