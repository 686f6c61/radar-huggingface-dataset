# xv0y5ncu/gemma-4-31B-it-GLQ-trellis-3inst-4bpw

## Resumen

GLQ 4bpw es una cuantizacion del modelo multimodal `google/gemma-4-31B-it` publicada por el usuario `xv0y5ncu` en Hugging Face. Aplica la tecnica GLQ (trellis-coded quantization con codebook QTIP TCQ, transformada de Hadamard aleatorizada y LDLQ) para comprimir los pesos del decodificador de texto a 4.0 bits por peso, manteniendo los torres de vision y audio en su formato nativo. El resultado es un checkpoint de 18.6 GB en el repositorio que, cargado en vLLM, ocupa unos 18.04 GiB de pesos, frente a los aproximadamente 62.5 GB que requeriria la referencia en bf16.

El problema que resuelve es el de servir un modelo de gran tamano en hardware con VRAM limitada: al reducir cuatro veces los bytes de pesos que hay que mover por token, la ventaja de velocidad es mayor en tarjetas con cuello de ancho de banda (24-32 GB) y practicamente nula en GPUs de 96 GB como la usada para medir. La model card es inusualmente transparente sobre el alcance de sus mediciones y advierte de que no hay linea base bf16 en el mismo equipo, por lo que las cifras no deben leerse como delta de cuantizacion.

Es relevante ahora porque demuestra un flujo completo de cuantizacion de 4 bits con kernels CUDA fusionados integrados en vLLM mediante plugin, incluyendo instrucciones para agentes de codigo (pi-code, opencode) y advertencias concretas sobre incompatibilidades de versiones de `transformers` y `glq`. El checkpoint tiene 44 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificador de texto cuantizado GLQ; torres de vision y audio en formato nativo |
| Parametros totales | 9.315.694.956 (segun safetensors del checkpoint cuantizado); el modelo base se denomina 31B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa `max_model_len=4096`) |
| Tipos de cuantizacion | GLQ 4.0 bits/peso uniforme (trellis nativo, una pasada de decodificacion, sin apilado de residuales); variante `3inst`; SQNR medio de pesos 22.42 dB sobre 410 capas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con `license_link` a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors; requiere `glq >= 0.8.2` y `transformers >= 5.13.1, < 5.15` |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: cuantiza el decodificador de texto de `google/gemma-4-31B-it`. La tecnica combina tres piezas: un codebook trellis con cuantizacion QTIP TCQ en la variante `3inst`, una transformada de Hadamard aleatorizada (RHT) que rota las activaciones para facilitar la cuantizacion, y LDLQ como algoritmo de asignacion de pesos. Los pesos permanecen comprimidos en memoria y se decodifican al vuelo mediante un kernel CUDA fusionado; el trellis se almacena en el layout de fragmentos MMA que consumen los kernels 3INST sin tabla de busqueda. La calibracion uso 128 muestras de 2048 tokens de WikiText-2.

El checkpoint concreto requiere `glq >= 0.8.2` porque las proyecciones FFN de 21504 anchos del modelo 31B se descomponen en un bloque de Hadamard de 16384 que el kernel de RHT de salida por lotes no puede mantener en memoria compartida; la version 0.8.2 enruta esas capas por la ruta por shard. La model card advierte ademas de que `transformers` 5.15.0 movio gemma-4 a una configuracion por capa que rompe `config.head_dim` y hace fallar a vLLM antes de cargar un solo peso, algo que afecta tambien al modelo bf16 original. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que el trabajo es exclusivamente de compresion.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), aunque la cuantizacion GLQ solo afecta al decodificador de texto; las torres de vision y audio se conservan nativas.
- Servicio como endpoint compatible con OpenAI a traves de `vllm serve`, lo que habilita su uso desde clientes estandar.
- Integracion con agentes de codigo: la model card documenta configuracion para pi-code y opencode apuntando al endpoint local.
- Capacidad de razonamiento en modo thinking: la model card menciona una evaluacion AIME-2026 con `avg@8` en modo thinking, aunque sin resultados medidos.
- Soporte de audio: la configuracion de ejemplo de vLLM limita `audio: 0` para servicio solo texto, lo que implica que el modelo base tiene entrada de audio, pero no se detalla su comportamiento tras la cuantizacion.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio local de chat multimodal en una unica GPU de 24-32 GB: el checkpoint ocupa 18.04 GiB de pesos, de modo que cabe en tarjetas consumer de gama alta y permite conversaciones de texto con contexto moderado sin recurrir a APIs externas.
- Agente de codigo en estacion de trabajo: sirviendo el modelo con `vllm serve` en el puerto 8000 y configurando pi-code u opencode como proveedor compatible con OpenAI, se obtiene un asistente de programacion local que no envia codigo a terceros.
- Procesamiento de documentos con imagen y texto: al conservar las torres de vision nativas, puede recibir capturas o escaneos junto a preguntas en texto, util para extraccion de datos en entornos con requisitos de privacidad.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia practica para comparar GLQ 4bpw frente a bf16 en tareas de razonamiento, midiendo perplejidad en WikiText-2 o MMLU-Pro con el mismo harness.
- Despliegue en entornos con VRAM ajustada y ancho de banda limitado: la ventaja de velocidad de GLQ es maxima precisamente en tarjetas de 24-32 GB, donde mover cuatro veces menos bytes de pesos por token se traduce en mayor throughput de decodificacion.
- Prototipado de pipelines multimodales con Transformers: la integracion `glq.hf_integration` permite cargar el modelo con `AutoModelForImageTextToText` y `device_map="cuda"` para experimentos que no requieran el rendimiento de vLLM.
- Servicio de solo texto de bajo coste: con `limit_mm_per_prompt={"image": 0, "video": 0, "audio": 0}` se evita cargar trabajo multimodal y se concentra la VRAM en el decodificador cuantizado.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones del propio checkpoint en una RTX PRO 6000 Blackwell (sm_120) bajo vLLM 0.25.1, segun la model card. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados en la informacion proporcionada.

