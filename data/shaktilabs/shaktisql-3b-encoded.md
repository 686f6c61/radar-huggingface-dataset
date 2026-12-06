# shaktilabs/ShaktiSQL-3B-Encoded

## Resumen

ShaktiSQL-3B-Encoded (v0.1) es un adaptador LoRA de rango 16 desarrollado por ShaktiLabs sobre el modelo base Qwen2.5-Coder-3B-Instruct, orientado a la generacion de texto-a-SQL sobre esquemas SQLite. El adaptador se entreno con QLoRA de 4 bits en formato NF4 durante dos epocas (1.000 pasos de optimizacion) sobre 8.000 pares pregunta-consulta en ingles, procedentes de una base de datos SQLite sintetica de tipo biblioteca. El checkpoint no devuelve SQL en texto plano, sino una representacion codificada en forma de array JSON con la estructura `[version, token_ids, parameters]`.

La propuesta del modelo es poco convencional: en lugar de generar la consulta SQL directamente, aprende a emitir una codificacion compacta que requiere un codebook v1 y un esquema SQLite compatible para poder ejecutarse. Este codebook no se incluye en la release, lo que limita la reproducibilidad fuera del entorno del autor. El adaptador se distribuye como pesos PEFT en safetensors (0,1 GB) y debe cargarse junto al modelo base enlazado.

