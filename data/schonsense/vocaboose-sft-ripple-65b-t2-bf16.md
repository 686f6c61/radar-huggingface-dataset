# schonsense/VOCaboose-SFT-Ripple-65B-T2-BF16

## Resumen

VOCaboose-SFT-Ripple-65B-T2-BF16 es un modelo de generacion de texto de aproximadamente 64.800 millones de parametros, publicado por el usuario schonsense en Hugging Face. Se trata de un ajuste fino (SFT) del modelo Caboose-SFT-Ripple-65B-T5-v1-BF16, del mismo autor, y forma parte de una familia de variantes identificadas con la etiqueta "ricursive" y "ripple" que no cuenta con documentacion tecnica publica en la informacion disponible.

El modelo se distribuye en formato safetensors con pesos en BF16, requiere codigo personalizado (`custom_code`) para su carga en transformers y esta pensado para generacion de texto conversacional. Su licencia es Apache 2.0, aunque el acceso esta restringido y exige aceptar condiciones en Hugging Face antes de la descarga.

La relevancia de esta ficha es limitada por la ausencia de model card detallada, benchmarks publicados o documentacion sobre datos de entrenamiento. Con 5 descargas y 0 likes en el momento de la consulta, se trata de un modelo de nicho, probablemente experimental, cuya evaluacion practica requiere probarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "ricursive"; requiere `custom_code`) |
| Parametros totales | 64.782.689.360 (~64,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna. La etiqueta "ricursive" y la necesidad de `custom_code` sugieren una implementacion no estandar dentro de transformers, posiblemente con componentes recurrentes o de atencion modificada, pero no hay documentacion que lo confirme. El nombre incluye "Ripple" y "T2", que probablemente identifican la variante y la iteracion del ajuste fino dentro de la familia del autor, sin que se explique su significado.

El modelo es un ajuste fino supervisado (SFT) del checkpoint Caboose-SFT-Ripple-65B-T5-v1-BF16. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas. Tampoco hay informacion sobre la tokenizer ni sobre el vocabulario.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Generacion de texto general (pipeline `text-generation`).
- No hay informacion publicada sobre soporte de tool calling o function calling.
- No hay informacion publicada sobre capacidades de agente o razonamiento multi-paso.
- No hay informacion publicada sobre capacidades multilingues; el campo de idiomas figura como no disponible.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Prototipado de chatbots conversacionales: al estar ajustado para dialogo, puede emplearse como base para experimentar con conversaciones multi-turno, aunque sin datos de contexto publicado habria que validar empiricamente la ventana efectiva.
- Investigacion sobre arquitecturas no estandar: la etiqueta "ricursive" y el `custom_code` lo convierten en un candidato para estudiar variantes arquitectonicas poco documentadas, siempre que se acepte el acceso restringido.
- Ajuste fino adicional (fine-tuning) sobre dominio propio: con licencia Apache 2.0 y pesos BF16, es viable continuar el entrenamiento en dominios especificos, sujeto a los recursos necesarios para un modelo de ~65 B.
- Generacion de texto creativo y asistencia de escritura: uso directo mediante el pipeline de transformers para tareas de redaccion y continuacion de texto.
- Evaluacion comparativa de la familia Caboose/Ripple: util para investigadores que quieran comparar las distintas iteraciones (T2 frente a T5) publicadas por el mismo autor.
- Base para experimentos de cuantizacion: al publicarse en BF16, puede servir para generar versiones GGUF/AWQ y medir el impacto de la cuantizacion en un modelo de este tamano, aunque no se distribuyan cuantizaciones oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 130 GB solo para pesos (64,8 B x 2 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: en torno a 65-70 GB; en 4 bits: en torno a 35-40 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: para BF16, multiples A100 80 GB o H100 80 GB (2-4 GPUs segun contexto y lote); para cuantizacion 4 bits, una sola A100 80 GB o H100.
- No cabe en GPUs de consumo (RTX 4090 24 GB) en BF16; en 4 bits podria ser ajustado en una RTX 4090 o RTX 5090 con contexto reducido, sin garantias al no existir cuantizaciones probadas.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura personalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VOCaboose-SFT-Ripple-65B-T2-BF16 | ~64,8 B | no disponible | Apache 2.0 | Gated, 5 descargas | Arquitectura no estandar, sin benchmarks |
| Llama 3.1 70B | 70 B | 128 K | Llama 3.1 Community | Abierto, ampliamente adoptado | Estandar en transformers, benchmarks publicos |
| Qwen2.5 72B | 72 B | 128 K | Apache 2.0 (mayoria de variantes) | Abierto | Soporte multilingue y de codigo documentado |
| Mistral Large 2 | 123 B | 128 K | Mistral Research/Commercial | Peso no abierto | Referencia comercial de gran tamano |

La comparacion es orientativa: no existen datos de rendimiento del modelo de schonsense que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no hay informacion sobre datos de entrenamiento, sesgos, contexto o idiomas, lo que dificulta evaluar riesgos.
- Riesgo de alucinacion desconocido y no medido; sin benchmarks no hay evidencia de robustez.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de usarlo en produccion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que anade friccion a la automatizacion de descargas.
- Arquitectura no estandar: la compatibilidad con herramientas del ecosistema (vLLM, TGI, llama.cpp) no esta garantizada.
- Licencia Apache 2.0 permite uso comercial, pero al ser un ajuste fino de otro checkpoint del mismo autor, conviene verificar la cadena de licencias del modelo base.
- Con 5 descargas y 0 likes, no hay validacion comunitaria ni reportes de uso en produccion.
- El tamano (~65 B en BF16, repo de 134,4 GB) exige infraestructura multi-GPU para inferencia sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/schonsense/VOCaboose-SFT-Ripple-65B-T2-BF16
- Modelo base: https://huggingface.co/schonsense/Caboose-SFT-Ripple-65B-T5-v1-BF16
- Perfil del autor: https://huggingface.co/schonsense
