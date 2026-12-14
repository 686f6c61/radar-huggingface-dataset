# simaai/LFM2-VL-1.6B-Autoround-a16w4

## Resumen

LFM2-VL-1.6B-Autoround-a16w4 es una compilación optimizada del modelo vision-language LiquidAI/LFM2-VL-1.6B, publicada por SiMa.ai para su plataforma de hardware de borde Modalix. El modelo original, desarrollado por Liquid AI, es un transformer multimodal de 1.600 millones de parámetros que procesa entradas de imagen y texto y genera texto, orientado a inferencia en dispositivos embebidos. Esta variante concreta no es un modelo nuevo: es un artefacto precompilado y cuantizado que se ejecuta sobre el runtime LLiMa de SiMa.ai, no sobre frameworks estándar como PyTorch o vLLM.

La relevancia de esta ficha radica en que ejemplifica el patrón de despliegue de modelos generativos en aceleradores de borde con cuantización agresiva. Los pesos del componente lingüístico se almacenan en INT4 con activaciones en BF16 (esquema A16W4), tras un proceso de cuantización previa con AutoRound. La compilación fija la resolución de entrada en 512x512 y el contexto en 4.096 tokens, con la posibilidad de recompilar para 8.192 tokens si el dispositivo lo permite.

El repositorio ocupa 25,2 GB, un tamaño desproporcionado respecto a los 1.600 millones de parámetros del modelo, lo que sugiere que incluye artefactos de compilación, gráficos intermedios y múltiples variantes de pesos más allá del checkpoint final. El modelo no es utilizable fuera del hardware Modalix: la librería declarada es `llima` y la model card indica explícitamente `inference: false` para el ecosistema Hugging Face convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2-VL (transformer multimodal vision-language); detalles internos del backbone no disponibles en la informacion proporcionada |
| Parametros totales | 1.600 millones (1.6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (compilado); recompilable a 8.192 tokens |
| Tipos de cuantizacion | A16W4 (activaciones BF16, pesos del LM en INT4) con excepciones de precision mixta; la model card menciona tambien A16W8 como variante |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; consultar terminos del modelo base LiquidAI/LFM2-VL-1.6B) |
| Formato de pesos | artefactos compilados para el runtime LLiMa de SiMa.ai Modalix (no safetensors ni GGUF estandar) |
| Resolucion de imagen | 512x512 fija (compilada) |
| Hardware objetivo | SiMa.ai Modalix |
| Libreria | llima |
| Tamano del repositorio | 25,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es LFM2-VL-1.6B de Liquid AI, un modelo vision-language que combina un codificador visual con un modelo de lenguaje LFM2 y una proyeccion multimodal. La model card de esta compilacion no detalla la arquitectura interna del backbone (numero de capas, dimensiones ocultas, mecanismo de atencion), por lo que esos datos no estan disponibles en la informacion proporcionada. Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

Lo que si documenta esta ficha es el pipeline de optimizacion: el checkpoint fuente se cuantizo previamente con AutoRound, una tecnica de cuantizacion post-entrenamiento con ajuste de pesos por redondeo, y despues se compilo con el SiMa Model Compiler para el acelerador MLA de Modalix. La compilacion fija la resolucion de entrada en 512x512 y el presupuesto de contexto en 4.096 tokens, que incluye tanto tokens de entrada como generados. La cuantizacion A16W4 mantiene excepciones de precision mixta heredadas del checkpoint pre-cuantizado, lo que habitualmente protege capas sensibles (embeddings, cabezas de atencion o proyecciones) de la perdida de precision del INT4.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos multi-turno con soporte de imagen.
- Procesamiento de una imagen de 512x512 por peticion, con codificacion visual y proyeccion integradas en el grafo compilado.
- Generacion de texto autoregresiva con decodificacion token a token; la model card reporta tasas de generacion de aproximadamente 62-74 tokens por segundo segun la carga.
- Capacidades de razonamiento y codigo del modelo base LFM2-VL: no verificadas de forma independiente en esta compilacion, por lo que deben tratarse como heredadas y sujetas a la perdida de precision de la cuantizacion.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente visual en dispositivos de borde: el modelo se ejecuta integramente en el SoC Modalix sin conexion a la nube, lo que permite desplegar asistencia basada en camara en entornos con requisitos de privacidad o conectividad limitada, como inspeccion industrial o retail.
- Descripcion de imagenes para accesibilidad: con una latencia de primer token de 0,26 s para una imagen de 512x512, es viable integrarlo en aplicaciones de lectura de escenas en tiempo casi real sobre hardware empotrado.
- Control de calidad visual en linea de produccion: la resolucion fija de 512x512 y el throughput de unos 74 tokens/s permiten clasificar y describir defectos en piezas capturadas por camara dentro de un ciclo de inspeccion.
- Extraccion de informacion de documentos y etiquetas: el modelo puede responder preguntas sobre imagenes de formularios, tickets o etiquetas, con el contexto de 4.096 tokens suficiente para prompts de instruccion mas la respuesta.
- Robotica y agentes embebidos: la API compatible con OpenAI y Ollama del servidor GenAI de SiMa.ai facilita integrar el modelo como modulo de percepcion en pipelines de agentes que ya hablan esos protocolos.
- Prototipado de producto multimodal: para equipos que desarrollan sobre Modalix, este artefacto precompilado evita el ciclo de cuantizacion y compilacion, permitiendo validar la experiencia de usuario antes de invertir en un build propio con contexto de 8.192 tokens.
- Demostraciones interactivas en ferias o entornos sin red: el modelo se ejecuta con el comando `llima run` y la aplicacion GenAI Multimodal Assistant, lo que simplifica montar demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de latencia y throughput en el dispositivo Modalix, con batch size 1, cuatro muestras por longitud de entrada y `max_new_tokens=128`.

