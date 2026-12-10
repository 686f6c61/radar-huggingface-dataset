# nkkbr/Mini-K3-1H-decay-g4-v2_B

## Resumen

Mini-K3-1H-decay-g4-v2_B es un checkpoint de preentrenamiento de aproximadamente mil millones de parametros logicos desarrollado por el usuario nkkbr como parte de un experimento controlado de ablacion de arquitecturas. El modelo reproduce a escala reducida los operadores centrales de la familia Kimi-K3: atencion lineal KDA (Kimi Delta Attention) combinada con Gated MLA (Multi-head Latent Attention), residuales de atencion por bloques, mezcla de expertos Stable LatentMoE, activaciones SiTU y Quantile Balancing en el enrutador. El objetivo no es ofrecer un asistente utilizable, sino aislar el efecto de decisiones arquitectonicas concretas sobre la perdida de preentrenamiento.

Esta variante concreta estudia la granularidad de decaimiento en KDA: usa cuatro grupos de decaimiento contiguos por cabeza y un kernel de convolucion causal de longitud 4, con MLA en modo NoPE (sin codificacion posicional explicita). Se trata de una de las 20 arquitecturas comparadas dentro del mismo protocolo experimental, con inicializacion determinista por semilla y orden de datos congelado.

Es relevante para investigadores que trabajen en atencion lineal, hibridos KDA/MLA o enrutamiento de expertos, porque publica el checkpoint final tras exactamente 16.000 millones de tokens objetivo con manifiestos JSON de hashes, receta de optimizacion y esquema de datos. No es un modelo para produccion: es un proxy de investigacion sin postentrenamiento ni evaluacion downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido: 9 capas KDA (atencion lineal) + 4 capas Gated MLA, con bloque Attention Residuals y Stable LatentMoE |
| Parametros totales | 1.015.052.956 (logicos) |
| Parametros activos | 351.828.636 por token (MoE) |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, con estado de decaimiento KDA, convolucion, normalizacion y router en FP32) |

Otros datos tecnicos: 13 capas decoder, indices KDA `[1, 2, 3, 5, 6, 7, 9, 10, 11]`, indices Gated MLA `[4, 8, 12, 13]`, ancho oculto 1024, 12 cabezas de atencion, ancho de cabeza KDA 128, kernel de convolucion depthwise causal 4, 4 grupos de decaimiento contiguos por cabeza, MLA en modo NoPE con puerta de salida activada, 1 capa densa antes del MoE, 64 expertos enrutados, 2 compartidos y top-k 4, ancho oculto de experto enrutado 512, tamano de bloque de Attention Residuals 4, vocabulario 163840 con BOS 163584, EOS de generacion 163586 y PAD 163839.

## Arquitectura y entrenamiento

El modelo es un decoder de 13 capas que alterna dos mecanismos de atencion. Nueve capas usan KDA, una atencion lineal con estado recurrente, convolucion depthwise corta sobre Q/K/V y decaimiento por grupos; en esta variante el decaimiento se reparte en cuatro grupos contiguos por cabeza y el kernel de convolucion mide 4. Las cuatro capas restantes usan Gated MLA con mascara causal bloqueada por documento y sin codificacion posicional (NoPE), con puerta de salida. Sobre el tronco se aplica un esquema de Attention Residuals con bloques de tamano 4 y una capa Stable LatentMoE con 64 expertos enrutados, 2 compartidos y top-k 4, activaciones SiTU y enrutamiento con scores sesgados combinados mediante sigmoide no sesgado renormalizado.

El entrenamiento consumio exactamente 16.000 millones de tokens objetivo validos en 24.415 pasos de optimizador con secuencias de 8.192 tokens. La receta combina Muon por cabeza para las matrices Q/K/V expandidas, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza, decaimiento coseno, 1 por ciento de warmup lineal y Quantile Balancing en linea con histograma de 1.000 bins. Los documentos empaquetados estan aislados de forma estricta: MLA usa mascara causal bloqueada por documento y KDA reinicia su estado recurrente y el historial de convolucion en cada frontera de segmento. No hubo postentrenamiento (ni RLHF ni DPO). Esta ejecucion se recupero tras un fallo en el arranque original por un desajuste en el layout serializable de `dt_bias`; se reinicio desde cero tokens manteniendo orden de datos, semilla, arquitectura y receta de optimizador, cambiando unicamente la serializacion portable.

## Capacidades

- Generacion de texto autoregresiva a nivel de token, como checkpoint de preentrenamiento sin ajuste instructivo.
- Modelado de lenguaje base: prediccion de siguiente token, util para medir perplejidad y NLL en dominios concretos.
- Razonamiento emergente limitado por escala y por ausencia de postentrenamiento; no se documenta ningun modo de pensamiento explicito.
- Capacidad multilingue: no documentada; el vocabulario de 163.840 entradas sugiere cobertura amplia, pero no se especifica la composicion linguistica del corpus.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes, planificacion multi-paso ni uso de herramientas externas.
- Sin capacidades de vision ni audio: el autor indica explicitamente que es un checkpoint text-only.
- Capacidad de servir como banco de pruebas de arquitectura: permite comparar KDA frente a MLA, granularidad de decaimiento, longitud de convolucion y modo posicional bajo un protocolo identico.

