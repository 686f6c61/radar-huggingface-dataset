# TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-5.08bpw-hb8

## Resumen

Gemma-4-26B-A4B-StyleTune-V2 es un ajuste fino de estilo (style tune) sobre el modelo google/gemma-4-26B-A4B-it, publicado por el usuario TeamUNLa (los créditos de la model card apuntan a Gryphe, autor también de las variantes de 31B y 12B). El objetivo no es mejorar capacidades cognitivas, sino sustituir la voz estilística del modelo base para escritura creativa y roleplay, reduciendo la densidad de clichés en el texto generado. La intervención es quirúrgica: se entrena exclusivamente el tensor `lm_head`, la proyección de salida que decide el siguiente token, dejando intactas las 30 capas del transformer, las cabezas de atención y los MLP.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de bajo coste (un solo tensor, un overnight en hardware de consumo) que preserva íntegramente el conocimiento y el razonamiento del modelo base. Por otro, el artefacto publicado es una cuantización EXL3 de 5,08 bits por peso (sufijo `exl3-5.08bpw-hb8`), empaquetada en safetensors, lo que la hace desplegable en GPUs de gama alta de consumo. El repositorio ocupa 19,7 GB y declara 9.837.029.838 parámetros reales en safetensors, un dato que no cuadra con la nomenclatura "26B-A4B" del modelo base: conviene tratar ese desajuste con cautela.

La model card es explícita sobre las limitaciones del proceso: V1 usó múltiples épocas y produjo inestabilidad en modelos MoE; V2 corrige esto con una sola época y una técnica por lo demás idéntica. Los idiomas declarados se limitan al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 con mezcla de expertos (MoE), segun la nomenclatura A4B del modelo base; no se detalla la configuracion exacta de expertos |
| Parametros totales | 9.837.029.838 (safetensors del repo); el nombre del modelo base indica 26B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | No disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmacion en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 5,08 bits por peso (hb8); no se enumeran otras variantes en el repo |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuantizacion EXL3) |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 con arquitectura de mezcla de expertos, identificado como 26B-A4B-it en la nomenclatura de Google. El ajuste realizado por TeamUNLa no modifica esa arquitectura: congela los 30 bloques del transformer, todas las cabezas de atención y todos los MLP, y entrena únicamente el tensor `lm_head`. La model card cifra el cambio en "un tensor de 659", lo que da una medida concreta de la magnitud de la intervención.

El entrenamiento usa datos exclusivamente narrativos, los mismos del release Pantheon Reasoning previo, con la excepción de eliminar el conjunto "instruct 24k". La diferencia clave respecto a V1 es el número de épocas: V1 usó varias y, según el autor, eso "hace todo tipo de cosas desagradables a los modelos MoE"; V2 usa una sola época con la técnica por lo demás sin cambios. No se documentan RLHF, DPO ni número de tokens de entrenamiento. Tampoco se describe la composición exacta del dataset más allá de su carácter narrativo y "certificado libre de clichés".

## Capacidades

- Generacion de texto narrativo y de ficcion, con un estilo de escritura distinto al del modelo base.
- Roleplay multi-turno, ambito en el que se midio la reduccion de cliches.
- Escritura creativa en general (relatos, dialogos, descripciones).
- Conserva el razonamiento, el conocimiento del mundo, el seguimiento de instrucciones y la comprension del lenguaje del modelo base, segun el autor, porque esas capacidades no residen en `lm_head`.
- Plantilla de chat nativa de Gemma 4 aplicada automaticamente.
- No se documentan tool calling, function calling, capacidades de agente, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso

- Roleplay conversacional de larga duracion: el ajuste esta disenado especificamente para este escenario y se evaluo contra 200 prompts diversos de roleplay; la reduccion de cliches (52% menos por cada 100 palabras) se traduce en dialogos menos repetitivos en sesiones largas.
- Generacion de ficcion interactiva: la baja superposicion de trigramas (19,9% respecto al base) hace que las respuestas eviten formulas manidas, algo util en motores de historia ramificada donde la variedad lexical importa.
- Prototipado de personajes con voz propia: al cambiar solo `lm_head`, se puede comparar el mismo modelo base con y sin style tune manteniendo constantes el resto de variables, lo que sirve para aislar el efecto del estilo en pruebas A/B.
- Escritura asistida de narrativa breve: el modelo mantiene el seguimiento de instrucciones del base y adopta un registro menos generico, adecuado para borradores de relato que luego se editan.
- Despliegue en hardware de consumo: la cuantizacion EXL3 a 5,08 bpw y el hecho de que el ajuste requiera poca VRAM de entrenamiento lo hacen accesible para entusiastas con una sola GPU, sin necesidad de infraestructura de servidor.
- Investigacion sobre tecnicas de ajuste eficiente: el caso documenta empiricamente el efecto de entrenar un unico tensor y el impacto de multiples epocas en modelos MoE, material util para quien estudie fine-tuning de bajo coste.

## Benchmarks y rendimiento

La model card solo aporta metricas de estilo comparadas contra el modelo base instruct, no benchmarks estandar de capacidad.

| Metrica | Modelo base | StyleTune V2 |
|---|---|---|
| Cliches por 100 palabras | 1,141 | 0,551 (reduccion del 52%) |
| Vocabulario de trigramas compartido | referencia | 19,9% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 19,7 GB en EXL3 a 5,08 bpw; se necesita al menos esa cantidad de VRAM para cargar los pesos en GPU, mas overhead de contexto y cache KV.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, encaja en GPUs de 24 GB o mas (RTX 3090, RTX 4090) y en soluciones profesionales tipo A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores, segun el tamano del repo; no confirmado por el autor.
- Opciones de despliegue: el formato EXL3 requiere el runtime ExLlamaV3; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor recomienda temperatura 1.0, MinP 0.10 y el sampler DRY para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-StyleTune-V2 (este) | 9,84B en safetensors (nombre base 26B) | No disponible | Style tune sobre `lm_head`, cuantizado EXL3 | Apache 2.0 | Hugging Face, 0 descargas |
| Gemma-4-31B-StyleTune | No disponible | No disponible | Mismo style tune sobre la variante 31B | No disponible | Hugging Face (Gryphe) |
| Gemma-4-12B-StyleTune | No disponible | No disponible | Mismo style tune sobre la variante 12B | No disponible | Hugging Face (Gryphe) |
| google/gemma-4-26B-A4B-it | 26B (segun nombre) | No disponible | Modelo base instruct, sin ajuste de estilo | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El ajuste solo altera el estilo; no mejora razonamiento, conocimiento ni seguimiento de instrucciones, y cualquier expectativa en ese sentido es infundada.
- La model card advierte que multiples epocas sobre modelos MoE producen inestabilidad; V2 corrige esto, pero el proceso sigue siendo experimental y el autor lo describe como "un poco menos wonky", no como definitivo.
- Existe una discrepancia no resuelta entre el nombre del modelo (26B) y los parametros reales en safetensors (9,84B); conviene verificar el artefacto antes de usarlo en produccion.
- Idioma limitado al ingles declarado; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se hereda el del modelo base.
- Sesgos: no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google y sus terminos propios podrian aplicar en cascada; no se detalla esta interaccion.
- El formato EXL3 limita las opciones de despliegue a ExLlamaV3; no hay GGUF ni otras cuantizaciones en el repo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-5.08bpw-hb8
- Variante 31B: https://huggingface.co/Gryphe/Gemma-4-31B-StyleTune
- Variante 12B: https://huggingface.co/Gryphe/Gemma-4-12B-StyleTune
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Organizacion Anthracite: https://huggingface.co/anthracite-org
- Organizacion Latitude: https://huggingface.co/LatitudeGames
