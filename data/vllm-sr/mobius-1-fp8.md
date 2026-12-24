# vllm-sr/mobius-1-FP8

## Resumen

MOBIUS-1 FP8 (`vllm-sr/mobius-1-FP8`) es la version cuantizada en FP8 del modelo base MOBIUS-1 (30B), desarrollado por vllm-sr. Se presenta como un "modelo de decisiones fundacional" multimodal: en lugar de generar texto libre, lee una entrada (texto, JSON, imagen, video o PDF) una sola vez y responde simultaneamente entre 1 y 128 preguntas, devolviendo para cada una la opcion elegida junto con su probabilidad. Esto lo convierte en una alternativa a los LLM generativos para tareas de clasificacion zero-shot, extraccion de informacion y verificacion, con salidas estructuradas listas para consumir desde codigo.

El modelo integra un backbone de lenguaje de 26,51B parametros, una torre de vision con su adaptador y una cabeza de lectura de 1,7M parametros que sustituye al LM head clasico; en total unos 28,4B parametros (denominado 30B por su base). Soporta contextos de hasta 65.536 posiciones, imagenes de hasta 1,6 megapixeles (hasta 64 por peticion), videos de hasta 10 minutos y PDFs de hasta 50 paginas. Su licencia Apache-2.0 y la disponibilidad de builds BF16, FP8 e INT4 lo hacen relevante para despliegues de produccion que necesitan decisiones rapidas y deterministas sin coste de generacion autoregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision y cabeza de lectura (readout) en lugar de LM head; extensiones con adaptadores y cabezas propias |
| Parametros totales | ~28,4B con torre de vision (lenguaje 26,51B + vision + adaptador + readout de 1,7M); denominado 30B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 65.536 posiciones para entrada y pregunta mas larga |
| Tipos de cuantizacion | FP8 W8A8 (E4M3, escalas por canal de salida, activaciones FP8 por token); builds BF16 e INT4 disponibles en repos separados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, compressed-tensors, custom_code) |

## Arquitectura y entrenamiento

MOBIUS-1 combina un modelo de lenguaje de 26,51B parametros con una torre de vision y un adaptador multimodal, y sustituye la cabeza de generacion por un modulo de lectura (readout) de 1,7M parametros que produce probabilidades sobre opciones, niveles o etiquetas definidas en lenguaje natural. Sobre el nucleo congelado se acoplan extensiones con adaptadores y cabezas dedicadas (Extract, Span, Verify, Relation, Box, Track), cada una de aproximadamente 0,1B parametros (Relation ~0,3B), sin alterar las respuestas del nucleo. La cuantizacion FP8 W8A8 aplica pesos en FP8 E4M3 con una escala por canal de salida y activaciones FP8 por token cuantizadas en tiempo de ejecucion; se cuantizan las 416 proyecciones del decodificador, mientras que el embedding de tokens, las normalizaciones, el readout en FP32 y los modulos de vision permanecen sin cuantizar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal declarada es el paradigma de "una lectura, todas las decisiones": el modelo procesa la entrada una vez y responde en paralelo hasta 128 preguntas con sus probabilidades, sin generar tokens, lo que reduce latencia y elimina la necesidad de parsear salidas.

## Capacidades

- Clasificacion zero-shot con hasta 255 opciones (Choice), devolviendo la opcion elegida, su confianza y la probabilidad de cada opcion.
- Preguntas booleanas (Yes/No) con probabilidad asociada.
- Puntuacion ordinal con hasta 10 niveles (Score), incluyendo nivel esperado y distribucion de probabilidad.
- Extraccion de campos normalizados (texto, numero o fecha) con localizacion y probabilidad (extension Extract).
- Etiquetado de menciones o spans con posicion y probabilidad (extension Span).
- Verificacion de respuestas contra su fuente, identificando las palabras no respaldadas (extension Verify).
- Clasificacion de relaciones entre dos entidades entre 96 tipos, o ninguno (extension Relation).
- Deteccion de objetos en imagen mediante cajas (extension Box) y seguimiento en video (extension Track).
- Entradas multimodales: texto, JSON, imagenes (hasta 1,6 MP, hasta 64 por peticion), video (hasta 10 minutos) y PDF (hasta 50 paginas, con capa de texto y paginas leidas como imagen).
- Aplicaciones declaradas de deteccion de PII, deteccion de alucinaciones, seguridad de contenido, extraccion de informacion y clasificacion de tokens.
- No se menciona soporte explicito de tool calling ni de razonamiento multi-paso generativo; el modelo no genera texto.

## Casos de uso

