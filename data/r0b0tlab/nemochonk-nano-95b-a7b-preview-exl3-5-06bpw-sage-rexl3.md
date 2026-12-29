# r0b0tlab/NemoChonk-Nano-95B-A7B-Preview-EXL3-5.06bpw-SAGE-REXL3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-EXL3-5.06bpw-SAGE-REXL3 es una cuantización en formato EXL3 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario r0b0tlab (revisión `9cd610c3f4de49ebdaed5ca745acee74757713d6` del modelo base) mediante el cuantizador REXL3. El pack está pensado para servirse con el runtime REXL3 sobre un único NVIDIA DGX Spark (GB10), con una ventana de 262.144 tokens y capacidad multimodal de texto e imagen.

El modelo base es un transformer de tipo Mixture-of-Experts con mezcladores de atención recurrente y atención dispersa, un bloque de predicción multi-token (MTP) utilizable como drafter y una torre de visión. El repositorio pesa 33.581.428.447 parámetros totales según los metadatos del Hub, con una media de 5,06 bits por peso en 30.018 capas lineales cuantizadas y un tamaño en disco de 67,18 GB. La cuantización utiliza el método SAGE de precisión mixta, no publicado, con anchuras de 5 bits en los expertos enrutados, 6 bits en expertos compartidos y proyecciones densas, y 8 bits en las proyecciones latentes de expertos y en la cabeza de salida.

Es relevante porque demuestra que un modelo MoE de gran tamaño puede ejecutarse en un único nodo GB10 con calidad prácticamente indistinguible de la versión en bf16: la divergencia medida frente a la referencia de alta precisión es KL 0,0063 con un 95,5 % de acuerdo en el top-1, cifras que se solapan con las del propio modelo base evaluado en bf16. La licencia es la Mistral 5 Ecosystem Open-Weight License, que exige una licencia comercial separada para negocios de Model-as-a-Service y para organizaciones por encima de su umbral de ingresos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mezcladores de atención recurrente y atención dispersa, bloque de predicción multi-token (MTP) y torre de visión |
| Parametros totales | 33.581.428.447 (metadatos del Hub); el nombre del pack indica A7B (aproximadamente 7.000 millones activos) |
| Parametros activos | No disponible con cifra exacta; la nomenclatura A7B del modelo base apunta a unos 7.000 millones |
| Longitud de contexto | 262.144 tokens (ventana del runtime REXL3 sobre GB10) |
| Tipos de cuantizacion | EXL3 trellis con método SAGE de precisión mixta: 5 bits en expertos enrutados (28 capas MoE x 512 expertos, más 512 del bloque MTP), 6 bits en expertos compartidos, capas feed-forward densas y proyecciones de los mezcladores, 8 bits en proyecciones latentes de expertos y cabeza de salida; media de 5,06 bits por peso |
| Idiomas soportados | No disponible con lista oficial; el conjunto de calibración incluye inglés, chino y texto multilingüe |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia de pesos abiertos con condiciones comerciales adicionales) |
| Formato de pesos | EXL3 trellis, almacenado en safetensors; requiere el loader de REXL3 |
| Parametros no cuantizados | Embeddings de tokens, normas, pesos del router, pequeños parámetros por capa de los mezcladores, indexador de atención dispersa y torre de visión |
| Tamano en disco | 67,18 GB (repositorio de 67,2 GB) |
| Libreria | rexl3 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base, desarrollado por Mistral, combina capas MoE con un diseño híbrido de atención: mezcladores de atención recurrente junto con mecanismos de atención dispersa que seleccionan 2.048 posiciones anteriores por token. Incorpora además un bloque de predicción multi-token (MTP) que en el pack cuantizado se utiliza como drafter para decodificación especulativa, y una torre de visión que permanece sin cuantizar.

