# Zapdev-Labs/GLM-5.4-DERISKED-Compact-GGUF

## Resumen

GLM-5.4-DERISKED-Compact-GGUF es la version cuantizada en formato GGUF del paquete compacto GLM-5.4-DERISKED-Compact, publicado por Zapdev-Labs el 24 de diciembre de 2026 y derivado a su vez de GLM-5.4-DERISKED de Blackfrost Research. Se trata de un modelo de lenguaje solo texto basado en la arquitectura GLM Loop Transformer (un transformer con capas recurrentes en bucle), con 743.578.286.082 parametros en los metadatos del Hub, 78 capas fisicas y 256 expertos enrutados repartidos en 75 capas MoE dispersas con routing top-8 y un experto compartido por capa.

El paquete elimina la vision y la capa MTP del modelo original y redistribuye los pesos en 20 shards GGUF con dos esquemas de cuantizacion propios: GTQ2L (codigos de 2 bits de cuatro niveles con escala logaritmica de un byte) y Dynamic IQ (seleccion guiada por calibracion de formatos GGML IQ por matriz de experto). La variante de referencia GTQ2L ocupa 199,29 GB y alcanza una perplejidad de 4,1623 en WikiText-2, frente a 4,1583 del paquete Compact en safetensors y 1,8753 del original MXFP8.

Su relevancia practica es limitada pero muy especifica: no funciona con llama.cpp estandar ni con Ollama, y requiere aplicar dos parches a un fork concreto de llama.cpp con el layout GLM Loop parcheado. Es, por tanto, un artefacto experimental de evaluacion y compresion de modelos MoE de gran tamano, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM Loop Transformer (transformer MoE con capas ejecutadas en bucle), solo texto |
| Parametros totales | 743.578.286.082 (metadatos del Hub) |
| Parametros activos | no disponible (routing top-8 sobre 256 expertos enrutados, mas un experto compartido por capa) |
| Longitud de contexto | no disponible en la informacion proporcionada (ejemplo de ejecucion con `-c 4096`) |
| Tipos de cuantizacion | GTQ2L (2 bits, 128 pesos por bloque, escala log de 1 byte, escalas FP16 por fila) y Dynamic IQ (formatos GGML IQ seleccionados por calibracion); variante de referencia solo GTQ2L |
| Idiomas soportados | en, zh |
| Licencia | glm-5.4-license (license: other) |
| Formato de pesos | GGUF dividido en 20 shards (variante GTQ2L); tamano del repo 199,3 GB |

## Arquitectura y entrenamiento

El modelo sigue el layout GLM Loop, que no es un transformer convencional capa a capa: consta de 26 capas de preludio, 28 capas que se ejecutan dos veces y 24 capas de coda, lo que da 78 capas fisicas totales. Dentro de esa estructura hay 75 capas MoE dispersas con 256 expertos enrutados, routing top-8 y un experto compartido por capa. Es un modelo solo texto; la model card indica explicitamente que la vision y la capa MTP (multi-token prediction) no estan incluidas en este paquete.

No se dispone de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otra fase de alineacion: esa informacion no aparece en la model card proporcionada. En cuanto a la cuantizacion, GTQ2L codifica cada bloque de 128 pesos con codigos de 2 bits de cuatro niveles y una escala logaritmica de un byte, conservando por separado escalas de referencia FP16 por fila; mantiene los codigos y escalas de los expertos enrutados del paquete Compact, deja las proyecciones Q/output de la atencion y los MLP densos/compartidos en 4 bits afines, y almacena las proyecciones K/V de la atencion en FP16. La variante Dynamic IQ calibra con 64 ventanas crudas de entrenamiento de WikiText-2 y fija atencion, proyecciones densas/compartidas, embeddings, head y tensores de rotacion/referencia. Ambas son variantes propias de Zapdev Labs, no builds oficiales de Unsloth.

## Capacidades

- Generacion de texto conversacional en ingles y chino (`pipeline_tag: text-generation`, tag `conversational`).
- Modelado de lenguaje y evaluacion de perplejidad sobre muestras de WikiText-2 (el unico uso medido y documentado).
- Razonamiento mediante arquitectura MoE con routing top-8 y capacidad representacional de 743,6 mil millones de parametros totales, aunque sin benchmarks publicados que lo respalden.
- No incluye vision: la model card confirma que vision y MTP han sido eliminados del paquete.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas a en y zh segun los metadatos.
- Modo thinking: no disponible (no documentado).

## Casos de uso

