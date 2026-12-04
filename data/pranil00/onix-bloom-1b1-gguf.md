# pranil00/ONIX-bloom-1b1-GGUF

## Resumen

ONIX-bloom-1b1-GGUF es una cuantizacion en formato GGUF (concretamente Q5_K_M) del modelo bigscience/bloom-1b1, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". El modelo base, BLOOM-1b1, es un transformer decoder-only de 1.065.314.304 parametros desarrollado por BigScience como parte de la familia BLOOM, entrenado sobre el corpus ROOTS en 46 lenguajes naturales y 13 lenguajes de programacion. Esta version cuantizada reduce el peso de los pesos a aproximadamente 0,77 GB, lo que permite ejecutar el modelo en hardware modesto mediante llama.cpp u Ollama.

La relevancia de esta ficha es limitada: se trata de una conversion de pesos sin entrenamiento adicional, sin model card tecnica detallada, sin datos de evaluacion y con cero descargas en el momento de la consulta. No obstante, resulta util como ejemplo de despliegue local de un modelo multilingue pequeno y como referencia para quienes necesiten un modelo de 1B parametros con licencia permisiva en formato GGUF.

El modelo conserva la arquitectura y capacidades del BLOOM-1b1 original (generacion de texto autoregresiva, sin vision ni tool calling nativo), pero no anade ninguna mejora funcional sobre el. Su interes practico reside en el formato de distribucion (GGUF Q5_K_M) y en la ligereza del artefacto, no en capacidades nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BLOOM) |
| Parametros totales | 1.065.314.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BLOOM-1b1 original: 2048 tokens) |
| Tipos de cuantizacion | Q5_K_M (unica variante publicada en este repo) |
| Idiomas soportados | no disponibles en la model card (BLOOM base: 46 lenguajes naturales y 13 de programacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del repo: 0,8 GB; pesos Q5_K_M: 0,77 GB) |

## Arquitectura y entrenamiento

El modelo base bigscience/bloom-1b1 es un transformer decoder-only con atencion causal, desarrollado por BigScience dentro del proyecto BLOOM. La familia BLOOM se entreno sobre el corpus ROOTS (aproximadamente 1,6 TB de texto en 46 lenguajes naturales y 13 lenguajes de programacion), con un tokenizador multilingue propio y mecanismos de entrenamiento en paralelo sobre GPUs. La variante 1b1 corresponde al modelo mas pequeno de la familia, con 1.065 millones de parametros.

Esta publicacion concreta no aporta informacion sobre el proceso de entrenamiento, los datos exactos utilizados, ni sobre tecnicas de alineacion (RLHF, DPO). Se trata exclusivamente de una conversion de pesos a GGUF Q5_K_M realizada, segun la model card, "on Apple Silicon Metal" y verificada mediante llama.cpp. No hay innovaciones tecnicas anadidas: no hay decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto autoregresiva en multiples idiomas (heredada del modelo base BLOOM, aunque la model card no detalla la lista exacta).
- Capacidad de completar texto, responder preguntas y generar parrafos coherentes a corto plazo.
- Soporte de generacion de codigo basico (BLOOM se entreno con 13 lenguajes de programacion, pero el modelo de 1B tiene capacidad limitada).
- No dispone de tool calling ni function calling nativo.
- No dispone de soporte de agentes ni razonamiento multi-paso estructurado.
- No dispone de modo thinking ni etiquetas think.
- No dispone de vision, audio ni capacidades multimodales.
- Capacidades multilingues limitadas por el tamano del modelo (1B), con degradacion notable fuera de ingles y lenguajes mayoritarios.

## Casos de uso

- Prototipado local de pipelines de generacion de texto: el modelo cabe en 0,77 GB y puede ejecutarse en CPU o GPU de gama baja mediante llama.cpp, lo que permite validar flujos de inferencia antes de escalar a modelos mayores.
- Educacion y experimentacion: util para demostrar el funcionamiento de la cuantizacion GGUF y comparar calidad entre Q5_K_M y otras variantes en un modelo de 1B.
- Generacion de texto en entornos con recursos muy limitados: despliegue en dispositivos edge o contenedores sin GPU dedicada, donde un modelo de 1B cuantizado es viable.
- Completado de texto simple y autocompletado en editores o formularios, aprovechando la baja latencia esperada en hardware consumer.
- Traduccion basica entre lenguajes mayoritarios: aunque limitada por el tamano, puede servir para tareas de traduccion de frases cortas en prototipos.
- Generacion de texto creativo de baja exigencia (descripciones, resumenes cortos) en aplicaciones de demostracion o juguetes.
- Base para fine-tuning ligero: al estar en GGUF no es ideal para fine-tuning directo, pero el modelo base original (safetensors) si puede adaptarse y luego cuantizarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,2 GB con Q5_K_M (pesos de 0,77 GB mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060) o incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en Raspberry Pi 4/5 con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (`ollama run pranil00/ONIX-bloom-1b1-GGUF`), y cualquier runtime compatible con GGUF (koboldcpp, llamafile). No es compatible con vLLM ni TGI en formato GGUF sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en un modelo de 1B cuantizado en CPU se espera un throughput del orden de decenas de tokens por segundo, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-bloom-1b1-GGUF (este) | 1,065B | no disponible (base: 2048) | Apache 2.0 | GGUF Q5_K_M | Hugging Face, 0 descargas |
| bigscience/bloom-1b1 (base) | 1,065B | 2048 | Apache 2.0 | safetensors | Hugging Face, ampliamente usado |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | safetensors, GGUF | Hugging Face, muy popular |
| Qwen2.5-0.5B | 0,49B | 32768 | Apache 2.0 | safetensors, GGUF | Hugging Face, muy popular |

La comparativa es orientativa: no hay datos de rendimiento publicados para este modelo concreto, por lo que no se puede afirmar superioridad o inferioridad frente a alternativas. TinyLlama y Qwen2.5-0.5B suelen ofrecer mejor calidad por parametro en tareas de generacion e instruccion, pero no se dispone de benchmarks en la informacion proporcionada para este artefacto.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus ROOTS y del modelo base BLOOM-1b1, incluyendo sesgos de genero, raza y geografia presentes en datos web.
- Riesgo de alucinacion: alto, especialmente en tareas factuales, dado el reducido tamano del modelo (1B) y la falta de alineacion especifica.
- Limitaciones de contexto o idioma: la model card no especifica la longitud de contexto de esta conversion; el modelo base soporta 2048 tokens. El rendimiento multilingue es limitado por el tamano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor de la conversion no ofrece garantias sobre la calidad o integridad de los pesos cuantizados.
- Caveat para produccion: cero descargas y cero likes en el momento de la consulta; no hay verificacion independiente de la conversion mas alla de la afirmacion del autor. Se recomienda validar los pesos antes de usarlos en produccion.
- No apto para tareas que requieran tool calling, agentes, vision o razonamiento multi-paso.
- El repositorio tiene un tamano de 0,8 GB, coherente con un unico archivo GGUF Q5_K_M, pero no se detalla si incluye otros archivos (tokenizador, configuracion).

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/ONIX-bloom-1b1-GGUF
- Modelo base: https://huggingface.co/bigscience/bloom-1b1
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Paper BLOOM: no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
