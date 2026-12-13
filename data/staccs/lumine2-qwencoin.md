# staccs/Lumine2-Qwencoin

## Resumen

Lumine2-Qwencoin es un "open bake" (un checkpoint experimental) publicado por el usuario staccs sobre el modelo base LumineResearch/Lumine2. Se presenta como un ejercicio de investigacion abierta en el que se intenta incorporar "circuitos" ejecutables (verificacion SHA-256, un componente llamado QWork/1 y otro llamado Leanify/1) directamente en los pesos de un modelo multimodal orientado a agentes. El propio autor reconoce en la model card que el bake esta abierto y que los circuitos no estan probados en los pesos de este commit.

El modelo hereda la arquitectura del base: un transformer multimodal de tipo Qwen3_5ForConditionalGeneration (model_type qwen3_5) con 9.653.104.368 parametros en safetensors bfloat16 (17,98 GiB en cuatro ficheros), orientado a tareas image-text-to-text y a agentes que interactuan con videojuegos mediante teclado y raton. Su relevancia es mas documental que practica: sirve como ejemplo de publicacion transparente de un proceso fallido, con una tabla de compuertas (gate) que registra explicitamente que pruebas pasan y cuales no.

Conviene subrayar que la model card incluye advertencias fuertes: el cargador estandar falla, no hay manifiesto de circuitos, no existen ficheros de conformidad y el autor retira afirmaciones de versiones anteriores. Por tanto, no debe tratarse como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (model_type qwen3_5), familia Qwen3.5 |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio (solo bfloat16); no hay GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 17,98 GiB en 4 ficheros; incluye un fichero adicional model-qwencoin-circuits.safetensors sin manifiesto |

## Arquitectura y entrenamiento

El modelo se apoya en la familia Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa entradas de imagen y texto. La model card menciona que el "sitio del circuito" deberia situarse en un host Gated DeltaNet + SwiGLU, con capas adicionales de atencion lineal como punto de ejecucion, pero aclara que la fusion rv1 existente ensancha y renombra tensores del base, por lo que no puede pasar la prueba de identidad de bytes hasta que se reescriba con tensores aditivos. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El estado del entrenamiento es, segun el propio autor, un "bake abierto": no hay construccion que haya pasado la compuerta, el checkpoint preparado no tiene mapa de pesos y no se ha generado ningun token desde ningun checkpoint. La model card indica que el modo es "card revision (no weights changed)", es decir, que en este commit solo se ha revisado la tarjeta y no los pesos. No se documenta ninguna innovacion tecnica verificada (decodificacion especulativa, atencion lineal efectiva, etc.).

## Capacidades

- Generacion de texto y de respuestas conversacionales multimodales (image-text-to-text), heredadas del modelo base.
- Procesamiento de imagenes junto con texto, orientado a tareas de agente generalista.
- Interaccion mediante teclado y raton en entornos de videojuego (tags game-agent, keyboard-and-mouse).
- Soporte previsto de tool calling en la sintaxis nativa de la familia (qwen_hermes/qwen35_xml), con llamadas del tipo `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`; segun la model card, esta funcionalidad esta pendiente de implementar y verificar.
- Capacidades multilingues limitadas a ingles y chino.
- Modo de agente multi-paso y tiempo real (tags generalist-agent, real-time), aunque no verificado en este commit.

## Casos de uso

- Investigacion sobre interpretabilidad y "bakes" de circuitos: el repositorio sirve como caso de estudio de como documentar un intento de incorporar circuitos verificables en pesos, con una tabla de compuertas que registra fallos y pendientes.
- Auditoria de publicaciones de modelos: util para equipos que quieran evaluar como distinguir una model card aspiracional de un checkpoint funcional, comparando afirmaciones con evidencias (ficheros de conformidad, manifiestos, pruebas de forward).
- Prototipado de agentes de videojuego: el modelo base esta orientado a interaccion con teclado y raton; en este commit solo podria explorarse en laboratorio una vez resuelto el fallo del cargador.
- Experimentacion multimodal en ingles y chino: para tareas image-text-to-text de laboratorio, siempre que se valide primero que el checkpoint carga con el cargador correcto.
- Desarrollo de tool calling estructurado: el trabajo pendiente describe la integracion de llamadas sha256 y leanify en la ranura nativa de herramientas, lo que puede servir de referencia para disenar esquemas de function calling en modelos Qwen.
- Docencia y divulgacion: ejemplo realista de las dificultades de publicar modelos con garantias de reproducibilidad (commits, hashes, conformidad).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,23 GiB en total para bfloat16 (17,98 GiB de pesos), segun la tabla del autor.
- GPU compatibles segun la model card: tarjetas con 24 GB de VRAM o mas (por ejemplo RTX 4090 de 24 GB), 36 GB y 128 GB (Strix Halo).
- Cabe en GPU de consumo: si, en modelos con al menos 24 GB de VRAM en bfloat16; no hay cuantizaciones disponibles en el repositorio.
- Despliegue: transformers y vLLM con safetensors. No hay GGUF, por lo que llama.cpp y Ollama no estan soportados en este commit.
- TensorFold (ROCm, MLX, MPS): anunciado como proximo, con PR abiertos, pero sin tokens generados desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Lumine2-Qwencoin | 9,65 B | no disponible | apache-2.0 | Bake abierto, cargador falla, sin benchmarks |
| LumineResearch/Lumine2 (base) | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Qwen3.5 (familia) | no disponible | no disponible | no disponible | Familia arquitectonica de referencia |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El cargador estandar falla: la configuracion declara Qwen3_5ForConditionalGeneration mientras la receta nombra Qwen3_5ForCausalLM.
- El checkpoint preparado no tiene mapa de pesos y no se ha generado ningun token desde ningun checkpoint.
- No existe manifiesto qwencoin-circuits.json; el fichero model-qwencoin-circuits.safetensors no esta cubierto por ningun manifiesto.
- Faltan los ficheros SHA256-CONFORMANCE.json, LEANIFY-CONFORMANCE.json y NODE-CONFORMANCE.json.
- El autor retira explicitamente las afirmaciones de versiones anteriores sobre circuitos y hashes en los pesos.
- No hay plantilla de chat upstream.
- Riesgo de alucinacion y sesgos: no documentados; al ser un derivado de un base no verificado, no hay evaluacion de sesgos disponible.
- Idiomas limitados a ingles y chino; sin soporte declarado de castellano.
- Licencia apache-2.0 permite uso comercial, pero el estado tecnico del checkpoint hace inviable su uso en produccion.
- No debe citarse como "Qwencoin" ni "Leanify": el propio autor indica que el repositorio no lleva esos nombres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Lumine2-Qwencoin
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