La relevancia actual del checkpoint es fundamentalmente de investigacion: sirve como banco de pruebas para estudiar la generacion codificada y el ajuste fino parametrizado eficiente en tareas text-to-SQL. Los resultados publicados por el autor muestran que el modelo aprendio el formato de salida mucho mejor de lo que aprendio a construir consultas correctas, por lo que no esta pensado para uso en produccion sin validacion exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer decoder-only Qwen2.5-Coder-3B-Instruct |
| Parametros totales | 3B en el modelo base; el adaptador LoRA solo contiene las actualizaciones aprendidas (tamano de repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | Entrenamiento con QLoRA 4-bit NF4; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-research (Qwen Research License Agreement), uso no comercial para investigacion y evaluacion |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros especializado en codigo. La adaptacion se realizo mediante LoRA de rango 16 con cuantizacion de 4 bits en formato NF4 (QLoRA), durante dos epocas y 1.000 pasos de optimizacion. El conjunto de entrenamiento consta de 8.000 pares pregunta-consulta en ingles generados a partir de una base de datos SQLite sintetica con estructura de biblioteca.

La innovacion principal del checkpoint es el formato de salida: el modelo emite un array JSON `[version, token_ids, parameters]` en lugar de SQL legible. Esta codificacion no es cifrado, pero exige el codebook v1 correspondiente y un esquema SQLite compatible para decodificar y ejecutar el resultado. El autor no incluye el codebook en la release, lo que convierte al checkpoint en un artefacto dependiente de un componente externo no publicado. No se documentan fases de RLHF, DPO ni datos de preferencia en la informacion disponible.

## Capacidades

- Generacion de texto-a-SQL codificado: produce arrays JSON con la estructura `[version, token_ids, parameters]` a partir de preguntas en ingles sobre un esquema SQLite de biblioteca.
- Aprendizaje del formato de salida: segun el autor, el modelo asimilo el formato de emision sustancialmente mejor que la construccion de consultas correctas.
- Generacion de codigo heredada: al partir de Qwen2.5-Coder-3B-Instruct, conserva las capacidades de codigo del modelo base, aunque el ajuste se centra en la tarea SQL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible; el checkpoint no documenta estas capacidades.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: salida codificada dependiente de codebook externo (no incluido).

## Casos de uso

- Investigacion sobre generacion codificada: el checkpoint permite estudiar como un modelo pequeno aprende a emitir representaciones compactas `[version, token_ids, parameters]` en lugar de texto libre, y comparar la fidelidad de formato frente a la correccion semantica.
- Evaluacion de QLoRA en tareas text-to-SQL: sirve como baseline experimental para medir el efecto de LoRA de rango 16 con cuantizacion 4-bit NF4 sobre un modelo de 3B en una tarea estructurada.
- Analisis de brecha formato-contenido: los resultados publicados (1.000/1.000 salidas decodificadas frente a 64/1.000 resultados esperados) lo convierten en un caso de estudio util sobre por que un modelo puede dominar el formato sin dominar la tarea.
- Reproduccion de experimentos controlados: al estar entrenado sobre una base SQLite sintetica de biblioteca, permite replicar el pipeline de datos y el esquema en entornos de laboratorio.
- Desarrollo de decodificadores y codebooks: util para equipos que investiguen la construccion de codebooks v1 y validadores de consultas codificadas antes de su ejecucion.
- Pruebas de validacion pre-ejecucion: dado que el modelo genera consultas que fallan con frecuencia, sirve para disenar y probar capas de validacion estatica y ejecucion en sandbox sobre SQLite.
- Docencia sobre ajuste fino eficiente: ejemplo practico de adaptador PEFT pequeno (0,1 GB) que se carga junto a un modelo base de 3B en hardware modesto.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.000 prompts de validacion con plantillas de consulta no vistas:

| Metrica | Resultado |
|---|---:|
| Salidas decodificadas | 1.000 / 1.000 |
| Consultas ejecutadas con exito en las tres fixtures | 964 / 1.000 |
| Consultas con resultados esperados en las tres fixtures | 64 / 1.000 (6,4%) |
| Coincidencia exacta con la codificacion de referencia | 0 / 1.000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en FP16 requiere aproximadamente 6-7 GB; en cuantizacion 4-bit, alrededor de 2-3 GB. El adaptador anade solo ~0,1 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para FP16; GPUs consumer con 8 GB o mas para cuantizacion 4-bit.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en FP16 con margen.
- Opciones de despliegue: carga mediante la libreria PEFT junto al modelo base; compatible con frameworks de inferencia que soporten adaptadores LoRA (por ejemplo, vLLM con soporte LoRA, TGI o transformers + PEFT). No se documenta soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShaktiSQL-3B-Encoded | 3B (adaptador LoRA r16) | no disponible | Text-to-SQL codificado sobre SQLite | qwen-research (no comercial) | Hugging Face, codebook no incluido |
| Qwen2.5-Coder-3B-Instruct | 3B | no disponible en la informacion | Modelo base generalista de codigo | Apache 2.0 (segun modelo base) | Hugging Face |
| Alternativas text-to-SQL de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Baja correccion semantica: solo el 6,4% de las consultas devolvieron los resultados esperados en las tres fixtures de validacion; el checkpoint no es apto para produccion sin validacion.
- Cero coincidencias exactas con la codificacion de referencia (0/1.000), lo que sugiere divergencias sistematicas en la representacion generada.
- Dependencia de componentes no publicados: el codebook v1 no se incluye en la release, por lo que la ejecucion de las salidas no es reproducible fuera del entorno del autor.
- Requiere un esquema SQLite compatible con el de entrenamiento (base de biblioteca sintetica); el rendimiento fuera de ese dominio no esta documentado.
- Solo ingles: no se documenta soporte multilingue.
- Licencia qwen-research: restringe el uso a investigacion y evaluacion no comercial; el uso comercial requiere revisar los terminos del acuerdo.
- Riesgo de alucinacion en la construccion de consultas: el modelo puede emitir arrays JSON bien formados pero semanticamente incorrectos.
- La codificacion no es cifrado; no debe tratarse como mecanismo de seguridad.
- Alucinacion, sesgos y comportamiento fuera de distribucion del modelo base no estan evaluados en la model card.
- Checkpoint experimental (v0.1) con cero descargas y un solo like en el momento de la consulta; madurez y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shaktilabs/ShaktiSQL-3B-Encoded
- Modelo base Qwen2.5-Coder-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/tree/488639f1ff808d1d3d0ba301aef8c11461451ec5
- Licencia Qwen Research License Agreement: https://huggingface.co/shaktilabs/ShaktiSQL-3B-Encoded/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/shaktilabs/ShaktiSQL-3B-Encoded/blob/main/NOTICE
