# WaveCut/Qwen4-35B-A3B-DMTP-NInfer-v3

## Resumen

Qwen4-35B-A3B-DMTP-NInfer-v3 es un modelo borrador (draft model) de 684,5 MiB en BF16 publicado por WaveCut, pensado para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B mediante decodificación especulativa. No es un modelo generativo autonomo: funciona como superposicion (overlay) que propone hasta seis tokens adicionales por ronda, que luego verifica el modelo objetivo. Su modelo base es Piggy12/Qwen4-35B-A3B-dmtp y esta empaquetado en el formato propietario `.ninfer` para el motor NInfer-all, un fork del proyecto NInfer mantenido por el propio autor.

La relevancia de esta pieza radica en que permite reducir la latencia de decodificacion de un modelo MoE de 35B parametros totales y 3B activos sin tocar el archivo del modelo objetivo ni la tabla de n-gramas existente. El borrador se apoya en el bloque MTP (multi-token prediction) nativo del objetivo: el bloque MTP propone el primer token y el borrador utiliza ese token, el estado oculto que lo predijo, el ultimo token emitido y caracteristicas del objetivo para predecir en paralelo hasta seis tokens mas. El modelo objetivo valida la cadena y solo los tokens aceptados pasan al historial.

La ficha se centra en el uso de este artefacto como acelerador dentro del ecosistema NInfer-all, con las restricciones de compatibilidad, memoria y concurrencia que documenta el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con prediccion multi-token (MTP) y borrador especulativo DMTP; modelo objetivo de cuatro flujos, 40 capas |
| Parametros totales | No disponible (peso del borrador: 684,5 MiB en BF16) |
| Parametros activos | No disponible (modelo objetivo: 35B totales / 3B activos) |
| Longitud de contexto | Hasta 262.144 posiciones, sujeto a memoria disponible |
| Tipos de cuantizacion | BF16 para el borrador; el objetivo puede usar cuantizacion UD-IQ4_XS en formato `.ninfer` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all); no usa safetensors ni GGUF |
| Vocabulario (objetivo) | 248.320 tokens |
| Longitud de borrador | `--draft-tokens` de 2 a 7 (incluido el primer token); por defecto 7 |
| Concurrencia | Hasta 8 slots; con 2 peticiones activas, hasta 3 borradores cada una; con 3 o 4, solo el token MTP; con 5 o mas, decodificacion normal |
| Memoria adicional | 684,5 MiB de pesos y 80 MiB de KV del borrador por secuencia a 32.768 posiciones, mas snapshots y workspace |

## Arquitectura y entrenamiento

El borrador actua sobre el bloque MTP del modelo objetivo Qwen4-35B-A3B, que es un transformer MoE de cuatro flujos con 40 capas, vocabulario de 248.320 tokens, embeddings en dispositivo y cabeza de salida completa. El mecanismo DMTP (draft multi-token prediction) encadena la propuesta del bloque MTP nativo con una prediccion paralela de hasta seis tokens adicionales, usando como entrada el token propuesto, el estado oculto asociado, el ultimo token emitido y caracteristicas proporcionadas por el objetivo. El objetivo verifica la cadena completa y solo los tokens aceptados y su propia salida entran en el historial confirmado.

El autor no documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO al borrador. Tampoco se detalla la arquitectura interna del borrador mas alla de su funcion como modelo de prediccion especulativa. La innovacion tecnica destacable es la integracion con la tabla de n-gramas BF16 y con el bloque MTP nativo, lo que permite mantener el archivo objetivo y la tabla existentes sin reentrenamiento. El modelo esta etiquetado con `inference: false`, lo que indica que no se distribuye para inferencia generativa autonoma sino como componente del motor.

## Capacidades

- Generacion de texto: no aplica de forma autonoma; el borrador no puede generar texto por si solo y requiere el modelo objetivo Qwen4-35B-A3B.
- Razonamiento y codigo: hereda la calidad del modelo objetivo, pero el borrador solo acelera la decodificacion; no anade capacidades nuevas.
- Decodificacion especulativa: propone hasta siete tokens por ronda (incluido el primero) mediante `--spec dmtp`.
- Integracion con MTP nativo: alternativa `--spec mtp --draft-tokens 2` como linea base; `--spec none` desactiva el borrador.
- Soporte de tabla de n-gramas: puede combinarse con la tabla BF16 de n-gramas del mismo autor.
- Concurrencia limitada: hasta 8 slots, con degradacion progresiva de la longitud de borrador segun el numero de peticiones activas.
- Entrada de texto en una sola GPU, sin Vision, sin adaptadores de bucle y sin copy drafting.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y modo thinking: no documentados para este artefacto.

## Casos de uso

