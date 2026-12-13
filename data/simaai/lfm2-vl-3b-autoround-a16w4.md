# simaai/LFM2-VL-3B-Autoround-a16w4

## Resumen

LFM2-VL-3B-Autoround-a16w4 es una version compilada y cuantizada del modelo multimodal LiquidAI/LFM2-VL-3B, publicada por SiMa.ai y optimizada especificamente para su plataforma de hardware embebido Modalix. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: el checkpoint original de Liquid AI (arquitectura LFM2-VL, 3.000 millones de parametros, vision-lenguaje) se pre-cuantiza con AutoRound y se compila para el acelerador MLA de SiMa.ai, con pesos de lenguaje en INT4 y activaciones en BF16 (esquema A16W4).

El interes practico de esta ficha esta en que documenta un caso de inferencia en el borde (edge): un VLM de 3B ejecutandose en un SoC dedicado con latencias de TTFT de 0,08 s para 128 tokens de entrada y tasas de generacion de aproximadamente 37 tokens/s sostenidos, tanto en texto como con imagen de 512x512. La ventana de contexto queda fijada en 4096 tokens en el build distribuido, ampliable a 8192 mediante recompilacion.

Es relevante ahora porque ejemplifica la tendencia a empaquetar modelos abiertos en artefactos precompilados para hardware especifico, lo que reduce el trabajo de integracion pero ata el modelo a un runtime propietario (LLiMa sobre Neat) y a un dispositivo concreto. Para desarrolladores que evaluen desplegar IA generativa multimodal en dispositivos de baja potencia, esta ficha aclara que se gana (eficiencia, latencia predecible) y que se pierde (portabilidad, flexibilidad de resolucion y contexto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2-VL (transformer multimodal vision-lenguaje), compilada para SiMa.ai MLA |
| Parametros totales | 3B (aproximadamente 3.000 millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4096 tokens (build distribuido); recompilable a 8192 |
| Tipos de cuantizacion | A16W4 (activaciones BF16, pesos de lenguaje INT4) con excepciones de precision mixta del checkpoint pre-cuantizado; se menciona tambien A16W8 |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; consultar terminos del modelo base LiquidAI/LFM2-VL-3B) |
| Formato de pesos | artefactos compilados para LLiMa/Neat (no safetensors ni GGUF estandar); repo de 35,7 GB |
| Resolucion de entrada | 512x512 fija (fijada en compilacion) |
| Runtime | LLiMa sobre SiMa.ai Neat Runtime |
| Hardware objetivo | SiMa.ai Modalix |
| Pre-cuantizacion | AutoRound |

## Arquitectura y entrenamiento

El modelo subyacente es LFM2-VL-3B de Liquid AI, un modelo vision-lenguaje que combina un codificador visual con un modelo de lenguaje LFM2. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base y no se reproducen aqui. Lo que si se documenta es el proceso de adaptacion: el checkpoint original se pre-cuantiza con AutoRound (cuantizacion post-entrenamiento con ajuste de pesos) y despues se compila con el SiMa Model Compiler para el acelerador MLA de Modalix.

La innovacion tecnica de esta version no esta en el entrenamiento sino en el despliegue: se fija la resolucion de entrada a 512x512 en tiempo de compilacion para maximizar el throughput, se limita el contexto a 4096 tokens para acotar el consumo de KV-cache en el dispositivo, y se retienen excepciones de precision mixta del checkpoint pre-cuantizado para preservar exactitud en capas sensibles. El esquema A16W4 mantiene activaciones en BF16 mientras comprime los pesos de lenguaje a INT4, un compromiso habitual en inferencia embebida. El contexto es un presupuesto compartido entre tokens de entrada y tokens generados.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Procesamiento de una imagen de 512x512 por peticion a la resolucion compilada.
- Generacion de texto puro sin imagen, con el componente de lenguaje funcionando de forma autonoma.
- Razonamiento basico y respuesta conversacional multi-turno dentro del limite de 4096 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el contexto de 4096 tokens limita cadenas largas de razonamiento.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Inspeccion visual en el borde: un dispositivo Modalix con camara puede clasificar, describir o responder preguntas sobre imagenes de 512x512 en el propio equipo, sin enviar datos a la nube, con TTFT de aproximadamente 0,39 s incluyendo decodificacion y codificacion visual.
- Asistente multimodal embebido: la aplicacion GenAI Multimodal Assistant de SiMa.ai permite montar un asistente que recibe imagen y texto y responde de forma conversacional; el modelo encaja por su latencia estable y su consumo acotado.
- Control de calidad industrial por vision: con resolucion fija de 512x512 y throughput de unos 37 tokens/s, el modelo puede generar informes textuales sobre defectos detectados en una linea de produccion en tiempo casi real.
- Procesamiento de documentos escaneados: lectura de formularios o etiquetas y extraccion de campos en texto, siempre que el documento se adapte a 512x512 o se trocee en regiones.
- Asistencia a personas con discapacidad visual: descripcion de escenas capturadas por camara en dispositivos portatiles, donde la inferencia local evita dependencia de conectividad.
- Prototipado de producto en hardware dedicado: validar la viabilidad de un VLM de 3B en un SoC antes de comprometerse con un desarrollo a medida, usando el runtime LLiMa y las APIs compatibles con OpenAI u Ollama que ofrece SiMa.ai.
- Filtrado y moderacion de contenido visual en el dispositivo: analisis de imagenes entrantes con baja latencia y sin salida de datos del equipo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan mediciones de inferencia en el dispositivo Modalix con MoLE, batch size 1 y `max_new_tokens=128`:

| Entrada (tokens de texto) | TTFT medio (s) | Tasa de generacion (tokens/s) |
|---:|---:|---:|
| 128 | 0,08 | 37,62 |
| 256 | 0,14 | 37,56 |
| 512 | 0,28 | 37,24 |
| 1024 | 0,57 | 36,76 |
| 2048 | 1,19 | 34,81 |
| 3072 | 2,03 | 33,97 |

| Modalidad | Resolucion | TTFT medio (s) | Tasa de generacion (tokens/s) | Tokens generados (media) |
|---|---:|---:|---:|---:|
| Imagen + texto | 512x512 | 0,39 | 37,66 | 194 |

Las mediciones de texto puro excluyen la codificacion y proyeccion visual; las de imagen incluyen decodificacion, preprocesado, codificacion visual, proyeccion, prefill del modelo de lenguaje y primer token generado. La tasa de generacion se mide despues del primer token.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix con el runtime Neat instalado (LLiMa se instala como parte de Neat).
- VRAM: no aplica en el sentido convencional de GPU; el modelo compilado ocupa espacio en el almacenamiento del dispositivo (repo de 35,7 GB) y consume memoria del acelerador MLA y KV-cache en funcion del contexto.
- GPU recomendadas: no disponible; el artefacto no esta pensado para GPU de escritorio ni para A100/H100/RTX 4090.
- Cabe en GPU de consumo: no, en el formato compilado; el modelo base LFM2-VL-3B podria ejecutarse en GPU de consumo, pero esta version no.
- Opciones de despliegue: CLI `llima run`, aplicacion GenAI Multimodal Assistant y servidor GenAI con APIs compatibles con OpenAI u Ollama, todos sobre Modalix.
- Latencia y throughput: TTFT de 0,08 a 2,03 s segun longitud de entrada; generacion de 33,97 a 37,66 tokens/s; con imagen de 512x512, TTFT de 0,39 s y 37,66 tokens/s.
- Recompilacion: es posible generar un build de 8192 tokens modificando `--max_num_tokens` en `compile.sh`, con mayor requisito de KV-cache que debe caber en el dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada visual | Despliegue | Licencia |
|---|---:|---:|---|---|---|
| LFM2-VL-3B-Autoround-a16w4 (este) | 3B | 4096 (hasta 8192 recompilando) | 512x512 fija | SiMa.ai Modalix (LLiMa/Neat) | other |
| LiquidAI/LFM2-VL-3B (base) | 3B | no disponible en esta informacion | resolucion dinamica | GPU/CPU con frameworks estandar | licencia de Liquid AI |
| Alternativas VLM de 3B en formato GGUF | no disponible | no disponible | variable | llama.cpp, Ollama | variable |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto, resolucion y via de despliegue.

## Limitaciones y advertencias

- Cuantizacion A16W4: aunque se busca mantener la exactitud, pueden aparecer desviaciones menores respecto al modelo en precision completa.
- Resolucion fija de 512x512: la arquitectura LFM2-VL admite resolucion dinamica, pero este build la fija en compilacion; imagenes de otra relacion de aspecto o con texto pequeno pueden degradar el rendimiento.
- Contexto limitado a 4096 tokens compartidos entre entrada y salida; insuficiente para documentos largos o razonamiento multi-paso extenso.
- Dependencia total del hardware SiMa.ai Modalix y del runtime propietario Neat/LLiMa; no es portable a GPU convencional ni a llama.cpp, vLLM u Ollama estandar.
- Licencia "other": es imprescindible revisar los terminos del modelo base LiquidAI/LFM2-VL-3B antes de cualquier uso comercial.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano sin evaluacion previa.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en tareas visuales con imagenes de baja resolucion.
- Sin datos publicados de benchmarks academicos ni de sesgos conocidos en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa de esta build concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simaai/LFM2-VL-3B-Autoround-a16w4
- Modelo base: https://huggingface.co/LiquidAI/LFM2-VL-3B
- Guia de inicio de SiMa.ai Neat: https://developer.sima.ai/software/getting-started/
- Aplicacion GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
- Servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Ejecutar un VLM: https://developer.sima.ai/software/tutorials/run-a-vlm
