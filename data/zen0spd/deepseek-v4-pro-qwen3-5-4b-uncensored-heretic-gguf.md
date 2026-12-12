# zen0spd/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic es un modelo de lenguaje de 4.326.350.848 parametros (aproximadamente 4,3 mil millones) distribuido en formato GGUF por el usuario zen0spd, que actua como empaquetador de cuantizaciones estaticas del modelo original publicado por xtools-at. El modelo base combina, segun sus etiquetas, una destilacion de conocimiento de DeepSeek con la arquitectura Qwen 3.5 y ha sido sometido a un proceso de "abliteration" o decensura (etiquetas heretic, uncensored, abliterated) que elimina total o parcialmente los rechazos de seguridad aprendidos durante el alineamiento.

La relevancia de esta ficha es doble: por un lado documenta un modelo pequeno (4B) con capacidades declaradas de razonamiento, matematicas y STEM, destilado a partir de un modelo mayor; por otro, ejemplifica una practica creciente en la comunidad open source, la publicacion de variantes "uncensored" derivadas de modelos alineados, con implicaciones legales y de seguridad que conviene conocer antes de desplegarlas.

El repositorio es exclusivamente una coleccion de cuantizaciones GGUF (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB, mas suplementos multimodales mmproj), generadas con la herramienta de mradermacher, y esta publicado bajo licencia Apache 2.0. No incluye pesos en safetensors ni informacion sobre el entrenamiento original, por lo que muchos datos tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen 3.5 (etiqueta qwen3_5); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3B, dato de safetensors del modelo base) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); no se incluyen safetensors en este repo |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio: se trata de un transformer decoder-only de la familia Qwen 3.5, con 4,3 mil millones de parametros, destilado (etiqueta distillation) a partir de un modelo mayor identificado como DeepSeek-V4-Pro. Las etiquetas sft y mtp sugieren un ajuste supervisado y posiblemente multi-token prediction, pero no se aportan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El rasgo tecnico mas destacable es el proceso de "abliteration" (etiquetas heretic, abliterated, uncensored, decensored), una tecnica que identifica y neutraliza las direcciones de activacion asociadas al comportamiento de rechazo en modelos alineados. El resultado es un modelo que responde a peticiones que el modelo original rechazaria, pero cuyos efectos colaterales sobre la calidad general y la coherencia no estan documentados. Ademas, los suplementos mmproj indican soporte multimodal (vision), aunque el alcance concreto no se especifica.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta conversational).
- Razonamiento explicito con modo de pensamiento (etiquetas reasoning y think), con etiquetas think en la salida.
- Matematicas y tareas STEM (etiquetas math y stem).
- Destilacion de un modelo mayor, lo que puede aportar capacidades de razonamiento superiores a las tipicas de un 4B.
- Soporte multimodal declarado mediante los ficheros mmproj (vision), sin detalle de alcance.
- Multilinguismo en ingles, chino, coreano, japones, espanol y ruso.
- Comportamiento sin censura (abliterated): responde a contenido que el modelo base rechazaria.
- Tool calling y function calling: no disponible (no se documenta explicitamente).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explicitamente).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar empiricamente que capacidades y sesgos se alteran al aplicar abliteration sobre un modelo destilado, comparando respuestas con el modelo base alineado.
- Generacion creativa sin restricciones tematicas: escritura de ficcion con violencia, temas adultos o contenido controvertido que los modelos alineados suelen rechazar, en un entorno controlado y con revision humana.
- Asistente local en espanol: al soportar espanol y caber en GPU de consumo en cuantizaciones Q4, puede desplegarse con llama.cpp u Ollama para tareas de redaccion y resumen en equipos sin aceleradores de datacenter.
- Prototipado de pipelines de razonamiento: su modo de pensamiento y su origen destilado lo hacen util para experimentar con cadenas de razonamiento en tareas de matematicas y STEM antes de escalar a modelos mayores.
- Analisis de documentos multilingues: con soporte de seis idiomas, puede emplearse para resumir y extraer informacion de textos en ingles, chino, japones, coreano, ruso y espanol en entornos de investigación.
- Evaluacion de cuantizaciones: el repositorio ofrece doce niveles de cuantizacion, lo que permite medir la degradacion de calidad (perplejidad, coherencia) entre Q2_K y Q8_0 en un mismo modelo, util para calibrar pipelines de despliegue.
- Educacion y divulgacion: como ejemplo didactico de como se publica y cuantiza un modelo derivado, incluyendo el flujo de mradermacher y los suplementos mmproj.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K), 2,9 GB (Q4_K_M), 4,7 GB (Q8_0) y 8,8 GB (f16), sin contar el contexto KV cache ni el suplemento mmproj (0,5-0,8 GB adicionales si se usa vision).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM para Q4_K_M o Q5_K_M; RTX 3060, RTX 4060, RTX 4090 para cuantizaciones altas o contextos largos; A100/H100 solo justificables para servicio concurrente a gran escala.
- Cabe en GPU de consumo: si, en todas las cuantizaciones hasta Q8_0; f16 requiere al menos 10-12 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag text-generation-inference sugiere compatibilidad con TGI, aunque no se documenta configuracion.
- Latencia y throughput estimados: no disponibles (dependen del hardware y la cuantizacion; no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (este) | 4,3B | no disponible | Apache 2.0 | GGUF | Destilado + abliterated, multimodal via mmproj |
| Qwen2.5-3B-Instruct | 3,1B | 32K (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Alineado, sin abliteration, sin vision |
| Llama-3.2-3B-Instruct | 3,2B | 128K (segun model card oficial) | Llama 3.2 Community License | safetensors, GGUF | Alineado, licencia con restricciones de uso |
| Phi-3.5-mini-instruct | 3,8B | 128K (segun model card oficial) | MIT | safetensors, GGUF | Alineado, fuerte en razonamiento y codigo |

La comparativa es orientativa: los datos de contexto de los modelos alternativos provienen de sus model cards oficiales, mientras que para este modelo no se dispone de esa cifra. La diferencia principal no es de tamano sino de naturaleza: este es un derivado no alineado, con implicaciones de uso distintas.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion del comportamiento de rechazo puede degradar la coherencia, aumentar la toxicidad y producir contenido danino sin filtro; no es apto para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: como todo modelo de 4B, especialmente en cuantizaciones bajas (Q2_K, Q3_K), la fidelidad factual es limitada; no se han publicado evaluaciones.
- Licencia Apache 2.0: permite uso comercial, pero el autor del derivado no ofrece garantias sobre el cumplimiento de las condiciones del modelo base ni sobre las implicaciones legales del contenido generado.
- Idiomas: aunque se declaran seis idiomas, no hay evaluacion de calidad por idioma; el espanol puede rendir por debajo del ingles y el chino.
- Contexto y tool calling no documentados: no se puede asumir una ventana larga ni soporte fiable de function calling en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad; conviene tratar la calidad como no verificada.
- Fecha de creacion futura (2026-12-12) en los metadatos, lo que sugiere posible manipulacion o error en el registro; verificar la procedencia antes de confiar en el artefacto.
- Los ficheros mmproj no garantizan vision funcional si el modelo base no fue entrenado para ello; probar antes de asumir multimodalidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zen0spd/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
