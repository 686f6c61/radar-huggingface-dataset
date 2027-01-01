# RoushniJat/bge-small-en-v1.5

## Resumen
`RoushniJat/bge-small-en-v1.5` es un espejo (mirror) personal del modelo de embeddings `BAAI/bge-small-en-v1.5` de BAAI, publicado por el usuario RoushniJat. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) basado en arquitectura BERT, disenado para generar embeddings densos de texto en ingles. Su proposito principal es servir de base para sistemas de recuperacion aumentada por generacion (RAG), busqueda semantica y clasificacion de textos, con un enfoque en despliegue ligero sobre CPU.

El modelo produce vectores normalizados de 384 dimensiones y se distribuye con la libreria `sentence-transformers`, incluyendo los archivos de pooling (`1_Pooling/`) y una exportacion a ONNX. Cuenta con aproximadamente 33,36 millones de parametros, lo que permite ejecutarlo en entornos con recursos muy limitados. Es relevante ahora como alternativa de coste minimo para indexacion de embeddings a gran escala en CPU, aunque su utilidad practica esta condicionada por el hecho de ser un espejo no oficial con 0 descargas y 0 likes en la fecha de publicacion de esta ficha.

Al ser una copia, todos los creditos y pesos pertenecen a BAAI bajo licencia MIT. El repositorio declara un tamano de 169,4 GB, dato llamativamente desproporcionado para un modelo de 33 millones de parametros; conviene verificar el contenido real del repositorio antes de clonarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | 33.360.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (se incluye exportacion ONNX; el modelo base admite cuantizacion, pero no se detalla en la model card) |
| Idiomas soportados | ingles (embeddings en ingles segun la model card; campo de idiomas no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors, pytorch, onnx |
| Dimension del embedding | 384 (normalizado) |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento
El modelo repite la arquitectura del `BAAI/bge-small-en-v1.5`: un encoder transformer de tipo BERT con 33,36 millones de parametros, orientado a la tarea de feature-extraction. No se trata de un modelo generativo ni de mezcla de expertos, sino de un modelo de representacion que codifica cada texto en un vector denso normalizado de 384 dimensiones. La model card no aporta detalles sobre la composicion del dataset de entrenamiento, el numero de tokens, fases de RLHF o DPO, ni innovaciones tecnicas especificas del espejo.

El repositorio incluye los archivos de pooling y la exportacion ONNX del modelo base, lo que facilita su ejecucion en CPU y su integracion en rutas de inferencia ligeras. Todos los pesos y el entrenamiento proceden de BAAI bajo la licencia MIT original.

## Capacidades
- Generacion de embeddings de texto en ingles de 384 dimensiones y normalizados.
- Adecuado para tareas de feature-extraction y similitud semantica.
- Soporte para RAG (recuperacion semantica de pasajes) y busqueda semantica.
- Encoder de contexto: codifica cada texto en un vector, no genera texto.
- Compatible con la libreria `sentence-transformers`.
- Exportacion ONNX incluida para despliegue en CPU y entornos ligeros.
- No soporta tool calling, function calling ni comportamiento de agentes (no es un modelo generativo).
- Capacidades multilingues: no disponible (el modelo se declara para ingles).

## Casos de uso
- Indexacion de embeddings a escala en CPU: el modelo es lo bastante pequeno (33,36 millones de parametros) para generar embeddings de grandes volumenes de documentos en CPU, reduciendo costes de infraestructura en pipelines de indexacion.
- RAG ligero en entornos con recursos limitados: se usa como codificador de consultas y pasajes; su embedding de 384 dimensiones permite almacenar y buscar en bases vectoriales con bajo consumo de memoria.
- Busqueda semantica en aplicaciones web: integrable via `sentence-transformers` para anadir busqueda por significado sobre catalogos o documentacion en ingles.
- Clasificacion y clustering de textos: los embeddings normalizados sirven de entrada a clasificadores o algoritmos de clustering sobre textos en ingles.
- Deduplicacion de contenido: comparar embeddings normalizados para detectar documentos o frases casi identicas en corpus en ingles.
- Prototipado rapido en notebooks: su carga ligera y la exportacion ONNX facilitan experimentos de prototipado de sistemas de recuperacion en entornos de desarrollo modestos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 33,36 millones de parametros en precision de 32 bits el modelo ocupa del orden de 130 MB, y mucho menos en cuantizacion u ONNX, aunque este calculo no figura en la informacion proporcionada.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU segun la model card.
- Compatibilidad con GPU de consumo: por su tamano reducido es compatible en principio con cualquier GPU de consumo, pero no hay confirmacion en la model card.
- Opciones de despliegue: `sentence-transformers`, ONNX, y compatibilidad declarada con text-embeddings-inference y endpoints (tags `text-embeddings-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoushniJat/bge-small-en-v1.5 (espejo) | 33.360.512 | no disponible | ingles | MIT | Espejo personal, 0 descargas, 0 likes |
| BAAI/bge-small-en-v1.5 (original) | 33.360.512 | no disponible | ingles | MIT | Repositorio oficial de BAAI |
| bge-base-en-v1.5 | no disponible | no disponible | ingles | no disponible | Modelo de la familia BGE |
| bge-large-en-v1.5 | no disponible | no disponible | ingles | no disponible | Modelo de la familia BGE |

## Limitaciones y advertencias
- Es un espejo personal no oficial; la fuente de referencia es `BAAI/bge-small-en-v1.5`. Para produccion se recomienda usar el repositorio original de BAAI.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha, sin evidencia de mantenimiento ni de uso por terceros.
- El tamano declarado del repo (169,4 GB) es incoherente con un modelo de 33 millones de parametros; verificar el contenido antes de descargarlo.
- El campo de idiomas no esta disponible; la model card indica que produce embeddings de texto en ingles, por lo que no debe asumirse soporte multilingue.
- No es un modelo generativo: no genera texto, no soporta tool calling ni agentes.
- No se han publicado benchmarks en la informacion disponible; no hay evidencia empirica de calidad en este repositorio.
- No requiere prefijo de instruccion obligatorio, pero la model card muestra el uso del prefijo "Represent this sentence for searching relevant passages:" para consultas de busqueda; aplicarlo de forma incorrecta puede degradar la recuperacion.
- No se detallan sesgos conocidos ni riesgo de alucinacion (no aplica de la misma forma al ser un modelo de embeddings).
- Licencia MIT: permite uso comercial, pero los creditos y pesos pertenecen a BAAI y deben atribuirse.

## Enlaces
- Hugging Face (espejo): https://huggingface.co/RoushniJat/bge-small-en-v1.5
- Modelo base original: https://huggingface.co/BAAI/bge-small-en-v1.5
