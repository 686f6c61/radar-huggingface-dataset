# xv0y5ncu/gemma-4-E2B-it-GLQ-trellis-3inst-4bpw

## Resumen

`gemma-4-E2B-it-GLQ-trellis-3inst-4bpw` es una cuantizacion de 4,0 bits por peso del modelo multimodal `google/gemma-4-E2B-it`, publicada por el usuario `xv0y5ncu`. El checkpoint emplea GLQ, un metodo de cuantizacion con codebook trellis (QTIP TCQ, variante `3inst`), transformada de Hadamard aleatorizada (RHT) y LDLQ, cuyos pesos permanecen comprimidos en memoria y se decodifican al vuelo mediante un kernel CUDA fusionado.

El modelo base es un transformer multimodal any-to-any de aproximadamente 2.453 millones de parametros (2,45 B) con torres de vision y audio, orientado a generacion de texto, razonamiento y codigo. La cuantizacion afecta unicamente al decodificador de texto: las torres de vision y audio se conservan en su formato nativo. El checkpoint ocupa 4,9 GB en el repositorio del Hub y, cargado en vLLM, declara 5,04 GiB de pesos frente a unos 10,2 GB en bf16.

Su relevancia practica es que permite ejecutar un modelo multimodal de 2,45 B con un presupuesto de memoria reducido a la mitad, con un SQNR medio de pesos de 22,10 dB y una tasa de decodificacion de 170,8 tok/s en batch 1 sobre una RTX PRO 6000 Blackwell. Es un caso claro de cuantizacion agresiva a 4 bpw con kernel propio, no de un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto cuantizado; torres de vision y audio en formato nativo) |
| Parametros totales | 2.453.008.963 (2,45 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `max_model_len=4096` |
| Tipos de cuantizacion | GLQ a 4,0 bits/peso (trellis-coded, `3inst`), SQNR medio de pesos 22,10 dB en 276 capas cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers; layout de trellis en formato MMA-fragment para kernels CUDA 3INST) |

Datos adicionales del repositorio: tamano 4,9 GB, pipeline `any-to-any`, 49 descargas y 0 likes en el momento de la consulta, creado el 2026-08-03 y actualizado el 2026-12-20.

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base `google/gemma-4-E2B-it`. No se ha entrenado ningun modelo nuevo: la arquitectura subyacente es la del Gemma 4 E2B instruct, un transformer multimodal con decodificador de texto y torres de vision y audio, y la unica modificacion es la representacion de los pesos del decodificador.

El metodo GLQ combina tres piezas: un codebook trellis (QTIP TCQ en variante `3inst`, con tasa nativa de 4,0 bpw en una sola pasada de decodificacion, sin apilamiento de residuales), una transformada de Hadamard aleatorizada (RHT) y LDLQ. La calibracion se realizo con 128 muestras de 2048 tokens de WikiText-2. Los pesos se almacenan comprimidos y se decodifican al vuelo mediante un kernel CUDA fusionado, lo que traslada el coste de memoria a computo. El checkpoint requiere `glq >= 0.8.0`, ya que el trellis se guarda en el layout MMA-fragment que consumen los kernels 3INST sin lookup. No se documentan datos de entrenamiento del modelo base, ni uso de RLHF o DPO, en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento, con modo "thinking" confirmado en las evaluaciones del autor (etiquetas think).
- Capacidad multimodal any-to-any en el modelo base: entrada de imagen, video y audio ademas de texto, segun el pipeline declarado y el ejemplo con `limit_mm_per_prompt`.
- Generacion de codigo y uso como backend de agentes de programacion: la model card documenta configuracion para `pi-code` y `opencode` mediante endpoint compatible con OpenAI.
- Razonamiento matematico de varios pasos, medido con AIME-2026 en modo thinking.
- Soporte de chat template (`apply_chat_template`) en la libreria transformers.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; la integracion como agente se documenta solo a nivel de endpoint compatible con OpenAI.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio local de agentes de programacion: exponer el checkpoint con `vllm serve` en un endpoint compatible con OpenAI y conectarlo a `pi-code` u `opencode`; el formato de configuracion ya esta documentado en la model card, lo que reduce el trabajo de integracion a copiar dos ficheros JSON.
- Despliegue en GPU de consumo de 24-32 GB: al mover 4 veces menos bytes de pesos, la ventaja de velocidad de GLQ es maxima en tarjetas limitadas por ancho de banda, segun el propio autor; encaja en escenarios de un solo usuario o pocos usuarios concurrentes.
- Razonamiento matematico asistido en local: el modelo alcanza un 29,2 % de media en AIME-2026 con presupuesto de 32k tokens y modo thinking, util para prototipos de resolucion de problemas con verificacion posterior.
- Procesamiento de documentos con imagen: el modelo base acepta imagen y texto, por lo que puede usarse para extraccion o descripcion de contenido visual; conviene activar los limites multimodales en vLLM en lugar de los valores a 0 del ejemplo de texto.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para comparar GLQ a 4 bpw frente a bf16 en el mismo harness, dado que el autor publica SQNR por capa y metricas de generacion.
- Prototipado de asistentes conversacionales multiuso con ventana corta: con `max_model_len=4096` y 5,04 GiB de pesos, es viable levantar instancias multiples en una sola GPU para pruebas A/B.
- Backend de generacion de codigo en pipelines internos: la tasa de 170,8 tok/s en batch 1 sobre Blackwell permite respuestas interactivas, aunque la ausencia de benchmark de codigo publicado limita la confianza para produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| AIME-2026 (avg@8, thinking) | 29,2 % | pass@8 16/30 problemas, 0 truncamientos, 40/240 generaciones sin `\boxed{}` parseable, media de 6680 tokens generados, n=30 x 8 muestras, presupuesto 32k, sin system message, temperature 1,0 / top_p 0,95 / top_k 64, seed 0 |
| SQNR medio de pesos | 22,10 dB | 276 capas cuantizadas |
| Decodificacion, batch 1 | 170,8 tok/s | RTX PRO 6000 Blackwell (sm_120), vLLM 0.25.1 |
| Pesos cargados | 5,04 GiB | Linea `Model loading took X GiB` de vLLM; referencia bf16 ~10,2 GB |

