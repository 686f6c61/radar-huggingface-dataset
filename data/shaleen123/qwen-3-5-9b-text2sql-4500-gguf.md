# Shaleen123/Qwen-3.5-9B-text2sql-4500-GGUF

## Resumen

Qwen-3.5-9B-text2sql-4500-GGUF es un ajuste fino del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario Shaleen123 y publicado en Hugging Face. El modelo esta especializado en la tarea de text-to-SQL: traducir preguntas en lenguaje natural a consultas SQL ejecutables sobre esquemas relacionales complejos. Se distribuye unicamente en formato GGUF cuantizado a 8 bits (Q8_0), lo que lo hace apto para inferencia local en CPU, GPU de consumo y Apple Silicon mediante llama.cpp, Ollama o LM Studio.

El modelo hereda del base Qwen3.5 una arquitectura hibrida con ventana de contexto extendida y 8.953.803.264 parametros totales (aproximadamente 9B). El ajuste fino se ha orientado a respetar estrictamente las definiciones DDL proporcionadas, reducir alucinaciones de tablas y columnas, y generar SQL limpio y determinista listo para ejecucion en pipelines automatizados. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Es relevante ahora porque cubre un nicho concreto (generacion de SQL en local, con privacidad de datos) y porque el empaquetado GGUF facilita su despliegue sin infraestructura cloud. El repositorio tiene 187 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion todavia incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida (heredada de Qwen3.5-9B; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija `-c 8192` |
| Tipos de cuantizacion | Q8_0 (8 bits); unico archivo publicado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, descrito en la model card como una arquitectura hibrida de 9 mil millones de parametros con ventana de contexto extendida. No se detalla en la informacion disponible la composicion exacta de la arquitectura (atencion, capas, posibles componentes de estado recurrente) ni el numero de tokens de entrenamiento del ajuste fino. El nombre del repositorio ("4500") sugiere un conjunto de datos de ajuste fino de aproximadamente 4500 ejemplos, aunque este dato no se confirma explicitamente en la model card.

El ajuste fino se ha orientado a la tarea text-to-SQL: condicionamiento sobre DDL (`CREATE TABLE`), claves foraneas y tipos de columna; generacion de joins multiples, CTEs (`WITH`), funciones de ventana (`ROW_NUMBER`, `RANK`, `OVER`) y agregaciones anidadas. No se documenta si se emplearon tecnicas de RLHF, DPO o supervision puramente supervisada. La model card menciona que el modelo esta entrenado para producir salida SQL limpia y determinista, lo que en la practica se traduce en el uso de temperatura 0.0 en los ejemplos.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural, condicionada por el esquema DDL proporcionado.
- Manejo de joins multiples, subconsultas anidadas, CTEs y funciones de ventana.
- Agregaciones y calculos sobre columnas con tipos declarados.
- Generacion de SQL dialecto-especifico segun el esquema y las instrucciones del sistema.
- Salida determinista y limpia, pensada para ejecucion directa en pipelines.
- Capacidades de generacion de codigo heredadas del modelo base (no verificadas en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la etiqueta `language: en`.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el modelo recibe el DDL del esquema y la pregunta del usuario y devuelve la consulta SQL, lo que permite construir interfaces de autoservicio para equipos de analisis sin conocimientos de SQL.
- Generacion de SQL en pipelines de CI/CD de datos: integrado en herramientas de validacion o migracion, puede generar consultas de verificacion a partir de descripciones en lenguaje natural y ejecutarlas contra entornos de prueba.
- Agentes de analitica on-premise: al ejecutarse en local con llama.cpp u Ollama, permite generar SQL sin enviar esquemas ni datos a servicios externos, cumpliendo requisitos de privacidad y soberania del dato.
- Documentacion automatica de consultas: a partir de una pregunta y un esquema, el modelo produce SQL legible que puede revisarse y anotarse como parte de la documentacion de un almacen de datos.
- Prototipado rapido de informes: equipos de producto pueden describir metricas en lenguaje natural y obtener consultas ejecutables para validar hipotesis sobre datos historicos.
- Educacion y formacion en SQL: el modelo sirve como generador de ejemplos de consultas con joins, CTEs y funciones de ventana sobre esquemas didacticos.
- Automatizacion de tareas de ETL ligeras: generacion de consultas de extraccion y transformacion a partir de especificaciones en lenguaje natural, con ejecucion posterior en el motor SQL de destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 9,5 GB, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM) para cargarlo; con overhead de contexto conviene disponer de 10-12 GB.
- GPU recomendadas: tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100). En GPUs con menos VRAM puede ejecutarse con offload parcial a CPU.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; en GPUs de 8 GB requerira offload parcial.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio y cualquier runtime compatible con GGUF. No se indica soporte de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen-3.5-9B-text2sql-4500-GGUF | ~9B | no disponible | GGUF (Q8_0) | Apache 2.0 | Text-to-SQL ajustado |
| Qwen/Qwen3.5-9B (base) | ~9B | extendido (no detallado) | safetensors y otros | Apache 2.0 (segun base) | Proposito general |
| Alternativas text-to-SQL de 7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros modelos text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado unicamente para ingles; las preguntas en castellano u otros idiomas pueden degradar la calidad de la consulta generada.
- Riesgo de alucinacion de identificadores (tablas, columnas) si el esquema DDL no se proporciona de forma completa o consistente en el prompt.
- La model card no documenta sesgos especificos; al heredar de un modelo base general, pueden persistir sesgos del corpus de entrenamiento original.
- El unico archivo publicado es Q8_0 (~9,5 GB); no hay cuantizaciones mas agresivas (Q4, Q5) que faciliten el despliegue en GPUs de gama baja.
- No se documentan resultados de benchmarks, por lo que la calidad real frente a alternativas no puede verificarse con datos publicos.
- El uso de temperatura 0.0 es recomendado por el autor para obtener salida determinista; temperaturas altas pueden producir SQL invalido.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5-9B antes de un despliegue comercial.
- El repositorio tiene muy poca traccion (187 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shaleen123/Qwen-3.5-9B-text2sql-4500-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
