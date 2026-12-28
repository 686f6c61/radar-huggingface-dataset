# Onrulin/Jezdec-Small-GGUF

## Resumen

Jezdec Small GGUF es la version cuantizada en formato GGUF de Jezdec Small, un modelo de generacion de texto de 89,9 millones de parametros desarrollado por Onrulin, centrado en checo e ingles. Pertenece a la serie checa de modelos pequenos Jezdec, orientada a ejecucion en hardware muy limitado. El repositorio publica varias cuantizaciones (F16, Q8_0, Q5_0 y Q4_0) con metricas de perplejidad y comprension lectora medidas en llama.cpp, lo que permite elegir el equilibrio entre tamano y calidad.

El modelo parte de una arquitectura transformer de 90M de parametros con una ventana de contexto corta (las mediciones se hicieron con 512 tokens) y licencia Apache 2.0. Su relevancia actual es practica: demuestra que es posible ejecutar un modelo conversacional en checo con menos de 100 MB de pesos y obtener resultados razonables en tareas de lectura comprensiva (en torno al 40 % en SQAD), algo interesante para despliegues en dispositivos, entornos embebidos o pipelines con restricciones severas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 89.884.800 (~90M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (contexto usado en las mediciones) |
| Tipos de cuantizacion | F16, Q8_0, Q5_0, Q4_0 (sin Q4_K_M: la anchura de capa no es divisible por 256) |
| Idiomas soportados | Checo (cs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el dataset de entrenamiento ni el proceso de alineamiento (RLHF/DPO) de Jezdec Small en la informacion proporcionada. Se sabe que una de las peculiaridades tecnicas es que la anchura de las capas no es divisible por 256, lo que impide generar cuantizaciones K (como Q4_K_M) con calidad adecuada; el autor indica que una version "Medium" posterior si tendra anchura divisible por 256 y soporte de K-quants.

Las metricas de evaluacion se obtuvieron en llama.cpp. La perplejidad se midio sobre 34 kB de texto checo no visto en entrenamiento con contexto de 512 tokens, y la prueba SQAD (comprension lectora) con 300 preguntas, decodificacion greedy y maximo de 32 tokens generados.

## Capacidades

- Generacion de texto conversacional en checo e ingles.
- Comprension lectora de textos cortos (evaluada con SQAD, ~41 % en Q8_0).
- Modo conversacional (`conversational` en los metadatos del Hub).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio, razonamiento multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Chatbot ligero en checo para entornos con memoria muy reducida: con Q8_0 (96,3 MB) cabe en dispositivos de 128 MB de RAM y puede atender conversaciones cortas con ventana de 512 tokens.
- Procesamiento local en navegador o aplicaciones de escritorio: el peso Q4_0 (61,6 MB) facilita empaquetar el modelo dentro de binarios sin dependencias de red.
- Prototipado rapido de pipelines de NLP en checo: permite evaluar prompts y generaciones con llama.cpp antes de migrar a modelos mayores.
- Generacion de respuestas a partir de fragmentos cortos de texto (comprension lectora basica), como resumenes o respuestas concretas sobre parrafos de hasta 512 tokens.
- Educacion y demos de IA local: al ser un modelo de 90M bajo licencia Apache 2.0, es apto para talleres y pruebas de concepto en maquinas modestas.
- Filtrado y clasificacion textual de baja latencia en checo: tareas simples donde no se requiere un modelo grande y el coste computacional es critico.

## Benchmarks y rendimiento

Metricas publicadas por el autor (perplejidad sobre 34 kB de checo no visto, contexto 512; SQAD con 300 preguntas, greedy, max 32 tokens; mediciones en llama.cpp):

| Fichero | Tamano | Perplejidad (menor es mejor) | SQAD (comprension lectora) |
|---|---|---|---|
| Original FP32 (`model.safetensors`) | 359,6 MB | 34,77 ± 1,86 | 41,0 % |
| F16 | 180,6 MB | 34,77 ± 1,86 | 40,7 % |
| Q8_0 (recomendado) | 96,3 MB | 34,73 ± 1,86 | 41,3 % |
| Q5_0 | 70,3 MB | 34,85 ± 1,86 | 37,7 % |
| Q4_0 | 61,6 MB | 36,45 ± 1,95 | 36,0 % |

Nota del autor: la incertidumbre en SQAD es de unos ±5,6 puntos, por lo que Q8_0 no es estadisticamente mejor que el original; Q5_0 y Q4_0 muestran una degradacion apreciable. No se publican benchmarks de modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 62 MB (Q4_0) y 360 MB (original FP32) para los pesos; con los buffers de llama.cpp, menos de 1 GB en cualquier caso.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer puede ejecutarlo (incluso integradas), aunque el modelo esta disenado para CPU.
- Cabe en cualquier GPU consumer y en dispositivos embebidos (Raspberry Pi, telefonos, navegadores con WebGPU/WebAssembly).
- Opciones de despliegue: llama.cpp (metodo empleado por el autor), Ollama y cualquier runtime compatible con GGUF; los metadatos indica `endpoints_compatible` para inferencia gestionada.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque por tamano deberia ser del orden de cientos de tokens por segundo en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jezdec Small GGUF | 89,9M | 512 tokens (medido) | Apache 2.0 | Hugging Face, GGUF |
| Onrulin Jezdec-small (original) | 89,9M | no disponible | Apache 2.0 | Hugging Face, safetensors |
| Otros modelos 90M en checo/ingles | no disponible | no disponible | no disponible | no disponible |

Las alternativas de la misma categoria y tamano para checo no estan documentadas en la informacion disponible; la comparativa se limita al propio modelo base frente a su version cuantizada.

## Limitaciones y advertencias

- Tendencia a entrar en bucles o a responder incorrectamente aunque conozca la respuesta; el autor recomienda regenerar varias veces.
- Ventana de contexto corta (512 tokens en las mediciones), lo que limita conversaciones y textos largos.
- Cobertura linguistica restringida a checo e ingles; el rendimiento en espanol u otros idiomas no esta documentado y previsiblemente sera bajo.
- Sin cuantizaciones K (Q4_K_M) disponibles por la anchura de capa no divisible por 256.
- Incertidumbre significativa en las metricas de SQAD (±5,6 puntos), por lo que las diferencias entre cuantizaciones altas deben interpretarse con cautela.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no ofrece garantias de calidad para tareas criticas; su tamano lo hace propenso a errores factuales y alucinaciones.
- Ajustes recomendados por el autor: temperatura 0.7, top-k 40, top-p 0.95, repetition penalty 1.1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Onrulin/Jezdec-Small-GGUF
- Modelo base: https://huggingface.co/Onrulin/Jezdec-small
- Perfil del autor: https://huggingface.co/Onrulin
- Coleccion Jezdec: https://huggingface.co/collections/Onrulin/jezdec
