# Znnz50/pixel-alpha-4M

## Resumen

Pixel Alpha 4M es un modelo de lenguaje autoregresivo causal de 3,80 millones de parametros (3.797.051 exactos) desarrollado por el usuario Znnz50 y entrenado desde cero en un Apple M5 MacBook Air usando el backend MPS. Se presenta como sucesor de Pixel Alpha 7M y constituye un experimento de modelado a muy pequeña escala, orientado a explorar tecnicas de entrenamiento (optimizador ParagonLite, schedule WSD) mas que a competir en capacidades generales.

La arquitectura es propietaria ("custom hybrid autoregressive LM", con etiqueta `hybrid_lexical` y `custom_code` en Hugging Face), con una anchura de 128 dimensiones, 2 capas y 2 cabezas de atencion. El vocabulario es de solo 2.048 tokens BPE y la ventana de contexto es de 512 tokens, lo que lo situa en la categoria de modelos juguete o de investigacion docente.

El entrenamiento completo abarco 20.000 pasos con 32.768 tokens por paso, es decir, unos 655,4 millones de tokens, y alcanzo una perdida de validacion de 2,5008 (perplejidad 12,19). Su relevancia actual es limitada fuera del ambito educativo o de prototipado: sirve para estudiar dinamicas de entrenamiento a pequeña escala, no para cargas de produccion reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida autoregresiva causal personalizada (transformer, segun d_model/n_layers/n_heads) |
| Parametros totales | 3.797.051 (3,80 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere `custom_code` y `trust_remote_code`) |

Otros datos tecnicos declarados por el autor: `d_model=128`, `n_layers=2`, `n_heads=2`, vocabulario BPE de 2.048 tokens, optimizador ParagonLite (actualizaciones matriciales ortogonales con Nesterov) y schedule WSD con decaimiento `1-sqrt` del 10%.

## Arquitectura y entrenamiento

El modelo es un LM causal autoregresivo de tipo transformer de dos capas, con 128 dimensiones de modelo y 2 cabezas de atencion. La model card lo describe como "custom hybrid autoregressive LM" y la etiqueta `hybrid_lexical` sugiere algun componente lexico o hibrido no detallado; el codigo de implementacion no se incluye en la informacion disponible, por lo que no se puede precisar la innovacion arquitectonica concreta. El vocabulario BPE de 2.048 tokens es inusualmente pequeño y limita la cobertura lexica.

El entrenamiento se ejecuto integramente en un Apple M5 MacBook Air (MPS) durante 20.000 pasos, con 32.768 tokens por paso (655,36 M de tokens totales). Se uso un warmup lineal de 100 pasos, una fase estable con learning rate 1,20e-03 y un cooldown WSD de 2.000 pasos con decaimiento `1-sqrt` hasta 1,20e-04. El optimizador es ParagonLite, una variante propietaria con actualizaciones matriciales ortogonales y momento de Nesterov. No se menciona RLHF, DPO ni datos de entrenamiento mas alla del volumen de tokens. El throughput reportado es de aproximadamente 245.000 a 283.000 tokens por segundo.

## Capacidades

- Generacion de texto autoregresiva basica en ingles, con contexto de 512 tokens.
- Razonamiento y matematicas: no disponible; no se documentan capacidades especificas.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- La model card no documenta ninguna capacidad funcional mas alla de la generacion de texto a pequeña escala.

## Casos de uso

- Docencia y divulgacion de entrenamiento de LLM: el modelo permite reproducir un ciclo completo de entrenamiento (WSD, warmup, cooldown, evaluacion cada 250 pasos) en hardware de consumo como un MacBook, con curvas de perdida publicadas y trazables.
- Prototipado de pipelines de inferencia: sirve para validar integraciones con `transformers` y `trust_remote_code` en entornos de prueba antes de migrar a modelos mayores, dado su tamaño de 3,8 M de parametros.
- Pruebas de cuantizacion y tooling de serializacion: al ser un modelo diminuto en safetensors, es util para verificar flujos de conversion y carga de pesos personalizados sin coste de GPU.
- Investigacion de optimizadores: el uso de ParagonLite y del schedule WSD documentado permite comparar dinamicas de convergencia frente a AdamW en regimenes de pocos tokens.
- Generacion de texto de relleno o sintetico: para tareas de test de UI o de sistemas de cola de mensajes donde no se requiere calidad linguistica real, con contexto corto de 512 tokens.
- Experimentos de tokenizacion: el vocabulario BPE de 2.048 tokens permite estudiar el efecto de vocabularios reducidos en la perplejidad y en la longitud efectiva de contexto.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni tareas multilingues, dada su escala y su ventana de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de entrenamiento y validacion internas del autor:

| Metrica | Valor |
|---|---|
| Perdida de validacion inicial (paso 0) | 4,7538 |
| Perdida de validacion final (paso 20.000) | 2,5008 |
| Perplejidad de validacion inicial | 116,02 |
| Perplejidad de validacion final | 12,19 |
| Tokens totales de entrenamiento | 655,36 M |
| Throughput de entrenamiento | ~245k-283k tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (3,8 M de parametros, aproximadamente 15 MB en fp32 para los pesos); el cuello de botella es el codigo personalizado, no la memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente; el modelo se entreno en MPS sobre Apple M5, por lo que funciona en Apple Silicon.
- Cabe en cualquier GPU consumer e incluso en CPU; no requiere acelerador dedicado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via natural; llama.cpp, Ollama, vLLM o TGI requeririan conversion y soporte del codigo de arquitectura personalizado, que no esta documentado en la informacion disponible.
- Latencia y throughput de inferencia: no disponibles; el throughput de 245k-283k tok/s corresponde al entrenamiento, no a la generacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia cualitativa de la misma categoria de modelos diminutos de investigacion:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pixel Alpha 4M | 3,80 M | 512 | no disponible | Hugging Face (custom_code) |
| Pixel Alpha 7M (predecesor, mismo autor) | ~7 M (segun nombre) | no disponible | no disponible | Hugging Face |
| Modelos tipo TinyStories / nanoGPT | 1-15 M | 256-1.024 | variable (MIT en muchos casos) | Hugging Face / repos publicos |

La comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Escala muy reducida (3,8 M de parametros): la calidad linguistica y la coherencia mas alla de unas pocas frases seran limitadas; no es apto para produccion.
- Ventana de contexto de 512 tokens: insuficiente para conversaciones multi-turno, documentos largos o agentes.
- Vocabulario BPE de solo 2.048 tokens: cobertura lexica pobre y mayor fragmentacion del texto.
- Solo ingles declarado; sin soporte multilingue verificado.
- Riesgo elevado de alucinacion y de generar texto incoherente, inherente a la escala.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Requiere `trust_remote_code` por el codigo de arquitectura personalizado, lo que implica ejecutar codigo del autor; auditar antes de usar.
- No se documentan sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño reportado de 0,0 GB; no hay evidencia de uso o validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Znnz50/pixel-alpha-4M
- Predecesor Pixel Alpha 7M: https://huggingface.co/Znnz50/pixel-alpha-7M
