# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1

## Resumen

SZL-Nemotron-Mini-4B-Estate-v1 es un adaptador LoRA de tipo PEFT publicado por SZL Holdings sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct. No se trata de un modelo completo, sino de un ajuste fino de bajo rango (r16) entrenado sobre una copia local del modelo base, orientado a un caso de uso interno de la organizacion denominado "estate". El repositorio contiene unicamente el fichero `adapter_model.safetensors` (10.502.640 bytes) y su `adapter_config.json`, sin tokenizer ni pesos completos.

El modelo hereda la arquitectura del Nemotron-Mini-4B-Instruct de NVIDIA, un transformer decoder-only de aproximadamente 4.190 millones de parametros. La model card no documenta detalles de arquitectura, composicion del dataset de entrenamiento ni resultados de evaluacion; la informacion disponible se limita al recibo de entrenamiento (`model_receipt.json`), que registra 200 pasos, una perdida inicial de 14,409 y una perdida final de 13,763, con un cociente final/inicial de 0,96.

La relevancia de esta ficha es limitada y fundamentalmente critica: se trata de un adaptador con evidencia de entrenamiento muy debil (la perdida apenas se movio durante el run), sin benchmarks publicados, sin tokenizer incluido y con una configuracion que apunta a una ruta de entrenamiento local no reproducible. Debe tratarse como un artefacto experimental interno, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de nvidia/Nemotron-Mini-4B-Instruct); este repo es un adaptador LoRA |
| Parametros totales | 4.190.509.056 (modelo base); adaptador LoRA de 10.502.640 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones del conjunto base+adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); no incluye tokenizer |
| Biblioteca | peft |
| Modelo base | nvidia/Nemotron-Mini-4B-Instruct |
| Rango LoRA | r16 (segun la model card) |
| Pasos de entrenamiento | 200 |
| Perdida inicial / final | 14,409 / 13,763 (ratio 0,96) |
| Hardware de entrenamiento | 1 GPU, 200,7 s de runtime |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de rango 16 sobre el modelo nvidia/Nemotron-Mini-4B-Instruct. La arquitectura subyacente corresponde a un transformer decoder-only de unos 4.190 millones de parametros, pero la model card no aporta detalles sobre atencion, normalizacion, tokenizer ni ventana de contexto del modelo base. El adaptador no incluye tokenizer y su `adapter_config.json` registra una ruta de entrenamiento local ("local estate copy"), lo que impide reproducir el ajuste sin conocer las revisiones exactas del modelo base y del tokenizer.

El entrenamiento se realizo en 200 pasos sobre una GPU, con un runtime de 200,7 segundos. El recibo (`model_receipt.json`) registra una perdida inicial de 14,409 y una perdida final de 13,763, es decir, una reduccion de apenas el 4 % en 200 pasos. Este comportamiento sugiere un ajuste marginal, posiblemente por un learning rate bajo, un dataset pequeno o una configuracion de entrenamiento conservadora. No se documenta el volumen de datos, la composicion del dataset, ni si hubo RLHF, DPO o cualquier otra fase de alineamiento. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto: hereda las capacidades del modelo base Nemotron-Mini-4B-Instruct, aunque el adaptador no documenta mejoras medibles.
- Ajuste especifico de dominio: orientado a un caso de uso interno "estate" no descrito en detalle.
- Soporte de tool calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no documentadas.
- No es un asistente de proposito general segun la propia model card.

## Casos de uso

- Evaluacion interna de adaptadores LoRA: el repositorio sirve como ejemplo de publicacion de un adaptador PEFT con recibo de entrenamiento, util para equipos que quieran auditar el formato y la trazabilidad de artefactos de ajuste fino.
- Experimentacion con el modelo base Nemotron-Mini-4B-Instruct: cargar el adaptador sobre el base para comparar el comportamiento antes y despues del ajuste en tareas del dominio "estate".
- Pruebas de pipeline de carga de adaptadores: verificar la integracion de PEFT con el modelo base en entornos controlados, dado que la configuracion apunta a una ruta local no reproducible.
- Reproduccion de experimentos de bajo coste: el entrenamiento de 200 pasos en una sola GPU permite replicar el proceso con recursos minimos para estudiar el efecto de ajustes marginales en la perdida.
- Investigacion sobre calidad de artefactos publicados: caso de estudio sobre como documentar (o no) un adaptador en Hugging Face, con recibos de entrenamiento y limitaciones explicitas.
- Base para futuros ajustes: punto de partida para quien quiera continuar el entrenamiento con un dataset mayor y una configuracion mas agresiva, siempre que se resuelva la reproducibilidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se hacen afirmaciones de calidad ("no quality claims made on this card").

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en fp16 requiere aproximadamente 8-9 GB de VRAM; en cuantizacion 8-bit, unos 4-5 GB; en 4-bit, unos 3 GB. Estas cifras son estimaciones para el modelo base, no para el adaptador, que anade un coste despreciable (10 MB).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para uso en consumer.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en 4-6 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base; el adaptador requiere PEFT o la carga nativa de adaptadores LoRA del servidor de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Estate-v1 | 4,19B (base) + LoRA | No disponible | nvidia-open-model-license | Hugging Face (adaptador) |
| nvidia/Nemotron-Mini-4B-Instruct | 4,19B | No disponible | nvidia-open-model-license | Hugging Face (modelo completo) |
| Alternativas de ~4B (p. ej. Phi-3-mini, Qwen2.5-3B) | 3-4B | 4K-128K segun modelo | MIT / Apache 2.0 / otras | Hugging Face |

La comparativa con modelos de la misma categoria no puede completarse con datos de rendimiento porque no se han publicado benchmarks para este adaptador. Frente al modelo base, la unica diferencia documentada es el ajuste LoRA de 200 pasos con una perdida que apenas se redujo.

## Limitaciones y advertencias

- Evidencia de entrenamiento debil: la perdida paso de 14,409 a 13,763 en 200 pasos (ratio 0,96), lo que sugiere un ajuste marginal y posiblemente insuficiente.
- No es un asistente de proposito general: la propia model card lo limita a un caso de uso "estate" no descrito.
- Riesgo de alucinacion e instrucciones mal seguidas: reconocido explicitamente por el autor.
- Reproducibilidad: la configuracion apunta a una ruta de entrenamiento local y no identifica las revisiones exactas del modelo base ni del tokenizer.
- Falta de tokenizer: el repositorio no incluye tokenizer, por lo que la carga requiere el del modelo base.
- Idioma: solo ingles declarado; no hay soporte multilingue documentado.
- Licencia: nvidia-open-model-license, con terminos especificos que deben revisarse antes de uso comercial; el adaptador hereda restricciones del modelo base.
- Sin benchmarks: no hay evidencia cuantitativa de calidad ni de mejora sobre el modelo base.
- Estado de publicacion: la propia tarjeta marca `publication_eligible: UNKNOWN`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1/blob/ba2b6530a51218287a2bd14f4e97dc6a2c699358/model_receipt.json
