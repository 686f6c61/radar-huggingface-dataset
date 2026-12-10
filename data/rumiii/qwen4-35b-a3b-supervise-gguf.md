# Rumiii/Qwen4-35B-A3B-Supervise-GGUF

## Resumen

Qwen4-35B-A3B-Supervise-GGUF es la distribucion en formato GGUF del modelo Rumiii/Qwen4-35B-A3B-Supervise, una variante afinada (supervisada) sobre una base de la familia Qwen4 con arquitectura Mixture of Experts (MoE). El identificador "35B-A3B" indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, un diseno que busca un equilibrio entre capacidad y coste de inferencia. Este repositorio concreto no contiene los pesos originales, sino las cuantizaciones listas para llama.cpp y Ollama, junto con el proyector de vision (mmproj) y el modulo MTP para decodificacion especulativa.

El modelo cubre la modalidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. El pipeline declarado y la presencia del proyector mmproj en BF16 confirman soporte multimodal. El repositorio incluye ocho niveles de cuantizacion (desde Q2_K hasta Q8_0) mas los artefactos auxiliares, lo que permite desplegarlo desde equipos con ~24 GB de VRAM hasta servidores con GPUs de 80 GB.

Es relevante ahora porque empaqueta en un unico repositorio todo lo necesario para inferencia local en llama.cpp: pesos cuantizados, proyector visual, modulo de decodificacion especulativa MTP y una tabla de ajustes recomendados para modo thinking y no-thinking. La ficha se limita a lo que declara la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer; modalidad image-text-to-text |
| Parametros totales | 55.518.065.792 (55,5 B, segun safetensors del modelo base); la nomenclatura del nombre indica 35B-A3B |
| Parametros activos | ~3 B por token (segun nomenclatura "A3B"); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0; proyector vision en BF16; MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Tamano del repo | 221,8 GB |
| Tamano de pesos por cuantizacion | Q2_K 22,98 GB; Q3_K_M 26,55 GB; IQ4_XS 28,61 GB; Q4_K_M 33,08 GB; Q5_K_M 37,61 GB; Q8_0 55,02 GB |
| Artefactos auxiliares | mmproj BF16 0,84 GB; MTP Q8_0 1,86 GB |

Nota: existe una discrepancia entre el nombre del modelo (35B) y el recuento real de parametros del safetensors del modelo base (55,5 B). Se reflejan ambos datos sin resolverla, ya que la model card no la aclara.

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture of Experts, segun la nomenclatura "A3B" que indica activacion dispersa de aproximadamente 3.000 millones de parametros por token sobre un total nominal de 35.000 millones. El recuento real de parametros del safetensors del modelo base asciende a 55.518.065.792, cifra que no coincide con el nombre; no hay informacion en la model card que explique esta diferencia (posiblemente el nombre refleja parametros no-embedding o una convencion del autor). El modelo incorpora un proyector visual (mmproj) para entrada de imagen, lo que lo situa como modelo multimodal.

En cuanto a entrenamiento, la model card no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. El sufijo "Supervise" del nombre sugiere un ajuste supervisado (SFT), pero no se documenta el procedimiento. La innovacion tecnica destacable es la inclusion del modulo MTP (Multi-Token Prediction) en Q8_0, que habilita decodificacion especulativa mediante `--spec-type draft-mtp`, acelerando la generacion al proponer varios tokens por paso. Tambien se documenta un modo thinking con ajustes de muestreo diferenciados.

## Capacidades

- Generacion de texto y razonamiento en dos modos: thinking (temperature 1.0, top_p 0.95, top_k 20) y no-thinking (temperature 0.7, top_p 0.80, top_k 20, presence_penalty 1.5).
- Comprension de imagenes y texto combinados (image-text-to-text) mediante el proyector mmproj en BF16.
- Decodificacion especulativa con MTP (`--spec-type draft-mtp`) para reducir latencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el servidor de llama.cpp (`llama-server`) y Ollama.
- Soporte de plantillas Jinja (`--jinja`), lo que habilita tool calling y function calling si la plantilla del modelo lo define.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de codigo, matematicas y agentes multi-paso: no documentadas explicitamente en la model card.

## Casos de uso

- Asistente multimodal local: procesar capturas de pantalla, diagramas o fotografias junto con preguntas de texto usando el proyector mmproj, adecuado para entornos de escritorio con privacidad de datos.
- Despliegue en estaciones de trabajo con una sola GPU: la cuantizacion IQ4_XS (28,61 GB) o Q4_K_M (33,08 GB) permite ejecutar el modelo en GPUs de 32-48 GB, cubriendo tareas de generacion y vision sin infraestructura de servidor.
- Prototipado rapido con Ollama: el comando `ollama run hf.co/Rumiii/Qwen4-35B-A3B-Supervise-GGUF:Q4_K_M` permite validar el modelo en local antes de invertir en despliegue productivo.
- Inferencia de baja latencia con decodificacion especulativa: activando el modulo MTP se reduce el tiempo por token en generacion larga, util para asistentes interactivos donde la latencia percibida importa.
- Razonamiento con modo thinking: tareas que requieren cadenas de razonamiento (analisis, planificacion) con los parametros de muestreo recomendados para thinking mode.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece ocho niveles, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Procesamiento de documentos con imagenes: extraccion de informacion de PDFs escaneados o formularios combinando entrada visual y textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~23 GB; Q3_K_M ~26,5 GB; IQ4_XS ~28,6 GB; Q4_K_M ~33 GB; Q5_K_M ~37,6 GB; Q8_0 ~55 GB. Sumar ~0,84 GB para vision (mmproj) y ~1,86 GB para MTP si se usan.
- GPUs recomendadas: Q8_0 requiere GPUs de 80 GB (A100 80GB, H100); Q4_K_M y Q5_K_M encajan en A100 40GB/48GB o en configuraciones multi-GPU; IQ4_XS y Q3_K_M en GPUs de 32 GB (por ejemplo, RTX 5090 o A6000).
- GPU de consumo: Q2_K (~23 GB) es la unica cuantizacion que se acerca a GPUs de consumo de gama alta con 24 GB (RTX 4090), y con margen muy ajustado; el resto requiere VRAM profesional o reparto en CPU/GPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI no se mencionan en la model card.
- Latencia y throughput: no disponibles. La decodificacion especulativa con MTP deberia reducir la latencia frente a generacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, el diseno MoE con ~3 B activos sobre un total nominal de 35 B es comparable en concepto a familias como Qwen MoE o Mixtral, pero no se dispone de datos verificables para contrastar parametros, contexto, rendimiento o licencia de este modelo frente a ellas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; verificar antes de cualquier despliegue productivo.
- Idiomas soportados no documentados: el rendimiento fuera del ingles (incluido el castellano) es incierto.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos largos sin verificacion empirica.
- Discrepancia entre el nombre (35B) y los parametros reales del safetensors (55,5 B): conviene validar el comportamiento y el consumo real de memoria antes de dimensionar infraestructura.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad, conviene tratarlo como artefacto no verificado.
- El modo thinking requiere ajustes de muestreo especificos; usar los parametros incorrectos puede degradar la calidad.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) pueden degradar tareas sensibles a precision, especialmente vision y razonamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Supervise-GGUF
- Modelo base: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Supervise
