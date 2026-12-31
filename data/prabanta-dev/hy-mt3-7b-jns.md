# prabanta-dev/Hy-MT3-7B-JNS

## Resumen

Hy-MT3-7B-JNS es una conversion del modelo de traduccion Hy-MT3-7B de Tencent al formato JNS, el formato de pesos propio del motor de inferencia Janas-LLM, desarrollado por el proyecto Janas (prabanta-dev). No es un modelo nuevo ni reentrenado: es el mismo fichero GGUF cuantizado en Q4_K_M publicado por Tencent, reescrito en el orden de lectura que espera Janas-LLM, con los metadatos conservados. Su proposito es permitir la inferencia local en CPU, GPU o NPU de un modelo de traduccion de 7.000 millones de parametros en equipos de consumo.

El modelo base, Hy-MT3-7B, es un transformer denso de Tencent orientado exclusivamente a traduccion, con una plantilla de chat sin modo de razonamiento ni soporte de herramientas. La ficha del autor reporta una verificacion de equivalencia numerica frente a llama.cpp sobre el mismo GGUF: en cuatro traducciones en el formato propio del modelo (300 tokens), el token mas probable coincide en 298 de 300 posiciones en CPU token a token, 254 de 256 en CPU por bloques de 64, 253 de 256 en GPU por bloques de 64 y 251 de 256 en NPU en FP16. No se han medido cifras de velocidad.

