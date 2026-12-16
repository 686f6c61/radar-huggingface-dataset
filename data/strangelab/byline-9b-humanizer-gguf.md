# strangelab/byline-9b-humanizer-GGUF

## Resumen

Byline-9b-humanizer-GGUF es la distribucion cuantizada en formato GGUF del modelo strangelab/byline-9b-humanizer, un modelo de generacion de texto de 9B parametros orientado a reescritura de prosa y humanizacion de textos generados por IA. Lo desarrolla el usuario strangelab y esta pensado para ejecutarse localmente en Ollama, llama.cpp y LM Studio, sin depender de APIs externas. Su propuesta diferencial no es el razonamiento generalista, sino la preservacion de hechos y cadencias naturales al reescribir texto, con enfasis explicito en mantener cadenas literales y cifras del texto fuente.

El modelo base declara 8.953.803.264 parametros (aproximadamente 8,95B) y se distribuye bajo licencia Apache 2.0, con soporte exclusivo de ingles. La model card lo vincula a la familia Qwen3.5 (tags qwen3.5 y qwen3.5-9b), aunque no se detalla la arquitectura exacta. El repo GGUF ocupa 15,2 GB e incluye cuantizaciones Q4_K_M (5,68 GB) y Q8_0 (9,53 GB), lo que permite desplegarlo en GPU de consumo.

La relevancia actual del modelo radica en su enfoque "anti-slop": en lugar de competir en benchmarks generales, mide su rendimiento en tareas de reescritura con preservacion de cadenas obligatorias (35/35 en Q4 y Q8) y de cifras del original (19/20 en Q4, 18/20 en Q8). Es una herramienta especializada para editores, redactores tecnicos y pipelines que necesitan pasar notas o borradores a prosa sin perder datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags del autor; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,68 GB), Q8_0 (9,53 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Los tags de la model card lo asocian a Qwen3.5-9B, lo que sugiere una arquitectura transformer decoder-only de aproximadamente 9B parametros, pero no se publican datos sobre numero de capas, dimensiones de atencion, cabezas, ni sobre la composicion del dataset de entrenamiento o si se aplicaron tecnicas de RLHF o DPO.

La model card si documenta el proceso de cuantizacion y evaluacion: los ficheros GGUF derivan del modelo strangelab/byline-9b-humanizer y se han validado con un conjunto propio de 20 prompts de escritura, seis de ellos documentos largos. Tambien se mencionan tecnicas de aceleracion compatibles con llama.cpp, como prompt lookup y DFlash Q4, con mediciones de latencia en Apple M4. No se aportan detalles sobre innovaciones arquitectonicas propias.

## Capacidades

- Generacion y reescritura de texto en ingles orientada a prosa natural y estilo humano.
- Humanizacion de borradores generados por IA ("anti-slop"), con enfasis en cadencia y variacion estilistica.
- Transformacion de notas y vinetas en parrafos redactados (notes-to-prose).
- Preservacion de hechos: mantiene cadenas literales y cifras del texto fuente (35/35 cadenas y 19/20 textos sin cifras perdidas en Q4).
- Transferencia de estilo y reescritura con control de tono.
- Asistencia a redaccion tecnica y conversacional.
- Modo de razonamiento con etiquetas think, desactivable mediante `--think=false` en Ollama (el autor recomienda desactivarlo por latencia).
- No se documentan capacidades de vision, audio, tool calling ni uso como agente multi-paso.

## Casos de uso

- Reescritura de borradores IA en local: el modelo convierte un texto generado por otro LLM en prosa con cadencia mas natural, ejecutandose en Ollama o llama.cpp sin enviar datos a terceros. Adecuado por su enfoque especifico en humanizacion y su licencia Apache 2.0.
- Pasar notas a prosa en documentacion tecnica: a partir de vinetas o apuntes, genera parrafos manteniendo cifras y cadenas obligatorias (19/20 en Q4), lo que reduce el riesgo de perder datos al reescribir.
- Edicion de articulos y newsletters: reescritura de parrafos con preservacion de nombres propios y cifras, util en flujos editoriales donde la fidelidad factual es critica.
- Integracion en Writing Tools en macOS: la model card documenta un preset de Ollama para la app Writing Tools 6.1, con 12/12 llamadas completadas en menos de 25 segundos y mediana de 4,0 s por llamada en M4.
- Generacion de variantes estilisticas: producir varias versiones de un mismo texto con distinto registro (formal, conversacional, tecnico) para seleccion editorial.
- Preprocesado en pipelines de contenido: normalizar y humanizar textos antes de publicarlos en CMS, con despliegue local en servidor sin GPU de datacenter (Q4 cabe en GPU de consumo).
- Prototipado de asistentes de escritura: base para herramientas de escritura conversacional en ingles que requieran baja latencia tras la carga inicial (mediana de 4 s en M4 con Q4).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Peso de descarga (GB) | 5,68 | 9,53 |
| Cadenas obligatorias preservadas en seis textos largos | 35/35 | 35/35 |
| Salidas sin cifras del original perdidas | 19/20 | 18/20 |

Pruebas de Writing Tools 6.1 Rewrite (Ollama 0.40.22, Q4, Apple M4):

| Metrica | Valor |
|---|---|
| Llamadas preset con texto en menos de 25 s | 12/12 |
| Mediana por llamada preset (incluye primeras cargas) | 4,0 s |
| Llamadas por defecto completadas | 0/1 (timeout tras el primer intento) |

Tiempos de reescritura con llama.cpp b13269 en Apple M4 (Q4, servidor caliente):

| Configuracion | Seis textos cortos | Mismos seis en orden inverso | Tres extractos largos | Coincidencias con default |
|---|---|---|---|---|
| Default | 26,77 s | 28,25 s | 32,40 s | referencia |
| Prompt lookup | 17,13 s | 18,07 s | 18,46 s | 14/15 |
| DFlash Q4 | 13,22 s | 12,43 s | 12,72 s | 14/15 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB con Q4_K_M (pesos de 5,68 GB mas overhead de contexto) y 10-11 GB con Q8_0 (pesos de 9,53 GB).
- GPU recomendadas: cualquier GPU con 8 GB o mas para Q4 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); para Q8 se recomienda 12 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, Q4_K_M en tarjetas de 8 GB y Q8_0 en tarjetas de 12 GB o superiores.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio y cualquier runtime compatible con GGUF; no se mencionan vLLM ni TGI.
- Latencia y throughput: en Apple M4 con Q4 y llama.cpp, 13,22 s para seis textos cortos con DFlash Q4 y 17,13 s con prompt lookup; mediana de 4,0 s por llamada en Writing Tools con Ollama. En Ollama, el autor advierte de que el modo por defecto (con razonamiento activado) supero los tres minutos en su Mac, mientras que con `--think=false` las mismas notas tardaron siete segundos tras la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Byline-9b-humanizer-GGUF | ~8,95B | no disponible | Humanizacion y reescritura en ingles | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base inferida por tags) | ~9B | no disponible | Modelo generalista | no disponible en esta ficha | no disponible en esta ficha |
| Alternativas de humanizacion GGUF | no disponible | no disponible | Reescritura de prosa | no disponible | no disponible |

