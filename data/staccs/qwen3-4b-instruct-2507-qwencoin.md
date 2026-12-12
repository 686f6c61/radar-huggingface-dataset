# staccs/Qwen3-4B-Instruct-2507-Qwencoin

## Resumen

Qwen3-4B-Instruct-2507-Qwencoin es un repositorio publicado por el usuario staccs sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 de Alibaba Qwen. Segun la propia model card, el autor retira las afirmaciones de versiones anteriores del repositorio (que hablaban de circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos) y deja el estado del proyecto como "bake abierto": no hay conversion validada, no hay manifiesto de circuitos y la puerta de verificacion esta en su mayoria en estado pendiente o fallido. El unico artefacto funcional declarado es una cuantizacion Q4_K_M para llama.cpp.

El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B), de la familia Qwen3ForCausalLM, con licencia Apache 2.0. El repositorio incluye pesos en safetensors en bfloat16 (7,49 GiB en tres ficheros) y una version GGUF Q4_K_M de 2,33 GiB. La model card indica explicitamente que no se ha modificado ningun peso respecto al modelo original ("card revision, no weights changed") y que la construccion de circuitos no ha superado la puerta de validacion.

La relevancia de este repositorio es limitada y fundamentalmente documental: sirve como ejemplo de publicacion fallida de un "bake" de circuitos sobre un modelo abierto, no como un modelo nuevo con capacidades adicionales. Para uso practico, conviene acudir directamente al modelo base Qwen/Qwen3-4B-Instruct-2507.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3ForCausalLM (model_type: qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); safetensors en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (terminos upstream preservados) |
| Formato de pesos | safetensors (bfloat16, 7,49 GiB en 3 ficheros); GGUF Q4_K_M (2,33 GiB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3ForCausalLM, un transformer decoder-only denso de aproximadamente 4B parametros. La model card del repositorio derivado no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; esa informacion deberia consultarse en la model card de Qwen/Qwen3-4B-Instruct-2507.

El repositorio de staccs no ha modificado los pesos del modelo base. Segun la propia tabla de estado, la construccion es "none: no conversion of this family has passed the gate" y el modo es "card revision (no weights changed)". El autor describe un trabajo pendiente (work list) para incrustar circuitos ejecutables de SHA-256, QWork/1 y Leanify/1, pero ninguna de esas piezas esta validada: la fila `forward-reads-circuit` figura como "fail" y las filas de conformidad (`sha256-trace`, `leanify-trace`, `node-invariant`) estan pendientes por ausencia de los ficheros JSON de conformidad. El repositorio incluye ademas un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre.

## Capacidades

Las capacidades efectivas son las del modelo base Qwen3-4B-Instruct-2507, ya que los pesos no se han alterado:

- Generacion de texto conversacional en modo instruct.
- Razonamiento y respuesta a instrucciones en multiples turnos.
- Generacion de codigo y matematicas (capacidades propias del modelo base Qwen3).
- Soporte de tool calling segun la sintaxis nativa de Qwen (qwen_hermes / qwen_hermes_json), aunque la model card indica que el "tool-slot" para las funciones de circuito esta pendiente.
- Capacidades multilingues: no detalladas en la informacion proporcionada.
- No incluye vision ni audio segun la informacion disponible.
- No incluye modo thinking especifico declarado en este repositorio; las etiquetas think, si existen, corresponden al modelo base y no se documentan aqui.

## Casos de uso

- Evaluacion del modelo base en local: usar la cuantizacion Q4_K_M (2,33 GiB) con llama.cpp para probar Qwen3-4B-Instruct-2507 en hardware modesto, ya que el repositorio solo reempaqueta el modelo original.
- Prototipado de asistentes conversacionales: el modelo base es adecuado para dialogos multi-turno en entornos de desarrollo, con la ventaja de que la licencia Apache 2.0 permite uso comercial.
- Generacion de codigo en pipelines de desarrollo: el modelo base Qwen3-4B-Instruct-2507 esta orientado a tareas de codigo; se puede integrar via transformers o llama.cpp en herramientas de autocompletado o revision.
- Despliegue en GPU de consumo: la cuantizacion Q4_K_M cabe en GPUs de 24 GB y en configuraciones de 36 GB y 128 GB (Strix Halo) segun la tabla del autor, lo que permite ejecucion local sin servidores dedicados.
- Estudio de publicaciones de "bakes" y circuitos: el repositorio sirve como caso documental de un intento de incrustar circuitos verificables en un modelo abierto, util para investigadores interesados en verificacion de pesos y conformidad.
- Pruebas de integracion con llama.cpp en distintas plataformas: la model card indica compatibilidad con builds HIP, Vulkan y Metal, lo que permite validar el modelo en hardware AMD, Intel y Apple.
- Base para experimentos de tool calling: aunque el slot de herramientas para circuitos esta pendiente, el modelo base soporta la sintaxis de tool calling de Qwen y puede usarse para probar agentes simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio derivado no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; para datos de rendimiento del modelo base debe consultarse la model card de Qwen/Qwen3-4B-Instruct-2507.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 2,33 GiB de pesos y 3,45 GiB totales segun la tabla del autor; safetensors en bfloat16 ocupa 7,49 GiB en tres ficheros.
- GPU recomendadas: el autor indica compatibilidad con configuraciones de 24 GB, 36 GB y 128 GB (Strix Halo). No se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: si, la cuantizacion Q4_K_M cabe en GPUs de 24 GB (por ejemplo, RTX 3090 o RTX 4090) y en configuraciones inferiores con margen.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), transformers con safetensors, y text-generation-inference segun los tags del repositorio. TensorFold (ROCm, MLX, MPS) esta en desarrollo con PRs abiertos y sin tokens generados aun.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3-4B-Instruct-2507-Qwencoin | 4.022.468.096 | no disponible | Apache 2.0 | Hugging Face, GGUF Q4_K_M | Repositorio derivado sin pesos modificados; estado de bake pendiente |
| Qwen/Qwen3-4B-Instruct-2507 | aproximadamente 4B | no disponible | Apache 2.0 | Hugging Face, modelo base oficial | Modelo original; referencia para benchmarks y uso en produccion |
| Otros modelos de 4B de la familia Qwen3 | no disponible | no disponible | Apache 2.0 | Hugging Face | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada; la comparativa se limita al modelo base y a la variante derivada.

## Limitaciones y advertencias

- El repositorio no modifica los pesos del modelo base; cualquier capacidad atribuida a "circuitos" (SHA-256, QWork/1, Leanify/1) no esta validada y la propia model card la declara pendiente o fallida.
- La fila `forward-reads-circuit` figura como "fail": no hay evidencia de que el checkpoint cargue tensores de circuito.
- Ausencia de ficheros de conformidad (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`), por lo que las filas correspondientes fallan cerradas.
- El fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto, lo que impide verificar su contenido.
- Riesgo de alucinacion: inherente al modelo base Qwen3-4B-Instruct-2507; no se documentan mitigaciones adicionales en este repositorio.
- Sesgos conocidos: no documentados en la informacion proporcionada; deben consultarse en la model card del modelo base.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero los terminos upstream deben preservarse; la model card indica que se preservan literalmente.
- Para produccion, se recomienda usar directamente Qwen/Qwen3-4B-Instruct-2507 en lugar de este repositorio derivado, dado que no aporta mejoras verificadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen3-4B-Instruct-2507-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
