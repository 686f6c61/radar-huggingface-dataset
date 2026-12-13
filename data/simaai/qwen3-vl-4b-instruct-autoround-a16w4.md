# simaai/Qwen3-VL-4B-Instruct-Autoround-a16w4

## Resumen

Qwen3-VL-4B-Instruct-Autoround-a16w4 es una compilación del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, optimizada y empaquetada por SiMa.ai para su plataforma de hardware Modalix, orientada a inferencia en el borde (edge). No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue: parte del checkpoint oficial de 4B parámetros, lo pre-cuantiza con AutoRound a un esquema A16W4 (activaciones BF16, pesos del modelo de lenguaje en INT4) y lo compila para ejecutarse sobre la NPU de Modalix mediante el runtime LLiMa.

La relevancia de esta ficha es practica: demuestra como un VLM de 4B parámetros, originalmente pensado para GPUs, puede ejecutarse en un SoC embebido con un contexto recortado a 4096 tokens y una resolución de imagen fija de 448x448. El resultado es un modelo image-text-to-text con latencias de primer token (TTFT) en el rango de 0,14 a 4,92 segundos según la longitud de entrada y una tasa de generación de aproximadamente 16-24 tokens por segundo en el dispositivo.

El repositorio tiene un tamano de 36 GB, lo que refleja los artefactos compilados y los pesos empaquetados para el compilador de SiMa, no el peso del modelo en precision completa. La licencia es Apache 2.0, heredada del modelo base. Creado en enero de 2026 y actualizado en noviembre de 2026, es un artefacto de nicho con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-language, vision encoder + proyector + LLM decoder) |
| Parametros totales | 4B (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4096 tokens (build publicado); recompilable a 8192 tokens |
| Tipos de cuantizacion | A16W4 (activaciones BF16, pesos del LLM INT4) con excepciones de precision mixta heredadas del checkpoint pre-cuantizado; pre-cuantizacion con AutoRound |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos compilados para SiMa.ai Modalix (runtime LLiMa); no safetensors ni GGUF estandar |
| Resolucion de entrada | 448x448 fija (compilada) |
| Runtime | LLiMa (parte del Neat runtime de SiMa.ai) |
| Hardware objetivo | SiMa.ai Modalix |
| Tamano del repositorio | 36,0 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-VL, un modelo vision-language de la familia Qwen3 que combina un codificador visual con un decodificador de lenguaje tipo transformer. El checkpoint base es Qwen/Qwen3-VL-4B-Instruct, ya ajustado por instrucciones por el equipo de Qwen. Esta version de SiMa.ai no reentrena el modelo: aplica cuantizacion post-entrenamiento con AutoRound para generar un checkpoint A16W4, conserva las excepciones de precision mixta del checkpoint pre-cuantizado y despues compila el grafo para la NPU de Modalix con el compilador de SiMa.

Las modificaciones respecto al modelo original son de despliegue, no de aprendizaje: contexto recortado a 4096 tokens (ampliable a 8192 recompilando con `--max_num_tokens 8192` en `compile.sh`), resolucion de imagen fijada a 448x448 en tiempo de compilacion para maximizar throughput, y empaquetado de pesos en el formato que consume el runtime LLiMa. No se documentan en la informacion disponible los detalles del dataset de entrenamiento original, el numero de tokens vistos ni las etapas de RLHF/DPO del modelo base; esos datos corresponden a la model card de Qwen, no a este repositorio.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del LLM de Qwen3-VL-4B-Instruct.
- Comprension de imagenes y respuesta texto-a-partir-de-imagen (image-text-to-text) con una unica imagen de 448x448 por peticion en el build compilado.
- Generacion de codigo y matematicas: capacidades propias del modelo base, sujetas a la degradacion por cuantizacion INT4 en los pesos del LLM.
- Soporte multilingue: no disponible en la informacion proporcionada para este artefacto concreto; depende del modelo base.
- Tool calling / function calling: no documentado en esta model card; debe verificarse contra la del modelo base.
- Razonamiento agente multi-paso: no documentado en esta model card.
- Modo thinking: no documentado para este artefacto; el nombre "Instruct" sugiere comportamiento de instrucciones sin modo de razonamiento explicito, pero no se confirma.
- Servido mediante APIs compatibles con OpenAI u Ollama a traves del flujo GenAI server de SiMa.ai.
- Ejecucion local en dispositivo embebido sin GPU dedicada.

## Casos de uso

- Asistente multimodal en el borde: desplegar un VLM en un dispositivo Modalix para responder preguntas sobre imagenes capturadas por camaras locales, sin enviar datos a la nube. La TTFT de 0,35 s con imagen de 448x448 y 23,31 tokens/s lo hace viable para interaccion en tiempo casi real.
- Inspeccion visual en entornos industriales: analizar imagenes fijas de 448x448 de lineas de produccion o equipos y generar descripciones o alertas textuales, aprovechando que el modelo corre en hardware de bajo consumo integrado en la planta.
- Atencion al cliente en kioscos o terminales: gestionar conversaciones multi-turno de hasta 4096 tokens con soporte opcional de imagen (por ejemplo, el usuario muestra un producto o un recibo) en un terminal con NPU Modalix.
- Procesamiento de documentos escaneados: extraer y describir contenido de imagenes de documentos a resolucion fija, integrado en flujos de digitalizacion on-premise donde no se permite salida de datos.
- Automatizacion de accesibilidad: generar descripciones textuales de imagenes para personas con discapacidad visual en dispositivos empotrados, con latencias de generacion de 16-24 tokens/s suficientes para lectura asistida.
- Prototipado de productos edge con IA generativa: usar el runtime LLiMa y las APIs compatibles con OpenAI/Ollama para validar rapidamente una aplicacion multimodal sobre Modalix antes de invertir en hardware mayor.
- Demostraciones y evaluaciones de cuantizacion: comparar el comportamiento A16W4 frente al modelo base en tareas de imagen y texto, usando el script de compilacion para generar variantes de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de latencia y throughput en el dispositivo Modalix.

Generacion solo texto (batch 1, `max_new_tokens=128`, medias aritmeticas, sin codificacion de vision):

| Tokens de entrada | TTFT medio (s) | Tasa de generacion (tokens/s) |
|---:|---:|---:|
| 128 | 0,14 | 23,87 |
| 256 | 0,25 | 23,59 |
| 512 | 0,51 | 22,89 |
| 1024 | 1,06 | 21,64 |
| 2048 | 2,46 | 16,90 |
| 3072 | 4,92 | 16,03 |

Generacion imagen + texto (una imagen de 448x448, cinco peticiones nuevas, extremo a extremo incluyendo decodificacion, preprocesado, vision encoder, proyeccion, prefill del LLM y primer token):

| Resolucion de imagen | TTFT medio (s) | Tasa de generacion (tokens/s) | Tokens generados medios |
|---:|---:|---:|---:|
| 448x448 | 0,35 | 23,31 | 456 |

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix con el runtime Neat y LLiMa instalados. El modelo no esta pensado para ejecutarse en GPU convencional ni en CPU generica con llama.cpp u Ollama estandar.
- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta sobre la NPU y memoria del SoC Modalix. No se especifica en la informacion disponible el consumo de memoria del artefacto compilado.
- GPU recomendadas: no aplica. Para ejecutar el modelo base Qwen3-VL-4B-Instruct sin compilar harian falta GPUs con suficiente memoria para 4B parametros en BF16 (aproximadamente 8 GB o mas, incluyendo overhead), pero esa no es la ruta soportada por este repositorio.
- Cabe en GPU consumer: el artefacto compilado no; el modelo base de 4B si cabria en GPUs consumer con 8-12 GB de VRAM en cuantizaciones de 4 bits, pero requeriria otro formato de pesos.
- Opciones de despliegue: CLI `llima run Qwen3-VL-4B-Instruct-Autoround-a16w4`; servidor GenAI de SiMa.ai con APIs compatibles con OpenAI u Ollama; aplicacion de demostracion GenAI Multimodal Assistant.
- Latencia y throughput: TTFT de 0,14 s (128 tokens de texto) a 4,92 s (3072 tokens); 0,35 s con imagen 448x448. Generacion de 16,03 a 23,87 tokens/s en texto y 23,31 tokens/s con imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion de imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Autoround-a16w4 (este) | 4B | 4096 (build publicado) | 448x448 fija | Apache 2.0 | Artefacto compilado para SiMa.ai Modalix |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | no disponible en esta ficha | dinamica (segun arquitectura Qwen3-VL) | Apache 2.0 | Pesos estandar en Hugging Face |
| Otros VLM de ~4B (p. ej. familias tipo PaliGemma, Phi-3.5-vision) | ~3-4B | variable | variable | variable | Pesos estandar; no compilados para Modalix |

La comparacion directa de rendimiento con alternativas no es posible porque no hay benchmarks de calidad publicados para este artefacto. La diferencia clave frente al modelo base es el contexto recortado (4096 frente al contexto nativo de Qwen3-VL), la resolucion fija y la cuantizacion INT4, a cambio de ejecucion en hardware embebido.

## Limitaciones y advertencias

- Cuantizacion A16W4: los pesos del LLM en INT4 pueden introducir desviaciones menores respecto al modelo en precision completa; la propia model card lo reconoce.
- Contexto limitado a 4096 tokens en el build publicado, que incluye tanto entrada como salida. Para conversaciones largas o documentos extensos es insuficiente; se puede recompilar a 8192 tokens, pero aumenta el uso de KV-cache y debe caber en el dispositivo.
- Resolucion de imagen fija a 448x448: no se soportan resoluciones dinamicas en este build, lo que penaliza imagenes con texto fino o detalles pequenos.
- Dependencia de hardware propietario: solo funciona en SiMa.ai Modalix con el runtime Neat/LLiMa; no es portable a GPU, CPU o entornos cloud convencionales.
- Idiomas soportados no documentados para este artefacto; la cobertura linguistica depende del modelo base y no se verifica aqui.
- Riesgo de alucinacion: inherente a los VLM de esta escala, especialmente en descripcion de imagenes con poco detalle o texto pequeno; no hay evaluacion publicada de fidelidad visual para este build.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3-VL-4B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue requiere hardware y runtime de SiMa.ai, cuyas condiciones de uso son independientes.
- Cero descargas y cero likes en el momento de la consulta: ecosistema muy reducido, poca validacion comunitaria y soporte limitado fuera de la documentacion oficial de SiMa.ai.
- No se documentan capacidades de tool calling, agentes ni modo thinking para este artefacto concreto; conviene verificar contra la model card del modelo base antes de disenar flujos que dependan de ellas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/simaai/Qwen3-VL-4B-Instruct-Autoround-a16w4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guia de inicio de SiMa.ai Neat: https://developer.sima.ai/software/getting-started/
- Aplicacion de demostracion GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
- Servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Ejecutar un VLM: https://developer.sima.ai/software/tutorials/run-a-vlm
