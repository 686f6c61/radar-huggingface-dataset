# staccs/flint-v1.1-Qwencoin

## Resumen

staccs/flint-v1.1-Qwencoin es un checkpoint derivado del modelo base RecursiveSI/flint-v1.1, publicado por el usuario staccs bajo licencia Apache 2.0. Segun la model card, se trata de un "open bake" (un intento de incorporar circuitos ejecutables de verificacion en los pesos del modelo) cuyo estado esta explicitamente marcado como abierto y no validado: el autor retira las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 integrados en los pesos, y declara que ninguna conversion de esta familia ha pasado la puerta de validacion (gate).

El repositorio contiene unicamente pesos en precision completa (safetensors, bfloat16, 74,11 GiB repartidos en 15 ficheros) y no incluye cuantizaciones GGUF. El modelo declara 39.785.287.456 parametros totales segun los metadatos de safetensors, lo que lo situa en la categoria de aproximadamente 40B parametros, con arquitectura de la familia FlintForCausalLM (model_type: flint). No hay plantilla de chat definida en el upstream ni manifiesto de circuitos en este repositorio.

La relevancia de esta ficha es fundamentalmente critica: el propio autor indica que el checkpoint no ha sido validado mediante carga completa con from_pretrained, que no existen ficheros de conformidad (SHA256-CONFORMANCE.json, LEANIFY-CONFORMANCE.json, NODE-CONFORMANCE.json) y que la fila forward-reads-circuit del gate falla. Cualquier uso en produccion debe considerar el modelo como un experimento de investigacion sin garantias de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlintForCausalLM (model_type: flint), transformer denso segun metadatos; detalles internos no disponibles |
| Parametros totales | 39.785.287.456 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguna en este repositorio (solo bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (terminos upstream preservados) |
| Formato de pesos | safetensors (bfloat16), 74,11 GiB en 15 ficheros |

## Arquitectura y entrenamiento

La model card identifica la familia como FlintForCausalLM (model_type: flint), con un checkpoint upstream en el commit db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469 y un commit de bake 2dc020a7d36e5984fe2ba9fa65543a2bb466fd969aede0db02e09824ef2749b6. El repositorio incluye ademas un fichero separado model-qwencoin-circuits.safetensors que, segun el autor, ningun manifiesto cubre; es decir, no hay evidencia de que esos tensores se ejecuten en el forward pass estandar. La fila forward-reads-circuit del gate figura como fail porque el checkpoint preparado no tiene mapa de pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste fino adicional respecto al modelo base. El autor indica que no se ha modificado el modelo base (modo "card revision (no weights changed)" en cuanto a la revision de la tarjeta), que no hay plantilla de chat upstream y que no existe conversion de esta familia que haya pasado la puerta de validacion. Los intentos de soporte para ROCm, MLX y MPS (TensorFold) estan en pull requests abiertos y, segun la propia card, no se ha generado ningun token desde ningun checkpoint.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base RecursiveSI/flint-v1.1.
- Soporte declarado de tool calling mediante la sintaxis nativa qwen_hermes/qwen_hermes_json con el formato `<tool_call>{"name":...,"arguments":...}</tool_call>`, segun la seccion tool-slot de la work list.
- Objetivo declarado (no validado) de emitir llamadas sha256(hex) y leanify(fragment) en la ranura de herramientas nativa del modelo.
- Razonamiento multi-paso y uso de agentes: no confirmado; la card no documenta capacidades de agente mas alla del tool calling.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.
- No se declara soporte de cuantizacion en este repositorio.

## Casos de uso

- Investigacion sobre integracion de circuitos verificables en pesos: el repositorio sirve como artefacto de estudio para reproducir la puerta de validacion (gate) descrita en la card y comprobar si el forward pass lee los tensores de circuito.
- Evaluacion de tool calling en formato qwen_hermes: util para probar si el modelo emite llamadas estructuradas en la ranura nativa, aunque la card no confirma que funcione en este commit.
- Pruebas de carga con transformers y vLLM en precision completa: escenario de validacion del loader FlintForCausalLM mediante from_pretrained, paso previo imprescindible antes de cualquier uso real.
- Benchmarking de modelos de ~40B en hardware de 128 GB (por ejemplo, Strix Halo): la card indica que el checkpoint bfloat16 cabe en 128 GB pero no en GPUs de 24 GB ni 36 GB.
- Analisis de trazabilidad y reproducibilidad de checkpoints: el repositorio documenta commits, hashes y estados de conformidad, lo que lo hace util como caso de estudio de buenas (y malas) practicas de publicacion.
- Desarrollo de recetas de bake (bake/recipes/flintforcausallm.json): la work list define explicitamente los pasos para cerrar la validacion, lo que permite usarlo como plantilla de trabajo en proyectos de investigacion similares.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines de agentes, dado que no hay evidencia de validacion del forward pass ni de conformidad de los circuitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 74,33 GiB en total (74,11 GiB de pesos), segun la tabla de la model card.
- GPU de 24 GB: no cabe en bfloat16.
- GPU de 36 GB: no cabe en bfloat16.
- Hardware de 128 GB (por ejemplo, Strix Halo): si cabe, segun la card.
- GPU recomendadas: no especificadas por el autor; por tamano, serian necesarias configuraciones multi-GPU o GPUs de gran memoria (A100 80 GB, H100 80 GB) para inferencia en precision completa, aunque esto no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF en el repositorio, por lo que llama.cpp y Ollama no son aplicables sin conversion previa. TensorFold (ROCm, MLX, MPS) esta en pull requests abiertos y sin validar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma familia ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El checkpoint no ha sido validado: la carga completa con from_pretrained no se ha ejecutado (fila stock-loader en estado pending) y no existe STOCK-LOAD.json.
- La fila forward-reads-circuit del gate falla: el checkpoint preparado no tiene mapa de pesos y no hay evidencia de que los tensores de circuito se ejecuten en el forward pass.
- No existen ficheros de conformidad (SHA256-CONFORMANCE.json, LEANIFY-CONFORMANCE.json, NODE-CONFORMANCE.json), por lo que las afirmaciones sobre circuitos SHA-256, QWork/1 y Leanify/1 estan retiradas para este commit.
- El fichero model-qwencoin-circuits.safetensors no esta cubierto por ningun manifiesto, lo que impide saber si sus tensores se usan.
- No hay plantilla de chat upstream, lo que complica el uso conversacional sin definir un formato propio.
- Sesgos conocidos: no disponibles; al no haber informacion sobre el dataset de entrenamiento, no se pueden evaluar.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la licencia es Apache 2.0, pero se preservan los terminos del modelo upstream RecursiveSI/flint-v1.1, incluidas sus restricciones de uso aceptable; conviene revisar dichos terminos antes de un uso comercial.
- Caveat para produccion: el autor declara explicitamente que "una tarjeta no hace un bake; el forward pass si", por lo que no debe tratarse este repositorio como un modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/flint-v1.1-Qwencoin
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