El autor advierte explicitamente de que estas cifras corresponden a una unica ejecucion y a una unica GPU, y de que no existe una rama bf16 emparejada en el mismo harness, por lo que la tabla no debe leerse como delta de cuantizacion. Tampoco se han medido perplexity en WikiText-2 ni MMLU-Pro.

## Requisitos de hardware

- VRAM para inferencia: 5,04 GiB de pesos cargados en vLLM (frente a ~10,2 GB en bf16); hay que sumar cache KV y overhead del runtime, no cuantificados en la model card.
- GPU recomendadas: RTX PRO 6000 Blackwell (sm_120) verificada por el autor con vLLM 0.25.1; el metodo esta pensado para destacar en tarjetas de 24-32 GB limitadas por ancho de banda.
- GPU de consumo: cabe en tarjetas de 24 GB o superiores por presupuesto de pesos; no se publican pruebas en RTX 4090 ni en GPUs de menos de 24 GB.
- Despliegue: vLLM es el runtime recomendado (`quantization="glq"`, plugin registrado automaticamente por `glq`); tambien hay integracion con transformers mediante `glq.hf_integration` y `AutoModelForImageTextToText`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Versiones: `glq >= 0.8.0` y `transformers >= 5.13.1, < 5.15`; con 5.15.0 el modelo falla al cargar por un cambio a config por capa en gemma-4 (afecta tambien al bf16 original).
- Latencia y throughput: 170,8 tok/s en batch 1 sobre RTX PRO 6000 Blackwell; sin datos de batch mayor ni de latencia de primera token.
- Nota de operacion: al ejecutar vLLM como script es obligatorio el guard `if __name__ == "__main__"`, porque el metodo de arranque `spawn` reimporta el fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E2B-it-GLQ-trellis-3inst-4bpw | 2,45 B | no disponible | GLQ 4,0 bpw | apache-2.0 | Hugging Face, 49 descargas |
| google/gemma-4-E2B-it (bf16) | 2,45 B | no disponible | bf16 (~10,2 GB) | licencia Gemma 4 | Hugging Face, modelo oficial |
| Alternativas de 2-3 B cuantizadas a 4 bits (p. ej. formatos GGUF Q4) | no disponible | no disponible | 4 bits | variable | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento cuantitativa.

## Limitaciones y advertencias

- No hay rama bf16 emparejada en el mismo harness: la perdida de calidad atribuible a la cuantizacion no esta medida; el unico indicador es el SQNR de 22,10 dB.
- No se han publicado perplexity en WikiText-2, MMLU-Pro ni benchmarks de codigo, por lo que el rendimiento en tareas distintas de AIME-2026 es desconocido.
- La cuantizacion solo cubre el decodificador de texto; las torres de vision y audio mantienen su formato nativo y su huella de memoria no se detalla.
- La tasa de decodificacion depende fuertemente de la GPU: el autor indica que en tarjetas de 96 GB la ventaja frente a bf16 es aproximadamente paridad, no un multiplo fijo.
- Riesgo de alucinacion y sesgos: no documentados en la model card; deben asumirse los del modelo base, no evaluados aqui.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Dependencia de versiones fragiles: `transformers` debe fijarse por debajo de 5.15 y `glq` en 0.8.0 o superior; versiones distintas rompen la carga.
- Requiere kernel CUDA propio: no hay soporte documentado para llama.cpp, Ollama ni backends sin CUDA, lo que restringe el despliegue a entornos NVIDIA.
- El ejemplo de vLLM de la model card desactiva imagen, video y audio (`limit_mm_per_prompt` a 0) para servir solo texto; para uso multimodal hay que reconfigurarlo.
- Repositorio de terceros con 49 descargas y 0 likes: no es un checkpoint oficial de Google y su mantenimiento no esta garantizado.
- La licencia declarada es apache-2.0, pero el enlace apunta a la licencia de Gemma 4; conviene revisar los terminos aplicables antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-E2B-it-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper QTIP (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
- Referencia adicional citada en los tags (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
- Configuracion de agente opencode: https://opencode.ai/config.json
