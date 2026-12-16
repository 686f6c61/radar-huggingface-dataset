# rrivera1849/LUAR-MUD

## Resumen

LUAR-MUD es un modelo de extraccion de caracteristicas basado en la arquitectura LUAR (Learning Unsupervised Author Representations) desarrollado por rrivera1849 y entrenado sobre el Reddit Million User Dataset (MUD). Su proposito no es la generacion de texto, sino la produccion de embeddings de estilo de autor (representaciones vectoriales de 512 dimensiones) que capturan la huella estilistica de un autor a partir de un conjunto de documentos.

El modelo emplea un diseno jerarquico de dos niveles: un transformer codificador que procesa cada documento individualmente (hasta 32 tokens por documento) y un mecanismo de agregacion a nivel de episodio que combina multiples documentos de un mismo autor (tipicamente 16) en una unica representacion de 512 dimensiones. Esta arquitectura lo hace adecuado para tareas de atribucion y verificacion de autoria, estilometria y analisis forense de texto.

Con aproximadamente 82,5 millones de parametros, licencia Apache 2.0 y un peso de repositorio de 0,7 GB, LUAR-MUD es un modelo ligero que puede ejecutarse en hardware modesto, incluyendo GPU de consumo y CPU. Su relevancia actual radica en que ofrece una alternativa open source y reproducible para problemas de atribucion de autoria, un area historicamente dominada por metodos propietarios o heuristicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador jerarquico (LUAR: encoder por documento + agregacion por episodio) |
| Parametros totales | 82.512.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens por documento; 16 documentos por episodio (segun ejemplos de la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (transformers con custom_code) |

## Arquitectura y entrenamiento

LUAR-MUD implementa la arquitectura LUAR descrita en el paper de EMNLP 2021 (Rivera-Soto et al.). El modelo procesa un "episodio", es decir, una coleccion de documentos que se presume pertenecen a un mismo autor. Cada documento se tokeniza con una longitud maxima de 32 tokens y se pasa por un transformer codificador que genera representaciones a nivel de token. Posteriormente, un mecanismo de agregacion (atencion a nivel de episodio) combina las representaciones de todos los documentos del episodio para producir un unico vector de 512 dimensiones que representa el estilo del autor.

El entrenamiento se realizo sobre el Reddit Million User Dataset (MUD), un corpus de gran escala con textos de aproximadamente un millon de usuarios de Reddit, lo que proporciona una senal de supervision debil basada en la identidad del autor. El modelo expone las atenciones del transformer (48 cabezas, 12 capas segun el ejemplo de la model card: `torch.Size([48, 12, 32, 32])`), lo que permite inspeccionar que tokens contribuyen a la representacion estilistica. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Extraccion de embeddings de estilo de autor: genera vectores de 512 dimensiones a partir de un episodio de documentos.
- Atribucion de autoria: permite comparar embeddings para identificar al autor mas probable de un texto.
- Verificacion de autoria: determina si dos conjuntos de textos pertenecen al mismo autor.
- Estilometria: captura rasgos estilisticos (vocabulario, sintaxis, puntuacion) mas alla del contenido semantico.
- Inspeccion de atenciones: expone los mapas de atencion del transformer para analisis interpretativo.
- Procesamiento por lotes: soporta inferencia en batch con estructuras 3D (batch, episodio, tokens).
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Atribucion forense de documentos: dado un texto anonimo y un conjunto de candidatos con textos conocidos, se generan embeddings para cada candidato y se calcula la similitud coseno con el texto anonimo para identificar al autor mas probable. Es adecuado porque LUAR fue disenado especificamente para esta tarea y no requiere fine-tuning.
- Deteccion de plagio estilistico: comparar el estilo de un texto sospechoso con el corpus conocido de un autor para detectar imitaciones o suplantaciones, aprovechando que los embeddings capturan rasgos estilisticos independientes del tema.
- Analisis de foros y redes sociales: agrupar cuentas de Reddit o foros por similitud estilistica para detectar cuentas sockpuppet o usuarios que operan multiples identidades.
- Moderacion de contenido y verificacion de identidad: en plataformas donde un usuario afirma ser quien no es, comparar su estilo de escritura actual con su historial para detectar suplantaciones.
- Investigacion en humanidades digitales: estudiar la evolucion estilistica de autores a lo largo del tiempo o agrupar documentos historicos por autoria probable.
- Clasificacion de documentos por autor en pipelines de archivado: procesar lotes de documentos con el ejemplo de inferencia en batch (batch_size=32, 16 documentos por autor) para asignar cada documento a su autor probable.
- Deteccion de texto generado por IA: aunque no es su proposito principal, la diferencia estilistica entre humanos y modelos puede medirse comparando embeddings, si bien se requiere validacion empirica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en FP32 para los 82,5 millones de parametros, mas el overhead de activaciones durante el procesamiento por lotes (batch_size=32, 16 documentos, 32 tokens). En la practica, menos de 2 GB de VRAM para lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluso GTX 1650 o superiores) y en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por la arquitectura custom), PyTorch. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es de generacion de texto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUAR-MUD | 82,5 M | 32 tokens/doc, 16 docs/episodio | Embeddings de estilo de autor | Apache 2.0 | Hugging Face |
| LUAR-Reddit (variantes) | no disponible | no disponible | Embeddings de estilo de autor | no disponible | no disponible |
| StyloNet / modelos estilometricos clasicos | no disponible | no disponible | Estilometria | variable | no disponible |
| Sentence-BERT (como baseline de embeddings) | ~110 M | 512 tokens | Embeddings semanticos | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La diferencia clave de LUAR-MUD frente a modelos de embeddings semanticos como Sentence-BERT es que captura estilo en lugar de contenido, lo que lo hace mas adecuado para atribucion de autoria.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: su rendimiento en otros idiomas no esta garantizado y probablemente sea deficiente.
- Entrenado sobre Reddit: los estilos capturados reflejan el registro informal de foros; puede degradarse en textos formales, academicos o literarios.
- Ventana de contexto muy limitada: 32 tokens por documento y 16 documentos por episodio, lo que restringe la cantidad de texto por autor que puede procesarse en una sola inferencia.
- Riesgo de sesgo hacia usuarios prolificos de Reddit: autores con pocos documentos pueden obtener representaciones menos fiables.
- Requiere `trust_remote_code=True`: ejecuta codigo personalizado del repositorio, lo que implica revisar el codigo antes de usarlo en produccion.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero si existe riesgo de falsos positivos en atribucion cuando los estilos son similares o los textos son muy cortos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del dataset MUD si se redistribuyen derivados.
- No es un modelo de proposito general: no debe usarse para generacion, razonamiento ni tareas fuera de la estilometria.

## Enlaces

- Hugging Face: https://huggingface.co/rrivera1849/LUAR-MUD
- Paper LUAR (EMNLP 2021): https://aclanthology.org/2021.emnlp-main.70.pdf
- Repositorio de entrenamiento y evaluacion: https://github.com/llnl/luar
- Paper del dataset MUD (NAACL 2021): https://aclanthology.org/2021.naacl-main.415.pdf
