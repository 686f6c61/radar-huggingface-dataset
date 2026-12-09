# SZLHOLDINGS/cosmos3-nano-vlm-forge-run2

## Resumen

Cosmos3-Nano-VLM Forge Run2 es un modelo vision-lenguaje (VLM) publicado por SZLHOLDINGS en Hugging Face, construido sobre una base denominada Cosmos3-Nano-VLM que, segun la model card, corresponde a una fusion con Qwen3-VL-8B (750 tensores). El modelo se ha sometido a un ajuste fino supervisado (SFT) sobre un conjunto de datos propietario ("forge clean set") de 4.970 filas, entrenando unicamente la cola del modelo de lenguaje (capas 28-36) mientras se congelaban la torre de vision y las capas iniciales. La arquitectura subyacente es la de Qwen3-VL, registrada en Transformers bajo la clase `qwen3_vl`, con pipeline `image-text-to-text`.

La relevancia de esta publicacion es, sin embargo, fundamentalmente documental y de trazabilidad de artefactos, no de rendimiento. La propia evaluacion del autor (veredicto RED) concluye que el ajuste fino **degradó** el rendimiento del modelo base: la perdida de validacion text-only paso de 1,8540 en el base a 2,0062 en run2, un empeoramiento de 0,1522. El autor publica los pesos "por transparencia y procedencia del artefacto, no como una mejora desplegable". Cualquier evaluacion practica deberia por tanto tomar el modelo base como referencia y tratar run2 como un experimento fallido documentado.

El modelo tiene 8.767.123.696 parametros totales (segun safetensors), un repositorio de 17,5 GB distribuido en 5 shards, y no declara idiomas soportados ni detalles de licencia mas alla de "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (clase `qwen3_vl` en Transformers; base Qwen3-VL-8B fusionado) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (contexto de entrenamiento declarado; no se especifica el maximo de inferencia) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; el entrenamiento uso bf16 con master fp32) |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia detallado en la informacion disponible) |
| Formato de pesos | safetensors (5 shards, 17,53 GB); checkpoint original `model.pt` de 17.534.556.999 bytes |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Etiquetas | world-model, vlm, sft, cosmos, qwen3-vl, conversational |

## Arquitectura y entrenamiento

El modelo parte de una base descrita como "Cosmos3-Nano-VLM (Qwen3-VL-8B merge, 750 tensors)", es decir, una arquitectura Qwen3-VL de aproximadamente 8B parametros con torre de vision y modelo de lenguaje. Sobre esa base se aplico un ajuste fino supervisado con los siguientes hiperparametros declarados: 2 epocas sobre 4.970 filas (2.485 pasos de optimizador con grad_accum 4, micro-batch 1, contexto 8.192, semantica verificada de 4 filas por paso y reshuffle por epoca), bf16 con Adam fusionado y master en fp32, learning rate 2e-5 con schedule coseno, warmup 2 y semilla 0. Solo se entrenaron las capas 28-36 (cola del LM); la torre de vision y las capas tempranas permanecieron congeladas. La perdida final de entrenamiento fue 0,1153.

