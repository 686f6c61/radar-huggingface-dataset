# Piggy12/Qwen4-35B-A3B-dmtp

## Resumen

Qwen4-35B-A3B-dmtp es un checkpoint draft (borrador) para decodificacion especulativa, disenado para acelerar la inferencia del modelo objetivo Qwen/Qwen4-35B-A3B. Lo publica el usuario Piggy12 sobre la base del metodo DMTP (Dual-anchor MTP with Parallel drafting), descrito en el paper arXiv:2611.37561. No es un modelo generativo autonomo: contiene unicamente los pesos del borrador y requiere, de forma obligatoria, el modelo objetivo, el MTP nativo, el tokenizer, los embeddings compartidos y la cabeza del modelo de lenguaje del Qwen4-35B-A3B original.

El modelo resuelve un problema concreto de eficiencia en produccion: la decodificacion autorregresiva token a token es el cuello de botella de latencia en LLM grandes. DMTP combina dos mecanismos: el MTP nativo del modelo objetivo propone el primer token candidato (T1), y un borrador paralelo de estilo DFlash2 condiciona sobre ese token y su representacion predictiva para proponer la continuacion completa del bloque, que el modelo objetivo verifica despues.

Con aproximadamente 359 millones de parametros en BF16 y una arquitectura de cinco capas con atencion deslizante y completa, el checkpoint es deliberadamente pequeno frente a los 35B (3B activos) del objetivo, de modo que el coste de proponer candidatos sea marginal respecto al de verificarlos. Es relevante para equipos que despliegan Qwen4-35B-A3B en entornos de alta concurrencia y necesitan reducir la latencia por token sin reentrenar el modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer draft de 5 capas con atencion deslizante (4) y completa (1), hyper-connections y MRoPE; integrado en esquema de decodificacion especulativa DMTP |
| Parametros totales | 358.857.216 (aproximadamente 359M) |
| Parametros activos | no disponible (el draft no es MoE; el objetivo Qwen4-35B-A3B si es MoE con 3B activos) |
| Longitud de contexto | no disponible como spec aislada del draft; la evaluacion reportada usa limite de entrada de 128K tokens y salida de 64K tokens |
| Tipos de cuantizacion | pesos almacenados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (solo los pesos del draft; el modelo objetivo y dependencias tienen sus propias licencias) |
| Formato de pesos | safetensors (BF16), con config.json de arquitectura y condicionamiento |
| Tamano del repositorio | 0,7 GB |
| Hidden size | 2048 |
| FFN size | 512 |
| Cabezas de atencion | 16 query heads, 2 KV heads, head dimension 256 |
| Selector de candidatos | rank-256, top-16 |
| Residual MTP | factorizacion lineal rank-256 (W_up W_down), sin SiLU |

## Arquitectura y entrenamiento

El borrador es un transformer de cinco capas con hidden size 2048 y FFN de 512, 16 cabezas de query y 2 de KV con dimension de cabeza 256. Cuatro capas usan atencion deslizante y una usa atencion completa, lo que abarata el coste de computo del borrador frente a un modelo denso equivalente. Incorpora convoluciones DFlash2, un selector de candidatos rank-256 con top-16, hyper-connections y MRoPE; estas caracteristicas especificas de arquitectura deben preservarse en la implementacion de inferencia.

El mecanismo DMTP funciona en cuatro pasos: el MTP nativo del objetivo propone T1; el borrador paralelo recibe el ultimo token emitido (A), T1 y posiciones MASK; la representacion MTP que predijo T1 se normaliza y se proyecta mediante un residual lineal rank-256 que se suma solo al embedding de T1, segun la formula E(T1) <- E(T1) + W_up W_down RMSNorm(h_MTP); finalmente DFlash2 redacta la continuacion en paralelo y el objetivo verifica las propuestas combinadas. El embedding de A, los embeddings MASK y la ruta de caracteristicas del contexto del objetivo permanecen inalterados.

El checkpoint se entreno sobre datos de preentrenamiento continuo (CPT) centrados en tareas de agente, vision-lenguaje y contexto largo, y segun el autor puede afinarse adicionalmente con SFT sobre OPC y otros datasets de codigo. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Aceleracion de decodificacion especulativa: propone bloques de tokens candidatos que el modelo objetivo Qwen4-35B-A3B verifica, reduciendo la latencia por token en generacion autorregresiva.
- Borrador paralelo de estilo DFlash2 condicionado por el primer token del MTP nativo y su representacion predictiva.
- Soporte de contexto largo: la evaluacion reportada cubre entradas de hasta 128K tokens y salidas de hasta 64K, con analisis separado por rangos de 0-32K a 128-256K.
- Integracion con tareas de agente y vision-lenguaje, segun los datos de CPT usados en el entrenamiento del draft.
- No genera texto de forma autonoma: carece de tokenizer, embeddings y cabeza LM propios; hereda las capacidades linguisticas y multilingues del modelo objetivo.
- No soporta tool calling ni razonamiento multi-paso por si mismo; esas capacidades residen en el modelo objetivo que verifica las propuestas.

## Casos de uso

