# roman220220/gemma-4-26B-A4B-it-gptq-mlx-jang

## Resumen

Gemma 4 26B-A4B-it es un modelo multimodal (texto e imagen) de arquitectura Mixture of Experts desarrollado por Google, con 26.500 millones de parametros totales y aproximadamente 4000 millones activos por token (de ahi el sufijo "A4B"). Este repositorio concreto, publicado por el usuario roman220220, no es el checkpoint original: es una cuantizacion mixta en formato MLX realizada con GPTQ y la receta propietaria JANG, pensada para ejecutar el modelo en Apple Silicon con un consumo de memoria de unos 15 GB en lugar de los 51,6 GB del checkpoint en bf16.

La relevancia de esta ficha radica en que permite desplegar un MoE de 26B con vision en un Mac con memoria unificada de gama alta, algo inviable con los pesos originales. La cuantizacion no es uniforme: se aplica 8 bits a las proyecciones de atencion y a los embeddings, 4 bits a las MLP densas y a los 128 expertos enrutados de cada capa, y se deja intacto el router, que es especialmente sensible a la precision.

El modelo base es la variante instruct de Gemma 4 con 128 expertos y top-8, es decir, cada token activa 8 expertos por capa. Esta version no incluye torre de audio (el campo `audio_config` es nulo en el checkpoint real), por lo que sus capacidades multimodales se limitan a texto e imagen. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) hibrido denso + MoE, con torre de vision; 30 capas de decodificador, 128 expertos, top-8 |
| Parametros totales | 27.802.119.758 (segun safetensors); el autor indica 26,5B en la model card |
| Parametros activos | Aproximadamente 4B por token (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ mixto: 8 bits en atencion, 8 bits RTN en embeddings, 4 bits en MLP densas y expertos MoE, router sin cuantizar; group-size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida en la que cada una de las 30 capas del decodificador calcula simultaneamente una ruta MLP densa y una ruta de expertos enrutados, combinadas de forma aditiva (`hidden_states_1 + hidden_states_2`); el router opera sobre el residual previo a la MLP densa. Cada capa contiene 128 expertos con enrutamiento top-8, lo que concentra la mayor parte de los parametros en los expertos. El modulo `Gemma4TextExperts` consume tensores apilados `[128, out, in]` como `nn.Parameter` dentro de un bucle Python, no como submodulos `nn.Linear`, un detalle relevante para cualquier proceso de calibracion o cuantizacion.

El proceso de cuantizacion de este repositorio aplica GPTQ con correccion de error basada en la matriz de Hessian en cada capa Linear cuantizable, tanto del decodificador de texto como de la torre de vision. La calibracion se hizo con `group-size 64` sobre datos reales: prompts de texto diversos para el modelo de lenguaje y fotografias reales de COCO para la torre de vision. Los expertos se calibraron por experto, replicando el `expert_mask` y el `token_idx` reales para agrupar las filas de calibracion segun el enrutamiento efectivo; la entrada de calibracion de `down_proj` se recalcula como `act_fn(gate)*up` usando el `gate_up_proj` real sin corregir. La MLP de vision tiene un `intermediate_size` de 4304, no divisible por los tamanos de grupo que soporta `mx.quantize` (32, 64, 128), por lo que sus proyecciones `gate/up/down` se rellenan con ceros hasta 4352, un relleno matematicamente exacto que se declara en `config.json` mediante `vision_config.intermediate_size`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento con modo de pensamiento propio de Gemma 4 (etiquetas think incluidas en la cadena de generacion).
- Comprension de imagenes: la model card valida la respuesta a "What animal is in this picture?" sobre una fotografia real de COCO con dos gatos.
- Entrada multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Sin torre de audio: esta variante es solo texto e imagen.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se carga con `mlx_lm` y responde en modo chat sin salir del equipo, lo que encaja en flujos con requisitos de privacidad estrictos gracias a que los pesos ocupan unos 15 GB.
- Descripcion y analisis de imagenes en local: la torre de vision permite responder preguntas sobre fotografias (por ejemplo, identificar animales u objetos) sin enviar la imagen a un servicio externo.
- Prototipado de agentes con API compatible con OpenAI: la model card menciona que LLMTray expone una API compatible con OpenAI, de modo que este checkpoint puede servir como backend local para herramientas que ya hablan ese protocolo.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta con detalle la receta GPTQ por rol de tensor, lo que lo convierte en una referencia practica para estudiar el impacto de la cuantizacion mixta en un MoE con vision.
- Desarrollo de aplicaciones macOS con inferencia integrada: al distribuirse como safetensors MLX y requerir solo el fork `ipsupport-llc/mlx-lm`, se puede empaquetar en apps nativas de Apple Silicon.
- Educacion e investigacion sobre arquitecturas MoE: la estructura hibrida denso+MoE con 128 expertos y top-8 es un caso de estudio util para analizar enrutamiento y precision por componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta una validacion cualitativa: respuesta correcta a una pregunta factual de razonamiento en texto y respuesta correcta ("There are two cats in this picture.") a una pregunta sobre una fotografia real de COCO.

## Requisitos de hardware

- Memoria estimada: aproximadamente 15 GB de pesos cuantizados; el repo ocupa 15,6 GB en disco. Para inferencia hay que sumar la cache KV y el estado de activaciones, por lo que conviene disponer de al menos 20-24 GB de memoria unificada.
- Plataforma: exclusivamente Apple Silicon mediante MLX; no se puede ejecutar en GPU NVIDIA ni en CPU x86 con este formato.
- GPU recomendadas: no aplica en el sentido tradicional; se requiere un Mac con memoria unificada suficiente. Los equipos con 32 GB o mas (M1/M2/M3/M4 Pro, Max o Ultra) son el objetivo natural.
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada; no en GPUs discretas de consumo porque el formato es MLX.
- Opciones de despliegue: `mlx_lm` desde el fork `git+https://github.com/ipsupport-llc/mlx-lm.git@main`, o la aplicacion LLMTray para macOS. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este checkpoint (Gemma 4 26B-A4B-it GPTQ MLX JANG) | 27,8B | ~4B | no disponible | MLX safetensors, ~15 GB | Apache 2.0 | Solo Apple Silicon; texto e imagen |
| google/gemma-4-26B-A4B-it (original) | 26,5B | ~4B | no disponible | bf16, 51,6 GB | Apache 2.0 | Requiere mucha mas memoria; multiplataforma |
| Otros MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 4 bits de los expertos y las MLP densas introduce perdida de precision frente al checkpoint bf16; el autor no publica metricas cuantitativas de degradacion.
- El router se mantiene sin cuantizar precisamente por su sensibilidad, lo que sugiere que pequenos errores de enrutamiento pueden tener impacto desproporcionado.
- El relleno de la MLP de vision a 4352 anade columnas y filas nulas; aunque el autor argumenta que es matematicamente exacto, es una modificacion estructural que conviene validar en cada caso de uso.
- La generacion con imagenes requiere un bucle manual porque `mlx_lm.generate()` no incluye plomería de vision en este fork; no hay una API de alto nivel lista para produccion.
- El modelo esta atado a un fork no oficial de `mlx_lm`, lo que implica riesgo de mantenimiento y de compatibilidad con versiones futuras.
- Sin torre de audio: no admite entradas de voz.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingue uniforme.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y de los pesos derivados antes de desplegar en produccion.
- El repositorio tiene 39 descargas y 0 likes en el momento de la consulta, con validacion limitada a pruebas cualitativas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/gemma-4-26B-A4B-it-gptq-mlx-jang
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Codigo del modelo (fork MLX): https://github.com/ipsupport-llc/mlx-lm
- Pipeline de cuantizacion: https://github.com/rromenskyi/quant-ternary/tree/main/gemma4-quant
- LLMTray (app macOS): https://www.ipsupport.us/llmtray/
- Descarga de LLMTray: https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
- Repositorio GitHub de LLMTray: https://github.com/ipsupport-llc/llmtray
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- Web de IPSupport: https://www.ipsupport.us