- Enrutamiento de modelos y agentes: dada una consulta, plantear como Choice que capacidad o modelo debe atenderla; el modelo devuelve la opcion y su probabilidad en una sola lectura, lo que permite decidir con umbral de confianza.
- Guardrails y moderacion de contenido: formular preguntas Yes/No o Score (hasta 10 niveles de riesgo) sobre entradas de usuario; la salida probabilistica facilita politicas de bloqueo o escalado.
- Verificacion de grounding en RAG: usar la extension Verify para comprobar si una respuesta generada esta respaldada por el documento fuente e identificar las palabras no soportadas.
- Procesamiento de documentos y PDFs: extraer campos normalizados (fechas, importes, identificadores) con la extension Extract y localizar entidades con Span sobre PDFs de hasta 50 paginas.
- Deteccion de PII y cumplimiento: etiquetar menciones de datos personales con Span o clasificar con Choice/Yes-No para decidir redaccion o anonimizacion antes de almacenar.
- Analisis de imagen y video: localizar objetos descritos en lenguaje natural con Box y seguirlos a lo largo de un video de hasta 10 minutos con Track, por ejemplo en inspeccion visual o vigilancia.
- Construccion de grafos de conocimiento: aplicar Relation para asignar uno de 96 tipos de relacion entre pares de entidades extraidas de texto o PDF.
- Evaluacion automatica y senales de recompensa: usar Score para puntuar respuestas generadas por otros modelos (calidad, utilidad, riesgo) sin coste de generacion.
- Busqueda y ranking: clasificar candidatos con Choice o Score para reordenar resultados en pipelines de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en inferencia (FP8): 36,2 GiB en peticiones tipicas y 46,1 GiB en la peticion mas larga (62.812 tokens), segun la model card, con una peticion a la vez.
- Peso de los pesos del modelo de lenguaje: 27,9 GB en FP8; 31,7 GB de descarga incluyendo los modulos de vision.
- GPU recomendadas: no se especifican modelos concretos; por memoria, se requiere una GPU con al menos 48 GB (A100 80GB, H100 80GB, L40S 48GB, RTX 6000 Ada 48GB) para las peticiones mas largas; las tipicas de 36,2 GiB caben en GPUs de 40-48 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8; se sugiere la build INT4 (`vllm-sr/mobius-1-INT4`) para reducir requisitos, aunque no se dispone de cifras de VRAM para esa variante.
- Opciones de despliegue: transformers con `custom_code` y `compressed-tensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card destaca que al no generar tokens las respuestas son rapidas y estructuradas, pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con modelos alternativos en la informacion proporcionada. Como referencia estructural, la model card indica que existen builds BF16 (`vllm-sr/mobius-1`) e INT4 (`vllm-sr/mobius-1-INT4`) del mismo modelo, con la misma licencia Apache-2.0 y arquitectura, diferenciandose solo en la precision de pesos y activaciones.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| mobius-1-FP8 | ~28,4B (30B nominal) | 65.536 | Apache-2.0 | safetensors FP8 |
| mobius-1 (BF16) | ~28,4B (30B nominal) | 65.536 | Apache-2.0 | safetensors BF16 |
| mobius-1-INT4 | ~28,4B (30B nominal) | 65.536 | Apache-2.0 | safetensors INT4 |
| Alternativas de otros autores | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no genera texto: solo responde a preguntas predefinidas con probabilidades; no es adecuado para tareas generativas abiertas.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de robustez.
- Riesgo de alucinacion no cuantificado; la salida probabilistica mitiga pero no elimina errores de clasificacion o extraccion.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Restricciones de contexto: 65.536 posiciones, imagenes de hasta 1,6 MP y 64 por peticion, video de hasta 10 minutos y PDF de hasta 50 paginas; entradas mayores requieren troceado.
- Requiere `custom_code` y `compressed-tensors` en transformers; la integracion con otros motores de inferencia no esta documentada.
- La cuantizacion FP8 deja sin cuantizar el embedding, las normalizaciones, el readout en FP32 y los modulos de vision, por lo que el ahorro de memoria es parcial.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y las extensiones deben verificarse por separado en sus repositorios.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; las cifras de tamano y VRAM proceden de la model card del autor.

## Enlaces

- Repositorio Hugging Face (FP8): https://huggingface.co/vllm-sr/mobius-1-FP8
- Modelo base BF16: https://huggingface.co/vllm-sr/mobius-1
- Build INT4: https://huggingface.co/vllm-sr/mobius-1-INT4
- Space de demostracion: https://huggingface.co/spaces/vllm-sr/mobius-1
- API gratuita: https://app.vllm-sr.ai
- Coleccion MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
