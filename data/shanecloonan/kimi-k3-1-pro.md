# shanecloonan/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje nativamente multimodal y orientado a tareas agénticas, publicado como pesos abiertos por Moonshot AI. Se presenta como el primer miembro de la serie K3.1 y deriva de Kimi K3 mediante un post-entrenamiento basado en aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream. Con 2,8 billones de parametros totales y 104.000 millones activos por token, se situa en la categoria de modelos de clase 3T con arquitectura de mezcla de expertos (MoE).

La relevancia del modelo radica en su ventana de contexto de un millon de tokens combinada con una arquitectura de atencion hibrida (69 capas KDA y 24 capas Gated DSA), lo que permite manejar documentos y trayectorias agénticas muy largas sin el coste cuadratico de la atencion densa. El modelo declara mejoras sustanciales en generacion de codigo, creacion 3D, investigacion financiera y precision factual respecto a su predecesor.

El repositorio de Hugging Face analizado corresponde a una publicacion de terceros (usuario `shanecloonan`) que replica la model card oficial de Moonshot AI. El peso real de los safetensors asciende a 2.780.110.363.392 parametros y el repositorio ocupa 1561,4 GB, lo que lo convierte en un modelo exclusivamente desplegable en infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida KDA + Gated DSA |
| Parametros totales | 2.780.110.363.392 (2,8T) |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit (compressed-tensors); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (licencia propia, etiquetada como "other") |
| Formato de pesos | safetensors (con compressed-tensors) |

Otras especificaciones declaradas en la model card: 93 capas (1 densa), dimension de atencion 7168, 96 cabezas de atencion, dimension latente MoE 3584, 896 expertos con 16 seleccionados por token y 2 expertos compartidos, dimension oculta por experto 3072, vocabulario de 160K tokens, indice DSA con 32 cabezas, dimension 128 y top-k de 2048.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de mezcla de expertos con 93 capas, de las cuales solo una es densa. La atencion combina dos mecanismos: 69 capas KDA (atencion lineal) y 24 capas Gated DSA (atencion dispersa con indice aprendido, top-k de 2048). Esta hibrida reduce el coste de atencion en contextos de un millon de tokens manteniendo la capacidad de recuperacion de informacion a larga distancia. El bloque MoE usa dimension latente de 3584 y 896 expertos, activando 16 por token mas 2 compartidos, lo que da lugar a los 104B parametros activos.

El entrenamiento parte de Kimi K3 y aplica un post-entrenamiento de aprendizaje por refuerzo conjunto sobre cientos de dominios downstream. La model card no detalla el volumen de tokens de preentrenamiento, la composicion del dataset ni si se emplearon tecnicas especificas de RLHF o DPO mas alla del RL conjunto mencionado. Tampoco se especifican innovaciones como decodificacion especulativa. La naturaleza multimodal nativa (pipeline image-text-to-text) indica que el modelo procesa imagenes y texto de forma conjunta desde el entrenamiento, no mediante un adaptador acoplado.

## Capacidades

- Generacion de texto y razonamiento multi-paso en contextos de hasta un millon de tokens.
- Generacion y comprension de codigo, con mejoras declaradas respecto a Kimi K3.
- Capacidades multimodales nativas de imagen y texto (pipeline image-text-to-text).
- Creacion 3D y tareas de investigacion financiera, segun la model card.
- Comportamiento agéntico: el modelo se describe como "agentic model", orientado a trayectorias con uso de herramientas.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con un millon de tokens de contexto, el modelo puede ingerir bases de codigo enteras y responder preguntas de arquitectura, dependencias o refactorizaciones sin trocear el codigo.
- Investigacion financiera asistida: la model card cita mejoras en este dominio; se usaria para sintetizar informes, estados financieros y noticias en una unica ventana de contexto.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD para revision de parches y generacion de tests, aprovechando sus capacidades de codigo declaradas.
- Creacion 3D asistida: generacion y edicion de descripciones o estructuras 3D a partir de instrucciones e imagenes, dado su caracter multimodal.
- Agentes autonomos de larga duracion: trayectorias multi-paso con historial extenso que se benefician del contexto de un millon de tokens y de la atencion hibrida.
- Atencion al cliente con historial largo: conversaciones multi-turno con documentacion de producto adjunta que cabe entera en el contexto.
- Analisis de documentos legales o cientificos: revision de contratos o papers extensos con preguntas de detalle y verificacion factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mejoras cualitativas en codigo, creacion 3D, investigacion financiera y precision factual, pero no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada: los 2,8T parametros en 8-bit requieren del orden de 2,8 TB de memoria, por lo que el modelo no cabe en una sola GPU; el despliegue exige sharding multi-nodo.
- GPU recomendadas: clusters de H100 o A100 de 80 GB en configuracion multi-nodo; no es viable en GPUs consumer.
- Cabe en GPU consumer: no. Ni siquiera en cuantizaciones de 4 bits (que no se ofrecen en el repositorio) cabria en una RTX 4090.
- Opciones de despliegue: transformers con soporte de compressed-tensors; vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles. Con 104B parametros activos, el coste por token es elevado y requiere tensor parallelism y expert parallelism.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T | 104B | 1M | kimi-k3.1-pro (other) | Pesos abiertos en HF |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Referenciado como base |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: no cuantificado en la model card; la mencion a mejoras en precision factual no sustituye a una evaluacion independiente.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas: el listado de idiomas soportados no esta disponible, lo que impide garantizar calidad fuera de los idiomas principales.
- Licencia: se trata de una licencia propia ("kimi-k3.1-pro", etiquetada como "other"); es imprescindible revisar el fichero LICENSE del repositorio oficial antes de cualquier uso comercial.
- Repositorio de terceros: la publicacion analizada pertenece al usuario `shanecloonan`, no a Moonshot AI; conviene verificar la integridad de los pesos frente al repositorio oficial.
- Coste de despliegue: 1561,4 GB de repositorio y ~2,8 TB en 8-bit hacen inviable el uso en infraestructura no dedicada.
- Tool calling y modo de razonamiento: no confirmados explicitamente en la informacion disponible.

## Enlaces

- Repositorio analizado: https://huggingface.co/shanecloonan/Kimi-K3.1-Pro
- Organizacion oficial en Hugging Face: https://huggingface.co/moonshotai
- Repositorio oficial del modelo: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Web de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
