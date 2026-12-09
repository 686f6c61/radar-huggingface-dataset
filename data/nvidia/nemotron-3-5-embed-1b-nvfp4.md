# nvidia/Nemotron-3.5-Embed-1B-NVFP4

## Resumen

Nemotron-3.5-Embed-1B-NVFP4 es la variante cuantizada en NVFP4 del modelo de embeddings multimodales Nemotron-3.5-Embed-1B-BF16, desarrollado por NVIDIA. Su funcion es convertir documentos (paginas de imagen, texto o combinaciones imagen-texto) y consultas de usuario en vectores densos de 2048 dimensiones para recuperacion semantica en aplicaciones de RAG y busqueda sobre grandes corpus. El modelo pertenece a la familia Nemotron 3.5 Embed, que incluye variantes de 1B y 8B en BF16 y NVFP4.

La arquitectura es un transformer multimodal que combina un codificador de vision destilado a partir de Ministral-3-8B-Instruct-2512-BF16 con un modelo de lenguaje inicializado desde Nemotron-3-Embed-1B-BF16. El modelo completo, a su vez, es una destilacion del teacher Nemotron-3.5-Embed-8B-BF16. Cuenta con 1.554.710.528 parametros totales y un repositorio de 1,3 GB, lo que lo hace adecuado para despliegues con requisitos de memoria moderados.

Su relevancia actual radica en dos factores: la cuantizacion NVFP4 sobre capas lineales del modelo de lenguaje y del codificador de vision, que reduce el coste de inferencia manteniendo el espacio de embeddings compartido con la version BF16, y la cobertura multilingue evaluada en 34 idiomas para texto y 18 para imagen. Esta pensado para recuperacion de documentos visuales con tablas, graficos e infografias, un caso de uso creciente en pipelines de RAG empresariales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de vision destilado de Ministral-3-8B-Instruct-2512-BF16 y modelo de lenguaje inicializado desde Nemotron-3-Embed-1B-BF16) |
| Parametros totales | 1.554.710.528 (1,55B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones de capas lineales), formato compressed-tensors; version BF16 disponible en el modelo base |
| Idiomas soportados | Multilingue: 34 idiomas evaluados en recuperacion de texto (incluye espanol, ingles, arabe, chino, hindi, portugues, frances, aleman, japones, coreano, entre otros) y 18 en recuperacion de imagen |
| Licencia | OpenMDW-1.1 (uso comercial y no comercial permitido) |
| Formato de pesos | safetensors (compressed-tensors) |
| Dimension del embedding | 2048 |
| Entrada admitida | Texto (consulta y documento), imagen RGB (documento) o combinacion imagen + texto |
| Resolucion de imagen por defecto | Lado mayor de 1.120 pixeles |
| Libreria de despliegue | vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal orientado a generacion de embeddings. La rama de vision es un codificador destilado del modelo Ministral-3-8B-Instruct-2512-BF16, mientras que la rama de lenguaje se inicializa desde Nemotron-3-Embed-1B-BF16. El modelo completo se obtiene por destilacion del teacher Nemotron-3.5-Embed-8B-BF16, lo que permite a la variante de 1B aproximar el comportamiento del modelo de 8B. El vector final se calcula mediante average pooling sobre las representaciones a nivel de token del transformer, produciendo un embedding denso de 2048 dimensiones.

La cuantizacion se aplica como post-training quantization sobre pesos y activaciones de las capas lineales, tanto en el modelo de lenguaje como en el codificador de vision, apuntando al tipo de dato NVFP4. Para recuperar precision, especialmente en secuencias de entrada largas, se aplico Quantization-Aware Distillation (QAD). La herramienta utilizada fue NVIDIA Model Optimizer (nvidia-modelopt v0.47.0) y el checkpoint resultante se convirtio al formato compressed-tensors para su distribucion. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y busqueda densa.
- Generacion de embeddings de imagen para recuperacion de documentos visuales (paginas escaneadas, tablas, graficos e infografias).
- Embeddings conjuntos imagen + texto para representar paginas de documento con contenido mixto.
- Recuperacion multimodal: consulta en texto contra corpus de documentos en imagen, texto o mixtos.
- Soporte multilingue en recuperacion de texto (34 idiomas evaluados) y de imagen (18 idiomas evaluados).
- Interoperabilidad con la version BF16: ambos modelos comparten espacio de embeddings y pueden usarse de forma intercambiable, previa validacion de calidad.
- Integracion con vLLM para servir embeddings en produccion.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento. Su funcion es exclusivamente de representacion vectorial.

## Casos de uso

