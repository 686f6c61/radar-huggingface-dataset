# tysirai/Qwen2.5-VL-7B-Age

## Resumen

tysirai/Qwen2.5-VL-7B-Age es un modelo alojado (hosted) publicado por TysirAI que envuelve los pesos de Qwen/Qwen2.5-VL-7B-Instruct para una tarea concreta: la estimacion de edad a partir de recortes de rostros alineados. No se trata de un modelo entrenado desde cero ni de un fine-tuning con pesos propios, sino de un grafo de inferencia que carga los pesos originales de Qwen en un commit fijo (cc594898137f) y aplica un prompt especifico (age_integer_v1) con decodificacion greedy y un maximo de 8 tokens nuevos en bfloat16.

El modelo subyacente, Qwen2.5-VL-7B-Instruct, es un modelo vision-lenguaje de 7 mil millones de parametros desarrollado por el equipo Qwen de Alibaba, descrito en el informe tecnico arXiv:2502.13923 (Bai et al., 2025). La relevancia de esta publicacion concreta radica en su caracter de ejemplo de empaquetado reproducible: declara linaje, commits exactos, licencias y un conjunto de fidelidad con tolerancias, lo que facilita la auditoria de la cadena de dependencias.

La ficha del repositorio es extremadamente escasa en cuanto a datos de rendimiento: no se publican benchmarks, no se declaran idiomas y el tamano del repositorio es de 0.0 GB porque los pesos no se copian, se referencian. Cualquier evaluacion de calidad debe remitirse al modelo base Qwen2.5-VL-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en el transformer Qwen2.5-VL (modelo base Qwen/Qwen2.5-VL-7B-Instruct) |
| Parametros totales | 7 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 en la inferencia declarada; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | safetensors (referenciados desde el repositorio de Qwen, no copiados) |

## Arquitectura y entrenamiento

El modelo envuelve la arquitectura del Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje, segun el informe tecnico arXiv:2502.13923. TysirAI no aporta entrenamiento propio: la model card indica explicitamente "Zero-shot use of Qwen/Qwen2.5-VL-7B-Instruct (commit cc594898137f) for age estimation". Es decir, no hay fine-tuning, no hay RLHF adicional ni DPO sobre este envoltorio.

La innovacion tecnica del paquete es de ingenieria de reproducibilidad, no de aprendizaje. El grafo declara un commit exacto de los pesos externos, un prompt versionado (age_integer_v1), decodificacion greedy, limite de 8 tokens nuevos y precision bfloat16. La salida de edad se obtiene tomando el primer entero de la respuesta; si la respuesta no contiene ningun numero, se cuenta como fallo y no se puntua. El conjunto de fidelidad declara tolerancias atol=0 y rtol=0 para la salida age:years, lo que implica una exigencia de coincidencia exacta en la reproduccion sobre el conjunto de referencia.

## Capacidades

- Estimacion de edad a partir de recortes de rostros alineados (entrada de tipo face), devuelta como tensor de anos (age:years).
- Salida auxiliar text:clean de tipo booleano, que indica si el texto generado por el VLM esta limpio o no.
- Hereda las capacidades del modelo base Qwen2.5-VL-7B-Instruct en la medida en que el envoltorio las utilice, aunque la interfaz declarada solo expone las dos salidas anteriores.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este envoltorio.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): vision si, por herencia del modelo base; el resto no disponible.

## Casos de uso

- Moderacion de contenido con verificacion de edad: el modelo puede recibir el recorte de rostro alineado de un usuario y devolver una estimacion en anos que sirva como senal auxiliar en un pipeline de cumplimiento, combinada con otros metodos.
- Analisis demografico agregado en estudios de imagen: procesar lotes de rostros y agregar las edades estimadas para caracterizar la composicion de un conjunto de datos visuales, siempre con las cautelas de sesgo del modelo base.
- Control de acceso a contenido restringido: usar la edad estimada como una capa adicional de verificacion en sistemas que ya cuentan con otros mecanismos de autenticacion.
- Investigacion sobre sesgos de VLM: al declarar el prompt y el commit exacto, permite reproducir experimentos sobre como un VLM de 7B estima la edad en distintos grupos demograficos.
- Pruebas de regresion de infraestructura de inferencia: el conjunto de fidelidad con atol=0 y rtol=0 sirve para verificar que una actualizacion de CUDA, de libreria o de dispositivo no altera las salidas del grafo.
- Auditoria de cadena de suministro de modelos: el repositorio documenta linaje, commits y licencias, lo que lo convierte en un ejemplo util para validar practicas de trazabilidad en despliegues de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de fidelidad (conjunto fidelity) con tolerancias atol=0 y rtol=0 para la salida age:years, que mide reproducibilidad, no calidad predictiva. No se aportan metricas de error de edad (MAE, CS) ni comparaciones con otros estimadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 7B en bfloat16, se requeriria del orden de 14-16 GB solo para pesos, mas el coste del codificador visual y del contexto, pero este dato no lo declara el autor.
- GPU recomendadas: no disponible. La model card solo menciona que las salidas de fidelidad se produjeron en cuda, sin especificar el dispositivo.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: la unica via documentada es el cargador propio de TysirAI (`tysirai.load("hf://tysirai/Qwen2.5-VL-7B-Age@v1")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen2.5-VL-7B-Age | 7B (heredados) | no disponible | Estimacion de edad sobre rostros | Apache-2.0 | Hugging Face, cargador TysirAI |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | no disponible en la informacion proporcionada | Vision-lenguaje general | Apache-2.0 | Hugging Face |
| Alternativas especificas de estimacion de edad | no disponible | no disponible | Estimacion de edad | no disponible | no disponible |

La unica comparacion documentada es con el propio modelo base, del que este paquete es un envoltorio zero-shot. No se dispone de datos para comparar con estimadores de edad dedicados ni con otros VLM de la misma categoria.

## Limitaciones y advertencias

- No hay fine-tuning: la estimacion de edad es zero-shot sobre un VLM generalista, por lo que la precision puede ser inferior a la de modelos especificamente entrenados para regresion de edad.
- La salida se obtiene del primer entero de la respuesta del VLM; respuestas sin numero se cuentan como fallo y no se puntuan, lo que puede inflar la tasa de errores en rostros dificiles.
- La fidelidad declarada (atol=0, rtol=0) se midio sobre rostros dibujados en cuda; la propia model card advierte de que un VLM puede responder de forma distinta en otro dispositivo o version de libreria.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque al heredar el modelo base pueden aparecer sesgos demograficos en la estimacion de edad.
- Riesgo de alucinacion: no cuantificado; el filtro text:clean mitiga parcialmente respuestas mal formadas, pero no garantiza correccion.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: codigo y pesos Apache-2.0, pero los datos de entrenamiento estan sin divulgar (undisclosed), lo que limita la auditoria del origen de los datos.
- Uso en produccion: al ser un modelo hosted con cero descargas y cero likes, carece de validacion externa; conviene evaluarlo contra un conjunto propio antes de desplegarlo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tysirai/Qwen2.5-VL-7B-Age
- Pesos originales: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Commit de los pesos externos: cc594898137f460bfe9f0759e9844b3ce807cfb5
- Paper: Bai et al., Qwen2.5-VL Technical Report, arXiv:2502.13923, 2025: https://arxiv.org/abs/2502.13923
