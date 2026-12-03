# Santhosh9030/qwen3-vl-2b-text-to-sql

## Resumen

Qwen3-VL-2B-Text-to-SQL es un ajuste fino supervisado del modelo multimodal Qwen3-VL-2B-Instruct de Alibaba, publicado por el usuario Santhosh9030 en Hugging Face. Su proposito es generar borradores de consultas SQL a partir de un esquema de base de datos y una pregunta en lenguaje natural en ingles. El entrenamiento se realizo con QLoRA de 4 bits sobre el checkpoint cuantizado de Unsloth, y los pesos resultantes se fusionaron y publicaron en BF16.

El modelo parte de la arquitectura Qwen3-VL, un transformer multimodal con capacidad de procesamiento imagen-texto, aunque este ajuste concreto se entreno unicamente con entradas de texto. Cuenta con 2.127.532.032 parametros totales (aproximadamente 2,1 mil millones) y una ventana de contexto de entrenamiento de 2048 tokens. El repositorio ocupa 4,3 GB e incluye tokenizador, configuracion del procesador y plantilla de chat.

Su relevancia es practica: demuestra que es posible adaptar un modelo pequeno de 2B a una tarea verticalizada (text-to-SQL) con recursos minimos, en concreto una unica GPU de portatil con 4 GB de VRAM y menos de 30 minutos de entrenamiento. Es un ejemplo de ajuste eficiente orientado a la generacion de borradores de SQL sujetos a revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (image-text-to-text) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (contexto de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); el base se entreno desde un checkpoint bnb-4bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL, un transformer multimodal disenado para tareas de imagen-texto a texto. Este ajuste concreto se entreno solo con texto: el esquema de la base de datos se coloca en el mensaje de sistema y la peticion en ingles en el mensaje de usuario, con la respuesta SQL como objetivo en el mensaje del asistente. Las respuestas SQL se envuelven en bloques de codigo Markdown etiquetados como `sql`.