| Metrica | Valor | Notas |
|---|---|---|
| Pesos cargados | 18.04 GiB | Linea `Model loading took X GiB` de vLLM; referencia bf16 ≈ 62.5 GB |
| Decodificacion, batch 1 | 34.3 tok/s | GPU especifica: RTX PRO 6000 Blackwell (96 GB) |
| SQNR medio de pesos | 22.42 dB | Sobre 410 capas cuantizadas |
| AIME-2026 (avg@8, thinking) | no medida | La model card indica "not yet measured" |
| Perplejidad WikiText-2 | no medida | Pendiente segun la model card |
| MMLU-Pro | no medido | Pendiente segun la model card |

La propia model card advierte de que no existe una linea base bf16 medida en el mismo equipo, por lo que la tabla no puede interpretarse como delta de cuantizacion, solo como cifras absolutas de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18.04 GiB solo de pesos; hay que sumar cache KV y activaciones. La model card sugiere combinar con el cache KV E8 (unas 4 veces mas pequeno) para ampliar contexto en la misma VRAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (sm_120) es la unica verificada en la model card; por el perfil de memoria, deberia caber en GPUs de 24-32 GB, donde la ventaja de ancho de banda de GLQ es mayor.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o mas, aunque no se aportan mediciones en ese hardware.
- Opciones de despliegue: vLLM (recomendado, con `quantization="glq"` y plugin registrado automaticamente) y Transformers con `glq.hf_integration`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 34.3 tok/s en decodificacion batch 1 sobre RTX PRO 6000 Blackwell; no hay datos de throughput agregado ni de latencia de prefill.
- Requisitos de software: `glq >= 0.8.2` y `transformers >= 5.13.1, < 5.15`; verificado con vLLM 0.27.1 y 0.25.1. Si se sirvio antes de actualizar, hay que borrar `~/.cache/vllm/torch_compile_cache` porque la cache de compilacion no esta indexada por el codigo del plugin.
- Nota de ejecucion: al lanzar vLLM como script es obligatorio el guard `if __name__ == "__main__"`, porque vLLM cambia a multiprocessing "spawn" tras inicializar CUDA y los workers reimportan el fichero.

## Comparativa con modelos similares

No se dispone de datos de otros checkpoints GLQ del mismo modelo ni de cuantizaciones alternativas de gemma-4-31B-it en la informacion proporcionada. La comparacion mas directa posible es contra el modelo base sin cuantizar, con los datos que la propia model card aporta:

| Modelo | Parametros | Contexto | Pesos en memoria | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-31B-it-GLQ-trellis-3inst-4bpw | 9.315.694.956 (checkpoint cuantizado) | no disponible | 18.04 GiB | apache-2.0 | safetensors (GLQ) |
| google/gemma-4-31B-it (bf16) | no disponible | no disponible | ≈ 62.5 GB | apache-2.0 (licencia Gemma 4) | safetensors |

No hay datos de rendimiento de calidad para ninguno de los dos en la informacion disponible, por lo que no es posible establecer una comparativa de accuracy. Tampoco se dispone de datos de otras tecnicas de cuantizacion (GPTQ, AWQ, bitsandbytes) aplicadas a este modelo base.

## Limitaciones y advertencias

- No hay mediciones de calidad publicadas: perplejidad WikiText-2, MMLU-Pro y AIME-2026 estan pendientes segun la model card, de modo que no se conoce la degradacion real frente a bf16.
- El SQNR de 22.42 dB es una metrica de reconstruccion de pesos, no de calidad de tareas; no debe interpretarse como garantia de rendimiento.
- La velocidad de 34.3 tok/s esta medida en una unica GPU (RTX PRO 6000 Blackwell); extrapolarla a otras tarjetas sin medir es incorrecto, segun advierte el autor.
- Solo se cuantiza el decodificador de texto; las torres de vision y audio permanecen en su formato nativo y consumen VRAM adicional si se habilitan.
- Fuerte acoplamiento a versiones: requiere `glq >= 0.8.2` y `transformers < 5.15`; la 5.15.0 rompe gemma-4 en vLLM incluso sin cuantizar.
- La cache de compilacion de vLLM puede reproducir errores obsoletos tras actualizar el plugin; es necesario limpiarla manualmente.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser una cuantizacion del modelo base, heredaria los del original, pero no se documentan.
- Idiomas soportados: no disponible, aunque la licencia y el modelo base son de Google y la model card esta en ingles.
- Licencia: el campo declara apache-2.0, pero `license_link` apunta a la licencia de Gemma 4 de Google; conviene verificar los terminos reales de uso comercial en ese enlace antes de desplegar en produccion.
- Repositorio con muy poca traccion (44 descargas, 0 likes) y autor individual; no hay garantia de mantenimiento ni de soporte.
- El modelo base se denomina 31B pero el checkpoint cuantizado declara 9.315.694.956 parametros en safetensors; la discrepancia debe tenerse en cuenta al planificar memoria y al comparar con otras variantes.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-31B-it-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper referenciado en tags (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
- Paper referenciado en tags (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Repositorio del plugin GLQ: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