El pack no fue reentrenado: las únicas modificaciones son la cuantización de las capas lineales al formato EXL3 trellis con las anchuras indicadas y el re-empaquetado de los shards. Se generaron `config.json` (con bloque `quantization_config`, ya que el original incluye `params.json`), `generation_config.json`, `rexl3-pack.json` (manifiesto del pack) y el README; `params.json`, `tekken.json` y `LICENSE.md` provienen sin cambios del modelo base. La calibración usó aproximadamente 1,0 millón de tokens repartidos en 415 filas de hasta 32.768 tokens, con texto enciclopédico en inglés, chino y multilingüe, libros, código, matemáticas, texto estructurado y JSON, y conversaciones de chat y de uso de herramientas renderizadas con el formato de chat propio `tekken.json` en sus tres niveles de esfuerzo de razonamiento. Las filas de evaluación son disjuntas en documentos respecto a las de calibración.

## Capacidades

- Generación de texto autorregresiva con ventana de hasta 262.144 tokens.
- Capacidad multimodal de texto e imagen, gracias a la torre de visión del modelo base conservada sin cuantizar.
- Razonamiento con tres niveles de esfuerzo configurables, según el formato de chat `tekken.json` del modelo base.
- Conversaciones multi-turno y uso de herramientas (tool calling), presentes en el conjunto de calibración y en las filas de evaluación de uso de herramientas.
- Decodificación especulativa nativa mediante el bloque de predicción multi-token (MTP) como drafter, soportada por el runtime REXL3.
- Atención dispersa con selección de 2.048 posiciones anteriores por token para contextos largos.
- Generación de código, matemáticas y texto estructurado o JSON, evidenciada por la composición del conjunto de calibración.
- Muestreo recomendado en `generation_config.json`: `temperature` 1,0, `top_p` 1,0, `min_p` 0,005 y sin corte de `top_k` (valor 0); token de fin de secuencia `</s>` (id 2).
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma específica en la información disponible.

## Casos de uso

- Servicio de chat de largo contexto sobre hardware único: el runtime REXL3 permite una ventana de 262.144 tokens en un solo DGX Spark (GB10), suficiente para conversaciones con documentos extensos o repositorios completos sin troceado agresivo.
- Análisis de imágenes asistido por texto: la torre de visión sin cuantizar permite consultas multimodales combinadas con texto dentro de la misma ventana larga, útil en flujos de revisión de documentos o capturas.
- Agentes con tool calling: el modelo base está entrenado y calibrado con conversaciones de uso de herramientas y el pack conserva las proyecciones de los mezcladores para contexto largo, lo que permite encadenar varias llamadas a APIs en una misma conversación.
- Generación asistida de código en contextos de repositorio: la ventana de 262.144 tokens facilita pasar ficheros completos y el conjunto de calibración incluye código, por lo que la cuantización no degrada de forma apreciable la distribución de salida en esa área.
- Inferencia con decodificación especulativa para reducir latencia: el bloque MTP reutilizado como drafter permite acelerar la generación en el runtime REXL3 sin un modelo borrador adicional.
- Despliegue en entornos con restricciones de VRAM: con 67,18 GB en disco y una media de 5,06 bits por peso, el pack evita la necesidad de bf16 (que ocuparía aproximadamente el doble en pesos) y hace viable un modelo MoE de este tamaño en un único nodo GB10.
- Prototipado de investigación en cuantización híbrida: el pack incluye una evaluación reproducible frente a la referencia de alta precisión (KL y acuerdo top-1 con intervalos bootstrap), útil para comparar métodos de cuantización sobre un modelo MoE grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. La evaluación documentada mide la divergencia de la cuantización frente al modelo original:

| Comparación | KL (referencia \|\| pack) | Acuerdo top-1 |
|---|---|---|
| Este pack vs. referencia en alta precisión con redondeo FP8 de activaciones y caché | 0,0063 [0,0038, 0,0083] | 95,5 % |
| Este pack vs. modelo base calculado en bf16 | 0,0063 [0,0035, 0,0092] | 95,3 % |
| Modelo base en bf16 vs. referencia (sin cuantización) | 0,0063 [0,0033, 0,0096] | 95,2 % |