Generacion solo texto (sin imagen):

| Tokens de entrada | TTFT medio (s) | Tasa de generacion media (tokens/s) |
|---:|---:|---:|
| 128 | 0,05 | 72,38 |
| 256 | 0,07 | 72,41 |
| 512 | 0,13 | 71,48 |
| 1024 | 0,25 | 70,09 |
| 2048 | 0,55 | 64,76 |
| 3072 | 0,99 | 62,49 |

Generacion imagen + texto (una imagen de 512x512, cinco peticiones nuevas, extremo a extremo):

| Resolucion de imagen | TTFT medio (s) | Tasa de generacion media (tokens/s) | Tokens generados medios |
|---:|---:|---:|---:|
| 512x512 | 0,26 | 74,06 | 208 |

El TTFT en el caso multimodal incluye decodificacion y preprocesado de imagen, codificacion visual, proyeccion, prefill del modelo de lenguaje y el primer token generado.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix con el runtime Neat instalado. El modelo no se ejecuta en GPU convencionales ni en CPU con llama.cpp, Ollama o vLLM.
- VRAM estimada: no aplica en el sentido convencional; el modelo reside en la memoria del acelerador MLA de Modalix. No se especifica la huella de memoria exacta en la informacion proporcionada.
- GPU recomendadas: no aplica; no hay soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no, el artefacto esta compilado para un acelerador especifico.
- Opciones de despliegue: CLI `llima` (`llima run LFM2-VL-1.6B-Autoround-a16w4`), servidor GenAI con APIs compatibles con OpenAI y Ollama, y la aplicacion de demo GenAI Multimodal Assistant.
- Almacenamiento: el repositorio ocupa 25,2 GB; el modelo se instala por defecto en `/media/nvme/llima/models`, configurable mediante la variable `LLIMA_MODELS_PATH`.
- Latencia y throughput: TTFT de 0,05-0,99 s en texto segun longitud de entrada y 0,26 s con imagen de 512x512; throughput de 62-74 tokens/s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar el rendimiento de esta compilacion con alternativas. La comparativa se limita a caracteristicas de despliegue.

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| LFM2-VL-1.6B-Autoround-a16w4 (este) | 1,6B | 4.096 tokens | Compilado LLiMa, A16W4 | SiMa.ai Modalix | other |
| LiquidAI/LFM2-VL-1.6B (base) | 1,6B | no disponible en la informacion proporcionada | Pesos originales del autor | GPU convencional | otra licencia de Liquid AI |
| Alternativas de VLM de ~2B en formato GGUF | variable | variable | GGUF | CPU/GPU de consumo | variable |

No se dispone de informacion suficiente para comparar con modelos como Qwen2-VL-2B, SmolVLM o PaliGemma en terminos de calidad, ya que no hay benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware: el modelo solo funciona en SiMa.ai Modalix con el runtime Neat y LLiMa; no es portable a otros aceleradores ni frameworks.
- Cuantizacion A16W4: aunque la model card afirma que mantiene alta precision, pueden producirse desviaciones menores respecto al modelo en precision completa, especialmente en tareas de razonamiento o generacion de codigo.
- Resolucion fija de 512x512: la arquitectura LFM2-VL original soporta resoluciones dinamicas, pero esta compilacion las fija para maximizar el rendimiento; imagenes de otra relacion de aspecto requeriran redimensionado, con la consiguiente perdida de detalle.
- Contexto limitado a 4.096 tokens compartidos entre entrada y salida; ampliarlo a 8.192 exige recompilar y disponer de memoria KV suficiente en el dispositivo.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento correcto en castellano u otras lenguas sin validacion previa.
- Licencia "other": los terminos de uso comercial dependen de la licencia del modelo base de Liquid AI y de las condiciones de SiMa.ai; es necesario revisarlas antes de un despliegue en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; en tareas de descripcion visual o extraccion de datos de documentos debe acompanarse de validacion o umbrales de confianza.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base y los del dataset de entrenamiento original.
- Sin benchmarks de calidad publicados: no es posible evaluar la degradacion introducida por la cuantizacion sin pruebas propias en el dispositivo.
- Repositorio de 25,2 GB: el espacio de almacenamiento en el dispositivo es un requisito practico a planificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simaai/LFM2-VL-1.6B-Autoround-a16w4
- Modelo base: https://huggingface.co/LiquidAI/LFM2-VL-1.6B
- Guia de inicio de SiMa.ai Neat: https://developer.sima.ai/software/getting-started/
- Aplicacion de demo GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
- Tutorial para servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Tutorial para ejecutar un VLM: https://developer.sima.ai/software/tutorials/run-a-vlm