El entrenamiento consistio en un ajuste fino supervisado (SFT) con QLoRA de 4 bits y computo en BF16, usando Unsloth Studio, TRL 0.23.1, Transformers 5.5.4 y PEFT 0.18.1. Se emplearon 4800 ejemplos de entrenamiento y 1200 de evaluacion del dataset English SQL Queries Dataset, con particion agrupada por pares identicos de esquema y pregunta. La configuracion fue: rango LoRA 16, alpha 16, dropout 0.05, proyecciones objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`; 3 epocas, 93 pasos de optimizador, batch efectivo de 8 secuencias empaquetadas, optimizador AdamW de 8 bits, learning rate pico 2e-4, contexto de 2048 tokens con empaquetado best-fit decreasing y semilla 3407. Todo el entrenamiento se ejecuto en una unica NVIDIA GeForce RTX 3050 A Laptop GPU con 4 GB de VRAM en 28 minutos y 55 segundos, procesando 1.487.208 tokens de entrada.

## Capacidades

- Generacion de consultas SQL a partir de un esquema y una pregunta en ingles.
- Soporte de la plantilla de chat de Qwen3-VL con roles system, user y assistant.
- Salida estructurada en bloques de codigo Markdown etiquetados como `sql`.
- Procesamiento de entradas de texto; el base es multimodal pero este ajuste se entreno solo con texto.
- Capacidad de conversacion multi-turno segun la plantilla de chat heredada.
- Soporte de tool calling y function calling: no documentado en esta ficha.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).

## Casos de uso

- Generacion de borradores de SQL para revision: dado un esquema `CREATE TABLE` y una pregunta en ingles, el modelo produce una consulta candidata que un desarrollador o analista revisa antes de ejecutar. Adecuado por su entrenamiento especifico en esta tarea.
- Asistencia en herramientas de BI y analitica: integrado como primer paso de un pipeline que convierte preguntas de negocio en SQL sobre un esquema conocido, con validacion posterior contra el dialecto objetivo.
- Prototipado rapido de interfaces de consulta en lenguaje natural: al ser un modelo de 2B con licencia Apache 2.0, puede desplegarse en entornos locales o de bajo coste para demos y pruebas de concepto.
- Educacion y formacion en SQL: genera ejemplos de consultas a partir de esquemas didacticos, utiles como material de referencia o para comparar con la solucion del estudiante.
- Preprocesamiento en pipelines de datos: borradores de consultas para tareas repetitivas de extraccion o conteo sobre tablas con esquema estable, siempre con revision y validacion sintactica antes de la ejecucion.
- Evaluacion de tecnicas de ajuste eficiente: sirve como referencia reproducible de un flujo QLoRA completo (Unsloth, TRL, PEFT) sobre hardware de consumo, util para investigadores que estudian SFT de bajo coste en tareas verticales.
- Generacion de consultas en entornos con restricciones de privacidad: al caber en una GPU de consumo y publicarse en safetensors, puede ejecutarse on-premise sin enviar esquemas a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, exactitud de ejecucion SQL) en la informacion disponible. El autor solo reporta perdidas a nivel de token sobre las respuestas de referencia:

| Metrica | Valor |
|---|---|
| Perdida media de entrenamiento (global) | 0,1333 |
| Perdida de entrenamiento en el paso 93 | 0,0716 |
| Perdida media por epoca | 0,2415 / 0,0897 / 0,0686 |
| Perdida de evaluacion en el paso 10 | 0,203779 |
| Perdida de evaluacion en el paso 93 (final) | 0,095176 |
| Reduccion de la perdida de evaluacion | 53,3 % (del paso 10 al 93) |

La exactitud de ejecucion SQL, la exactitud exact-match y la perdida del modelo base sin ajustar no se midieron en esta ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 4,3 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 6-8 GB para comodidad.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,2-2,5 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1,2-1,5 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para BF16; GPUs de 4-6 GB pueden funcionar con cuantizacion. Para produccion, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, incluida una RTX 3050 de 4 GB en cuantizacion (el propio autor entreno en esa GPU).
- Opciones de despliegue: Transformers con PyTorch y Accelerate (metodo documentado); llama.cpp, Ollama, vLLM y TGI no estan documentados para este repositorio, aunque al publicarse en safetensors podrian requerir conversion.
- Latencia y throughput: no disponibles. El autor no reporta mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Santhosh9030/qwen3-vl-2b-text-to-sql | 2,13 B | 2048 (entrenamiento) | Text-to-SQL (SFT QLoRA) | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Instruct (base) | ~2 B | no disponible | Multimodal general | Apache 2.0 (segun base) | Hugging Face |
| Alternativas text-to-SQL de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo genera borradores de SQL que pueden contener sintaxis incorrecta, referenciar columnas inexistentes o modificar datos o permisos; debe revisarse contra el esquema y el dialecto SQL objetivo antes de ejecutarse.
- Solo soporta ingles; las preguntas en otros idiomas no estan cubiertas por el entrenamiento.
- El contexto de entrenamiento es de 2048 tokens, lo que limita el tamano de los esquemas que puede manejar en una sola peticion.
- Los conjuntos de entrenamiento y evaluacion comparten 25 contextos de esquema, por lo que la evaluacion mide preguntas retenidas sobre esquemas en gran medida familiares; el rendimiento en esquemas completamente nuevos no esta medido.
- El dataset de origen contenia 112 respuestas de entrenamiento en blanco, lo que puede introducir ruido en el aprendizaje.
- No se midieron exactitud de ejecucion ni exact-match, por lo que no hay evidencia cuantitativa de correccion funcional del SQL generado.
- Riesgo de alucinacion: al ser un modelo de 2B ajustado con pocos datos, puede inventar tablas, columnas o funciones no presentes en el esquema.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de validar las salidas y cumplir las condiciones de la licencia del modelo base.
- Para produccion, se recomienda anadir validacion sintactica, comprobacion contra el esquema y revision humana antes de ejecutar cualquier sentencia generada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Santhosh9030/qwen3-vl-2b-text-to-sql
- Checkpoint base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/shreeyashm/SQL-Queries-Dataset
