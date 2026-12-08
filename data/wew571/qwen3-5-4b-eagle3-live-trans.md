# wew571/Qwen3.5-4B-Eagle3-Live-Trans

## Resumen

Qwen3.5-4B-Eagle3-Live-Trans es un modelo borrador (draft model) de decodificacion especulativa construido sobre la arquitectura EAGLE-3 y disenado para acelerar la inferencia del modelo objetivo Qwen/Qwen3.5-4B. Lo publica el usuario wew571 en Hugging Face bajo licencia Apache 2.0. No es un modelo de proposito general: su funcion es predecir varios tokens futuros por paso para que el modelo objetivo los verifique en paralelo, reduciendo la latencia de generacion sin alterar la distribucion de salida del modelo grande.

El borrador esta especializado en un caso de traduccion muy concreto (JA/EN a VI, japones/ingles a vietnamita) dentro del ecosistema MangaLens, segun la model card. Con 189.035.008 parametros reales en safetensors y un vocabulario de borrador reducido de 32.768 entradas, es un modelo ligero pensado para acompanar a Qwen3.5-4B en pipelines de traduccion de bajo coste.

Su relevancia es practica: EAGLE-3 permite obtener aceleraciones significativas en decodificacion cuando el borrador esta bien alineado con el modelo objetivo. La model card reporta una precision top-1 en validacion del 70,03% en el primer paso y una estimacion de 2,491 tokens aceptados por paso con n_max=3, lo que situa la aceleracion teorica en torno a 1,8-2,5x segun la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (draft model para decodificacion especulativa) sobre Qwen3.5-4B |
| Parametros totales | 189.035.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos originales); tag gguf presente en el repo |
| Idiomas soportados | japones, ingles (entrada) y vietnamita (salida), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (segun tags) |
| Modelo objetivo | Qwen/Qwen3.5-4B |
| Hidden states auxiliares | [1, 15, 28] |
| Tamano de vocabulario del borrador | 32.768 |
| ttt_length | 4 |
| Epoca optima | 5/5 |
| Tamano del repo | 13,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura EAGLE-3, un esquema de decodificacion especulativa en el que un borrador ligero predice varios tokens futuros condicionados por las hidden states del modelo objetivo. En este caso, el borrador consume las hidden states de las capas 1, 15 y 28 de Qwen3.5-4B, lo que le permite alinearse con representaciones intermedias del modelo grande y mejorar la tasa de aceptacion. El vocabulario del borrador se reduce a 32.768 entradas, lo que disminuye el coste de la cabeza de prediccion.

El entrenamiento se realizo durante 5 epocas, seleccionandose la quinta como mejor checkpoint. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque el dominio declarado es traduccion JA/EN a VI en el contexto del proyecto MangaLens. No se menciona uso de RLHF ni DPO; el objetivo es puramente de modelado supervisado para prediccion de tokens.

## Capacidades

- Decodificacion especulativa: predice multiples tokens futuros por paso para que Qwen3.5-4B los verifique, acelerando la generacion.
- Traduccion JA/EN a VI: especializado en este par de idiomas segun la model card.
- Integracion con llama.cpp y ecosistema GGUF, segun los tags del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No es un modelo conversacional autonomo: no genera respuestas por si mismo sin el modelo objetivo.
- No soporta tool calling ni razonamiento multi-paso de forma nativa; esas capacidades residen en Qwen3.5-4B.
- Capacidades multilingues limitadas al par JA/EN-VI declarado; no se documentan otros idiomas.

## Casos de uso

