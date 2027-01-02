# shoumenchougou/RWKV7-G1o-13.3B-GGUF

## Resumen

RWKV7-G1o-13.3B-GGUF es la conversión a formato GGUF del modelo base RWKV-7 "Goose" G1o de 13.3B de parámetros, desarrollado en el proyecto RWKV (checkpoint original de BlinkDL) y empaquetado por el usuario shoumenchougou para inferencia local con Ollama y llama.cpp. RWKV-7 es un modelo de lenguaje recurrente sin atención (*attention-free*): en lugar de mantener una caché KV que crece con la secuencia, conserva un estado recurrente de tamaño constante, lo que implica coste de inferencia por token constante y memoria de estado fija independientemente de la longitud del contexto.

El modelo se publica con contexto declarado de 65 536 tokens y soporta doce idiomas (inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe) bajo licencia Apache 2.0. El repositorio ofrece cinco artefactos de cuantización activación-consciente (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16) con sumas SHA-256 por archivo.

Es relevante ahora porque RWKV-7 combina memoria de estado constante con entrenamiento paralelizable, y porque esta edición GGUF lleva soporte explícito para Ollama 0.33.2 o posterior y un `Modelfile` con plantilla conversacional incluida, lo que facilita su despliegue en equipos de consumo sin infraestructura de GPU dedicada. Conviene señalar que se trata de un modelo base, no de un asistente alineado con instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 ("Goose"): LM recurrente causal sin atención (estado recurrente de tamaño constante) |
| Parametros totales | 13 270 822 912 (~13.3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65 536 tokens (según el nombre del artefacto FP16 y el `num_ctx` del Modelfile) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16; Q4_K_M, Q5_K_M, Q6_K y Q8_0 usan cuantización *activation-aware*; Q4/Q5/Q6_K usan embeddings en Q6_K y Q8_0 usa embeddings en Q8_0 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también checkpoint `.pth` en el modelo base original) |

Datos adicionales de los artefactos publicados:

| Archivo | Tamano | Bytes | SHA-256 |
|---|---:|---:|---|
| rwkv7-g1o-13.3b-Q4_K_M.gguf | 7.81 GiB | 8 388 170 016 | 74f0430cc10d0047ad44625fa19e85ecab9512a23fd1d6b8fec692118c1fd409 |
| rwkv7-g1o-13.3b-Q5_K_M.gguf | 9.27 GiB | 9 956 839 712 | 22e7a00a7528b28ac874979fb9b38a2a33c9ffb3e662286d6d81a3874b32a752 |
| rwkv7-g1o-13.3b-Q6_K.gguf | 10.83 GiB | 11 623 551 264 | f3bf04f9e7946c760e76656b79cea9dcfce1ce75cd538eda4a70db7af20d1642 |
| rwkv7-g1o-13.3b-Q8_0.gguf | 13.72 GiB | 14 727 860 512 | c506101ce3eae5e05b98265fe37efbe80ccb8e6e16d78da6f3de987be4a6ac44 |
| rwkv7-g1o-13.3b-20261231-ctx65536-FP16.gguf | 24.91 GiB | 26 744 541 536 | 9d27d99d95001532c37037e866072a8f8a14112512060d843e7de2525f723e26 |

## Arquitectura y entrenamiento

RWKV-7, apodado "Goose", es una arquitectura recurrente causal sin mecanismo de atención. En lugar de una caché KV que crece linealmente con la longitud de la secuencia, mantiene un estado recurrente de tamaño constante, de modo que el trabajo de inferencia por token generado es constante y la memoria de estado no escala con el contexto. El entrenamiento, en cambio, sigue siendo paralelizable a lo largo de la secuencia, una propiedad que la model card destaca como ventaja frente a otras familias recurrentes.

El checkpoint G1o corresponde a la revisión concreta `rwkv7-g1o-13.3b-20261231-ctx65536.pth` de `BlinkDL/rwkv7-g1` (26 540 868 357 bytes, SHA-256 `2369174b1206c3c5a858ce00c5f50d74a76ea258a2a78b498659e9f249594aec`), con contexto de 65 536 tokens. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO; esa información no está disponible en la documentación proporcionada. El aviso de la propia model card indica que se publica un modelo base y no un asistente ajustado por instrucciones con alineación de seguridad.

Como innovación técnica destacable, la model card subraya que la propiedad de estado fijo describe únicamente el estado de secuencia de la arquitectura: el consumo total de memoria sigue dependiendo de los pesos seleccionados, del runtime, de la configuración de contexto, del tamaño de lote y del backend de hardware. Las cuantizaciones Q4_K_M, Q5_K_M, Q6_K y Q8_0 se han generado con cuantización *activation-aware*, y el GGUF incrusta un template Jinja conversacional (con las etiquetas *think* en el tokenizador de chat).

## Capacidades

- Generación de texto autoregresiva de tipo causal en un modelo base de 13.3B de parámetros.
- Generación multilingüe en doce idiomas: inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.
- Inferencia con estado recurrente de tamaño constante: la huella del estado no crece con la longitud de la secuencia.
- Ventana de contexto de 65 536 tokens configurada mediante `num_ctx` en el Modelfile.
- Interfaz conversacional mediante la plantilla "Go Bot" incluida en `Modelfile.ollama` y el template Jinja incrustado en el GGUF.
- Compatibilidad con las herramientas del ecosistema GGUF: llama.cpp y Ollama 0.33.2 o posterior con soporte de RWKV-7.
- Referencia explícita a ambos modos de *thinking* en el flujo de verificación descrito por el autor (importación y generación en los dos modos).
- No se documenta en la información disponible soporte de *tool calling*, *function calling*, uso de agentes, visión, audio ni razonamiento multi-paso estructurado; hay que tratarlos como no disponibles.

## Casos de uso

- Generación de texto largo en local con memoria acotada: gracias al estado recurrente de tamaño constante, un equipo puede procesar secuencias de decenas de miles de tokens con un consumo de memoria de estado que no crece con el contexto, lo que resulta adecuado para resúmenes y reescritura de documentos extensos.
- Asistente conversacional de escritorio con Ollama: el repositorio incluye `Modelfile.ollama` con plantilla Go Bot y parámetros de muestreo ajustados (temperatura 0.96, top_p 0.9, frequency_penalty 0.09, presence_penalty 1.0), de modo que basta `ollama create` y `ollama run` para disponer de un chat local.
- Evaluación e investigación de arquitecturas recurrentes: al ser un checkpoint base con pesos en GGUF y FP16 y sumas SHA-256 verificables, sirve para reproducir experimentos de estado recurrente frente a transformers con atención en igualdad de cuantización.
- Procesamiento multilingüe en entornos sin conexión: cubre doce idiomas, incluidos español, francés, alemán, italiano, portugués, ruso, chino, árabe, japonés, coreano y vietnamita, útil para tareas de clasificación, etiquetado o continuación de texto en documentos multilingües.
- Completado de texto y generación de código en modo base: al no estar ajustado por instrucciones, encaja mejor en tareas de continuación (*prompt completion*) que en diálogo con instrucciones estrictas; se puede usar como base para ajuste fino posterior en un dominio concreto.
- Despliegue en GPU de consumo con cuantización Q4_K_M: con 7.81 GiB de pesos, el modelo cabe en tarjetas de 12-16 GB de VRAM y deja margen para el estado recurrente y la caché del runtime.
- Verificación de integridad en pipelines de distribución de modelos: cada artefacto publica su tamaño exacto en bytes y su SHA-256, lo que permite automatizar comprobaciones con `sha256sum` o `Get-FileHash` antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni de otras evaluaciones; únicamente describe la arquitectura, los artefactos de cuantización y las instrucciones de ejecución.

## Requisitos de hardware

