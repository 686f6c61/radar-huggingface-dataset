# staccs/cadence-9b-Qwencoin

## Resumen

staccs/cadence-9b-Qwencoin es un checkpoint derivado de abhisheke203/cadence-9b, un modelo de 8.953.803.264 parametros (aproximadamente 9 mil millones) que se presenta como un "open bake" del modelo base. El autor lo publica en Hugging Face con la libreria transformers y el pipeline text-generation, y esta etiquetado como parte de la familia Qwen3_5ForCausalLM (model_type qwen3_5_text), lo que lo situa en la estirpe arquitectonica de Qwen 3.5. El repositorio ocupa 21,0 GB en formato safetensors.

La relevancia de esta ficha es limitada y conviene decirlo con claridad: la propia model card del autor declara que el "bake" esta en estado OPEN y que la mayoria de las comprobaciones de su lista de verificacion estan pendientes o han fallado. En concreto, la fila forward-reads-circuit figura como fail, y no existen los ficheros de conformidad SHA256-CONFORMANCE.json, LEANIFY-CONFORMANCE.json ni NODE-CONFORMANCE.json. El autor retira explicitamente las afirmaciones de la model card anterior sobre circuitos generados y sobre la presencia de un circuito SHA-256, QWork/1 o Leanify/1 en los pesos de este commit.

Se trata, por tanto, de un artefacto experimental de investigacion mas que de un modelo listo para produccion. La model card describe una intencion (incorporar un "kernel" ejecutable de verificacion en las capas del modelo) pero reconoce que la construccion no ha producido tensores verificables. Cualquier evaluacion practica debe partir de esa base: el checkpoint no acredita las capacidades que su nombre sugiere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3_5ForCausalLM (model_type qwen3_5_text); la model card menciona un host Gated DeltaNet + SwiGLU con capas de atencion lineal adicionales |
| Parametros totales | 8.953.803.264 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; el autor no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible de forma directa; la model card remite a los terminos del modelo base abhisheke203/cadence-9b, que se preservan "verbatim" |
| Formato de pesos | safetensors |
| Tamano del repositorio | 21,0 GB |
| Modelo base | abhisheke203/cadence-9b |
| Commit upstream | ae26f5b376361174b9a7d4cf7594e99c660a0f85 |
| Commit del bake | 7cc47cebb6ce60e16af65149231e07fa9c6c2073f467537dcd242424cd7f24a0 |
| Plantilla de chat | ninguna en upstream (segun la model card) |
| Descargas / likes | 120 / 0 |

## Arquitectura y entrenamiento

La model card identifica la familia como Qwen3_5ForCausalLM (model_type qwen3_5_text) y describe el host como Gated DeltaNet + SwiGLU, con capas de atencion lineal adicionales concebidas como "sitio ejecutable" del circuito. Esta descripcion encaja con una arquitectura hibrida que combina atencion lineal de tipo DeltaNet con bloques SwiGLU, aunque el autor no aporta detalles sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni vocabulario.

En cuanto al entrenamiento, las etiquetas del repositorio mencionan SFT y DPO, lo que sugiere un ajuste supervisado seguido de optimizacion por preferencias sobre el modelo base cadence-9b. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF adicional. La model card tampoco documenta innovaciones tecnicas verificadas: el mecanismo que describe (un "circuito" con componentes sha256, qwork y leanify integrado en los pesos) no ha superado la comprobacion forward-reads-circuit, que figura como fail. El autor reconoce que el checkpoint preparado no tiene mapa de pesos y que "una construccion que no produjo tensores no es un bake". No hay, por tanto, evidencia de que el entrenamiento haya incorporado nada distinto del ajuste sobre el modelo base.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y las etiquetas incluyen "conversational" y "writing", lo que apunta a un ajuste orientado a redaccion y dialogo.
- Ajuste por SFT y DPO: las etiquetas indican entrenamiento supervisado y optimizacion por preferencias, lo que en principio mejora el seguimiento de instrucciones y la calidad de las respuestas.
- Tool calling: la model card describe la intencion de que el modelo emita llamadas sha256(hex) y leanify(fragment) en la ranura nativa de herramientas, con sintaxis del tipo tool_call/function/parameter. Sin embargo, esta capacidad figura como pendiente (tool-slot) y no esta verificada en este commit.
- Razonamiento multi-paso y agentes: no disponible; no se documenta ni se verifica.
- Capacidades multilingues: no disponible; el autor no declara idiomas soportados.
- Capacidades especiales (vision, audio, thinking mode): no disponible; no se mencionan en la model card.
- Modo de verificacion formal: el autor lo enmarca como un "kernel" que acepta terminos y mantiene las axiomas visibles, pero lo excluye explicitamente de ser Mathlib, tacticas o un elaborador compilado en pesos. No es una capacidad demostrada.

