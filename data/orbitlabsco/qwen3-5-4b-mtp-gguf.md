# OrbitLabsCo/Qwen3.5-4B-MTP-GGUF

## Resumen

Qwen3.5-4B-MTP-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.5-4B desarrollada por OrbitLabsCo, empleando la tecnica Unsloth Dynamic 2.0. El modelo base Qwen3.5-4B es un modelo causal multimodal (texto e imagen) de 4.326.350.848 parametros publicado por el equipo Qwen de Alibaba, que combina una arquitectura hibrida de Gated DeltaNet (atencion lineal) con capas de atencion con compuertas, e incorpora decodificacion especulativa mediante Multi-Token Prediction (MTP).

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo multimodal de ultima generacion con una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, sobre hardware de consumo. La integracion de MTP en llama.cpp (fusionada el 16 de mayo de 2026) habilita una aceleracion de generacion de aproximadamente 1,5 a 2 veces, lo que reduce de forma sustancial la latencia en inferencia local.

El modelo forma parte de la familia Qwen3.5, que segun su model card soporta 201 idiomas y dialectos, e incorpora mejoras en tool calling (incluido el parseo de objetos anidados) y soporte del rol developer para entornos como Codex u OpenCode. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; hibrida Gated DeltaNet (atencion lineal) + Gated Attention, con FFN; layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 4.326.350.848 (4B) |
| Parametros activos | no disponible (la model card no especifica configuracion MoE para esta variante de 4B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | GGUF con Unsloth Dynamic 2.0 (incluye UD-Q4_K_XL entre otras variantes dinamicas) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base se distribuye en safetensors para transformers |
| Dimension oculta | 2560 |
| Capas | 32 |
| Embedding de tokens | 248.320 (padded, atado a la salida LM) |
| Gated DeltaNet | 32 cabezas lineales para V, 16 para QK; dimension de cabeza 128 |
| Gated Attention | 16 cabezas Q, 4 cabezas KV; dimension de cabeza 256; RoPE dim 64 |
| FFN intermedio | 9216 |
| MTP | Entrenado con multi-steps (decodificacion especulativa) |
| Tamano del repo | 4,9 GB |
| Descargas | 493 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que alterna bloques de Gated DeltaNet (una forma de atencion lineal con estado recurrente) con bloques de atencion con compuertas. El patron concreto es 8 repeticiones de tres capas Gated DeltaNet seguidas de una capa Gated Attention, lo que reduce el coste computacional del mecanismo de atencion sobre contextos largos frente a un transformer denso clasico. La dimension oculta es 2560 con 32 capas y una FFN de dimension intermedia 9216. El vocabulario es de 248.320 tokens, atado entre embedding de entrada y salida.

Segun la model card del modelo base, Qwen3.5 se entrena con fusion temprana de tokens multimodales (vision-lenguaje unificada), alcanzando paridad con Qwen3 en tareas de texto y superando a Qwen3-VL en razonamiento, codigo, agentes y comprension visual. El entrenamiento combina pre-entrenamiento y post-entrenamiento, con RL escalado sobre entornos multi-agente (millones de entornos con distribuciones de tareas progresivamente complejas). La infraestructura de entrenamiento reporta cerca del 100 % de eficiencia multimodal respecto a entrenamiento solo-texto. El modelo incorpora MTP (Multi-Token Prediction) entrenado con multiples pasos, lo que permite decodificacion especulativa nativa.

Esta variante GGUF ha sido producida con Unsloth Dynamic 2.0, una estrategia de cuantizacion que asigna precision variable por capa o tensor para preservar la exactitud en las partes mas sensibles del modelo.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text) y genera respuestas textuales.
- Razonamiento, codigo y matematicas: la model card del modelo base reporta mejoras en benchmarks de razonamiento, codigo y agentes frente a generaciones anteriores.
- Comprension visual: vision encoder integrado con fusion temprana de tokens.
- Tool calling / function calling: mejoras especificas en el parseo de objetos anidados para aumentar la tasa de exito en llamadas a herramientas.
- Soporte del rol developer: compatible con Codex, OpenCode y entornos de agentes de codigo.
- Razonamiento multi-paso y uso en agentes: entrenado con RL sobre entornos multi-agente.
- Multilingue: 201 idiomas y dialectos segun la model card.
- Decodificacion especulativa MTP: genera varios tokens por paso para acelerar la inferencia (1,5-2x segun el autor de la cuantizacion).
- Contexto largo: hasta 262.144 tokens nativos, extensible a 1.010.000.

## Casos de uso