- Validacion de pipelines de cuantizacion: comprobar que un fork parcheado de llama.cpp carga correctamente el layout GLM Loop con 20 shards y reproduce la perplejidad documentada de 4,1623 antes de adoptar el esquema GTQ2L en otros modelos.
- Investigacion sobre compresion extrema de MoE: medir el coste real de codigos de 2 bits de cuatro niveles frente al paquete Compact en safetensors (4,1623 frente a 4,1583 de perplejidad, una diferencia de 0,004 puntos) para justificar la eleccion de estandar de cuantizacion.
- Diseno de evaluadores GPU con streaming de capas: el evaluador FP32 en L40 con layer-streaming permite procesar 20 shards de 199,29 GB sin cargar el modelo completo en memoria, util como referencia de arquitectura.
- Reproduccion academica de perplejidades: la configuracion documentada (32 ventanas de 512 tokens, 8.160 predicciones puntuadas en posiciones 256-510) sirve como protocolo reproducible con `eval.json` y `SHA256SUMS` verificables por shard.
- Generacion de texto en ingles y chino tras integracion: es viable una vez compilado el binario parcheado con `-ngl 0 -c 4096`, por ejemplo como banco de pruebas interno de respuesta conversacional en entornos de investigacion aislados.
- Comparacion de licencias y trazabilidad de modelos derivados: el paquete enlaza cada eslabon de la cadena (Blackfrost Research, Zapdev Labs Compact, Zapdev Labs GGUF) y su licencia upstream, util para auditoria de artefactos generados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2, fuente MXFP8 DERISKED | 1,8753 |
| Perplejidad WikiText-2, paquete Compact (safetensors) | 4,1583 |
| Perplejidad WikiText-2, GTQ2L (GGUF de referencia) | 4,1623 |
| Metodologia | 32 ventanas x 512 tokens del split de test crudo, posiciones 256-510 predicen tokens 257-511, 8.160 predicciones puntuadas |
| Hardware de evaluacion | NVIDIA L40, pase forward FP32 sobre los tensores divididos reales |

La model card advierte que estos valores miden perplejidad de modelado de lenguaje sobre esta muestra concreta y no calidad de chat, programacion ni seguimiento de instrucciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 199,29 GB en decimal para los 20 shards de GTQ2L, mas espacio adicional para descargas y estado de runtime; el repo completo ocupa 199,3 GB.
- VRAM: no disponible de forma directa; el modelo se evaluo en una NVIDIA L40 con un evaluador GPU separado por streaming de capas, lo que indica que no cabe completo en una GPU consumer.
- GPU recomendadas: no hay listado oficial; la unica hardware documentado es NVIDIA L40. Con 743,6 mil millones de parametros totales, el modelo excede cualquier configuración consumer para carga completa.
- Opciones de despliegue: solo llama.cpp forkeado y parcheado (fork `notforu777/llama.cpp` en el commit `24cc58d7fc4d439bc5a736f8c1813ef7aefece57`, con dos parches aplicados en orden). vLLM, TGI y Ollama no estan soportados; la model card descarta explicitamente la compatibilidad con llama.cpp estandar u Ollama.
- Latencia y throughput: no disponibles. La ejecucion de ejemplo usa `-ngl 0` y `-c 4096`, con una compilacion CPU (`-DGGML_CUDA=OFF`).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zapdev-Labs/GLM-5.4-DERISKED-Compact-GGUF | 743,6 mil millones | no disponible | 4,1623 (GTQ2L) | glm-5.4-license (other) | GGUF en 20 shards, runtime parcheado |
| Zapdev-Labs/GLM-5.4-DERISKED-Compact | no disponible | no disponible | 4,1583 | no especificada en la informacion | safetensors, paquete compacto |
| Blackfrost-Research/GLM-5.4-DERISKED | no disponible | no disponible | 1,8753 (MXFP8) | no especificada en la informacion | modelo upstream, incluye vision y MTP |

No hay informacion sobre otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un runtime modificado: dos parches aplicados en orden sobre un fork concreto de llama.cpp. Cualquier actualizacion o build estandar de llama.cpp, Ollama, vLLM o TGI fallara al cargar el layout.
- El primer shard es el punto de entrada del modelo, no un fichero independiente: hay que descargar los 20 shards de una misma variante y verificar `SHA256SUMS`.
- Las variantes Dynamic IQ (balanced y small) estaban todavia en pruebas en el momento de la informacion disponible; solo GTQ2L tiene `eval.json` y checksums publicados.
- Sin vision y sin capa MTP: el paquete no cubre tareas multimodales ni la decodificacion multi-token del modelo original.
- Limitacion idiomatica a ingles y chino; sin evidencia de rendimiento en castellano.
- La perplejidad de 4,1623 no es comparable con los benchmarks de chat o codigo: el propio autor advierte que no mide calidad conversacional ni instruct-following.
- Licencia `glm-5.4-license` (categorizada como `other`): hay que revisar los terminos del fichero LICENSE antes de cualquier uso comercial; la model card no detalla restricciones adicionales.
- Riesgo de alucinacion: inherente a un modelo base sin benchmarks de alineacion documentados; no se ha publicado informacion sobre fases de RLHF o DPO.
- El aviso de la model card sobre WikiText-2 (CC BY-SA) indica que no se redistribuye texto fuente del dataset, pero el uso de ventanas de calibracion (64 ventanas de entrenamiento) queda documentado solo para Dynamic IQ.
- Tamanos en GB decimales: hay que reservar margen adicional de disco para descargas y de memoria para el estado del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zapdev-Labs/GLM-5.4-DERISKED-Compact-GGUF
- Variante GTQ2L: https://huggingface.co/Zapdev-Labs/GLM-5.4-DERISKED-Compact-GGUF/tree/main/GTQ2L
- Evaluacion GTQ2L: https://huggingface.co/Zapdev-Labs/GLM-5.4-DERISKED-Compact-GGUF/blob/main/GTQ2L/eval.json
- Modelo base (paquete Compact): https://huggingface.co/Zapdev-Labs/GLM-5.4-DERISKED-Compact/tree/6ea397e32211cdb4c74ff353e5781e9ad8941c27
- Modelo upstream: https://huggingface.co/Blackfrost-Research/GLM-5.4-DERISKED
- Fork de llama.cpp con GLM Loop: https://github.com/notforu777/llama.cpp/tree/24cc58d7fc4d439bc5a736f8c1813ef7aefece57
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
