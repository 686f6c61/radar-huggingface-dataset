# veripazari/kanarya-2b

## Resumen

Kanarya-2B es un modelo de lenguaje autoregresivo de 2.055 millones de parametros, especializado en turco, basado en la arquitectura GPT-J. Fue desarrollado originalmente por Ali Safaya en el marco del proyecto Turkish Data Depository (TDD) y esta archivado en Hugging Face bajo la cuenta veripazari, que ha traducido la documentacion al turco sin modificar los pesos ni la licencia. Es un modelo de tipo base (preentrenado, sin instrucciones), pensado para fine-tuning en tareas de PLN en turco, no para uso directo como asistente.

El modelo emplea una arquitectura transformer decoder-only con 24 capas, hidden size de 2560, 20 cabezas de atencion, embeddings posicionales rotatorios (RoPE) y un vocabulario de 32.768 tokens. Su ventana de contexto es de 2048 tokens, un valor limitado para los estandares actuales pero coherente con su diseno original de 2022. Se entreno sobre un corpus filtrado de OSCAR y mC4, lo que le proporciona cobertura amplia de turco escrito en dominios como noticias, articulos y webs.

Su relevancia actual es acotada pero concreta: es uno de los pocos modelos abiertos de tamano medio entrenados especificamente para turco, con licencia Apache 2.0 que permite uso comercial sin restricciones. Resulta util como base para fine-tuning en tareas turcas donde no se justifica desplegar un modelo multilingue de mayor tamano, y como referencia academica del ecosistema Mukayese. No obstante, su contexto corto, su naturaleza de modelo base y la ausencia de benchmarks publicados en la informacion disponible limitan su adopcion en produccion sin trabajo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-J) |
| Parametros totales | 2.055.676.928 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a 8/4 bits posible via herramientas externas, no documentada por el autor) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; compatible con PyTorch y JAX/Flax |

## Arquitectura y entrenamiento

Kanarya-2B sigue la arquitectura GPT-J, un transformer decoder-only con atencion completa, 24 capas, hidden size de 2560 y 20 cabezas de atencion (dimension por cabeza de 128). Emplea embeddings posicionales rotatorios (RoPE) en lugar de embeddings posicionales aprendidos, y un vocabulario de 32.768 tokens. El modelo se entreno con la implementacion JAX/Flax de GPT-J (mesh-transformer-jax), lo que explica la presencia de pesos compatibles con JAX ademas de PyTorch en el repositorio.

El preentrenamiento se realizo sobre un corpus en turco filtrado a partir de OSCAR y mC4, con diversidad de fuentes (noticias, articulos, webs). La model card no especifica el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF, DPO o instruccion. Se trata, por tanto, de un modelo estrictamente base, sin alineamiento posterior. El entrenamiento se ejecuto en la infraestructura TRUBA de TUBITAK ULAKBIM, segun los agradecimientos de la model card.

## Capacidades