- VRAM estimada según el artefacto: Q4_K_M 7.81 GiB de pesos, Q5_K_M 9.27 GiB, Q6_K 10.83 GiB, Q8_0 13.72 GiB y FP16 24.91 GiB. La model card advierte de que el tamaño del archivo no garantiza el uso total de RAM o VRAM, porque hay que sumar el estado recurrente, el runtime, la configuración de contexto y el tamaño de lote.
- GPU recomendadas: para FP16, GPU de 24 GB o más (RTX 3090/4090, A10, L4, A100, H100); para Q8_0, GPU de 16-24 GB; para Q4_K_M, GPU de 12-16 GB.
- Cabida en GPU de consumo: sí. Q4_K_M (7.81 GiB) entra en tarjetas de 12 GB como la RTX 3060 12 GB o la RTX 4070, y con holgura en RTX 4080/4090 de 16-24 GB. Las variantes Q5_K_M y Q6_K requieren 12-16 GB; Q8_0 pide 16 GB o más.
- Opciones de despliegue: Ollama 0.33.2 o posterior con soporte de RWKV-7 (flujo oficial documentado con `Modelfile.ollama`), llama.cpp y cualquier runtime compatible con GGUF que implemente RWKV-7. No se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card solo afirma que el trabajo de inferencia por token generado es constante por diseño arquitectónico, sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1o-13.3B-GGUF (este) | 13.3B | 65 536 | Recurrente sin atención (RWKV-7) | Apache 2.0 | GGUF en este repo; checkpoint `.pth` en BlinkDL/rwkv7-g1 |
| BlinkDL/rwkv7-g1 (modelo base) | 13.3B en la revisión G1o | 65 536 en el checkpoint G1o | Recurrente sin atención (RWKV-7) | Apache 2.0 | Pesos `.pth` originales |
| Otras variantes GGUF de RWKV-7 G1o | No disponible | No disponible | RWKV-7 | Apache 2.0 | No disponible en la información proporcionada |
| Alternativas transformer de ~13B | No disponible | No disponible | Transformer con atención | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación se limita a arquitectura, tamaño, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado con instrucciones: la propia model card advierte de que la plantilla conversacional proporciona una interfaz de diálogo, pero el modelo puede no seguir instrucciones de forma consistente.
- Riesgo de alucinación: al no haber datos de evaluación ni ajuste por instrucciones documentado, no hay garantías de fidelidad factual en producción.
- La propiedad de estado constante no implica memoria total constante: el consumo real depende de los pesos, el runtime, el contexto configurado, el lote y el backend.
- El contexto de 65 536 tokens está asociado al artefacto FP16 y al `num_ctx` del Modelfile; no se documenta el comportamiento de la calidad con contextos muy largos ni con cuantizaciones agresivas.
- Las cuantizaciones menores reducen almacenamiento y memoria a costa de calidad de salida, según la propia model card.
- Requiere Ollama 0.33.2 o posterior para el flujo oficial; versiones anteriores no soportan RWKV-7.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribución y aviso de licencia; no se documentan restricciones adicionales de uso aceptable en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada de los artefactos; conviene verificar las sumas SHA-256 antes de usarlos.
- La model card indica que la importación y la generación deben comprobarse sobre los artefactos G1o reales en ambos modos de *thinking* antes de publicar; ese paso de verificación se describe como pendiente en el texto.
- Los parámetros de muestreo del Modelfile (temperatura 0.96, top_k -1, top_p 0.9, frequency_penalty 0.09, presence_penalty 1.0, repeat_penalty 1) están pensados para la plantilla Go Bot y las cadenas de parada `✿`, `\nUser:` y `\n### User`; usarlos con otras plantillas puede degradar la salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1o-13.3B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original G1o: https://huggingface.co/BlinkDL/rwkv7-g1/blob/bfad4172c32f2e819e5d03afd160c9ca8ad725f5/rwkv7-g1o-13.3b-20261231-ctx65536.pth
- Paper RWKV-7 (arXiv:2503.14456v2): https://arxiv.org/abs/2503.14456v2
- Repositorio RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Sitio web del proyecto RWKV: https://www.rwkv.com/
- CLI de Hugging Face (`hf`): https://huggingface.co/docs/huggingface_hub/guides/cli
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
