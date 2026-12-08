# PurpleYoba/qwen4-35b-a3b-abliterated-orcarouter-ud-q4-k-xl

## Resumen

Qwen4-35B-A3B abliterated (OrcaRouter) en formato UD-Q4_K_XL es una cuantizacion GGUF de un modelo Qwen4-35B-A3B al que se le ha aplicado una edicion de pesos de tipo abliteration (eliminacion de direcciones de rechazo) para reducir las negativas del modelo a peticiones potencialmente daninas. El modelo base es Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts desarrollado por el equipo Qwen de Alibaba Cloud; la edicion de pesos la realiza OrcaRouter y la cuantizacion la publica PurpleYoba reutilizando el layout, la importance matrix y los ficheros MTP de Unsloth.

El repositorio contiene 56.376.690.560 parametros reales en safetensors de referencia y un tamano total de 38,2 GB repartido en dos shards GGUF mas un fichero MTP opcional. La edicion de OrcaRouter modifica 125 tensores: todos los que escriben en el residual stream pasan a ser W' = (I − R Rᵀ) W con tres direcciones R compartidas en las 40 capas y el bloque MTP, y el token embedding pasa a ser E (I − R Rᵀ).

La relevancia de esta ficha es doble: por un lado documenta un formato de cuantizacion de alta calidad (UD-Q4_K_XL con imatrix de Unsloth) para un MoE de 35B con 3B activos; por otro, advierte de que el propio autor declara el fichero como no probado (sin mediciones de rechazos, benchmarks ni deriva), por lo que debe tratarse como un experimento de edicion de modelos y no como un release validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE) y cabeza MTP (multi-token prediction); soporte `qwen4exp` en llama.cpp |
| Parametros totales | 56.376.690.560 (dato real en safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (residual writers Q8_0, expertos enrutados Q5_K/Q6_K, token embedding IQ4_NL, MTP writers Q5_K); fichero MTP adicional en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (Copyright 2026 Alibaba Cloud para los pesos base) |
| Formato de pesos | GGUF en dos shards (`00001-of-00002`, `00002-of-00002`) mas `mtp-Qwen4-35B-A3B-abliterated-Q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 56.376.690.560 parametros totales con 3B activos por token, lo que permite inferencia relativamente barata pese al tamano del checkpoint. Incluye un bloque MTP (multi-token prediction) integrado que actua como cabeza de borrador para decodificacion especulativa. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La edicion abliterated de OrcaRouter es una proyeccion lineal sobre los tensores que escriben en el residual stream: cada uno se transforma como W' = (I − R Rᵀ) W, con las mismas tres direcciones R aplicadas en las 40 capas y en el bloque MTP, y el token embedding como E (I − R Rᵀ). En total cambian 125 tensores. PurpleYoba recupera R a partir de los pesos de OrcaRouter y verifica que reproduce sus tensores hasta el redondeo BF16 (98,5 % de elementos bit-identicos, el resto a un paso de redondeo). La cuantizacion reutiliza la importance matrix de Unsloth; el autor indica que los bytes de los expertos enrutados no son reproducibles exactamente porque la snapshot de imatrix de Unsloth difiere ligeramente de la publicada, y que el error de sus expertos frente a BF16 queda dentro del 0,15 % del de Unsloth y es igual en la medida ponderada por importancia.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla heredada del modelo base Qwen4.
- Razonamiento multi-paso y decodificacion especulativa mediante la cabeza MTP integrada (`--spec-type draft-mtp --spec-draft-n-max 2`).
- Reduccion de rechazos: la abliteration elimina direcciones de rechazo, por lo que el modelo puede responder a peticiones que el base rechazaria.
- Soporte de cuantizacion GGUF para llama.cpp con extension `qwen4exp`.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el repositorio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre eliminacion de rechazos: el modelo permite estudiar como la proyeccion (I − R Rᵀ) afecta al comportamiento de negativa en un MoE de 56B, comparando respuestas con el base Qwen4-35B-A3B sin editar.
- Auditoria de edicion de pesos: los 125 tensores modificados y el manifest de build permiten reproducir la proyeccion y verificar que solo cambian los tensores previstos, util para trabajos de model editing.
- Despliegue local en estaciones de trabajo con llama.cpp: los dos shards GGUF y el fichero MTP opcional permiten ejecutar el modelo en hardware de gama alta sin infraestructura de servidor.
- Evaluacion de cuantizaciones UD-Q4_K_XL: sirve para medir la deriva de calidad frente a BF16 en un MoE con expertos en Q5_K/Q6_K y embedding en IQ4_NL.
- Pruebas de decodificacion especulativa: la cabeza MTP integrada y el fichero MTP Q8_0 separado permiten comparar latencia y throughput con y sin draft MTP en llama-server.
- Experimentacion con contenido sensible bajo politica propia: el autor lo destina a uso local por parte de quien aplique su propia politica de contenido, nunca a productos publicos sin moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que el fichero esta sin probar: no ha medido rechazos, benchmarks ni deriva, y no ha ejecutado una conversacion de chat con el.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 38,2 GB en GGUF Q4_K_XL; se necesita al menos esa cantidad de memoria (VRAM o RAM unificada) para cargar los dos shards, mas overhead de contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para despliegue comodo; en consumer, RTX 4090 24 GB no es suficiente para el checkpoint completo sin offload a RAM.
- Cabe en consumer GPU: no de forma completa; requiere offload parcial o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp / llama-server con soporte `qwen4exp` (cargar el shard 1 y llama.cpp localiza el shard 2). vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo indica que la cabeza MTP acelera la decodificacion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PurpleYoba/qwen4-35b-a3b-abliterated-orcarouter-ud-q4-k-xl | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF Q4_K_XL | Abliterated, sin probar, con MTP |
| orcarouter/Qwen4-35B-A3B-abliterated | no disponible | no disponible | Apache 2.0 | BF16 | Fuente de la edicion de pesos |
| Qwen/Qwen4-35B-A3B | 56,4B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin editar |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF UD-Q4_K_XL | Misma cuantizacion sin abliteration |

## Limitaciones y advertencias

- Fichero no probado: el autor no ha medido rechazos, benchmarks ni deriva, y no ha ejecutado un chat; no debe tratarse como release validado.
- La abliteration puede degradar capacidades generales del modelo base; no hay datos que cuantifiquen esa deriva.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen4-35B-A3B, no detallados.
- El modelo puede responder a peticiones daninas; el autor lo declara no apto para productos publicos sin moderacion.
- Los bytes de los expertos enrutados no son reproducibles exactamente respecto a Unsloth por diferencias en la snapshot de imatrix; el autor afirma precision equivalente.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-abliterated-orcarouter-ud-q4-k-xl
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion abliterated de OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