- Aceleracion de inferencia en produccion con Qwen4-35B-A3B: cargar el borrador junto al objetivo con `--spec dmtp --draft-model` para reducir la latencia de decodificacion en cargas de un solo slot, donde el borrador de siete tokens puede amortizar su coste computacional.
- Generacion de JSON estructurado: el autor recomienda DMTP en continuaciones predecibles como JSON estructurado, donde la tasa de aceptacion del objetivo es alta y el borrador de siete tokens aporta ganancias claras.
- Traduccion de textos largos: en traducciones largas y predecibles, el borrador de siete tokens puede mantener una tasa de aceptacion suficiente para compensar el coste adicional frente al MTP nativo de dos tokens.
- Servicio con concurrencia moderada: con dos peticiones activas, el motor asigna hasta tres borradores por peticion, lo que permite servir cargas ligeras manteniendo aceleracion parcial.
- Despliegue en una sola GPU con contexto largo: el borrador consume 684,5 MiB de pesos y 80 MiB de KV por secuencia a 32.768 posiciones, lo que permite operar con contexto de hasta 262.144 posiciones si la memoria disponible lo permite.
- Evaluacion comparativa de modos de decodificacion: el autor recomienda comparar `--spec dmtp`, `--spec mtp` y `--spec none` sobre los propios prompts para decidir el modo optimo segun la carga.
- Integracion en pipelines de NInfer-all: usar la imagen Docker `ghcr.io/iamwavecut/ninfer-all` o los releases de GitHub para desplegar el servidor `ninfer-serve` con el borrador y la tabla de n-gramas.

## Benchmarks y rendimiento

El autor menciona mediciones realizadas en Linux, GeForce RTX 4090 de 24 GB a 450 W, CUDA 12.9.2, con perfil de dispositivo calibrado, un servidor caliente por modo, decodificacion greedy, dos borradores MTP nativos o siete borradores DMTP. Sin embargo, la informacion proporcionada se corta antes de publicar los numeros concretos de esas mediciones.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: 684,5 MiB de pesos en BF16, mas 80 MiB de KV por secuencia a 32.768 posiciones, mas snapshots y workspace. La VRAM total depende del modelo objetivo Qwen4-35B-A3B, que en cuantizacion UD-IQ4_XS ocupa el grueso del presupuesto.
- GPU recomendadas: el autor valida en GeForce RTX 4090 de 24 GB a 450 W con CUDA 12.9.2. No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, el borrador cabe holgadamente en cualquier GPU de consumo; el limite real lo marca el modelo objetivo.
- Opciones de despliegue: exclusivamente NInfer-all, fork de NInfer mantenido por el autor. Se puede instalar desde los releases de GitHub (`https://github.com/iamwavecut/ninfer-all`) o usar la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no soporta este artefacto. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que las mediciones existen pero el texto se corta antes de mostrarlas.
- Configuracion de ejemplo del autor: `ninfer-serve` con `--max-context 8192 --max-concurrency 1 --prefill-chunk 512 --kv-dtype int8`, un slot de peticion y una GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DMTP-NInfer-v3 | Borrador especulativo DMTP | No disponible (684,5 MiB BF16) | Hasta 262.144 posiciones | Apache 2.0 | Solo NInfer-all |
| Qwen4-35B-A3B (objetivo) | MoE generativo | 35B totales / 3B activos | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Piggy12/Qwen4-35B-A3B-dmtp | Modelo base del borrador | No disponible | No disponible | No disponible | Hugging Face |
| MTP nativo del objetivo | Borrador integrado | Incluido en el objetivo | Igual que el objetivo | Apache 2.0 (objetivo) | NInfer-all |

La comparativa se limita a las piezas del mismo ecosistema porque la informacion disponible no describe modelos borrador equivalentes de otros autores. El borrador DMTP se diferencia del MTP nativo en que propone hasta siete tokens por ronda frente a los dos del MTP nativo, a cambio de un coste computacional adicional que solo se amortiza si el objetivo acepta suficientes tokens.

## Limitaciones y advertencias

- No es un modelo autonomo: el borrador no puede generar texto por si solo y requiere Qwen4-35B-A3B como objetivo.
- Compatibilidad restringida: solo funciona en NInfer-all, fork de NInfer mantenido por el autor. El NInfer upstream no lo soporta.
- Formato propietario: los pesos estan en `.ninfer`, no en safetensors ni GGUF, lo que impide usarlos con vLLM, llama.cpp, Ollama o TGI.
- Concurrencia limitada: con tres o cuatro peticiones activas solo se obtiene el token MTP; con cinco o mas, el motor decodifica de forma normal sin aceleracion.
- Coste no siempre amortizable: el autor advierte que un borrador largo solo compensa si el objetivo acepta suficientes tokens; recomienda comparar DMTP frente a MTP nativo en los propios prompts.
- Sin Vision, sin adaptadores de bucle y sin copy drafting en la configuracion soportada.
- Entrada solo de texto en una GPU.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: heredado del modelo objetivo; el borrador no introduce contenido nuevo en el historial confirmado porque solo los tokens aceptados y la salida del objetivo entran en el historial.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Sostenibilidad del proyecto: el autor solicita patrocinadores a largo plazo para costear las GPU de NInfer-all, lo que supone un riesgo de continuidad para el mantenimiento del motor.
- Fecha de creacion y actualizacion: 13 y 17 de diciembre de 2026, respectivamente; el modelo es reciente y con pocas descargas (592) y likes (2), por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-DMTP-NInfer-v3
- Modelo base: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado UD-IQ4_XS con bloque MTP: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
- Paper referenciado en los tags: arxiv:2611.37561