## Casos de uso

- Ablacion de arquitectura en investigacion: entrenar variantes con el mismo seed y orden de datos para medir el impacto de los grupos de decaimiento KDA o del kernel de convolucion sobre la perdida de validacion, usando los manifiestos JSON para verificar comparabilidad.
- Estudio de atencion lineal frente a atencion completa: comparar las 9 capas KDA con las 4 capas MLA en tareas de recuperacion de contexto largo dentro de la ventana de 8.192 tokens.
- Analisis de enrutamiento MoE: instrumentar el router de 64 expertos para estudiar balanceo de carga, colapso de expertos y efecto del Quantile Balancing con 1.000 bins.
- Generacion de texto base para destilacion o fine-tuning posterior: servir como inicializacion de bajo coste en experimentos academicos que necesiten un modelo de ~1B con contexto de 8K.
- Benchmarking de infraestructura: medir throughput y latencia de un hibrido KDA/MLA con 351,8 M de parametros activos en GPU consumer, comparandolo con un transformer denso de tamano similar.
- Reproducibilidad de recetas de optimizacion: validar la combinacion Muon por cabeza + AdamW de respaldo + QK-Clip en un regimen de 16.000 millones de tokens, reutilizando la configuracion publicada.
- Evaluacion de perplexidad en dominios especificos: calcular NLL sobre corpus propios para comparar el efecto de la codificacion posicional NoPE frente a variantes con RoPE dentro de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el checkpoint es intermedio de investigacion, que no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo en W&B y en las metricas JSONL de la ejecucion. No se deben inferir cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo para pesos (1.015 M de parametros a 2 bytes), mas overhead de activaciones, cache de estado recurrente KDA y buffers de convolucion; en la practica, reservar entre 4 y 6 GB para secuencias de 8K.
- El tamano del repositorio es de 16,7 GB, muy superior al de los pesos en BF16, lo que sugiere que incluye checkpoints o artefactos adicionales; conviene descargar solo `model.safetensors` y los ficheros de codigo.
- GPU recomendadas: cualquier GPU con 8 GB o mas para inferencia basica; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 son suficientes. El modelo cabe holgadamente en GPU consumer.
- Despliegue: el autor proporciona `modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py` y `smoke_test.py` para carga local con PyTorch. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la arquitectura hibrida KDA/MLA con estado recurrente probablemente requiera implementacion propia.
- Latencia y throughput: no disponibles. Con 351,8 M de parametros activos por token, el coste por token es comparable a un modelo denso de ese tamano, pero la naturaleza secuencial del estado recurrente KDA limita el paralelismo durante la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-decay-g4-v2_B | 1.015 M | 351,8 M | 8.192 | no disponible | Hugging Face, 18 descargas |
| Otras variantes de la familia Mini-K3-1H | ~1.000 M | no disponible | 8.192 | no disponible | mismas condiciones de experimento |
| Kimi-K3 (modelo completo) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| Transformers densos de ~1B (p. ej. familia Llama o Qwen) | ~1.000 M | densos | variable | variable | ampliamente disponibles |

La comparacion con modelos de proposito general no es directa: Mini-K3-1H-decay-g4-v2_B es un proxy de investigacion sin postentrenamiento, mientras que los transformers densos de ~1B suelen publicarse con ajuste instructivo y evaluaciones downstream. La comparacion mas significativa es interna, contra las otras 19 arquitecturas del mismo barrido experimental, cuyos resultados no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de preentrenamiento: no sigue instrucciones y no debe tratarse como asistente.
- Sin evaluacion downstream: no hay datos de MMLU, HumanEval, GSM8K ni de calidad conversacional.
- Riesgo alto de alucinacion, repeticion, sesgo y contenido inseguro, segun advierte el propio autor.
- Sesgos desconocidos: la composicion del corpus no se detalla y los datasets originales conservan sus propias licencias sin redistribuirse.
- Limitacion de contexto: la ventana de 8.192 tokens es la longitud de entrenamiento; no hay evidencia de generalizacion mas alla.
- Idiomas no documentados: no se puede garantizar un rendimiento aceptable en castellano ni en ningun idioma concreto.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- Escala reducida: el autor advierte que los rankings de arquitectura a ~1B y 8K de longitud necesitan confirmacion antes de extrapolarse a Kimi-K3 completo.
- Artefacto de investigacion con 18 descargas y 0 likes: sin validacion independiente de la comunidad.
- La recuperacion del entrenamiento tras el fallo de `dt_bias` se documento con hashes de codigo y manifiesto, pero conviene verificar la revision exacta (`checkpoint-tokens-016000000000-final`) antes de reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-decay-g4-v2_B
- Repositorio del autor en Hugging Face: https://huggingface.co/nkkbr
- Documentacion incluida en el repo: `ARCHITECTURE_PACKAGE_README.md`, `ARCHITECTURE.md`, `VARIANT.md`, `modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`
- Manifiestos JSON de entrenamiento y hashes: incluidos en el repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
