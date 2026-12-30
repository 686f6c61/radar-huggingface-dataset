# Xylolabs/Raon-1-nano-Tenstorrent-Tensix

## Resumen
Raon-1-nano-Tenstorrent-Tensix es una cuantización del modelo base Raon-1-nano de KRAFTON, publicada por Xylolabs y orientada específicamente a aceleradores Tenstorrent con núcleos Tensix (Wormhole y Blackhole). El artefacto no es un modelo nuevo: es una reempaquetadura de los pesos de Raon-1-nano en formato block-floating-point BFP8 (`bfloat8_b`) y en tiles Tensix, de modo que el modelo pueda ejecutarse sobre la pila `tt-metal`/`ttnn` en lugar de sobre GPUs convencionales.

La ficha del repositorio describe un único directorio, `bfp8-packed/`, de 5,66 GB empaquetados, que cuantiza las capas MLP, la atención delta, y la MLA con gating (excepto `kv_b_proj`), junto con la entrada de cada capa y la cabeza LM en `bfloat8_b`; el resto de tensores se mantiene en `bf16`. La cuantización reportada alcanza una divergencia media de KL frente al checkpoint BF16 del modelo base de 0,0019, un valor bajo que indica pérdida limitada de fidelidad respecto al original.

Es relevante para el ecosistema de IA open source por su nicho: permite llevar un modelo de texto coreano-inglés a hardware Tenstorrent sin operaciones de conversión manual, y publica el código de desempaquetado en abierto (`tensix-bfp-gptq`). El repositorio tiene un uso muy bajo (7 descargas, 0 likes) y un estado de madurez explícitamente temprano: según la propia model card, hasta la fecha el modelo completo solo se ha ejecutado en el simulador de Blackhole, sin comando de ejecución publicado todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador derivado de Raon-1-nano (MLA con gating, atención delta, MLP); cuantización BFP8 en tiles Tensix |
| Parametros totales | no disponible (heredados del modelo base KRAFTON/Raon-1-nano; no se indica cifra en la informacion disponible) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible (no especificada para el modelo base en la informacion disponible) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`, block-floating-point) en MLP, delta-attention, gated MLA (excepto `kv_b_proj`), per-layer-input y LM head; resto en `bf16`; almacenado como Tensix tiles (`tensix_pack.json`, `quant4.json`) |
| Idiomas soportados | Coreano (`ko`) e inglés (`en`) |
| Licencia | Apache 2.0 (los cambios respecto al modelo base se documentan en `NOTICE`) |
| Formato de pesos | `safetensors` y paquetes Tensix (BFP8) con desempaquetado a `bf16` mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento
Se trata de una cuantización del modelo base KRAFTON/Raon-1-nano (revisión `fcf2d1d`), no de un modelo entrenado desde cero. La información disponible describe partes de la arquitectura del base: MLA gated (atención multi-head latente con gating), atención delta (delta-attention) y capas MLP; la cuantización se aplica a esos bloques y deja fuera `kv_b_proj`, manteniendo en `bf16` los tensores no cuantizados. El artefacto se distribuye como `bfp8-packed/`, un conjunto de tiles Tensix propios de TT-NN, más un desglose sin empaquetar en formato BFP8.

Sobre el entrenamiento del modelo base no hay información en esta búsqueda: no se indican número de tokens, composición del dataset, ni si hubo RLHF o DPO. En cuanto a la técnica de cuantización, el punto destacado es el formato block-floating-point `bfloat8_b` aplicado con tiles Tensix, que permite cargar directamente los pesos en `ttnn` y deshacer el empaquetado a `bf16` con `tensix_bfp.packed` (del repositorio `tensix-bfp-gptq`) para usarlo con Transformers 5.22.1 o posterior. La model card reporta un error de cuantización de 0,0019 de KL media frente a BF16 y advierte de que los valores empaquetados son idénticos a los del grid desempaquetado salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades
- Generación de texto en coreano e inglés en tareas generales de lenguaje natural.
- Razonamiento y código: capacidades heredadas del modelo base, no cuantificadas en detalle en la ficha disponible.
- Atención de largo alcance y estructuras latentes (MLA gated, delta-attention) heredadas del modelo base.
- Ejecución sobre la pila Tenstorrent `tt-metal`/`ttnn` con tensores cuantizados BFP8 orientados a aceleradores Wormhole y Blackhole.
- Interoperabilidad con el ecosistema Transformers 5.22.1 o superior mediante desempaquetado a `bf16` (`trust_remote_code=True` para el archivo de modelado del base).
- Recomendación de uso con agentes codificadores para automatizar descarga y desempaquetado (instrucciones textuales en la model card).
- No se documenta soporte de tool calling, function calling, visión, audio, agentes multi-paso ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso
- Evaluación de hardware Tenstorrent en banco de pruebas: cargar el modelo en Wormhole o Blackhole (o en el simulador de Blackhole) para medir rendimiento y fidelidad de la cuantización frente al modelo base BF16, usando la KL media de 0,0019 como línea base de validación.
- Despliegue en entornos con aceleradores Tenstorrent sin GPUs NVIDIA: el repositorio ofrece pesos ya preparados en tiles Tensix y un script de desempaquetado, lo que reduce el trabajo de adaptación de formato para equipos que operan en hardware Tenstorrent.
- Inferencia multilingüe coreano-inglés en aplicaciones de generación de texto de cara al usuario, aprovechando que la cuantización preserva la fidelidad del modelo base con un error de KL muy bajo.
- Investigación sobre cuantización BFP8 para pilas no CUDA: el codebase `tensix-bfp-gptq` y los archivos `tensix_pack.json`/`quant4.json` sirven para validar metodologías de cuantización block-floating-point sobre otros modelos.
- Automatización de flujos de trabajo por agentes: la model card incluye una instrucción textual que un agente puede ejecutar para descargar el repositorio, desempaquetar a BF16 y seguir los pasos de inicio, útil en pipelines reproducibles.
- Integración en pruebas de regresión de CI con Transformers 5.22.1 o superior para verificar que los cambios en el modelado del base dedicado siguen funcionando tras actualizar el archivo de modelado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato numérico reportado es la divergencia media de KL frente al checkpoint BF16 del modelo base: 0,0019. No se han publicado cifras de peticiones, latencia ni throughput en GPU o acelerador.

## Requisitos de hardware
- Tamaño empaquetado: 5,66 GB (el directorio `bfp8-packed/`); suma un tamaño de repositorio de 5,7 GB, indicativo de un modelo del orden de pocos miles de millones de parámetros, sin cifra de parámetros publicada.
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole con núcleos Tensix; la pila de ejecución es `tt-metal`/`ttnn`.
- Estado de ejecución: la model card indica que el modelo completo solo se ha ejecutado en el simulador de Blackhole; no se publica aún un comando de ejecución para hardware real.
- Desempaquetado: se recomienda ejecutar `tensix_bfp.packed` en un entorno con Python y suficiente memoria para convertir el paquete de 5,66 GB a BF16; el desglose exacto de VRAM requerido no está disponible.
- Alternativa en GPU de consumo: no consta soporte de una ruta llama.cpp/Ollama/vLLM en la información; el desempaquetado a BF16 permite cargar el modelo con Transformers, pero el requisito de VRAM no se especifica. Se puede asumir que una GPU de 24 GB podría alojar el modelo en BF16, aunque ningún número está confirmado por el autor.
- Opciones de despliegue documentadas: `tensix-runner` (XylolabsInc/tensix-runner) y `tensix-bfp-gptq` para desempaquetar y volver a formatos BF16; no se documentan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Tenstorrent-Tensix | no disponible | no disponible | BFP8 Tensix tiles + BF16 para el resto | Apache 2.0 | Hugging Face, 7 descargas |
| KRAFTON/Raon-1-nano | no disponible | no disponible | BF16 de referencia | Apache 2.0 (heredada) | Hugging Face, base del anterior |
| Otros modelos Tenstorrent para Tensix | no disponible | no disponible | BFP8/BFP4 según el caso | varía | no disponible en esta búsqueda |

No se dispone de datos de modelos comparables de la misma categoría (mismo tamaño y tarea) en la información proporcionada.

## Limitaciones y advertencias
- Es un artefacto de cuantización y portabilidad, no un modelo nuevo ni afinado; sus capacidades son las del base Raon-1-nano y no hay evaluación independiente de las mismas en la información disponible.
- El autor advierte de que el modelo completo solo se ha ejecutado en el simulador de Blackhole; no hay ejecución verificada en Wormhole o Blackhole real, ni comando de ejecución publicado.
- La carga con Transformers 5.22.1 o superior requiere `trust_remote_code=True`, lo que ejecuta el archivo de modelado del modelo base; la model card recomienda revisar el código antes de confiar en él.
- La cuantización BFP8 introduce una divergencia medible respecto al BF16 (KL media 0,0019); pueden aparecer errores de precisión en tareas sensibles, no medidos en la ficha.
- El paquete de pesos no incluye `kv_b_proj` en la cuantización, que queda en BF16, por lo que no todos los bloques comparten el mismo formato.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al base se documentan en `NOTICE` y hay que respetar las marcas registradas de Tenstorrent (el proyecto es independiente y no está afiliado a Tenstorrent Inc.).
- El ecosistema de referencia es reducido (7 descargas, 0 likes) y el soporte de la pila `tt-metal`/`ttnn` puede cambiar entre versiones.
- Idiomas soportados: solo coreano e inglés; no hay evidencia de cobertura de castellano.
- No hay información sobre sesgos, alucinaciones, ni límites de contexto del modelo base en esta búsqueda.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-nano-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Recursos gráficos de referencia: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