- Generacion de texto autoregresiva en turco, con calidad condicionada al fine-tuning posterior.
- Modelo base: no incluye instrucciones ni formato de chat; requiere fine-tuning para tareas concretas.
- Capacidad de completar texto, continuar parrafos y generar articulos o resenas en turco.
- Base para fine-tuning supervisado en tareas de clasificacion, resumen, traduccion y respuesta a preguntas.
- Soporte de tool calling / function calling: no disponible de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues: limitadas al turco; no se documenta rendimiento en otros idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Fine-tuning para clasificacion de texto en turco: el modelo sirve como encoder-decoder base para tareas como deteccion de sentimiento o clasificacion de noticias, ajustando una cabeza de clasificacion sobre las representaciones de las 24 capas.
- Generacion de contenido editorial en turco: tras un fine-tuning ligero sobre un corpus de dominio, puede redactar resenas, descripciones de producto o resumenes de articulos, aprovechando su cobertura de OSCAR y mC4.
- Resumen automatico de documentos turcos: con fine-tuning sobre datasets de resumen en turco, el modelo puede condensar noticias o informes, aunque su contexto de 2048 tokens limita la longitud de entrada.
- Traduccion turco a otros idiomas: como modelo base entrenado solo en turco, requiere fine-tuning paralelo para traduccion; es adecuado cuando se dispone de corpus bilingue propio y se busca un modelo pequeno y desplegable.
- Prototipado academico y experimentacion: por su tamano (2B) y licencia Apache 2.0, es una base economica para investigacion en PLN turco, incluyendo estudios comparativos con modelos multilingues.
- Generacion aumentada por recuperacion (RAG) en turco: integrado en un pipeline RAG con recuperacion externa, puede generar respuestas a partir de fragmentos, aunque la ventana de 2048 tokens obliga a limitar el contexto inyectado.
- Despliegue en entornos con recursos limitados: al ser un modelo de 2B, cabe en GPUs consumer tras cuantizacion, lo que permite servir tareas de generacion turca en infraestructura propia sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas en turco, y no se han encontrado datos comparativos en la busqueda web realizada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 4,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para secuencias de contexto completo.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,1 GB para pesos; en 4 bits, aproximadamente 1,1 GB, con overhead adicional.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con throughput alto; RTX 4090, RTX 3090 o RTX A6000 para desarrollo y serving de baja concurrencia.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en FP16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: vLLM y TGI para serving en produccion; llama.cpp y Ollama para entornos locales tras conversion a GGUF; transformers con PyTorch o JAX/Flax para fine-tuning e inferencia de referencia.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kanarya-2B | 2,05B | 2048 | Turco | Apache 2.0 | Modelo base GPT-J, sin benchmarks publicados |
| Kanarya-0.7B | 0,7B (aprox.) | no disponible | Turco | Apache 2.0 | Version menor de la misma familia, mismo corpus |
| BERTurk (base) | 0,11B | 512 | Turco | MIT/Apache 2.0 | Modelo encoder para tareas discriminativas, no generativo |
| mGPT / XGLM | 1,3B-7,5B | 2048-4096 | Multilingue | MIT/Apache 2.0 | Alternativas multilingues con cobertura de turco, mayor coste |

La comparativa se limita a modelos de la misma familia y a alternativas multilingues de proposito general, ya que no se dispone de benchmarks publicados de Kanarya-2B que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones ni mantiene formato de chat; su uso directo produce continuaciones de texto, no respuestas.
- Riesgo de alucinacion y contenido toxico: la propia model card advierte que puede generar contenido sesgado, ofensivo o eticamente inadecuado, dado que se entreno sobre datos web sin filtrado posterior documentado.
- Contexto limitado a 2048 tokens: insuficiente para documentos largos, conversaciones multi-turno extensas o RAG con muchos fragmentos.
- Cobertura exclusivamente en turco: no se documenta rendimiento en otros idiomas y el vocabulario esta optimizado para turco.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad que permita comparar con alternativas sin evaluacion propia.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero el modelo se entrega "tal cual", sin garantias.
- Repositorio con 0 descargas y 0 likes: se trata de un archivo comunitario, no del repositorio oficial; conviene verificar la integridad de los pesos frente al original asafaya/kanarya-2b antes de usarlo en produccion.
- Fecha de creacion del repositorio en 2026: la metadata indica una fecha futura, lo que sugiere que el archivo es reciente y no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/kanarya-2b
- Modelo original: https://huggingface.co/asafaya/kanarya-2b
- Plataforma del archivador: https://veripazari.com.tr
- Turkish Data Depository: https://tdd.ai/
- Implementacion GPT-J en JAX: https://github.com/kingoflolz/mesh-transformer-jax
- Paper Mukayese (ACL 2022): https://aclanthology.org/2022.findings-acl.69
- DOI del paper: https://doi.org/10.18653/v1/2022.findings-acl.69
- KUIS AI Center: https://ai.ku.edu.tr/
- TRUBA (TUBITAK ULAKBIM): https://www.truba.gov.tr/index.php/en/main-page/
