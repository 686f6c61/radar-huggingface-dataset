# staccs/Lumine2-Qwencoin

## Resumen

Lumine2-Qwencoin es un "open bake" publicado por el usuario staccs sobre el modelo base LumineResearch/Lumine2. Se presenta como un checkpoint derivado orientado a tareas de agente generalista y agente de videojuegos, con capacidad multimodal de entrada imagen-texto y etiquetas que mencionan control por teclado y raton en tiempo real. El repositorio tiene 9.653.104.368 parametros segun los metadatos del Hub y un tamano de 22,4 GB, con pesos en safetensors en precision bfloat16 (17,98 GiB repartidos en 4 ficheros).

La propia model card es inusualmente critica con el artefacto: declara el estado de la "bake" como abierta y documenta que la puerta de validacion falla en varias filas (el config declara Qwen3_5ForConditionalGeneration mientras la receta nombra Qwen3_5ForCausalLM, y el checkpoint no tiene mapa de pesos para la supuesta circuiteria). Es decir, no hay evidencia publicada de que el modelo funcione como se anuncia. La relevancia practica es, por tanto, limitada: sirve como caso de estudio de un derivado no validado de un modelo multimodal de agente, no como un modelo listo para produccion.

La licencia declarada es Apache 2.0 y los idiomas soportados son ingles y chino. No hay plantilla de chat upstream ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (model_type: qwen3_5); la card menciona capas de atencion lineal Gated DeltaNet + SwiGLU |
| Parametros totales | 9.653.104.368 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo safetensors en bfloat16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), 17,98 GiB en 4 ficheros; tamano total del repo 22,4 GB |

## Arquitectura y entrenamiento

La familia declarada es Qwen3_5ForConditionalGeneration, con un config que apunta a `model_type: qwen3_5`. La model card describe un host Gated DeltaNet + SwiGLU en el que las capas extra de atencion lineal serian el "sitio ejecutable" donde supuestamente se alojaria la circuiteria anadida (componentes denominados sha256, QWork/1 y Leanify/1). No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se especifica la longitud de contexto ni el vocabulario.

No hay evidencia de que el ajuste se haya aplicado realmente: la tabla de puerta de validacion marca `stock-loader` como fail (incompatibilidad entre el config y la receta), `forward-reads-circuit` como fail (el checkpoint no tiene mapa de pesos y "una construccion que no produjo tensores no es una bake"), y deja en pending las comprobaciones de identidad base, trazas SHA-256, Leanify y Node. La card indica que no se ha cambiado ningun peso respecto a la revision de la card ("card revision (no weights changed)") y que no existe plantilla de chat upstream. En resumen: la arquitectura subyacente es la del modelo base Lumine2, pero las capacidades adicionales anunciadas no estan verificadas.

## Capacidades

- Generacion de texto conversacional multimodal (pipeline image-text-to-text).
- Etiquetas declaradas de agente de videojuegos y agente generalista, con control por teclado y raton en tiempo real.
- Soporte de tool calling segun la card: menciona la sintaxis nativa qwen_hermes/qwen35_xml con llamadas del tipo `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`, aunque el item `tool-slot` de la lista de trabajo esta abierto y no consta implementado.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan modos de razonamiento extendido, vision avanzada, audio ni otras capacidades especiales.
- Advertencia: las capacidades de "circuiteria" (sha256, QWork/1, Leanify/1) figuran como no probadas y la propia card las retira para este commit.

## Casos de uso

- Evaluacion de derivados no validados: el repositorio sirve para estudiar como se documenta una "bake" fallida y que comprobaciones (identidad de bytes base, mapa de pesos, conformidad SHA-256) son necesarias antes de publicar un checkpoint. Util para equipos de auditoria de modelos.
- Prototipado de agentes de videojuegos en laboratorio: las etiquetas de game-agent y keyboard-and-mouse sugieren uso en entornos simulados, pero al no haber evidencia de funcionamiento solo es adecuado para pruebas exploratorias con el modelo base Lumine2 como referencia.
- Investigacion sobre atencion lineal hibrida: la familia Qwen3_5 con capas Gated DeltaNet permite experimentar con arquitecturas de atencion lineal frente a atencion completa, comparando con el checkpoint base.
- Base para fine-tuning multimodal en ingles y chino: al ser Apache 2.0 y safetensors bfloat16, puede servir como punto de partida para ajustes propios, siempre que se verifique primero la integridad del checkpoint.
- Despliegue en infraestructura de 24 GB o superior: la card indica que el checkpoint en bfloat16 cabe en 24 GB, 36 GB y 128 GB (Strix Halo), lo que permite cargarlo en una unica GPU consumer de gama alta para pruebas de inferencia.
- Integracion en pipelines de transformers o vLLM: la card confirma que "runs on now: transformers / vLLM (safetensors)", por lo que puede incorporarse a un servidor de inferencia estandar, aunque sin garantias de que las funciones anunciadas operen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,98 GiB de pesos en bfloat16; con overhead de activaciones y KV cache, la card indica que cabe en 24 GB, 36 GB y 128 GB (Strix Halo).
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en RTX 4090 (24 GB), A100 40/80 GB, H100 y aceleradores de 36 GB o mas.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores (por ejemplo RTX 4090) segun la propia tabla de la card.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF cuantizado en el repositorio, por lo que llama.cpp u Ollama no son viables sin cuantizar previamente. TensorFold (ROCm, MLX, MPS) esta anunciado como "coming" con PRs abiertos y sin tokens generados aun.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| staccs/Lumine2-Qwencoin | 9,65 B | no disponible | Apache 2.0 | bake abierta, gate en fail | Derivado no validado de Lumine2 |
| LumineResearch/Lumine2 | no disponible | no disponible | no disponible | modelo base | Referencia upstream del que deriva |
| Qwen3.5 (familia Qwen3_5ForConditionalGeneration) | no disponible | no disponible | no disponible | modelo base de la arquitectura | Arquitectura declarada en el config |

La comparativa es limitada porque la informacion disponible no incluye especificaciones detalladas de Lumine2 ni de la familia Qwen3.5. No se dispone de datos de rendimiento para ninguno de los tres.

## Limitaciones y advertencias

- El propio autor declara que la bake no esta probada: `stock-loader` y `forward-reads-circuit` fallan, y las comprobaciones de conformidad SHA-256, Leanify y Node estan pendientes. No hay evidencia de que las capacidades anunciadas existan en los pesos.
- La card retira explicitamente afirmaciones previas sobre "circuiteria" en los pesos y sobre los bookends de flota; no deben tomarse como validas.
- No hay plantilla de chat upstream, lo que complica el uso conversacional correcto sin definirla manualmente.
- El config declara Qwen3_5ForConditionalGeneration pero la receta nombra Qwen3_5ForCausalLM: posible incompatibilidad de carga con el loader estandar.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion no cuantificado; al ser un derivado sin validar, el riesgo es mayor que en el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias tecnicas hace desaconsejable su uso en produccion.
- La card incluye contenido promocional ajeno al modelo (radio en streaming) y afirmaciones no verificables; conviene tratarla con cautela.
- No hay cuantizaciones GGUF ni soporte confirmado en llama.cpp, Ollama o TensorFold.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Lumine2-Qwencoin
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Contenido promocional incluido en la card (no relacionado con el modelo): https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream
