# omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX

## Resumen

Qwen4-35B-A3B-AppleSilicon-48GB-MLX es una cuantizacion del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen, empaquetada por el usuario omko-ai para ejecutarse en Macs con Apple silicon mediante el runtime oMLX. El modelo base tiene 35.000 millones de parametros nominales con 3.000 millones activos por token, lo que lo hace especialmente adecuado para inferencia local: pese a su tamano, solo una fraccion de la red se computa en cada paso.

Esta build concreta ocupa 34,9 GB en disco y esta pensada para equipos con 48 GB de memoria unificada o mas. Emplea cuantizacion de 3 bits (segun los tags del repositorio) y anade decodificacion especulativa mediante MTP (multi-token prediction) para acelerar la generacion. El autor reporta 84 tokens por segundo en un Mac mini con Apple M5 Pro de 48 GB, con SSD N-gram Offload activado, que reduce la huella en memoria a unos 27 GB.

La relevancia de esta ficha radica en que documenta una de las primeras builds publicas de la familia Qwen4 en formato MLX para hardware Apple, con metricas de fidelidad frente al modelo original (mean KLD de 0,060 y 93,0% de coincidencia en el token superior) que la situan como la build mas fiel entre las seis comparadas por el autor. Es, por tanto, una opcion practica para desarrollo e investigacion en local sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), familia Qwen4 |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B nominales en la nomenclatura del modelo base |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (build MLX); el autor publica tambien builds de 24 GB, 36 GB y GGUF desde 12,95 GB |
| Idiomas soportados | no disponible |
| Licencia | OOML (license_name: ooml, license: other) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts: de los 35.000 millones de parametros nominales, solo 3.000 millones se activan por token, lo que reduce el coste computacional por paso manteniendo una capacidad de representacion propia de un modelo mucho mayor. La model card de esta build no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo original de Qwen, que no se incluye en la informacion disponible.

La innovacion tecnica destacable de esta build es la integracion de MTP (multi-token prediction) como mecanismo de decodificacion especulativa, que se activa automaticamente en oMLX para esta variante. Ademas, el autor aplica SSD N-gram Offload, una tecnica que mantiene parte de los pesos en SSD y solo unos 27 GB en memoria unificada, permitiendo ejecutar la build en equipos de 48 GB. La cuantizacion a 3 bits se evalua con dos metricas: mean KLD (divergencia entre las probabilidades del siguiente token respecto al modelo BF16 original, sobre los 1.024 tokens mas probables) y same top token (frecuencia con la que coincide el token elegido). Los resultados se midieron sobre 854.335 tokens generados a partir de 600 prompts de chat, codigo, tool use, matematicas y multilingue.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Entrada multimodal de texto e imagen: el pipeline declarado es image-text-to-text, por lo que acepta imagenes adjuntas en la conversacion.
- Procesamiento de codigo, matematicas y tool use, segun los dominios cubiertos en el conjunto de evaluacion del autor (chat, coding, tool-use, math, multilingual).
- Capacidades multilingues: el conjunto de evaluacion incluye prompts multilingues, aunque no se detallan los idiomas concretos.
- Decodificacion especulativa mediante MTP, activada por defecto en oMLX para esta build.
- Servicio mediante API compatible con OpenAI a traves de `omlx-cli serve`, lo que permite integrarla en pipelines existentes.
- No se documenta soporte explicito de agentes multi-paso, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de desarrollo en local: un desarrollador puede ejecutar el modelo en su Mac con 48 GB y usarlo para autocompletar, explicar y refactorizar codigo sin enviar datos a servicios externos, aprovechando los 3B parametros activos para mantener latencia baja.
- Analisis de capturas y diagramas: al aceptar entrada de imagen, sirve para describir interfaces, extraer texto de diagramas de arquitectura o interpretar graficos durante sesiones de depuracion.
- Prototipado de aplicaciones con API OpenAI-compatible: levantando `omlx-cli serve --port 8000` se obtiene un endpoint `/v1/chat/completions` que permite probar integraciones sin coste de tokens en la nube.
- Evaluacion de cuantizaciones en investigacion: los datos de mean KLD y same top token publicados por el autor permiten estudiar el impacto de la cuantizacion a 3 bits frente al modelo BF16 en tareas de chat, codigo y matematicas.
- Procesamiento por lotes de documentos con imagenes en un equipo de sobremesa: con 84 tokens/s en un M5 Pro, es viable clasificar o resumir lotes moderados de documentos escaneados durante una jornada.
- Tool use en asistentes internos: el modelo base esta entrenado para tool calling, por lo que puede conectarse a funciones locales (consulta de bases de datos, ejecucion de scripts) en flujos de automatizacion ofimatica.
- Educacion y experimentacion sin GPU: estudiantes con un Mac de 48 GB pueden estudiar el comportamiento de un MoE de 35B sin acceso a A100 ni H100.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar como MMLU, HumanEval o GSM8K. Lo que si ofrece son metricas de fidelidad de la cuantizacion frente al modelo BF16 original, medidas sobre 854.335 tokens:

| Build | Tamano (GB) | Mean KLD | Same top token |
|---|---|---|---|
| Shiftedx Quality | 33,33 | 0,184 | 87,7% |
| Xylolabs MLX-4bit* | 34,81 | 0,075 | 92,1% |
| Omko MLX 48GB (esta build) | 34,90 | 0,060 | 93,0% |
| Unsloth MLX-4bit* | 34,90 | 0,067 | 92,8% |
| mlx-community oQ4e-mtp | 35,20 | 0,080 | 92,0% |
| VisualInference 4bit-36GB* | 36,45 | 0,085 | 91,7% |

Las builds marcadas con asterisco no cargan en oMLX 0.8.5 estandar y se puntuaron mediante parches del loader. El autor advierte que el KLD depende del texto de evaluacion, por lo que solo deben compararse valores dentro de la misma columna. Rendimiento de generacion reportado: 84 tokens/s en un Mac mini con Apple M5 Pro (48 GB) y macOS 27.0, con oMLX 0.8.5 sin parches.

## Requisitos de hardware

- Memoria: Mac con Apple silicon y 48 GB o mas de memoria unificada. Con SSD N-gram Offload activado, oMLX mantiene unos 27 GB del modelo en memoria.
- Almacenamiento: 34,9 GB para los pesos en disco, mas espacio temporal durante la descarga.
- GPU: no aplica GPU dedicada; requiere chip Apple silicon (el autor valido con M5 Pro). No se especifican otros chips probados.
- Sistema operativo: macOS 15 o superior; el runtime oMLX 0.8.5 o superior.
- Despliegue: aplicacion oMLX o CLI `omlx-cli serve` para API compatible con OpenAI. No es compatible con vLLM, llama.cpp ni TGI; para esos runtimes existe la build GGUF del mismo autor (desde 12,95 GB) y la build de 24 GB limitada a texto.
- Throughput: 84 tokens/s en M5 Pro de 48 GB con MTP y SSD N-gram Offload activos. No se publica latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko Qwen4-35B-A3B MLX 48GB (esta build) | 35B nominales, 3B activos | no disponible | MLX / oMLX | OOML | Hugging Face, 0 descargas |
| Omko Qwen4-35B-A3B MLX 36GB | 35B nominales, 3B activos | no disponible | MLX / oMLX | OOML | Hugging Face |
| Omko Qwen4-35B-A3B MLX 24GB | 35B nominales, 3B activos | no disponible | MLX / oMLX, solo texto | OOML | Hugging Face |
| Omko Qwen4-35B-A3B GGUF | 35B nominales, 3B activos | no disponible | GGUF / llama.cpp | OOML | Hugging Face, desde 12,95 GB |
| Qwen4-35B-A3B original | 35B nominales, 3B activos | no disponible | safetensors BF16 | licencia del modelo base, no disponible en esta ficha | Hugging Face (Qwen) |

No se dispone de datos de benchmarks estandar que permitan comparar el rendimiento de tarea frente a modelos de otras familias del mismo tamano.

## Limitaciones y advertencias

- La build esta restringida a Macs con Apple silicon y 48 GB o mas; no funciona en GPUs NVIDIA ni en CPUs convencionales.
- La cuantizacion a 3 bits introduce desviacion respecto al modelo original (mean KLD 0,060, 93,0% de coincidencia en el token superior); para tareas sensibles a la fidelidad exacta conviene validar contra el modelo BF16.
- La licencia OOML es una licencia propia del autor de la build; no se detallan en la informacion disponible las condiciones para uso comercial, por lo que debe revisarse el archivo LICENSE antes de desplegar en produccion.
- El modelo base Qwen4-35B-A3B tiene su propia licencia, independiente de la de esta cuantizacion, que tambien debe verificarse.
- No se documentan los sesgos conocidos del modelo base ni los idiomas exactamente soportados.
- Riesgo de alucinacion inherente a los modelos generativos; no se publican evaluaciones de factualidad para esta build.
- La longitud de contexto no esta disponible, lo que impide planificar cargas con ventanas largas sin consultar la model card del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- El rendimiento de 84 tokens/s esta medido en un unico equipo (M5 Pro, 48 GB); en chips inferiores el throughput puede ser notablemente menor o directamente inviable por memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 24 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Build de 36 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Runtime oMLX (repositorio): https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases
- Instalador de uv: https://docs.astral.sh/uv/install.sh
- Equipo Qwen en Hugging Face: https://huggingface.co/Qwen