- Aceleracion de traduccion JA/EN a VI en produccion: el borrador se empareja con Qwen3.5-4B para reducir la latencia por token en pipelines de traduccion de manga o documentacion, aprovechando la tasa de aceptacion reportada de 2,491 tokens por paso.
- Servicio de traduccion de bajo coste en GPU consumer: al ser un borrador de 189M de parametros, cabe junto al modelo objetivo de 4B en una sola GPU, permitiendo desplegar traduccion JA/EN-VI en hardware modesto.
- Preprocesado de catalogos de manga: traduccion por lotes de dialogos y descripciones con throughput mejorado gracias a la decodificacion especulativa.
- Integracion en llama.cpp: despliegue via GGUF en entornos de borde o estaciones de trabajo sin infraestructura de datacenter.
- Investigacion en decodificacion especulativa: util como caso de estudio de EAGLE-3 aplicado a un dominio estrecho (traduccion) con metricas de aceptacion publicadas.
- Pipeline de traduccion asistida por humanos: generacion rapida de borradores de traduccion que un revisor humano pule, reduciendo el tiempo de espera interactivo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision top-1 en validacion (t0) | 70,03% |
| Precision top-1 en validacion (t1) | 67,98% |
| Precision top-1 en validacion (t2) | 66,11% |
| Precision top-1 en validacion (t3) | 64,69% |
| Tokens aceptados por paso estimados (n_max=3) | 2,491 |
| Mejor epoca | 5/5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible; el modelo es un borrador y no se evalua como modelo generativo autonomo.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,4 GB en fp16 (189M parametros) y menos de 0,2 GB en cuantizacion de 8 bits.
- VRAM combinada con Qwen3.5-4B: alrededor de 8-9 GB en fp16 para el modelo objetivo mas el borrador; en cuantizacion 4-bit del objetivo puede bajar a 3-4 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para despliegues de produccion; el borrador en si cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, el borrador solo ocupa una fraccion de GB; el conjunto con el modelo objetivo cabe en GPUs de 8 GB o mas segun cuantizacion.
- Opciones de despliegue: llama.cpp (soporte GGUF y decodificacion especulativa), vLLM (soporte EAGLE-3 en versiones recientes), TGI segun compatibilidad con el modelo objetivo.
- Latencia y throughput: no disponibles de forma medida; la estimacion teorica de 2,491 tokens aceptados por paso con n_max=3 sugiere una aceleracion de aproximadamente 1,8-2,5x frente a decodificacion autoregresiva estandar, dependiendo del hardware y la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-4B-Eagle3-Live-Trans | 189M | no disponible | Apache 2.0 | Borrador EAGLE-3 para JA/EN-VI |
| Borradores EAGLE-3 genericos para Qwen | no disponible | no disponible | Apache 2.0 | Decodificacion especulativa general |
| Modelos de traduccion dedicados (NLLB, M2M-100) | 600M-12B | 512-1024 | CC-BY-NC / MIT | Traduccion multilingue directa |
| Qwen3.5-4B (modelo objetivo) | 4B | no disponible | Apache 2.0 | Modelo generativo completo |

La comparativa directa es limitada porque este modelo no compite como generador autonomo, sino como acelerador. Frente a un modelo de traduccion dedicado como NLLB, la ventaja es la reutilizacion del modelo objetivo y la aceleracion; la desventaja es que depende de Qwen3.5-4B y no cubre otros pares de idiomas.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen3.5-4B para generar salidas; no puede usarse solo.
- Especializado en un dominio estrecho (JA/EN a VI); su tasa de aceptacion fuera de ese par de idiomas no esta documentada y probablemente sea baja.
- La model card no detalla sesgos conocidos, composicion del dataset ni procedencia de los datos de entrenamiento.
- Riesgo de alucinacion: aunque el borrador no genera salidas finales, una mala aceptacion puede degradar la calidad si el modelo objetivo no verifica correctamente.
- Sin resultados de benchmarks estandar; la evaluacion se limita a precision top-1 en validacion del propio dominio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo Qwen3.5-4B debe verificarse por separado.
- Solo 2 descargas y 0 likes en el momento de la ficha: modelo muy reciente y sin validacion comunitaria.
- No se documenta longitud de contexto soportada; el rendimiento con secuencias largas es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/wew571/Qwen3.5-4B-Eagle3-Live-Trans
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper EAGLE-3: no disponible en la informacion proporcionada
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion vLLM sobre decodificacion especulativa: https://docs.vllm.ai
