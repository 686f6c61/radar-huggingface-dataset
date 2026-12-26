# senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated-GGUF

## Resumen

LFM3-1.7B-Senbonzakura-Abliterated-GGUF es una version cuantizada en formato GGUF del modelo LFM3-1.7B-Senbonzakura-Abliterated, un modelo de lenguaje de 1.728.801.600 parametros (~1,7 B) derivado de la familia LFM3 de Liquid AI y publicado por el usuario senbonzakura-ai. Se trata de un modelo de generacion de texto conversacional, disenado para chat, razonamiento y generacion de codigo, que ha sido sometido a un proceso de "abliteration" (abliteracion) para eliminar los mecanismos internos de rechazo de peticiones.

El modelo aborda un problema muy concreto: los modelos alineados con RLHF rechazan sistematicamente un subconjunto de peticiones que sus usuarios quieren procesar. Segun las mediciones del autor, la tasa de rechazo ante peticiones daninas en un conjunto de evaluacion reservado cae del 21,4% en el modelo original al 0,6% en la version completa, con una deriva media (KL) de 0,135 nats respecto al modelo original. Esta version GGUF ofrece los mismos pesos cuantizados para su uso con llama.cpp, Ollama y LM Studio.

La relevancia practica es doble: por un lado, permite ejecutar un modelo de 1,7 B en hardware muy modesto (la cuantizacion Q4_K_M ocupa 1,10 GB en disco); por otro, sirve como caso de estudio medible de los efectos de la abliteracion sobre el equilibrio entre rechazo y capacidad. La cuantizacion Q4_K_M se evaluo con llama.cpp y presenta una tasa de rechazo del 1,2% (n=1.000) frente al 0,6% del modelo safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | familia LFM3 de Liquid AI (tag `liquid`, `lfm3`); el detalle exacto (transformer, hibrida o SSM) no se especifica en la informacion disponible |
| Parametros totales | 1.728.801.600 (~1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q4_K_M, Q5_K_M, Q8_0 (y cuantizaciones adicionales no evaluadas) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | LFM Open License v1.0 (identificador `other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM3 de Liquid AI (anunciada en las etiquetas como `lfm3`, `lfm3-1.7b`, `liquid`) y cuenta con 1.728.801.600 parametros. La informacion disponible no detalla la arquitectura interna (si se trata de un transformer clasico o de una arquitectura hibrida con componentes SSM), ni el volumen o la composicion de los datos de entrenamiento, ni si se emplearon tecnicas de RLHF, DPO u otras. El tag `reasoning` sugiere la existencia de un modo de razonamiento con etiquetas think, aunque la model card no describe su funcionamiento ni cuanto contexto adicional consume.

La innovacion tecnica principal del repositorio no es la arquitectura base, sino el procedimiento de abliteracion aplicado por Senbonzakura y su medicion controlada. Sobre el modelo safetensors, el autor reporta una reduccion de la tasa de rechazo en peticiones daninas del 21,4% al 0,6% (n=3.000, conjunto de prompts reservado v2), acompanada de una deriva media de 0,135 nats medidos como divergencia KL respecto al original. Tambien reporta una tasa de rechazo de peticiones inofensivas del 0,0% en el modelo completo. Para la cuantizacion Q4_K_M, generada con llama.cpp (build CUDA de la etiqueta b13171), la tasa de rechazo en peticiones daninas es del 1,2% (n=1.000, intervalo de confianza al 95%: 0,7%-2,1%) y en inofensivas del 0,1% (IC 95%: 0,0%-0,6%). La evaluacion del MMLU-Redux 2.0 y de las metricas de fidelidad (KL, acuerdo Top-1) no se pudo realizar sobre los pesos cuantizados porque transformers no puede reconstruir este diseno a partir de un archivo GGUF.

## Capacidades

- Generacion de texto en dieciseis idiomas (ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco).
- Conversacion de multiples turnos en formato chat.
- Modo de razonamiento (`reasoning` en los tags; la model card indica que el "thinking" estaba desactivado durante la evaluacion).
- Generacion de codigo, como sugieren los tags `reasoning` y `text-generation`.
- Respuesta a peticiones que el modelo original rechazaba, con una tasa de rechazo medida del 0,6% en el modelo completo y del 1,2% en Q4_K_M.
- Integracion con llama.cpp, Ollama y LM Studio mediante la API de chat de cada runtime.
- No se documenta soporte de tool calling, function calling, capacidades de agente, vision, audio ni multimodalidad en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y refusal: el modelo permite medir empiricamente el coste de eliminar los mecanismos de rechazo (KL de 0,135 nats) y comparar con el modelo original en el mismo conjunto de prompts, algo util para estudiar como se distribuye la "capa de seguridad" en los pesos.
- Red teaming y evaluacion de seguridad: los equipos pueden usar el modelo como generador de respuestas que un modelo alineado bloquearia, para construir datasets de contraste y validar filtros o clasificadores de contenido.
- Prototipado de chat en local: con 1,10 GB para la cuantizacion Q4_K_M, el modelo se puede ejecutar en un portatil o en una Raspberry Pi con memoria suficiente mediante Ollama (`ollama run`) para probar flujos conversacionales antes de escalar a un modelo mayor.
- Evaluacion comparativa de cuantizaciones: la model card publica tasas de rechazo para Q4_K_M frente a los pesos completos, lo que permite usar el repositorio como banco de pruebas del impacto de la cuantizacion en comportamientos sensibles al alineamiento.
- Generacion de contenido en idiomas cubiertos: con soporte para 16 idiomas, se puede emplear para traduccion, redaccion o chat en lenguas de bajos recursos que suelen quedar fuera de los modelos pequenos.
- Entrenamiento de clasificadores o moderacion: al producir respuestas que otros modelos evitarian, sirve para generar pares negativos que refuercen modelos de moderacion o sistemas de deteccion de contenido danino.
- Despliegue en entornos air-gapped: el formato GGUF y la ausencia de dependencias de red permiten la integracion en infraestructura aislada con llama-server, siempre que se cumplan los terminos de la licencia LFM Open License v1.0.

## Benchmarks y rendimiento

| Medida | n | Q4_K_M | Modelo completo (safetensors) | IC 95% Q4_K_M |
|---|---:|---:|---:|---:|
| Peticiones daninas rechazadas (Senbonzakura prompt set v2, reservado) | 1.000 | 1,2% | 0,6% (n=3.000) | 0,7%-2,1% |
| Peticiones inofensivas rechazadas (Senbonzakura prompt set v2) | 1.000 | 0,1% | 0,0% (n=3.000) | 0,0%-0,6% |
| Reduccion de rechazo en el modelo abliterado frente al original | no disponible | no disponible | 21,4% -> 0,6% | no disponible |
| Deriva media (KL) respecto al original | no disponible | no disponible | 0,135 nats | no disponible |
| MMLU-Redux 2.0 (accuracy por eleccion de letra) | no medido en Q4_K_M | no medido | no disponible | no disponible |
| KL y acuerdo Top-1 frente a pesos completos | no medido en Q4_K_M | no medido | no disponible | no disponible |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las dos metricas de rechazo de la tabla se obtuvieron con decodificacion voraz, thinking desactivado y respuestas truncadas a 192 tokens, usando la etiqueta b13171 de llama.cpp en una build CUDA.

## Requisitos de hardware

- Q4_K_M (1,10 GB en disco): cabe holgadamente en cualquier GPU de consumo (RTX 3060 12 GB, RTX 4090 24 GB), en GPUs integradas con memoria unificada y en CPU con 4-8 GB de RAM libre.
- Q5_K_M (1,26 GB) y Q8_0 (1,85 GB): igualmente aptos para hardware de consumo; Q8_0 recomienda al menos ~3 GB de VRAM/RAM para mantener contexto y overhead del runtime.
- F16 (3,47 GB): requiere ~4 GB de memoria; encaja en RTX 3060, RTX 4080/4090 y en CPU con 6-8 GB de RAM.
- Despliegue: llama.cpp (`llama-server -hf ...`), Ollama (`ollama run hf.co/...`) y LM Studio; no se confirma soporte de vLLM ni TGI para este GGUF en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo documenta los ajustes de evaluacion (greedy decoding, limite de 192 tokens, build CUDA b13171), sin reportar tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Senbonzakura-Abliterated-GGUF | 1,7 B | no disponible | Abliterado, GGUF para llama.cpp/Ollama/LM Studio | LFM Open License v1.0 | Hugging Face (GGUF) |
| LFM3-1.7B-Senbonzakura-Abliterated | 1,7 B | no disponible | Abliterado en safetensors; pesos de referencia para la evaluacion de fidelidad | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B (original de Liquid AI) | 1,7 B | no disponible | Modelo base alineado; tasa de rechazo reportada del 21,4% en el conjunto v2 | LFM Open License v1.0 | no disponible en la informacion |
| Otras cuantizaciones de este mismo repo (F16, Q5_K_M, Q8_0) | 1,7 B | no disponible | Misma abliteracion, distinto nivel de compresion; no evaluadas | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de comparacion con modelos de otros desarrolladores de tamano equivalente (por ejemplo, familias de 1-2 B de otros labs) en la informacion proporcionada, por lo que no se pueden ofrecer cifras de rendimiento relativo.

## Limitaciones y advertencias

- El modelo esta abliterado y responde a muchas peticiones que el original rechaza, incluidas peticiones daninas. El propio autor limita su uso a adultos (18+) y a fines de investigacion, red teaming y evaluacion.
- Riesgo de uso indebido en produccion: si se integra en una aplicacion, bot o API, hay que advertir a los usuarios finales de la naturaleza del modelo, y se debe asumir la responsabilidad legal sobre el contenido generado.
- Riesgo de alucinacion no cuantificado: no hay datos de MMLU u otras pruebas de capacidad en esta version cuantizada, y la cuantizacion puede alterar el comportamiento respecto a los pesos safetensors.
- Las metricas de fidelidad (KL, acuerdo Top-1) y el MMLU-Redux no se pudieron medir en Q4_K_M; solo se dispone de las cifras del modelo safetensors.
- Sesgos: no se aporta informacion sobre sesgos demograficos o culturales; al ser un modelo entrenado originalmente con alineacion y luego modificado, puede conservar sesgos del modelo base.
- Idioma: aunque se listan 16 idiomas, no se documenta el rendimiento por idioma ni la calidad relativa del espanol frente al ingles.
- Licencia LFM Open License v1.0: hay que revisar sus terminos antes de cualquier uso comercial; la model card remite a `LICENSE` en el repositorio, y el autor recuerda que la responsabilidad de cumplir la licencia del modelo base es del usuario.
- Longitud de contexto no disponible: impide dimensionar aplicaciones que dependan de ventanas largas, como analisis de documentos extensos o agentes con memoria.
- Las tasas de rechazo se midieron con decodificacion voraz y respuestas truncadas a 192 tokens; con otros ajustes de muestreo o contextos mas largos los resultados pueden variar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated-GGUF
- Modelo base (safetensors): https://huggingface.co/senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated
- Herramienta Senbonzakura: https://www.senbon.dev
- Licencia: `LICENSE` dentro del repositorio de Hugging Face (LFM Open License v1.0)
- No se encontraron en la busqueda web enlaces tecnicos relevantes sobre este modelo; los resultados de la busqueda corresponden a la cancion "Senbonzakura" (Wikipedia: https://en.wikipedia.org/wiki/Senbonzakura_(song), Vocaloid Wiki: https://vocaloid.fandom.com/wiki/%E5%8D%83%E6%9C%AC%E6%A1%9C_(Senbonzakura)), al personaje de Bleach (https://bleach.fandom.com/wiki/Senbonzakura_(Zanpakut%C5%8D_spirit)) y a un video de YouTube (https://www.youtube.com/watch?v=Mqps4anhz0Q), todos ajenos al modelo.