No se dispone de datos comparativos con modelos equivalentes en la informacion proporcionada; la unica referencia es el propio modelo base sin cuantizar (strangelab/byline-9b-humanizer), del que este repo es la version GGUF.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Los benchmarks publicados son mediciones internas del autor, marcadas como no verificadas, y no incluyen evaluaciones estandar de razonamiento, codigo o matematicas.
- El modo de razonamiento activado por defecto puede provocar latencias muy altas (mas de tres minutos en el equipo del autor); se recomienda `--think=false` en Ollama.
- La prueba con la configuracion por defecto en Writing Tools no completo ninguna llamada (timeout en el primer intento), lo que sugiere problemas de latencia en ese escenario.
- Riesgo de alucinacion no cuantificado; aunque el modelo preserva cifras y cadenas en las pruebas del autor, no se evalua la correccion semantica del contenido reescrito.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento no estan documentados en detalle, por lo que conviene revisar obligaciones de atribucion.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no es adecuado para tareas fuera de generacion y reescritura de texto en ingles.
- El modelo tiene 0 likes y 2300 descargas en el momento de la consulta; la comunidad y el soporte son limitados.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
- Modelo base: https://huggingface.co/strangelab/byline-9b-humanizer
- Mediciones y limitaciones (README del repo): https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/blob/8eba27b0466ef7c68688acc71e1bef2d18405d51/README.md
- Datos de Writing Tools: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/blob/main/writing-tools.json
- Datos de velocidad de reescritura: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF/blob/main/rewrite-speed.json
