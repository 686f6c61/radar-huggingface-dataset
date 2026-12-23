# Useruser2statsaltalt/Eclipse-0.1-1.1M

## Resumen

Eclipse-0.1-1.1M es un modelo de lenguaje de tipo decoder-only Transformer de 1,13 millones de parametros, desarrollado por el usuario useruser2 como experimento de entrenamiento en CPU. El modelo se ha entrenado en apenas 10 minutos sobre un subconjunto del dataset HuggingFaceTB/cosmopedia-100k, lo que lo convierte en un ejemplo de "nano SLM" orientado a demostrar la viabilidad de entrenar modelos extremadamente pequenos en hardware de consumo.

Con un vocabulario de 4.096 tokens, una dimension oculta de 128 y solo 3 capas, el modelo esta disenado para tareas de generacion de texto muy basicas y para servir como base de experimentacion. El propio autor reconoce que el modelo "es muy tonto" y no puede generar frases coherentes, por lo que su relevancia radica en el plano educativo y de prototipado, no en aplicaciones de produccion.

La ficha se completa con los datos disponibles en la model card; los campos no documentados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer |
| Parametros totales | 1,13 M (1,13 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible; precision de entrenamiento FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best_model.pt`), tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con atencion causal multi-cabeza (4 cabezas, head_dim de 32), dimension oculta de 128, capa intermedia de 512, 3 capas y activacion GELU. Usa Pre-LayerNorm, embeddings posicionales absolutos aprendidos, weight tying entre la capa de entrada y la de salida, dropout de 0,1 y un tokenizador Byte-Level BPE con vocabulario de 4.096 tokens.

El entrenamiento se realizo exclusivamente en CPU durante aproximadamente 10 minutos sobre el dataset HuggingFaceTB/cosmopedia-100k. No se documentan el numero total de tokens vistos, la composicion exacta del dataset, ni si se aplico RLHF, DPO o algun tipo de ajuste posterior. No se mencionan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto autoregresiva basica con prompts cortos (maximo 128 tokens de contexto).
- Decodificacion con parametros de muestreo: temperature y top_k (el ejemplo de la model card usa temperature=0.7 y top_k=30).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- No se documenta modo thinking, vision, audio ni capacidades especiales.
- El autor indica explicitamente que el modelo no puede generar frases coherentes ni se recomienda para conocimiento.

## Casos de uso

- Prototipado educativo de pipelines de entrenamiento: sirve para validar el flujo completo (tokenizacion, entrenamiento, carga de pesos, generacion) en CPU en minutos, ideal para aprender como funciona un Transformer desde cero.
- Pruebas de inferencia en entornos sin GPU: al ser un modelo de 1,13 M de parametros en FP32 (pocos MB), puede ejecutarse en cualquier CPU domestica, lo que permite experimentar con decodificacion y sampling sin infraestructura.
- Base para experimentos de scaling laws: comparar el efecto de aumentar capas, dimension oculta o tokens de entrenamiento partiendo de esta configuracion minima.
- Generacion de texto de relleno en tests de integracion: util como modelo dummy en pruebas de sistemas que consumen APIs de generacion de texto, sin coste de computo.
- Investigacion sobre tokenizadores: su vocabulario BPE de 4.096 tokens permite estudiar el impacto de vocabularios reducidos en modelos pequenos.
- Demostracion de fine-tuning rapido: por su tamano y licencia Apache 2.0, es adecuado para ejercicios de ajuste fino sobre datasets pequenos en entornos academicos.

## Benchmarks y rendimiento

| Tarea | Metrica | Valor |
|---|---|---|
| arc_easy | acc | 0,2538 |
| arc_easy | acc_norm | 0,2723 |

No se han publicado mas resultados de benchmarks en la informacion disponible. Los valores de arc_easy son cercanos al azar (25 % en una tarea de cuatro opciones), lo que es consistente con la advertencia del autor sobre la baja calidad de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 (1,13 M de parametros), por lo que cabe en cualquier CPU o GPU.
- GPU recomendadas: no se requiere GPU; el modelo se entreno y se ejecuta en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPUs convencionales.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` de `best_model.pt`) y tokenizador `tokenizers` de Hugging Face, segun el ejemplo de la model card. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo en CPU duro 10 minutos, lo que sugiere inferencia en milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eclipse-0.1-1.1M | 1,13 M | 128 | Apache 2.0 | Hugging Face |
| Modelos nanoSLM comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada. Por su escala (1,13 M de parametros), no tiene equivalentes directos documentados en la model card.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no puede generar frases coherentes y no se recomienda para conocimiento.
- Riesgo de alucinacion muy alto: los ejemplos de la model card muestran texto gramaticalmente incorrecto y sin sentido.
- Contexto muy limitado (128 tokens), insuficiente para conversaciones multi-turno o documentos.
- Idiomas soportados no disponibles; el entrenamiento con cosmopedia-100k sugiere predominio del ingles, pero no se confirma.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo lo hace inadecuado para produccion.
- No hay informacion sobre sesgos, datos de entrenamiento detallados ni evaluaciones de seguridad.
- Existe una version posterior (Eclipse-0.2-1.1M) que el autor recomienda como sustituta.

## Enlaces

- Hugging Face: https://huggingface.co/Useruser2statsaltalt/Eclipse-0.1-1.1M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-100k
- Version posterior: https://huggingface.co/Useruser2statsaltalt/Eclipse-0.2-1.1M
