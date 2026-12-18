# staccs/Qwen4-35B-A3B-FP8-Qwencoin

## Resumen
`staccs/Qwen4-35B-A3B-FP8-Qwencoin` es una revision experimental publicada por el usuario `staccs` sobre el modelo base `Qwen/Qwen4-35B-A3B-FP8`, un modelo MoE multimodal de la familia Qwen4 con 56.823.261.843 parametros totales en pesos (metadatos del Hub) y una arquitectura identificada como `qwen4_moe` (`Qwen4MoeForConditionalGeneration`). La model card describe el repositorio como un "open bake" en estado abierto: un intento de incorporar tensores adicionales (denominados circuitos sha256, QWork/1 y Leanify/1) sobre el checkpoint cuantizado en FP8 del modelo base.

El propio autor retira explicitamente las afirmaciones de versiones anteriores (supuestos circuitos ya presentes en los pesos) y declara que la construccion no ha superado ninguna de las puertas de validacion: no existe manifiesto `qwencoin-circuits.json`, no hay mapa de pesos que cubra el archivo `model-qwencoin-circuits.safetensors`, y la fila `forward-reads-circuit` figura como fallida. En la practica, el repositorio es una instantanea cuantizada en FP8 (E4M3) del modelo base, sin chat template propio, sin GGUF y sin evidencia de que los tensores de circuito se ejecuten en el forward pass.