Metodología y matices: el pack, servido por REXL3 en un GB10 con ventana de 262.144 tokens, devuelve log-probabilidades de 8 filas retenidas de 512 tokens; se puntúan las posiciones que el modelo está entrenado para producir (2.591 posiciones de 6 filas; dos filas de uso de herramientas terminan dentro del prompt de sistema y no puntúan). La KL es una cota inferior sobre el top-20 más un cubo de cola; los intervalos son al 95 % con bootstrap de 2.000 remuestreos por fila. El cambio en log-loss medio por token es +0,0066 nats, con intervalo que incluye cero. Solo hay 6 filas puntuadas, por lo que las diferencias pequeñas no se resuelven, y las filas de más de 2.048 tokens (donde la atención dispersa selecciona 2.048 posiciones anteriores) aún no están cubiertas.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 67,18 GB en disco; en memoria durante la inferencia necesita espacio adicional para la caché KV y activaciones de una ventana de hasta 262.144 tokens, por lo que en la práctica se requiere un nodo con memoria unificada o VRAM de al menos el tamaño de los pesos más la caché (la información disponible no desglosa la cifra exacta de memoria total).
- GPU recomendada: un NVIDIA DGX Spark (GB10), configuración de referencia con la que se ha validado el servido y la evaluación.
- Cabe en GPU consumer: no disponible; no se documenta ejecución en RTX 4090 o tarjetas similares, y el runtime REXL3 está orientado al GB10.
- Opciones de despliegue: exclusivamente REXL3 (`rexl3`, perfil `nemochonk-nano-95b-a7b-sage-rexl3-5.06`); el pack está maquetado para su loader y verifica cada fichero contra una revisión concreta del repositorio. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; la decodificación especulativa mediante el bloque MTP se menciona como mecanismo de aceleración, pero no se publican cifras.
- Descarga: es necesario fijar la revisión `2d3d9a01dd697c5f75c14dea0ce492c852cd5aa4` con `hf download` para que el loader de REXL3 valide el pack.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Este pack (r0b0tlab, EXL3 5.06bpw) | 33.581.428.447 | ~7B según nombre A7B (no detallado) | 262.144 tokens en REXL3 | mistral-5-ecosystem-open-weight-license | EXL3 safetensors en Hugging Face; requiere REXL3 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | No disponible | ~7B según nombre A7B | No disponible en la información | mistral-5-ecosystem-open-weight-license | Pesos originales con `params.json`; referencia de precisión del pack |
| Otras alternativas de la misma categoría (MoE ~30-100B cuantizados para un nodo) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con modelos de otros desarrolladores no está respaldada por datos de la información proporcionada; únicamente se dispone del par pack cuantizado y modelo base.

## Limitaciones y advertencias

- La evaluación se limita a 6 filas puntuadas de 512 tokens: las diferencias pequeñas de calidad no se resuelven y las secuencias de más de 2.048 tokens (con atención dispersa) no han sido evaluadas.
- El método de cuantización SAGE no está publicado, lo que dificulta auditar o reproducir el proceso de decisión de anchuras por capa.
- El pack está atado del loader de REXL3 y a una revisión concreta del repositorio; usar otra revisión o un runtime distinto puede impedir la carga.
- La licencia Mistral 5 Ecosystem Open-Weight License exige una licencia comercial separada para negocios de Model-as-a-Service y para organizaciones por encima de su umbral de ingresos; no es uso comercial libre sin más.
- Se desconocen los sesgos concretos, la lista oficial de idiomas soportados y las alusiones a alucinación del modelo base; el autor indica que las limitaciones y declaraciones de uso previsto de la model card original se aplican a este derivado.
- No se han publicado cifras de latencia ni throughput.
- Riesgo de alucinación: no disponible en la información proporcionada.
- El repositorio tiene pocas descargas (179) y ningún "like", por lo que la trayectoria de mantenimiento comunitario es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/r0b0tlab/NemoChonk-Nano-95B-A7B-Preview-EXL3-5.06bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime REXL3: https://github.com/REXL3/REXL3
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