## Casos de uso

- Investigacion sobre integracion de kernels en pesos: el modelo sirve como caso de estudio de un intento de incorporar rutinas de verificacion (sha256, leanify) en las capas de un transformer, util para quienes investigan arquitecturas hibridas con atencion lineal.
- Reproduccion de artefactos experimentales: dado que el autor publica commits upstream y de bake, el checkpoint permite auditar como se construyo el artefacto y que comprobaciones fallaron, algo relevante para equipos de evaluacion de modelos.
- Generacion de texto conversacional en prototipos: si el ajuste SFT/DPO sobre cadence-9b funciona como se espera, podria emplearse en demos de redaccion y dialogo, siempre con validacion previa y sin asumir las capacidades del "circuito".
- Base para experimentos de tool calling: la model card define una sintaxis de llamada a herramientas; un equipo podria intentar cablearla y medir si el modelo la emite, aunque el propio autor la marca como pendiente.
- Estudio de licencias y trazabilidad: util para quienes necesitan analizar como se propagan los terminos del modelo base a un derivado, dado que la licencia se preserva del upstream.
- Docencia sobre model cards y verificacion: el documento es un ejemplo de model card que explicita no-claims y estados de comprobacion, aprovechable en formacion sobre evaluacion rigurosa de modelos.
- No recomendado para produccion: no se incluye como caso de uso real porque las comprobaciones de carga, identidad y forward estan pendientes o fallidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el autor no aporta cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.953.803.264 parametros en safetensors (21,0 GB de repositorio), la inferencia en precision completa requiere del orden de 18 GB solo para pesos, mas memoria para activaciones y cache KV; en cuantizacion de 8 bits rondaria los 9-10 GB y en 4 bits los 5-6 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: no disponible de forma oficial; por tamano, encajaria en A100 40/80 GB, H100 o L40S para precision completa, y en RTX 4090 (24 GB) con cuantizacion.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 con cuantizacion de 8 o 4 bits; en RTX 3090 (24 GB) de forma similar. No hay confirmacion del autor.
- Opciones de despliegue: transformers es la libreria declarada; la model card menciona que Qwen3_5ForCausalLM existe pero que la carga completa con from_pretrained no se ha ejecutado (fila stock-loader pendiente). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de verificacion |
|---|---|---|---|---|
| staccs/cadence-9b-Qwencoin | 8,95 B | no disponible | derivada del base cadence-9b | bake OPEN; forward-reads-circuit fail; sin ficheros de conformidad |
| abhisheke203/cadence-9b (base) | no disponible en esta ficha | no disponible | no disponible | modelo de referencia del que deriva |
| Qwen 3.5 (familia de referencia) | no disponible | no disponible | no disponible | familia arquitectonica citada, sin datos concretos |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria. Los datos de parametros y contexto de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El bake esta en estado OPEN y la comprobacion forward-reads-circuit figura como fail: el checkpoint no acredita que el circuito este presente en los pesos.
- Faltan los ficheros SHA256-CONFORMANCE.json, LEANIFY-CONFORMANCE.json y NODE-CONFORMANCE.json, por lo que las filas 4-6 de la lista de verificacion "fallan cerradas".
- La carga completa con from_pretrained no se ha ejecutado (stock-loader pendiente), lo que impide confirmar que el modelo cargue correctamente en transformers.
- El autor retira explicitamente las afirmaciones de la model card anterior sobre circuitos generados y sobre la presencia de SHA-256, QWork/1 o Leanify/1 en los pesos de este commit.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de fidelidad.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas ni ventana de contexto.
- Licencia: no se indica una licencia propia; se preservan los terminos del modelo base abhisheke203/cadence-9b, por lo que el uso comercial depende de dichos terminos, que no se detallan en la informacion disponible.
- Advertencia para produccion: no se recomienda su uso en produccion mientras las comprobaciones de carga, identidad y forward no esten verdes; el propio autor afirma que "una card no hace un bake; lo hace el forward pass".
- La model card incluye no-claims que conviene respetar: no es un buscador de pruebas, no es Mathlib ni un elaborador, no es una cadena ni un sistema de consenso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/cadence-9b-Qwencoin
- Modelo base: https://huggingface.co/abhisheke203/cadence-9b
- Commit upstream citado: ae26f5b376361174b9a7d4cf7594e99c660a0f85
- Commit del bake citado: 7cc47cebb6ce60e16af65149231e07fa9c6c2073f467537dcd242424cd7f24a0
- Papers, blogs, repos y demos adicionales: no disponible en la informacion proporcionada.
