# vycecrash/qwen3-coder-30b-vyce

## Resumen

Qwen3-Coder-30B-A3B-Vyce es una conversión cuantizada a int4 del modelo Qwen/Qwen3-Coder-30B-A3B-Instruct, empaquetada en el formato de contenedor que consume el motor de inferencia colibrì. No se trata de un checkpoint oficial de Qwen: los pesos son los del equipo Qwen, publicados bajo licencia Apache 2.0, y este repositorio únicamente cambia cómo se almacenan. El objetivo es ejecutar un modelo de código de 30B parámetros totales con 3,3B activos por token en la CPU de una máquina convencional, sin GPU.

La relevancia de esta conversión radica en su enfoque de streaming de expertos: el modelo MoE completo ocupa 19 GB en disco repartidos en 49 shards, y el motor colibrì mantiene en RAM únicamente un subconjunto de expertos por capa, ajustable mediante el parámetro `--cap` (de 8 a 128 expertos por capa). Con los 128 expertos residentes el consumo es de aproximadamente 15-17 GB, mientras que con 32 expertos baja a 6,5 GB, lo que permite desplegarlo en equipos de 16 GB de RAM.

El modelo está pensado exclusivamente para generación de texto y tool calling, sin modo de razonamiento (thinking) ni capacidades de visión. No carga en transformers ni en vLLM: requiere el motor `qwen36` de colibrì, con soporte de Qwen3 MoE a partir del PR #1828. El contexto nativo es de 262.144 tokens, aunque colibrì arranca por defecto en 8.192 y permite ampliarlo mediante la variable `Q36_MAXT`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3MoeForCausalLM (transformer MoE, 48 capas, atención completa) |
| Parametros totales | 30B |
| Parametros activos | 3,3B por token |
| Longitud de contexto | 262.144 tokens nativos; colibrì por defecto 8.192 (ampliable con `Q36_MAXT`) |
| Tipos de cuantizacion | Expertos enrutados int4 group-scaled (gs64, nibbles U8 + escala F32); resto de pesos en F16, cuantizados a int8 en carga por defecto (`COLI_DENSE_I8=0` los mantiene en f32) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario de colibrì (49 shards, 19,4 GB); no compatible con safetensors/GGUF estándar |
| Hidden size | 2048 |
| Cabezas de atención | 32 query, 4 key/value de 128 dimensiones, RMSNorm en q y k |
| Expertos | 128 expertos enrutados de anchura 768, routing top-8 renormalizado, sin experto compartido |
| Vocabulario | 151.936 tokens |
| RoPE | rotary sobre la cabeza completa, theta 1e7 |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3MoeForCausalLM, un transformer de mezcla de expertos con 48 capas de atención completa (sin atención lineal ni SSM). Cada capa dispone de 128 expertos enrutados de anchura 768 con routing top-8 renormalizado y sin experto compartido, lo que da lugar a 30B parámetros totales pero solo 3,3B activos por token. La atención usa 32 cabezas de query y 4 de key/value de 128 dimensiones, con RMSNorm aplicado sobre q y k, y RoPE sobre la cabeza completa con theta 1e7. El tamaño oculto es 2048 y el vocabulario de 151.936 tokens.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados ni las fases de RLHF/DPO del modelo original en la información proporcionada. La conversión realizada en este repositorio consiste en requantizar los expertos enrutados a int4 con una escala por cada 64 entradas, convertir el resto de pesos (atención, normas, router, embeddings y cabeza) a F16, añadir un fichero `qwen36_meta.json` que describe la arquitectura al motor y escribir el README. El proceso de conversión se reproduce con `tools/convert_qwen36.py --ebits 4 --gs 64` y tarda menos de un minuto en la máquina de referencia.

## Capacidades

