# zyMaViewer/Llama-2-7b-chat-OPQSpec-PQD-3bpw

## Resumen

Llama-2-7b-chat-OPQSpec-PQD-3bpw es un checkpoint cuantizado de tipo *draft* para decodificación especulativa, construido por zyMaViewer sobre el modelo base meta-llama/Llama-2-7b-chat-hf. No es un modelo para uso directo como generador de texto final: su funcion es actuar como modelo borrador que propone tokens rapidamente, que luego un modelo objetivo de mayor tamano (por ejemplo, Llama-2-70B-chat en FP16) verifica. El checkpoint emplea la tecnica OPQSpec (Outlier-Preserved Quantization for Speculative Decoding), presentada en un articulo aceptado en AAAI 2027, que combina cuantizacion mixta a 3 bits por peso con calibracion de escalas post-cuantizacion contra el borrador FP16 original.

El modelo se distribuye en formato EXL2 (ExLlamaV2) y ocupa 2,8 GB en el repositorio, con un cuerpo cuantizado a 3,000 bpw y una cabeza de salida opcional a 6 bits, lo que da un total empaquetado de 3,066 bpw. La relevancia de esta ficha es doble: por un lado documenta un artefacto de investigacion muy especifico (un borrador cuantizado para speculative decoding), y por otro ilustra una linea de trabajo que busca reducir el coste de memoria del borrador sin degradar la tasa de aceptacion de tokens.

El checkpoint esta pensado para integrarse en el runtime OPQSpec con backend ExLlamaV2 y un objetivo en FP16. La evaluacion publicada por el autor reporta una mejora del 6,7 % en MAT (mean accepted tokens) frente a un control EXL2 de 3 bpw bajo el mismo esquema PEARL, y un throughput de 1,033x respecto a ese control. El modelo hereda la licencia Llama 2 Community y esta etiquetado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), checkpoint cuantizado EXL2 para decodificacion especulativa |
| Parametros totales | 7 mil millones (heredados del modelo base Llama-2-7b-chat-hf) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 soporta 4.096 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | EXL2 mixta: cuerpo a 3,000 bpw, cabeza de salida opcional a 6 bits; empaquetado total 3,066 bpw |
| Idiomas soportados | en (ingles) |
| Licencia | llama2 (Llama 2 Community License + Acceptable Use Policy) |
| Formato de pesos | EXL2 / safetensors (output.safetensors), cargable con el loader nativo de ExLlamaV2 |

## Arquitectura y entrenamiento

El checkpoint parte de Llama-2-7b-chat-hf, un transformer decoder-only denso de 7 mil millones de parametros. Sobre ese modelo base, el autor aplica OPQSpec, una tecnica de cuantizacion mixta con preservacion de outliers y calibracion de escalas post-cuantizacion contra el borrador FP16. El resultado es un cuerpo de pesos empaquetado a 3,000 bpw (que incluye codigos empaquetados, escalas de grupo, metadatos y permutaciones inversas) y una cabeza de salida opcional a 6 bits, con un total de 3,066 bpw. Las embeddings y las capas de normalizacion quedan fuera del denominador de la matriz empaquetada.

El entrenamiento no es un preentrenamiento nuevo: es un proceso de cuantizacion y calibracion. El dataset de calibracion declarado es Salesforce/wikitext. La innovacion tecnica principal es el uso de este borrador cuantizado dentro de un pipeline de decodificacion especulativa, donde un modelo objetivo de mayor tamano (Llama-2-70B-chat en FP16 en la evaluacion publicada) verifica las propuestas. El autor reporta que la calibracion PQD (post-quantization scale calibration) contra el borrador FP16 mejora la tasa de aceptacion frente a un control EXL2 de 3 bpw. El articulo asociado se cita como "Outlier-Preserved Quantization for Speculative Decoding" (Ma, Zhang, Li y Qi, AAAI 2027).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama-2-7b-chat.
- Actua como modelo borrador (draft) en decodificacion especulativa: propone tokens que un modelo objetivo verifica.
- Compatible con el runtime OPQSpec y su backend ExLlamaV2 fijado.
- Soporta configuraciones con objetivo Llama-2-13B y Llama-2-70B-chat (el repositorio incluye configuraciones para un objetivo de 13B).
- Capacidad de razonamiento y codigo limitada por el modelo base de 7B; no se documentan capacidades adicionales en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la etiqueta de idioma.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Aceleracion de inferencia con modelos grandes: el checkpoint se usa como borrador de 3 bpw junto a un objetivo Llama-2-70B-chat en FP16 para reducir la latencia de generacion manteniendo la calidad del objetivo. Es adecuado porque el autor reporta un throughput de 1,033x frente al control EXL2+PEARL y 1,219x en el modo pre-verificacion con M=4.
- Despliegue con restricciones de memoria en el borrador: al ocupar 2,8 GB el repositorio, permite reservar la mayor parte de la VRAM para el modelo objetivo, algo relevante en pipelines donde el borrador comparte GPU con el verificador.
- Investigacion en decodificacion especulativa: sirve como punto de comparacion reproducible frente a borradores EXL2 estandar, con configuracion y protocolo de evaluacion publicados (80 primeros turnos de MT-Bench, batch 1, greedy, ventana de propuesta 19, 1.024 tokens de salida).
- Evaluacion de tecnicas de cuantizacion: util para estudiar el efecto de la calibracion PQD y la preservacion de outliers sobre la tasa de aceptacion (MAT) en un entorno controlado.
- Servicio de chat en ingles con verificador de mayor calidad: el par borrador 7B + objetivo 70B permite ofrecer respuestas de calidad cercana al modelo grande con menor coste por token generado.
- Reproduccion de resultados academicos: el repositorio incluye evaluation.json y quantization_info.json, lo que facilita replicar las cifras de MAT y throughput en un cluster con varias RTX 3090.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a la evaluacion de decodificacion especulativa con objetivo Llama-2-70B-chat en FP16, no a benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K no estan disponibles en la informacion proporcionada).