- Servicio de inferencia de alta concurrencia con Qwen4-35B-A3B: desplegar el draft junto al objetivo en un runtime DMTP-aware (SGLang) para reducir la latencia por token en cargas de chat multi-turno, donde cada milisegundo ahorrado se multiplica por el numero de peticiones.
- Generacion de codigo en produccion: al integrarse en un pipeline con el objetivo, acelera tareas de autocompletado y generacion de parches donde el borrador propone continuaciones plausibles que el objetivo valida, manteniendo la precision del modelo grande.
- Procesamiento de documentos largos: con soporte de contexto de hasta 128K tokens de entrada, acelera resumenes y extraccion sobre expedientes, contratos o informes extensos donde la decodificacion es el cuello de botella.
- Agentes autonomos multi-paso: los datos de CPT incluyen tareas de agente; el draft acelera la generacion de secuencias de acciones y llamadas a herramientas que el objetivo verifica.
- Investigacion en decodificacion especulativa: sirve como caso de estudio reproducible del metodo DMTP para comparar tasas de aceptacion y speedups frente a otros esquemas de borrador.
- Fine-tuning experimental: el autor indica que el checkpoint puede afinarse con SFT sobre OPC y otros datasets de codigo para adaptar la distribucion del borrador a un dominio concreto y mejorar la tasa de aceptacion.
- Despliegue con vision-lenguaje: al cubrir el CPT tareas vision-lenguaje, puede usarse junto al objetivo multimodal en pipelines que combinan imagenes y texto, siempre que el runtime soporte la arquitectura.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Longitud aceptada por verificacion (media macro por tarea) | 3,5528 |
| Limite de entrada en evaluacion | 128K tokens |
| Limite de salida en evaluacion | 64K tokens |
| Evaluacion de contexto largo | Por rangos de 0-32K a 128-256K (resultados en grafico del autor, sin cifras textuales) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este draft, lo cual es coherente con su naturaleza de modelo auxiliar: su rendimiento se mide en longitud aceptada por verificacion, no en precision de tareas.

## Requisitos de hardware

- VRAM del draft: aproximadamente 0,7 GB en BF16 (359M parametros). El coste dominante es el modelo objetivo Qwen4-35B-A3B, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- GPU recomendadas: el draft en si cabe en cualquier GPU consumer moderna; el despliegue conjunto depende del objetivo y de la implementacion DMTP-aware.
- Cabe en GPU consumer: si, el draft aislado; el objetivo de 35B requiere cuantizacion o GPUs de mayor capacidad.
- Opciones de despliegue: runtime DMTP-aware basado en SGLang (repositorio sglang-dmtp y PR de SGLang). No es compatible con Transformers estandar ni con lanzadores DMTP de Qwen3.6/Qwen3.8.
- Latencia y throughput: no disponibles; el autor indica que el rendimiento de inferencia sigue en optimizacion y que el scheduling, la gestion de KV-cache y la cobertura de CUDA Graph dependen del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-dmtp (este) | 359M (draft) | 128K entrada / 64K salida en evaluacion | Borrador especulativo DMTP para Qwen4-35B-A3B | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos (MoE) | no disponible | Modelo objetivo generativo | no disponible | Hugging Face |
| Borradores MTP nativos de Qwen | no disponible | no disponible | Propuesta del primer token | no disponible | integrados en el objetivo |
| Otros borradores DFlash2 | no disponible | no disponible | Borrador paralelo sin anclaje MTP | no disponible | no disponible |

No se dispone de datos publicos de borradores comparables de otros autores en la informacion proporcionada, por lo que la comparativa cuantitativa de speedup y tasa de aceptacion queda como no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Qwen4-35B-A3B, el MTP nativo, el tokenizer, los embeddings compartidos y la cabeza LM no puede generar nada.
- Requiere un runtime DMTP-aware especifico; no funciona con Transformers estandar ni con lanzadores de versiones anteriores (Qwen3.6/Qwen3.8).
- La implementacion debe preservar exactamente el tokenizer, el MTP nativo, la seleccion de capas de caracteristicas, la normalizacion del residual, el layout de atencion, el selector y la codificacion de posiciones; cualquier desviacion degrada la tasa de aceptacion.
- El rendimiento de inferencia sigue en optimizacion: scheduling, KV-cache y CUDA Graph son dependientes del runtime y pueden variar.
- Riesgo de alucinacion: el draft puede proponer tokens incorrectos, pero el objetivo los verifica; el riesgo residual es de latencia, no de calidad, siempre que la verificacion este bien implementada.
- Sesgos e idiomas: no disponibles para el draft; hereda los del modelo objetivo.
- Licencia: los pesos del draft son Apache-2.0, pero el modelo objetivo y las dependencias mantienen sus propias licencias, que deben revisarse para uso comercial.
- Adopcion muy temprana: 0 descargas y 1 like en el momento de la consulta, lo que implica escasa validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Paper: https://arxiv.org/abs/2611.37561
- Paper en Hugging Face: https://huggingface.co/papers/2611.37561
- Blog del metodo: https://sylvan820.github.io/D-MTP/
- Repositorio GitHub (sglang-dmtp): https://github.com/Sylvan820/sglang-dmtp
- PR de SGLang: https://github.com/sgl-project/sglang/pull/50270
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