- RAG sobre documentacion corporativa escaneada: el modelo indexa paginas en imagen (PDFs, facturas, informes) y permite recuperarlas a partir de consultas en texto, sin necesidad de OCR previo, gracias al codificador de vision.
- Busqueda semantica en bases de conocimiento multilingues: con 34 idiomas evaluados en texto, permite consultar en espanol un corpus en ingles, aleman o japones dentro del mismo espacio vectorial de 2048 dimensiones.
- Recuperacion de documentos financieros con tablas y graficos: al aceptar imagenes con tablas e infografias, es adecuado para localizar paginas concretas de informes anuales o estados financieros a partir de una pregunta en lenguaje natural.
- Atencion al cliente con base de conocimiento visual: indexacion de manuales, guias y FAQ con capturas o diagramas, recuperando el fragmento relevante para cada consulta del usuario.
- Deduplicacion y clustering de documentos: los embeddings permiten agrupar paginas similares o detectar duplicados en grandes repositorios documentales.
- Sistemas de recomendacion de contenido: representacion vectorial de articulos o fichas de producto (texto e imagen) para calcular similitud y sugerir contenido relacionado.
- Pipeline de investigacion multimodal: indexacion de articulos cientificos con figuras para busqueda por similitud visual y textual combinada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1,55B parametros en NVFP4, el peso de los pesos ronda los 0,8 GB; con overhead de activaciones y buffers de vLLM se puede estimar un consumo en torno a 2-4 GB de VRAM, aunque no se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: GPUs NVIDIA con soporte de NVFP4 (arquitecturas Blackwell, como B200 o RTX 50 series) para aprovechar la cuantizacion; en GPUs Ampere o Hopper puede requerirse la variante BF16.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090, RTX 5090 y modelos con 8 GB o mas de VRAM, aunque la aceleracion NVFP4 depende de la generacion de la GPU.
- Opciones de despliegue: vLLM es la libreria indicada por el autor; el formato compressed-tensors facilita su carga en stacks compatibles. No se confirma soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-1B-NVFP4 | 1,55B | No disponible | 34 (texto) / 18 (imagen) | OpenMDW-1.1 | safetensors (compressed-tensors) |
| Nemotron-3.5-Embed-1B-BF16 | 1,55B | No disponible | 34 (texto) / 18 (imagen) | OpenMDW-1.1 | safetensors (BF16) |
| Nemotron-3.5-Embed-8B-NVFP4 | 8B (aproximado) | No disponible | 34 (texto) / 18 (imagen) | OpenMDW-1.1 | safetensors (compressed-tensors) |
| Nemotron-3.5-Embed-8B-BF16 | 8B (aproximado) | No disponible | 34 (texto) / 18 (imagen) | OpenMDW-1.1 | safetensors (BF16) |

La comparativa se limita a la propia familia Nemotron 3.5 Embed, ya que la informacion disponible no incluye datos de rendimiento frente a modelos de otros fabricantes. La variante de 1B en NVFP4 prioriza eficiencia de memoria frente a la de 8B, que actua como teacher en el proceso de destilacion.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas, solo vectores; cualquier aplicacion de QA requiere un modelo generativo adicional que consuma los documentos recuperados.
- Riesgo de recuperacion irrelevante: como todo modelo de retrieval, puede devolver documentos semanticamente proximos pero incorrectos; se recomienda validar la calidad sobre una muestra representativa antes de migrar desde la version BF16.
- Cobertura multilingue desigual: los 34 idiomas de texto y 18 de imagen son los evaluados, no necesariamente todos los soportados con calidad equivalente; idiomas fuera de esas listas pueden degradar el rendimiento.
- Dependencia de hardware para NVFP4: la aceleracion de la cuantizacion requiere GPUs compatibles; en hardware anterior el rendimiento puede no ser mejor que la variante BF16.
- Sesgos: no se documentan en la informacion disponible analisis especificos de sesgo para este checkpoint; al heredar del modelo base y del teacher, puede reproducir sesgos presentes en los datos de entrenamiento de origen.
- Restricciones de licencia: OpenMDW-1.1 permite uso comercial, pero conviene revisar los terminos completos del acuerdo; los modelos base Ministral estan bajo Apache 2.0.
- Contexto maximo no documentado: la longitud de contexto no aparece en la informacion disponible, lo que impide planificar con precision la indexacion de documentos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-NVFP4
- Modelo base BF16: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Variante 8B BF16: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Variante 8B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4
- Modelo de lenguaje de inicializacion: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Codificador de vision de origen: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Blog de NVIDIA sobre retrieval: https://huggingface.co/blog/nvidia/nemotron-retriever-world-class-agentic-retrieval
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.02850
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