Su relevancia es limitada como modelo de produccion, pero resulta ilustrativa como caso de estudio sobre trazabilidad, verificacion de artefactos y buenas practicas de publicacion en el Hub: el autor documenta de forma inusualmente explicita que un README no constituye una bake valida y que solo el forward pass puede acreditarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (`qwen4_moe`, clase `Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la denominacion "35B-A3B" sugiere ~35B activos de un total mayor, dato no confirmado en la informacion disponible |
| Parametros activos | No disponible (la nomenclatura A3B apunta a ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8), 56,03 GiB en 33 archivos; tamano total del repo 63,2 GB |
| Pipeline | `image-text-to-text` |
| Modelo base | `Qwen/Qwen4-35B-A3B-FP8` (commit upstream `96ea0a8503cae69ab63ba4710bce595e50d2998e`) |
| Chat template | Ninguna (no detectada upstream) |
| Descargas / likes | 119 descargas, 0 likes |

## Arquitectura y entrenamiento
La arquitectura declarada es `Qwen4MoeForConditionalGeneration` con `model_type: qwen4_moe`, es decir, un transformer con capas de mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto, coherente con el pipeline `image-text-to-text`. El repositorio no aporta detalles sobre numero de capas, dimension de atencion, numero de expertos, funcion de enrutamiento ni longitud de contexto; todos esos datos figuran como no disponibles.

No se ha realizado ningun entrenamiento adicional verificable en este repositorio. La model card indica que la revision es de tipo "card revision (no weights changed)" y que la construccion de circuitos no ha superado la puerta de validacion ("Construction: none: no conversion of this family has passed the gate"). El autor enumera como trabajo pendiente la ubicacion de los tensores de circuito en una ruta residual compartida no enrutada (dado que un router aprendido de MoE no puede alojar el circuito), la cobertura de los tres componentes (sha256, QWork/1 y Leanify/1), el cableado en el slot nativo de herramientas del modelo y la preservacion de la exactitud bit a bit frente a la cuantizacion. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas del modelo base.

## Capacidades
- Generacion de texto e inferencia multimodal imagen-texto, segun el pipeline declarado (`image-text-to-text`).
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen4, aunque no documentadas en este repositorio.
- Tool calling / function calling: la model card menciona un "tool slot" nativo de la familia, pero senala que no se ha detectado chat template ni slot de herramientas upstream; no hay evidencia de que funcione en esta revision.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Soporte multilingue: no disponible.
- Capacidades especiales (modo thinking, vision, audio): vision inferida por el pipeline; el resto no disponible.
- Circuitos sha256 y Leanify/1: declarados como objetivo del bake, no operativos (fila `forward-reads-circuit` en estado fail).

## Casos de uso
- Evaluacion de artefactos de cuantizacion FP8: el repositorio sirve para inspeccionar como se distribuye un checkpoint MoE multimodal de ~56 GiB en 33 shards safetensors y que implicaciones tiene para el despliegue en nodos de 128 GB.
- Auditoria de trazabilidad en el Hub: util como ejemplo de model card con puertas de conformidad explicitas (STOCK-LOAD.json, SHA256-CONFORMANCE.json, LEANIFY-CONFORMANCE.json) y de por que un README no acredita un forward pass.
- Pruebas de carga con transformers o vLLM: el autor indica que el checkpoint safetensors esta pensado para cargarse con transformers/vLLM, por lo que puede emplearse para validar el loader de la familia `qwen4_moe` en entornos de laboratorio.
- Experimentos de verificacion criptografica integrada en modelos: el diseno propuesto (emitir sha256(hex) y leanify(fragment) en el slot de herramientas y devolver la traza en el mismo `generate()`) es un caso de estudio para investigacion sobre modelos con kernels deterministas.
- Docencia y formacion en ingenieria de modelos: la lista de trabajo abierta (cuantizacion de tensores enteros, preservacion de nombres y dtypes upstream, conformidad por vectores fijos) es material didactico sobre verificacion de checkpoints.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines de agentes: no hay chat template, no hay evidencia de conformidad y el propio autor desaconseja tratar el modelo como utilizable hasta que la puerta este en verde.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica; unicamente documenta el estado de las puertas de conformidad internas (`stock-loader` pending, `base-identity` pending, `forward-reads-circuit` fail, `sha256-trace` pending, `leanify-trace` pending, `node-invariant` pending, `card` pass).

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos FP8 ocupan 56,03 GiB (56,19 GiB totales con metadatos), por lo que se necesita al menos ~64 GB de memoria de GPU para cargar el checkpoint completo sin offload.
- GPU recomendadas: GPU de 80 GB (A100 80GB, H100 80GB) o nodos con 128 GB de memoria unificada como AMD Strix Halo, unico perfil que la model card marca como compatible ("128 GB Strix Halo: yes").
- GPU de consumo: no cabe en 24 GB ni en 36 GB segun la tabla del autor; no hay GGUF cuantizado en el repositorio que permita reducir el requisito.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF en el repo, por lo que llama.cpp y Ollama no son aplicables sin conversion previa. Los loaders para ROCm, MLX y MPS (TensorFold) estan en PRs abiertos y, segun el autor, no se ha generado ningun token desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| `staccs/Qwen4-35B-A3B-FP8-Qwencoin` | 56,82B (metadatos) | No disponible | Safetensors FP8, 56,03 GiB | Apache 2.0 | Bake abierta, sin conformidad |
| `Qwen/Qwen4-35B-A3B-FP8` (base) | No disponible en la informacion | No disponible | Safetensors FP8 | Apache 2.0 | Checkpoint upstream de referencia |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base, del que este repositorio es una revision de model card sin cambios de pesos verificados. No se dispone de datos de otros modelos MoE multimodales de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias
- Estado de validacion incompleto: la fila `forward-reads-circuit` figura como fail y las demas puertas estan pendientes; el autor retira explicitamente las afirmaciones de versiones anteriores sobre circuitos presentes en los pesos.
- Artefacto huerfano: el repositorio incluye `model-qwencoin-circuits.safetensors` sin manifiesto `qwencoin-circuits.json` que lo cubra, por lo que su contenido no esta verificado.
- Sin chat template: no se ha detectado plantilla de conversacion upstream, lo que complica el uso conversacional y el tool calling.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni pruebas de conformidad publicadas.
- Sesgos e idiomas: no documentados; el campo de idiomas del Hub esta vacio.
- Cuantizacion y exactitud: el propio autor advierte de que cuantizar tensores de circuito (potencias de dos y enteros) en formatos de baja precision rompe la exactitud bit a bit, lo que afecta a cualquier uso que dependa de sha256 o Leanify.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de conformidad y de chat template desaconseja su despliegue en produccion.
- Contenido ajeno al modelo: la model card incluye promocion de una radio online (fullstacc.fun) y referencias a un juego de cartas homonimo en los resultados de busqueda; nada de ello tiene relacion tecnica con el checkpoint.
- No es un modelo de proposito general validado: el autor lo describe como una bake en curso, no como un modelo listo para uso.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-FP8-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido en la model card (sin relacion tecnica con el modelo): https://fullstacc.fun
- Resultados de busqueda sin relacion con el modelo (juego de cartas homonimo): https://boardgamegeek.com/boardgame/449465/staccs, https://sticcy.cc/products/staccs-card-game-3d-energy
