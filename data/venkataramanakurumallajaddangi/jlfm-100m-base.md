# VenkataRamanaKurumallajaddangi/jlfm-100m-base

## Resumen

JLFM-100M Base es un modelo de lenguaje de tipo decoder-only desarrollado por VenkataRamanaKurumallajaddangi, entrenado desde cero sobre ingles, telugu, hindi y codigo Python con licencia permisiva. Con 106,61 millones de parametros, emplea una arquitectura hibrida que combina bloques ShortConv causal con doble compuerta en la mayoria de capas y atencion con consultas agrupadas (GQA) con RoPE y QK-Norm en las capas 2, 5, 8 y 11, junto con FFN SwiGLU.

El modelo se encuentra en la etapa `stage1_1k`, tras 32.000 pasos y 2.097,2 millones de tokens procesados, con una perdida de validacion media de 2,5119. Su ventana de contexto es de 1.024 tokens y utiliza un tokenizador propio de 32.768 entradas. Es relevante ahora porque demuestra que es viable entrenar desde cero modelos pequenos con arquitecturas hibridas y cobertura de idiomas indios de bajos recursos (telugu e hindi) en entornos con recursos limitados (DDP con world size 2).

La ficha corresponde a un modelo en fase de preentrenamiento base, sin ajuste por instrucciones, y con un rendimiento generativo todavia incipiente, tal y como muestran las muestras publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida decoder-only: ShortConv causal con doble compuerta y GQA con RoPE y QK-Norm en capas [2, 5, 8, 11]; FFN SwiGLU |
| Parametros totales | 106,61 M (weight-tied) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (rope_mode=standard, mscale=1.0000) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, telugu, hindi y Python (codigo) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pt` (pesos envueltos y checkpoint reanudable completo); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo tiene `d_model=768`, 12 capas, 12 cabezas de atencion y 3 cabezas KV (ratio GQA de 4:1), con un vocabulario de 32.768 tokens y longitud maxima de secuencia de 1.024. Solo 4 de las 12 capas usan atencion (2, 5, 8 y 11); el resto son bloques ShortConv con doble compuerta, una formulacion que reduce el coste de la atencion cuadratica y aporta mezclado secuencial de corto alcance. Los pesos estan atados entre la matriz de embeddings y la cabeza de salida, lo que explica el recuento de 106,61 M de parametros.

El preentrenamiento se ejecuto en dos procesos DDP (`world_size=2`) con un buffer de barajado de 2.000 y semilla de flujo 20261222. Se procesaron 2.097,2 millones de tokens repartidos entre ingles, telugu, hindi y codigo Python permisivamente licenciado, con tokens especiales de idioma (`<|en|>`, `<|te|>`, `<|hi|>`, `<|code|>`). No se documenta uso de RLHF, SFT ni DPO; se trata de una etapa puramente de modelado de lenguaje autoregresivo con perdida de entropia cruzada.

## Capacidades

- Generacion de texto autoregresiva en ingles, telugu e hindi.
- Generacion de codigo Python, aunque en estado muy preliminar y con errores sintacticos y logicos evidentes en las muestras publicadas.
- Modelado de lenguaje con identificadores de idioma explicitos por prefijo (`<|en|>`, `<|te|>`, `<|hi|>`, `<|code|>`).
- Capacidad de continuacion condicionada a contexto de hasta 1.024 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.
- No hay soporte documentado de chat ni ajuste por instrucciones.

## Casos de uso

- Experimentacion en arquitecturas hibridas: el repositorio incluye el checkpoint completo con estado de optimizador, scaler y estado de RNG, por lo que sirve como base para investigar el equilibrio entre capas ShortConv y capas GQA en modelos pequenos.
- Investigacion en idiomas de bajos recursos: sirve para evaluar tecnicas de preentrenamiento multilingue con telugu e hindi a escala de 100 M de parametros, comparando perdidas por dominio.
- Punto de partida para fine-tuning supervisado: los pesos base con licencia MIT y tokenizador propio pueden ajustarse en tareas especificas de dominio (clasificacion, resumen, extraccion) con ligeros requisitos de computo.
- Generacion de codigo asistida en entornos educativos: como modelo de referencia para enseñar como se comporta un modelo base sin SFT en tareas de completado de codigo Python.
- Validacion de pipelines de entrenamiento distribuidido: el checkpoint resumible y el historial `metrics.jsonl` permiten reproducir y auditar curvas de entrenamiento en configuraciones DDP pequenas.
- Prototipado de tokenizadores multilingues: el modelo esta ligado a `jlfm-32k-tokenizer`, útil para comparar eficiencia de tokenizacion en telugu e hindi frente a tokenizadores generalistas.
- Despliegue en entornos de recursos muy limitados: con 106,61 M de parametros y ventana de 1.024 tokens, encaja en CPU y GPUs modestas para tareas de generacion corta o como componente de experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la perdida de validacion por dominio en el paso 32.000:

| Dominio | Val loss |
|---|---|
| Ingles | 3,1221 |
| Telugu | 2,7480 |
| Hindi | 2,7001 |
| Codigo | 1,4773 |

Perdida media de validacion: 2,5119.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en FP32 (106,61 M de parametros), unos 0,25 GB en FP16/BF16 y menos de 0,15 GB en cuantizacion de 8 bits, sin contar el coste de activaciones para 1.024 tokens.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es sobrada, y el modelo cabe incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al distribuirse solo en `.pt`, requeriria exportar a safetensors o GGUF para usarlos.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas oficiales en la informacion disponible. Como referencia de categoria (modelos decoder pequenos entrenados desde cero), se comparan parametros, contexto y licencia:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JLFM-100M Base | 106,61 M | 1.024 | MIT | Hugging Face (`.pt`) |
| SmolLM-135M (referencia) | 135 M | 2.048 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen2.5-0.5B (referencia) | 494 M | 32.768 | Apache 2.0 | Hugging Face (safetensors, GGUF) |

Los datos de los modelos de referencia son orientativos de categoria y no proceden de la model card del modelo analizado; sus cifras de rendimiento no se han contrastado en esta ficha.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a instrucciones ni mantiene formato de chat; cualquier uso conversacional requiere fine-tuning previo.
- Calidad generativa baja en el paso actual: las muestras publicadas contienen degradacion en la generacion (codigo Python con condiciones y bucles incoherentes, textos que derivan hacia frases repetitivas), coherente con una perdida de validacion de 2,51.
- Riesgo alto de alucinacion: al estar preentrenado sobre 2.097,2 M de tokens y sin alineamiento, es esperable que invente hechos y datos.
- Dominio limitado de idiomas: solo ingles, telugu, hindi y Python; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Contexto muy corto: 1.024 tokens limita tareas que requieran contexto largo (documentos extensos, conversaciones multi-turno).
- Riesgo de sesgos: el dataset de codigo y texto multilingue no se describe en composicion ni filtrado, por lo que no se puede evaluar el sesgo.
- Licencia MIT: permite uso comercial, pero al tratarse de un modelo base sin garantia de calidad, cualquier despliegue en produccion exigiria evaluacion propia.
- Formato de pesos: no se ofrecen variantes cuantizadas ni formatos habituales (GGUF, safetensors), lo que anade trabajo de conversion para servir el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VenkataRamanaKurumallajaddangi/jlfm-100m-base
- Tokenizador: https://huggingface.co/VenkataRamanaKurumallajaddangi/jlfm-32k-tokenizer
