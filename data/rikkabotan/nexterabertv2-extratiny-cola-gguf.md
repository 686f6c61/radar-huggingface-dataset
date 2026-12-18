# RikkaBotan/NexteraBERTv2-extratiny-cola-gguf

## Resumen

NexteraBERTv2-extratiny-cola-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-extratiny-cola, un modelo encoder de tipo BERT fine-tuneado para clasificacion de secuencias (pipeline `text-classification`) y publicado por el investigador independiente RikkaBotan. El modelo base cuenta con 19.558.420 parametros, lo que lo situa en la categoria "extratiny", y esta orientado exclusivamente al idioma ingles.

La relevancia de esta publicacion no esta en el modelo en si, sino en el formato: los ficheros GGUF se generan con la herramienta NexteraBERTv2.cpp y contienen pesos, hiperparametros, tokenizer y cabeza de clasificacion en un unico contenedor. Sin embargo, la arquitectura no es reconocida por llama.cpp, por lo que los ficheros no cargan en `llama-server` ni `llama-embedding`, sino que deben cargarse mediante el script Python `nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos a PyTorch.

La ficha describe un artefacto muy pequeno (repo de 0,2 GB, ficheros de 15,5 a 78,0 MiB), con licencia MIT, sin descargas ni likes en el momento de la consulta y con fecha de creacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (familia NexteraBERTv2, tipo BERT) con cabeza de clasificacion de secuencias |
| Parametros totales | 19.558.420 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); pesos originales en PyTorch |
| Tamano del repositorio | 0,2 GB |
| Tamano por fichero | F32: 78,0 MiB; F16: 40,9 MiB; Q8_0: 23,6 MiB; Q6_K: 19,5 MiB; Q5_K_M: 17,4 MiB; Q4_K_M: 15,5 MiB |
| Modelo base | RikkaBotan/NexteraBERTv2-extratiny-cola |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia NexteraBERTv2, derivado de RikkaBotan/NexteraBERTv2-extratiny-cola y fine-tuneado para clasificacion de secuencias. Con 19.558.420 parametros totales, se trata de un encoder de muy baja capacidad, disenado para tareas de clasificacion ligeras y despliegue en entornos con recursos minimos.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles. La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y los tensores pequenos permanecen en float de 32 bits. Las cuantizaciones de tipo K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline `text-classification`).
- Soporte de entrada de una o dos frases (el ejemplo de uso acepta una frase o un par de frases tipo NLI).
- Carga autocontenida: cada fichero GGUF incluye pesos, hiperparametros, tokenizer y cabeza del modelo.
- Desquantizacion a PyTorch mediante `nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Clasificacion de textos cortos en ingles: el modelo puede asignar etiquetas a resenas, titulares o comentarios en un pipeline ligero, gracias a su tamano de 19,5 M de parametros y a ficheros de 15,5 MiB en Q4_K_M que caben en cualquier entorno.
- Clasificacion de pares de frases (NLI, similitud textual): el tokenizer admite dos frases como entrada, lo que permite tareas de inferencia de relacion entre textos.
- Filtrado previo en pipelines de datos: al ser un encoder pequeno y rapido de cargar, puede usarse para descartar o etiquetar documentos antes de pasarlos a un modelo mayor.
- Despliegue en entornos con memoria muy limitada: las versiones Q4_K_M (15,5 MiB) y Q5_K_M (17,4 MiB) permiten ejecutar la inferencia en CPU o en dispositivos embebidos con pocos recursos.
- Evaluacion de tecnicas de cuantizacion: el modelo publica metricas de MCC, acuerdo y coseno frente al modelo fp32 para cada tipo de cuantizacion, lo que lo convierte en un caso de estudio reproducible para comparar F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M.
- Integracion en herramientas basadas en GGUF: para proyectos que ya trabajan con el contenedor GGUF y quieren anadir un encoder de clasificacion sin depender de llama.cpp, cargando el fichero mediante el script Python del repositorio NexteraBERTv2.cpp.
- Prototipado de clasificadores en investigacion: el modelo base y sus versiones cuantizadas permiten experimentar con clasificacion de secuencias en ingles con un coste de descarga de 0,2 GB.

## Benchmarks y rendimiento

Los unicos datos publicados comparan cada fichero cuantizado con el modelo fp32 original tras desquantizar y ejecutar en el mismo modelo PyTorch. Las puntuaciones distintas del coseno estan multiplicadas por 100 y se evaluan sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder).

| Fichero | MCC | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 60,90 | - | - |
| F32 | 60,90 | 100,00 | 1,0000 |
| F16 | 60,35 | 99,80 | 1,0000 |
| Q8_0 | 60,46 | 99,80 | 0,9984 |
| Q6_K | 60,14 | 98,00 | 0,9839 |
| Q5_K_M | 60,57 | 97,00 | 0,9710 |
| Q4_K_M | 57,08 | 95,60 | 0,9373 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en todas las cuantizaciones; el fichero mas grande (F32) ocupa 78,0 MiB en disco y el mas pequeno (Q4_K_M) 15,5 MiB.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe en tarjetas de gama baja e incluso en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB de memoria libre (por ejemplo, GTX 1050, RTX 3050, RTX 4090).
- Opciones de despliegue: no es compatible con `llama-server` ni `llama-embedding` de llama.cpp; se carga mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza a PyTorch. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-extratiny-cola-gguf | 19,56 M | No disponible | MIT | GGUF (carga via script Python) | Clasificacion de secuencias en ingles |
| NexteraBERTv2-extratiny-cola (base) | 19,56 M | No disponible | MIT | PyTorch | Modelo original sin cuantizar |
| Otros encoders BERT pequenos | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks cruzados con otros modelos en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta multilingue.
- La arquitectura no es reconocida por llama.cpp, por lo que los ficheros GGUF no cargan en `llama-server` ni `llama-embedding`; es necesario usar el script Python de NexteraBERTv2.cpp.
- Con 19,5 M de parametros, la capacidad del modelo es muy limitada; el MCC de 60,90 sobre 500 ejemplos de validacion sugiere un rendimiento modesto y no comparable con encoders de mayor tamano.
- La cuantizacion Q4_K_M reduce el MCC de 60,90 a 57,08 y el acuerdo con fp32 al 95,60 %, por lo que puede degradar tareas sensibles.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos fuera de dominio.
- Restricciones de licencia: MIT permite uso comercial, pero se recomienda revisar los terminos del modelo base y del repositorio NexteraBERTv2.cpp.
- El modelo no incluye datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez; estos datos figuran como no disponibles.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- La fecha de creacion (diciembre de 2026) y la ausencia de benchmarks estandar aconsejan tratar el modelo con cautela en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-cola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-cola
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