- Generación de texto y código: el modelo está especializado en tareas de programación, con soporte para múltiples lenguajes y generación de código a partir de lenguaje natural.
- Tool calling / function calling: sigue la API de OpenAI. El gateway de colibrì renderiza el formato XML propio del modelo (idéntico byte a byte al `chat_template.jinja` del release original) y convierte las llamadas en `tool_calls` con argumentos tipados según el esquema enviado.
- Conversación multi-turno: pipeline de text-generation con soporte conversacional.
- Sin modo de razonamiento (thinking): el modelo no dispone de thinking mode, a diferencia de otras variantes de la familia Qwen3.
- Sin visión: no procesa imágenes.
- Capacidades multilingües limitadas: el tag de idioma declarado es únicamente `en` (inglés).
- No soporta agentes de forma nativa más allá de lo que permite el tool calling estándar.

## Casos de uso

- Asistencia de código en local sin GPU: el modelo puede generar y completar código en una máquina de sobremesa con 16 GB de RAM usando `--cap 32` (6,5 GB residentes), lo que lo hace adecuado para entornos sin acceso a GPU o con restricciones de hardware.
- Autocompletado y generación de funciones en editores: con el motor `coli serve` exponiendo una API compatible con OpenAI, se puede integrar en plugins de IDE que envíen prompts de código y reciban completaciones, aprovechando el tool calling para consultar definiciones de símbolos.
- Pipelines de CI/CD para generación de tests: el modelo puede generar pruebas unitarias a partir de fragmentos de código en un paso de integración continua, ejecutándose en runners con CPU y RAM moderada (15-17 GB con todos los expertos residentes).
- Automatización de tareas de refactorización por lotes: procesar ficheros de código en batch con `coli chat` y un contexto de 8.192 tokens por defecto, suficiente para funciones y módulos individuales, sin necesidad de infraestructura GPU.
- Servicio de chat para documentación técnica: desplegar `coli web` como interfaz de consulta sobre documentación de APIs, con tool calling para recuperar fragmentos de la base de conocimiento y responder en inglés.
- Prototipado de agentes de código en hardware de consumo: usar el endpoint compatible con OpenAI para construir agentes que invoquen herramientas (ejecutar tests, leer ficheros) en un entorno de desarrollo local, aceptando la latencia de CPU (8,5-13 tok/s en decodificación, ~2 minutos de procesamiento de prompt en frío para prompts de ~500 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una evaluación de fidelidad respecto al modelo original en BF16, con una pregunta y respuesta de código de 325 tokens evaluada con teacher forcing:

| Expertos | Pesos densos | Mismo token top-1 que BF16 | Solapamiento top-5 | Diferencia media abs. en log p |
|---|---|---|---|---|
| int4 gs64 (este repo) | int8 (por defecto) | 96,9% | 91,1% | 0,176 |
| int4 gs64 (este repo) | f32 (`COLI_DENSE_I8=0`) | 96,0% | 91,7% | 0,134 |
| int8 | int8 | 95,1% | 95,2% | 0,098 |
| int8 | f32 | 98,1% | 97,8% | 0,022 |

Rendimiento medido en un Ryzen 7 PRO 8700GE (8 núcleos), 64 GB RAM, NVMe, 128 tokens generados desde caché fría, pesos densos en int8:

| Contenedor | Expertos por capa en RAM | Decodificación | RAM residente |
|---|---|---|---|
| int4 gs64 (este repo) | 128 | 8,5 y 9,6 tok/s (dos ejecuciones) | 15,2 GB |
| int4 gs64 (este repo) | 32 | 5,1 tok/s | 6,5 GB |
| int8 | 128 | 6,4 tok/s | 25,1 GB |
| int8 | 32 | 3,8 tok/s | 9,6 GB |

En `coli chat` con todos los expertos en RAM y caché caliente, una respuesta de 577 tokens se emite a 13 tok/s. El procesamiento de prompt es el cuello de botella en CPU: una petición con definiciones de herramientas de ~500 tokens tarda unos dos minutos desde caché fría.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para ejecutarse en CPU. El consumo es de RAM del sistema, no de VRAM.
- RAM necesaria: 15-17 GB con los 128 expertos residentes (`--cap 128`); 6,5 GB con 32 expertos por capa (`--cap 32`); el motor arranca en el mínimo de 8 expertos por capa sin `--cap`, lo que lo hace unas tres veces más lento.
- GPU recomendadas: no aplica; el motor colibrì no usa GPU para este contenedor.
- ¿Cabe en GPU de consumo? No es el caso de uso; el formato no carga en vLLM ni transformers.
- Almacenamiento: 19,4 GB en disco (49 shards), idealmente en NVMe por el streaming de expertos.
- Opciones de despliegue: exclusivamente el motor colibrì (`qwen36`), con los comandos `coli chat`, `coli serve` y `coli web`. No compatible con llama.cpp, Ollama, TGI ni vLLM.
- Latencia y throughput: 8,5-13 tok/s en decodificación con todos los expertos en RAM; 5,1 tok/s con 32 expertos; ~2 minutos de procesamiento de prompt en frío para ~500 tokens. La máquina de referencia es un Ryzen 7 PRO 8700GE de 8 núcleos con 64 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización / formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Vyce (este repo) | 30B / 3,3B | 262.144 (8.192 por defecto en colibrì) | int4 gs64, contenedor colibrì | Apache 2.0 | CPU, motor colibrì |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (original) | 30B / 3,3B | 262.144 | BF16, safetensors | Apache 2.0 | GPU (transformers, vLLM, TGI) |
| Conversión int8 del mismo modelo (referencia en la model card) | 30B / 3,3B | 262.144 | int8, contenedor colibrì, 30 GB | Apache 2.0 | CPU, motor colibrì |

La comparación con alternativas de otros autores no está disponible en la información proporcionada. Frente al original BF16, esta conversión sacrifica fidelidad (96,9% de coincidencia top-1 frente a 98,1% de la variante int8 con pesos densos en f32) a cambio de reducir el espacio en disco de 30 GB a 19 GB y hacer viable la inferencia en CPU.

## Limitaciones y advertencias

- No es el checkpoint oficial: los pesos son de Qwen, pero el empaquetado y la cuantización son de un tercero (vycecrash). No debe tratarse como una release oficial de Qwen.
- Incompatibilidad de formato: no carga en transformers, vLLM, llama.cpp, Ollama ni TGI. Solo funciona con el motor `qwen36` de colibrì (PR #1828 en adelante).
- Pérdida de fidelidad por cuantización: la coincidencia top-1 con BF16 es del 96,9% con pesos densos en int8 y del 96,0% con f32, con una diferencia media absoluta en log p de 0,176 y 0,134 respectivamente. Para usos que requieran máxima fidelidad, la model card recomienda convertir la variante int8 y ejecutarla con `COLI_DENSE_I8=0`.
- Latencia alta en CPU: el procesamiento de prompt puede tardar minutos en frío, lo que desaconseja su uso en aplicaciones interactivas con prompts largos o definiciones de herramientas extensas.
- Sin modo de razonamiento ni visión: no apto para tareas que requieran thinking mode o procesamiento de imágenes.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Sesgos y alucinaciones: no se documentan sesgos conocidos en la información disponible; como todo modelo de lenguaje, existe riesgo de alucinación en código y en tool calling, especialmente con esquemas de herramientas complejos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda conservar el fichero LICENSE original incluido y atribuir al equipo Qwen.
- Contexto por defecto reducido: colibrì arranca en 8.192 tokens pese al contexto nativo de 262.144; ampliarlo con `Q36_MAXT` incrementa el consumo de RAM y la latencia.
- Sin métricas de benchmarks estándar publicadas: no hay datos de MMLU, HumanEval o GSM8K en la información disponible, solo la evaluación de fidelidad frente a BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vycecrash/qwen3-coder-30b-vyce
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct/blob/main/LICENSE
- Motor colibrì (repositorio): https://github.com/JustVugg/colibri
- Soporte de Qwen3 MoE en colibrì (PR #1828): https://github.com/JustVugg/colibri/pull/1828