- Asistencia de codigo en IDE y terminal: el modelo soporta el rol developer y tool calling mejorado, por lo que puede integrarse en herramientas tipo Codex u OpenCode para autocompletado, refactorizacion y ejecucion de comandos con llamadas a herramientas.
- Atencion al cliente multi-turno: con 262.144 tokens de contexto nativo puede mantener historiales de conversacion extensos y documentacion de producto en la misma ventana, reduciendo la perdida de contexto en dialogos largos.
- Analisis de documentos e imagenes combinados: al ser image-text-to-text, permite extraer informacion de capturas, formularios o diagramas junto al texto asociado en un unico flujo.
- Agentes autonomos de multiple paso: el entrenamiento con RL sobre entornos multi-agente y el soporte de tool calling lo hacen adecuado para pipelines donde el modelo planifica, invoca APIs y verifica resultados.
- Despliegue local en estaciones de trabajo: la cuantizacion GGUF UD-Q4_K_XL (repo de 4,9 GB) permite ejecutarlo con llama.cpp en GPU de consumo, util para prototipado sin conexion o con requisitos de privacidad.
- Generacion aumentada por recuperacion (RAG) sobre corpus grandes: la ventana extensible a 1.010.000 tokens permite inyectar muchos fragmentos recuperados sin truncar, adecuado para busqueda documental interna.
- Traduccion y localizacion multilingue: con 201 idiomas soportados sirve para localizacion de contenido y atencion multilingue en una sola instancia.
- Aceleracion de inferencia en produccion: el modo MTP con `--spec-type draft-mtp` reduce latencia de generacion aproximadamente 1,5-2x, util en servicios con requisitos de tiempo de respuesta ajustados.

## Benchmarks y rendimiento

La model card del modelo base incluye graficas de benchmarks (imagen `qwen3.5_small_size_score.png`) y una seccion de resultados de lenguaje, pero los valores numericos concretos no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible con cifras verificables para esta variante de 4B.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante UD-Q4_K_XL ocupa aproximadamente 2,5-3 GB de pesos; con overhead de contexto y cache KV, se estima un uso de 4-6 GB para contextos moderados. Para contextos muy largos (cientos de miles de tokens) el consumo de cache KV crece de forma significativa y puede requerir 16 GB o mas.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 para uso en consumo; A100 o H100 para despliegues con contexto largo o alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4 y contextos moderados; 6 GB puede ser justo segun el contexto.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con soporte MTP), Ollama, vLLM, SGLang, KTransformers y transformers. El autor indica que `-np > 1` y `--mmproj` aun no estan soportados junto con MTP.
- Latencia y throughput: el autor reporta 1,5-2x de aceleracion con decodificacion especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 6`). No se dispone de cifras absolutas de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-MTP-GGUF (esta ficha) | 4,3B | 262.144 (ext. 1.010.000) | Texto + imagen | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3.5-4B (base) | 4,3B | 262.144 (ext. 1.010.000) | Texto + imagen | Apache 2.0 | Hugging Face (safetensors) |
| Qwen3-VL (generacion anterior) | no disponible | no disponible | Texto + imagen | no disponible | Hugging Face |
| Qwen3 (generacion anterior) | no disponible | no disponible | Texto | no disponible | Hugging Face |

La model card indica que Qwen3.5 supera a Qwen3-VL en razonamiento, codigo, agentes y comprension visual, y alcanza paridad con Qwen3 en texto. No se dispone de cifras detalladas de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de razonamiento largo o con contexto muy extenso.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada; el entrenamiento multilingue en 201 idiomas puede introducir sesgos culturales y regionales no cuantificados.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens, el rendimiento efectivo en ventanas extremas (hasta 1.010.000) puede degradarse; no se aportan datos de evaluacion en esa longitud.
- Restricciones de MTP: el autor advierte que `-np > 1` (multiples procesos) y `--mmproj` (proyector multimodal) no estan soportados junto con la decodificacion especulativa MTP, lo que limita el uso concurrente y multimodal simultaneo en llama.cpp.
- Dependencia de version de llama.cpp: el soporte MTP requiere compilar la rama del PR correspondiente (fusionado el 16 de mayo de 2026) y el flag se renombro de `--spec-type mtp` a `--spec-type draft-mtp`; versiones antiguas no funcionaran.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base enlazada por el autor para confirmar terminos adicionales.
- Idiomas: la lista concreta de los 201 idiomas no esta disponible; el rendimiento real por idioma puede variar y no se aportan evaluaciones por lengua.
- Cuantizacion: las variantes dinamicas de Unsloth priorizan exactitud, pero toda cuantizacion GGUF introduce perdida respecto al modelo en safetensors; para maxima fidelidad usar el modelo base.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/OrbitLabsCo/Qwen3.5-4B-MTP-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Guia de ejecucion de Qwen3.5 (Unsloth): https://unsloth.ai/docs/models/qwen3.5
- Guia MTP de Qwen3.5 (Unsloth): https://unsloth.ai/docs/models/qwen3.5#mtp-guide
- Guia de fine-tuning de Qwen3.5 (Unsloth): https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Documentacion de Unsloth Dynamic 2.0 GGUF: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- PR de soporte MTP en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/22673
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