| Borrador | Esquema | MAT | Throughput relativo a EXL2+PEARL |
|---|---|---:|---:|
| EXL2 3bpw | PEARL | 4,784 | 1,000x |
| OPQSpec+PQD 3bpw | PEARL | 5,105 | 1,033x |
| OPQSpec+PQD 3bpw (mismo checkpoint) | Pre-verificacion, M=4 | 5,154 | 1,219x |

Protocolo: 80 primeros turnos de MT-Bench, batch size 1, decodificacion greedy, ventana de propuesta 19, 1.024 tokens de salida por pregunta, una pasada de medida en nueve RTX 3090 (un borrador y ocho objetivos). MAT cuenta propuestas aceptadas del borrador y excluye tokens correctivos o de bonus del objetivo. La mejora de MAT del checkpoint frente al control EXL2 es del 6,7 %.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 2,8 GB en disco; en VRAM, el cuerpo empaquetado a 3,066 bpw ronda los 2,6 GiB, mas overhead del runtime ExLlamaV2.
- GPU recomendadas: el autor evalua en RTX 3090 (24 GB); el borrador cabe en cualquier GPU consumer con al menos 4-6 GB libres.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas, aunque el requisito real lo marca el modelo objetivo que se use como verificador.
- Opciones de despliegue: runtime OPQSpec con backend ExLlamaV2 fijado (loader nativo para output.safetensors). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: 1,033x frente a EXL2+PEARL en el protocolo descrito; 1,219x en modo pre-verificacion con M=4. No se publican latencias absolutas en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Funcion | Licencia |
|---|---|---|---|---|---|
| Llama-2-7b-chat-OPQSpec-PQD-3bpw (este) | 7B | no disponible | EXL2, 3,066 bpw | Borrador especulativo con calibracion PQD | llama2 |
| Llama-2-7b-chat-EXL2-3bpw | 7B | no disponible | EXL2, 3 bpw | Borrador especulativo control | llama2 |
| Llama-2-7b-chat-hf (FP16) | 7B | 4.096 (segun modelo base) | safetensors FP16 | Modelo de chat / borrador de referencia | llama2 |

La comparativa se limita a los artefactos citados por el autor; no se dispone de datos de otros borradores cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo para generacion directa: esta disenado como borrador de decodificacion especulativa y requiere un modelo objetivo verificador.
- Solo soporta ingles segun la etiqueta de idioma del repositorio.
- La licencia Llama 2 Community impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy de Meta.
- Riesgo de alucinacion heredado del modelo base Llama-2-7b-chat; la verificacion por el objetivo mitiga pero no elimina este riesgo.
- La cuantizacion a 3 bpw puede degradar la calidad del borrador en dominios alejados del dataset de calibracion (Salesforce/wikitext).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de las cifras reportadas.
- Las cifras de MAT y throughput provienen de una unica pasada de medida en nueve RTX 3090; no se documenta variabilidad entre ejecuciones.
- No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni latencias absolutas.
- El soporte de tool calling, agentes y contexto largo no esta documentado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/zyMaViewer/Llama-2-7b-chat-OPQSpec-PQD-3bpw
- Codigo y guia de reproduccion: https://github.com/whucs21Mzy/OPQSpec
- Articulo (PDF): https://github.com/whucs21Mzy/OPQSpec/blob/main/docs/OPQSpec-arXiv.pdf
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Control EXL2 3bpw: https://huggingface.co/zyMaViewer/Llama-2-7b-chat-EXL2-3bpw
- Guia de inicio rapido de OPQSpec: https://github.com/whucs21Mzy/OPQSpec#quick-start