Su relevancia es acotada pero concreta: demuestra un pipeline de conversion GGUF a un formato de inferencia en C para hardware heterogeneo (Intel Core Ultra 9 185H con Arc GPU y NPU AI Boost) y sirve como referencia de validacion numerica de un motor propio frente a llama.cpp. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo no es compatible con la version publica de Janas y Brebus del 28 de diciembre de 2026: requiere una compilacion de la rama `develop`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (identificador de arquitectura en Janas: `hunyuan-dense`) |
| Parametros totales | 7B (segun el nombre del modelo; no se detalla el recuento exacto) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado, `hy-mt3-7b-q4km.jns`, 5,15 GB) |
| Idiomas soportados | No disponible en la model card (el pipeline es de traduccion) |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato propietario de Janas-LLM); convertido desde GGUF (`Hy-MT3-7B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `hunyuan-dense`, es decir, un transformer denso de la familia Hunyuan de Tencent, sin mezcla de expertos. No se aportan datos sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, longitud de contexto nativa ni sobre el corpus de entrenamiento (tokens, composicion, uso de RLHF o DPO). Tampoco se documenta ninguna innovacion tecnica del modelo base mas alla de su especializacion en traduccion.

La contribucion del repositorio es exclusivamente de formato e integracion. El fichero JNS se genera con la herramienta `gguf2jns` de Janas-LLM, que reescribe el GGUF de Tencent en el orden de lectura del motor y traslada los metadatos; no hay reentrenamiento ni poda. La model card documenta la validacion del pipeline: coincidencia del token mas probable con llama.cpp (commit 4ce0974e7) sobre el mismo GGUF en 298 de 300 posiciones en CPU token a token, 254 de 256 en CPU por bloques de 64, 253 de 256 en GPU por bloques de 64 y 251 de 256 en NPU con productos en FP16; las posiciones divergentes son empates con diferencias inferiores a 0,39 de logit. La tokenizacion coincide en 749 de 749 tokens en tres pruebas (conversacion, texto con nueve sistemas de escritura, emoji y espacios repetidos, y texto con marcas combinantes, joiners y contracciones) y la renderizacion de la plantilla de chat coincide con Jinja2 de Python en 36 de 36 conversaciones. En GPU, el pase completo token a token produce logits identicos byte a byte a los de CPU.

## Capacidades

- Traduccion automatica entre idiomas: es la unica tarea declarada en el pipeline (`translation`).
- Generacion de texto autoregresiva en el formato de conversacion propio del modelo, con plantilla de chat compatible con la renderizacion Jinja2.
- Inferencia local en CPU, en GPU (productos por bloques de 64) y en NPU en FP16, con ejecucion combinada GPU+NPU.
- Ejecucion token a token o por bloques de 64 tokens.
- No soporta modo de razonamiento: la plantilla no incluye etiquetas think.
- No soporta tool calling ni function calling: la plantilla no define herramientas.
- No se documentan capacidades de agentes, vision, audio ni multilingues mas alla de la propia tarea de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir parrafos y ficheros completos sin salida a red, ejecutandose en CPU o en la Arc GPU de un portatil con Core Ultra 9 185H, lo que encaja en entornos con requisitos de confidencialidad.
- Traduccion por lotes en servidores sin GPU: al estar en formato JNS con cuantizacion Q4_K_M (5,15 GB), cabe en memoria de un equipo de escritorio y permite procesar volumenes de texto en CPU con el motor Janas-LLM.
- Validacion de motores de inferencia propios: el repositorio sirve como caso de prueba reproducible para comparar logits de un motor en C frente a llama.cpp sobre los mismos pesos, con las cifras de coincidencia ya publicadas.
- Integracion en aplicaciones de escritorio con NPU: el modelo se ejecuta en la NPU AI Boost en FP16 por bloques de 64 tokens, util para asistentes de traduccion integrados en portatiles con acelerador neuronal.
- Traduccion interactiva de conversaciones: la plantilla de chat propia del modelo permite traducir turnos de conversacion manteniendo el formato, con la salvedad de que no hay soporte de herramientas ni razonamiento.
- Banco de pruebas de cuantizacion: al derivar de un GGUF Q4_K_M concreto (SHA-256 documentado), permite medir el impacto de la cuantizacion en la calidad de traduccion frente a pesos sin cuantizar.
- Estudio de portabilidad de formatos: util para evaluar el coste y la fidelidad de convertir GGUF a un formato de inferencia alternativo, con verificacion de tokenizador y plantilla de chat incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye cifras de equivalencia numerica frente a llama.cpp, no de calidad de traduccion ni de velocidad:

| Prueba (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Coincidencia del token mas probable con llama.cpp |
|---|---:|
| CPU, token a token | 298 de 300 |
| CPU, bloques de 64 | 254 de 256 |
| GPU, productos, bloques de 64 | 253 de 256 |
| GPU, pase completo, token a token | logits identicos byte a byte a CPU |
| NPU, productos en FP16, bloques de 64 | 251 de 256 |
| GPU y NPU combinadas, bloques de 64 | 251 de 256 |

## Requisitos de hardware

- VRAM/memoria: el fichero Q4_K_M ocupa 5,15 GB; se necesita al menos esa cantidad de memoria disponible mas el espacio de trabajo del contexto y del motor.
- GPU recomendadas: no se especifican modelos concretos. La unica plataforma medida es un Intel Core Ultra 9 185H con GPU Arc integrada y NPU AI Boost.
- GPU de consumo: el tamano de 5,15 GB es compatible con tarjetas de 8 GB o mas en teoria, pero no hay datos publicados de ejecucion en RTX 4090, RTX 3090 ni similares.
- NPU: el modelo es mayor que la memoria de la NPU del equipo de prueba como capas completas, por lo que la NPU procesa los productos en FP16 en lugar de capas enteras.
- Despliegue: exclusivamente mediante Janas-LLM (motor en C del proyecto Janas), en la rama `develop` a fecha del 31 de diciembre de 2026. Los ficheros JNS solo los lee Janas-LLM; no son compatibles con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no se han medido cifras de velocidad para este modelo, segun la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| Hy-MT3-7B-JNS (este) | 7B denso | No disponible | JNS (Q4_K_M, 5,15 GB) | Apache 2.0 | Janas-LLM (rama `develop`) |
| tencent/Hy-MT3-7B | 7B denso | No disponible | Pesos originales | Apache 2.0 | Ecosistema Transformers |
| tencent/Hy-MT3-7B-GGUF | 7B denso | No disponible | GGUF (Q4_K_M) | Apache 2.0 | llama.cpp y derivados |

La unica diferencia funcional entre las tres variantes es el formato y el motor de ejecucion; los pesos y la cuantizacion son los mismos. No se dispone de datos de benchmarks para comparar rendimiento de traduccion con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Incompatibilidad de version: no funciona con la version publica de Janas y Brebus del 28 de diciembre de 2026 ni con anteriores; requiere compilar la rama `develop` del repositorio Janas.
- Formato cerrado: los ficheros JNS solo los lee Janas-LLM, lo que impide usarlos con llama.cpp, vLLM, Ollama, TGI u otros motores.
- Modelo especializado: la plantilla no incluye razonamiento ni herramientas; no debe usarse como asistente general, para generacion de codigo ni para agentes.
- Sin datos de calidad: no hay benchmarks de traduccion publicados en la informacion disponible, por lo que no se puede evaluar la calidad frente a alternativas.
- Sin datos de velocidad: no se han medido latencia ni throughput.
- Contexto desconocido: no se documenta la longitud de contexto nativa, lo que limita el diseno de aplicaciones con documentos largos.
- Idiomas no documentados: la model card no enumera los pares de idiomas soportados.
- Cuantizacion fija: solo se publica Q4_K_M; no hay variantes de menor o mayor precision en este repositorio.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento o soporte comunitario.
- Licencia: Apache 2.0 en los pesos y en el fichero convertido; el motor Janas-LLM es GPL-3.0-or-later, licencia que segun la model card no se aplica a los ficheros de pesos, pero conviene revisarla antes de redistribuir el binario del motor.
- Riesgo de alucinacion: no se documenta ningun analisis; en tareas de traduccion el riesgo se manifiesta como omisiones o invenciones de contenido, sin evaluacion publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/prabanta-dev/Hy-MT3-7B-JNS
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- GGUF de origen: https://huggingface.co/tencent/Hy-MT3-7B-GGUF
- Motor Janas-LLM: https://github.com/prabanta-dev/janas
- Rama de desarrollo de Janas: https://github.com/prabanta-dev/janas/tree/develop
