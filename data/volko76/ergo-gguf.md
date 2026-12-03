# Volko76/ergo-gguf

## Resumen

Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR, con 1,1 billones de parametros totales y una ventana de contexto de 1.048.576 tokens. La version aqui descrita es una cuantizacion GGUF de muy baja precision (IQ2_XXS en las proyecciones up y Q2_K en las down de los expertos enrutados) generada originalmente por Salvatore Sanfilippo (antirez) para su runtime DwarfStar, y republicada sin modificaciones por el usuario Volko76 bajo la licencia Amazon Ergo Open-Weights. El artefacto ocupa 368,4 GB en disco, lo que refleja el enorme coste de almacenar un modelo de esta escala incluso a 2 bits por peso.

La relevancia de esta ficha es doble: por un lado documenta el unico artefacto publico de Ergo accesible en formato GGUF, y por otro ilustra las tecnicas de cuantizacion extrema y streaming desde SSD que permiten ejecutar modelos de escala billonaria en hardware que no dispone de memoria suficiente para alojarlos completos. El modelo base mantiene el router y los pesos no expertos en BF16/F32, de modo que solo los expertos enrutados se comprimen a 2 bits.

La informacion disponible no incluye datos sobre composicion del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con activacion squared ReLU y sin proyeccion de gate enrutada separada |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | IQ2_XXS (proyecciones up de expertos enrutados) y Q2_K (proyecciones down de expertos enrutados); router y pesos no expertos en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weights-license (incluye Acceptable Use Policy) |
| Formato de pesos | GGUF (fichero Ergo-IQ2_XXS-Q2_K.gguf, 368.112.467.968 bytes) |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture-of-experts con 1,1 billones de parametros totales y una ventana de contexto de 1.048.576 tokens. La model card indica que emplea activacion squared ReLU y que carece de proyeccion de gate enrutada separada, lo que simplifica el grafo de computo del bloque MoE. En esta cuantizacion concreta, los expertos enrutados se comprimen a IQ2_XXS en las proyecciones up y a Q2_K en las down, mientras que el router y el resto de pesos conservan la precision BF16/F32 original. El SHA-256 del fichero GGUF es 5458f08f965cbdb78a3b891db497e603f266ba306b818567966c8cf4b3c74e72.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones de decodificacion especulativa o atencion lineal mas alla de la propia arquitectura MoE. El unico detalle tecnico adicional relevante es el soporte de streaming desde SSD implementado en DwarfStar, que permite mantener en memoria solo los pesos residentes (no expertos) y cargar los expertos bajo demanda desde disco.

## Capacidades

- Generacion de texto conversacional y de proposito general, segun el pipeline_tag text-generation y la etiqueta conversational del repositorio.
- Razonamiento multi-paso y conversaciones multi-turno gracias a la ventana de contexto de 1.048.576 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no enumera idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion con streaming desde SSD mediante DwarfStar en Metal, CUDA y ROCm, y offload de expertos a RAM del host mediante llama.cpp (rama master, `LLM_ARCH_ERGO`).

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion, lo que resulta adecuado para resumen y extraccion de entidades sobre corpus largos.
- Investigacion sobre cuantizacion extrema: el artefacto sirve como banco de pruebas para estudiar la degradacion de calidad al comprimir expertos MoE a 2 bits manteniendo el router en BF16, un area activa de investigacion en eficiencia.
- Despliegue con memoria limitada mediante streaming: usando DwarfStar con `--ssd-streaming` y `--ctx 8192`, se puede ejecutar el modelo en una maquina con GPU unica y suficiente RAM/disco, aunque los pesos residentes medidos son de ~39,5 GiB antes de la cache de expertos.
- Offload de expertos a RAM del host: con llama.cpp en master se pueden descargar los expertos a memoria del sistema, lo que permite servir el modelo en servidores con GPU de 24-48 GB y mucha RAM DDR.
- Reproduccion y verificacion de integridad: el SHA-256 publicado permite validar la descarga y auditar que la copia es identica al espejo original de antirez, util en pipelines de suministro de modelos.
- Evaluacion comparativa de runtimes: al ser un GGUF estandar, permite contrastar el rendimiento de DwarfStar frente a llama.cpp en el mismo hardware y con los mismos pesos.
- Experimentacion academica con modelos de escala billonaria: facilita el estudio de comportamiento de MoE gigantes sin necesidad de infraestructura de centro de datos, a costa de latencia elevada por el streaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos residentes (no expertos) ocupan ~39,5 GiB medidos antes de la cache de expertos, por lo que no cabe en una GPU de 32 GB. El total del fichero es de 368,4 GB, de modo que la VRAM necesaria para alojarlo completo excede cualquier acelerador comercial actual.
- GPU recomendadas: para el modo residente de DwarfStar se requiere una unica GPU con al menos ~40 GiB libres (A100 80 GB, H100 80 GB, RTX 6000 Ada 48 GB). Para llama.cpp con offload de expertos a RAM, basta una GPU consumer de 24 GB (RTX 4090, RTX 3090) o incluso menos, siempre que la RAM del sistema sea amplia.
- Cabe en GPU consumer: solo con offload de expertos a RAM del host o con streaming desde SSD; no cabe de forma residente.
- Opciones de despliegue: DwarfStar (`./ds4 -m Ergo-IQ2_XXS-Q2_K.gguf --ssd-streaming --ctx 8192 -p '...'`) con backends Metal, CUDA y ROCm; llama.cpp en rama master con `LLM_ARCH_ERGO`.
- Latencia y throughput estimados: no disponibles. El streaming desde SSD introduce latencia dependiente del ancho de banda del disco y de la tasa de aciertos de la cache de expertos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo (esta ficha) | 1,1 B (MoE) | 1.048.576 | IQ2_XXS / Q2_K GGUF | Amazon Ergo Open-Weights | Hugging Face (espejo) |
| Alternativas de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada, por lo que no es posible establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- La cuantizacion a 2 bits (IQ2_XXS y Q2_K) degrada la fidelidad de los expertos enrutados; se espera una perdida de calidad respecto al modelo base en BF16, aunque no se han publicado mediciones.
- El modelo no cabe de forma residente en GPUs de 32 GB ni inferiores; el despliegue exige streaming desde SSD u offload a RAM, con la latencia asociada.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; deben asumirse los riesgos habituales de los modelos de lenguaje de gran escala.
- La licencia amazon-ergo-open-weights-license incluye una Acceptable Use Policy vinculante; es responsabilidad del usuario revisar LICENSE.md antes de cualquier uso comercial o redistribucion.
- El repositorio es un espejo no oficial del original de antirez; para produccion conviene verificar el SHA-256 y considerar el repositorio fuente.
- No hay informacion sobre tool calling, agentes ni alineamiento, por lo que no se recomienda asumir estas capacidades sin evaluacion previa.
- El rendimiento real dependera del ancho de banda del almacenamiento y de la RAM disponible; el streaming desde SSD puede ser inviable en discos lentos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Volko76/ergo-gguf
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio original del GGUF: https://huggingface.co/antirez/ergo-gguf
- Runtime DwarfStar: https://github.com/antirez/ds4
- Perfil del autor original: https://github.com/antirez
