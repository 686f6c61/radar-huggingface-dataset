# VixoStudio/WinLLM-Ember-1.0-GGUF

## Resumen

WinLLM Ember 1.0 es un modelo de lenguaje de 0,5 mil millones de parametros publicado por VixoStudio en formato GGUF para su ejecucion local con llama.cpp y runners compatibles. Se obtiene mediante un pipeline de ajuste QLoRA, fusion de pesos y cuantizacion Q4_0 sobre la base huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3, perteneciente a la familia Qwen2.5. El modelo se presenta como asistente conversacional y de proposito general orientado a matematicas, fisica, quimica, idiomas, historia y programacion, sin rechazos plantillados.

Su relevancia practica radica en el consumo reducido de recursos: el archivo principal Q4_0 ocupa 335,85 MiB y requiere entre 2 y 3 GB de RAM, por lo que puede ejecutarse en equipos sin GPU dedicada. La ventana de contexto es muy limitada (1024 tokens por defecto, 2048 como maximo), lo que restringe su uso a conversaciones cortas y tareas acotadas.

La licencia es Apache 2.0 y los idiomas declarados son rusol y ingles. El repositorio tiene un unico archivo cuantizado y fue creado el 29 de diciembre de 2026, sin descargas ni valoraciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), optimizada para GGUF |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens por defecto; maximo 2048 |
| Tipos de cuantizacion | Q4_0 (unico archivo publicado) |
| Idiomas soportados | Ruso e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de prompt chatml |
| Tamano del archivo principal | 335,85 MiB (352.160.032 bytes) |
| SHA-256 del archivo principal | 84c35ad88397cbb9785173eafa26a487c4b57208c17b4cb4491ce1a64a91bc72 |
| Memoria RAM recomendada | 2-3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 en su variante Instruct de 0,5B, con atencion causal estandar y sin mecanismos de estado recurrente ni mezcla de expertos. La base utilizada es la version abliterada de huihui-ai, un ajuste que elimina la direccion de rechazo en los pesos de la Instruct original.

Sobre esa base, VixoStudio aplica un pipeline propietario denominado WinLLM consistente en QLoRA, fusion de pesos y cuantizacion a GGUF Q4_0, entrenando sobre una mezcla de datos propia no especificada. No se publica informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni datos de evaluacion. Las notas de version describen el modelo como un "catalogo de arranque" basado en un GGUF abliterado verificado.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chatml.
- Respuesta a preguntas generales de matematicas, fisica, quimica, idiomas, historia y programacion segun la model card.
- Capacidad de cambio de idioma: responde en el idioma del usuario dentro de ruso e ingles.
- Comportamiento sin rechazos plantillados ni notaciones de moderacion, derivado del ajuste abliterado de la base.
- Compatibilidad con llama.cpp, llama-server y runners que acepten GGUF y plantillas Jinja.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Asistente local en escritorio: ejecucion con llama-cli o llama-server en un equipo con 2-3 GB de RAM disponibles, utiles para consultas rapidas sin conexion a red ni GPU dedicada.
- Generacion de respuestas cortas en entornos embebidos: el archivo de 335,85 MiB cabe en dispositivos de almacenamiento reducido y se carga en pocos segundos.
- Prototipado de pipelines RAG con ventana corta: como componente de resumen o reescritura de fragmentos de hasta 1024 tokens, por ejemplo para normalizar entradas antes de pasarlas a un modelo mayor.
- Chat de apoyo en idioma ruso o ingles: el modelo declara respuesta en el idioma del usuario, lo que permite usarlo como interfaz conversacional bilingue para usuarios de esos idomas.
- Servicio HTTP compatible con OpenAI: llama-server expone una API HTTP compatible, lo que permite integrar el modelo en aplicaciones existentes sin reescribir la capa de cliente.
- Evaluacion de tecnicas de cuantizacion y abliteracion en investigacion: al ser un GGUF Q4_0 pequeño con hash verificable, sirve como caso de estudio reproducible para medir perdida de calidad por cuantizacion frente a la base de 0,5B.
- Aprendizaje y docencia de despliegue local: ejemplo minimalista para demostrar el ciclo completo de descarga, arranque con `--jinja` y consumo de la API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: 2-3 GB de RAM recomendados por el autor; el archivo GGUF pesa 335,85 MiB.
- GPU: no requiere GPU dedicada; puede ejecutarse integramente en CPU.
- GPU consumer: cabe en cualquier tarjeta con al menos 1-2 GB de VRAM efectiva, incluidas graficas integradas recientes; funciona en configuracion solo CPU.
- Despliegue: llama-cli y llama-server (API HTTP compatible con OpenAI) con `llama-cli -m WinLLM-Ember-1.0-Q4_0.gguf -c 1024 -ngl auto --jinja`; tambien runners compatibles con GGUF (Ollama, si se importa el archivo localmente).
- Contexto de ejecucion: -c 1024 recomendado, con 2048 como maximo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WinLLM Ember 1.0 | 0,5B | 1024 (max. 2048) | Q4_0 | ru, en | Apache 2.0 | GGUF |
| huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3 (base) | 0,5B | no disponible en la informacion | safetensors (base) | no disponible | Apache 2.0 | pesos completos |
| Qwen2.5-0.5B-Instruct (familia base) | 0,5B | no disponible en la informacion | multiples cuantizaciones de terceros | no disponible | Apache 2.0 | safetensors y GGUF de terceros |

## Limitaciones y advertencias

- Modelo de 0,5B con contexto efectivo de 1024 tokens: probable perdida de coherencia en cadenas largas de razonamiento, repeticiones y errores en tareas complejas.
- Riesgo alto de alucinacion de hechos, cifras y citas; la propia model card recomienda verificar informacion critica.
- Cuantizacion Q4_0 unica: no se publican versiones de mayor precision para comparar calidad.
- Cobertura idiomatica limitada a ruso e ingles; el castellano no esta entre los idiomas soportados.
- Base abliterada: no garantiza la ausencia de contenido inapropiado o inexacto; el filtrado en produccion recae sobre el usuario.
- No sustituye asesoramiento legal, medico ni financiero.
- Licencia Apache 2.0 permite uso comercial, pero exige conservar avisos de copyright y texto de licencia; los pesos se ofrecen "como estan", sin garantia de idoneidad.
- Sin datos de benchmarks publicados que permitan validar las capacidades declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Ember-1.0-GGUF
- Modelo base: huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3 (referenciado en los metadatos; no se proporciona URL directa)
- No disponibles: paper, blog del autor, repositorio de codigo, demo ni datos de benchmarks.