El resultado de la evaluacion posterior (lap108f/k) es el dato tecnico mas relevante: con el checkpoint cargado de forma exacta (750/750 claves, 0 faltantes, 0 inesperadas) sobre una muestra de 100 filas de validacion y 100 de entrenamiento (extraidas de 562 filas de validacion text-only y 4.970 de entrenamiento), la perdida de validacion del base fue 1,8540 frente a 2,0062 de run2, y la perdida de entrenamiento de run2 fue 2,1708. La mejora de validacion resultante es -0,1522 (negativa). El autor califica el veredicto como RED y mantiene el base como referencia. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno (etiqueta `conversational`).
- Procesamiento de imagen y texto conjuntamente (pipeline `image-text-to-text`): el modelo acepta entradas visuales y textuales.
- Capacidad de "world model" segun la etiqueta del autor, sin especificacion tecnica adicional en la model card.
- Ajuste fino supervisado (SFT) sobre datos propios, orientado a comportamiento conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Referencia de procedencia de artefactos: el caso de uso principal documentado por el autor es la trazabilidad. Un equipo puede verificar los hashes sha256 de los 5 shards y del checkpoint original para auditar la cadena de entrenamiento y publicacion.
- Estudio de ajuste fino selectivo: sirve como caso documentado de SFT sobre la cola del LM (capas 28-36) con torre de vision congelada, util para investigadores que analicen como afecta este regimen a la perdida de validacion text-only (aqui, negativamente).
- Reproduccion de experimentos fallidos: el modelo permite reproducir el pipeline de evaluacion (100+100 filas, carga exacta de claves) y contrastar el veredicto RED frente al base.
- Base para experimentos de recuperacion: dado que run2 degrada el base, un equipo podria usarlo como punto de partida para probar tecnicas de correccion (reentrenamiento, merging, regularizacion) y medir si se recupera la perdida de 1,8540 del base.
- Pruebas de infraestructura de inferencia multimodal: al ser un VLM de ~8,8B en safetensors, sirve para validar pipelines de despliegue (vLLM, TGI, transformers) con entradas image-text sin depender de un modelo de produccion.
- Docencia y divulgacion: ejemplo realista de que un SFT con perdida de entrenamiento baja (0,1153) puede no mejorar la validacion, util para ilustrar sobreajuste y seleccion de checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son las perdidas declaradas por el autor:

| Metrica | Base | Run2 |
|---|---|---|
| Perdida de validacion (text-only, 100 filas) | 1,8540 | 2,0062 |
| Perdida de entrenamiento (text-only, 100 filas) | no disponible | 2,1708 |
| Mejora de validacion | referencia | -0,1522 (negativa) |
| Veredicto del autor | referencia | RED |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 17,5 GB solo para pesos (8,767B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, 20-24 GB como minimo.
- VRAM en cuantizacion de 8 bits: ~9 GB de pesos; en 4 bits: ~5 GB de pesos (estimaciones teoricas, ya que el autor no publica variantes cuantizadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16 sin cuantizar; RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con margen ajustado para contexto largo.
- Consumer GPU: cabe en RTX 4090/3090 (24 GB) en bf16 con contexto moderado; en GPUs de 12-16 GB requeriria cuantizacion, no publicada por el autor.
- Opciones de despliegue: Transformers (libreria declarada, clase `qwen3_vl`); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado / notas |
|---|---|---|---|---|
| Cosmos3-Nano-VLM Forge Run2 | 8,77B | 8.192 (entrenamiento) | other | Publicado; veredicto RED, degrada el base |
| Qwen3-VL-8B (base declarada) | ~8B | no disponible en la informacion | no disponible | Referencia; mejor perdida de validacion (1,8540) |
| Cosmos3-Nano-VLM (base del merge) | no disponible | no disponible | no disponible | Base previa citada por el autor |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y estado de publicacion.

## Limitaciones y advertencias

- El modelo **degrada** el rendimiento del base en validacion text-only (-0,1522); el propio autor lo desaconseja como mejora desplegable.
- Riesgo de sobreajuste: perdida de entrenamiento muy baja (0,1153) frente a perdida de validacion alta (2,0062) y peor que el base.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; sin benchmarks de fidelidad ni de tasas de alucinacion.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue.
- Licencia "other" sin texto detallado: es necesario contactar con el autor o revisar el repositorio antes de cualquier uso comercial.
- Contexto de entrenamiento limitado a 8.192 tokens; no se especifica el maximo de inferencia.
- Capacidades de tool calling, agentes y modo thinking no confirmadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.
- El autor menciona intentos de seguimiento (forge_bf1) en curso; el estado de run2 puede quedar obsoleto.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/cosmos3-nano-vlm-forge-run2
- Model card del autor: incluida en la pagina anterior (secciones Training, Evaluation, Artifacts y Status)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
