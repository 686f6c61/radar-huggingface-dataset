# UmairLafir/text2sql-qwen3-0.6b

## Resumen

Text-to-SQL Qwen3-0.6B (LoRA) es un adaptador LoRA de codigo abierto publicado por UmairLafir sobre el modelo base Qwen/Qwen3-0.6B, disenado para traducir preguntas en ingles a consultas SQL para SQLite. El adaptador se entrena mediante PEFT y TRL sobre 300 ejemplos depurados del dataset gretelai/synthetic_text_to_sql, con un objetivo muy acotado: recibir un esquema de tablas en sentencias `CREATE TABLE` junto con una pregunta y devolver una unica consulta `SELECT`.

El modelo es relevante ahora porque demuestra que un ajuste LoRA rank 16 sobre un transformer de 0,6 mil millones de parametros puede ejecutarse en minutos en la CPU de un portatil (24 minutos) y aun asi mejorar el rendimiento del modelo base en una tarea concreta: 26,3 % de respuestas correctas frente al 17,5 % del Qwen3-0.6B sin ajustar en su conjunto de prueba de 114 preguntas dificiles. El repositorio ocupa aproximadamente 0,1 GB y se distribuye como adaptador PEFT en formato safetensors, por lo que requiere cargar el modelo base para su uso.

Se trata de una version temprana y experimental, con una mejora estadisticamente no concluyente (p = 0,064 en test exacto de McNemar), por lo que debe tratarse como una prueba de concepto de fine-tuning economico mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA (rank 16, alpha 32, dropout 0.05, todas las capas lineales) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen/Qwen3-0.6B no especifica el desglose en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones del modelo base no se detallan) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-0.6B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El ajuste se realiza con LoRA configurado con rank 16, alpha 32, dropout 0.05 y aplicado a todas las capas lineales del modelo base, gestionado mediante las librerias PEFT y TRL. El entrenamiento consistio en 1 epoca, 75 pasos, tasa de aprendizaje 2e-4 y tamano de lote efectivo 4, ejecutado en la CPU de un portatil en 24 minutos, con una perdida de validacion final de 0,32.

Los datos de entrenamiento son 300 ejemplos depurados del dataset gretelai/synthetic_text_to_sql. El autor advierte de que algunas respuestas de referencia del dataset son incorrectas, lo que afecta tanto al entrenamiento como a las metricas. El prompt esperado por el adaptador es un mensaje de sistema que indica que se traducen preguntas a SQLite y se responde con una unica consulta `SELECT`, seguido de un mensaje de usuario con el esquema (`CREATE TABLE`) y la pregunta; la plantilla de chat debe aplicarse con `enable_thinking=False`. El autor no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion de preguntas en ingles a consultas SQL para SQLite a partir de un esquema proporcionado en `CREATE TABLE`.
- Generacion de una unica consulta `SELECT` por peticion, segun el formato de prompt indicado.
- Soporte conversacional mediante plantilla de chat (`apply_chat_template`).
- Uso opcional con `enable_thinking=False` para desactivar el modo de razonamiento del modelo base.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilinguismo; el idioma soportado es unicamente ingles.
- No se documentan modos especiales de razonamiento diferentes del modo think del modelo base, que el autor recomienda desactivar.

## Casos de uso

- Generacion de consultas SQL de exploracion sobre bases SQLite locales: el adaptador recibe el esquema en `CREATE TABLE` y la pregunta en ingles, y devuelve un `SELECT`, adecuado para herramientas de analisis de datos internas donde el esquema es pequeno y controlado.
- Asistentes de consulta para aplicaciones SPA o de escritorio que embeben SQLite: al ocupar el adaptador ~0,1 GB y ejecutarse sobre un modelo de 0,6B, puede integrarse en entornos con recursos limitados.
- Prototipado academico y de investigacion en text-to-SQL: sirve como linea base reproducible de fine-tuning LoRA con 300 ejemplos y bajo coste computacional (24 minutos en CPU).
- Automatizacion de tareas de informes ad hoc: dada una pregunta en ingles y el esquema de una tabla de clientes o ventas, el modelo produce un `SELECT` que puede ejecutarse en modo solo lectura para validar resultados.
- Integracion en pipelines de evaluacion de SQL: el adaptador permite comparar rapidamente el efecto de un ajuste LoRA frente al modelo base en un conjunto de preguntas con joins y subqueries.
- Ejemplo educativo de fine-tuning con PEFT y TRL: el repositorio incluye notebook de Colab y guia de servicio con vLLM, util para demostrar el flujo completo de adaptacion y despliegue.

## Benchmarks y rendimiento

Evaluacion del autor sobre 114 preguntas dificiles (joins, subqueries, window functions, operaciones de conjunto) con tablas no vistas en entrenamiento; cada consulta generada se ejecuto y se compararon las filas devueltas con la referencia.

| Modelo | Resultados correctos | Rango 95 % | SQL valido |
|---|---|---|---|
| Qwen3-0.6B | 17,5 % | 11,7–25,6 % | 71,1 % |
| Este adaptador | 26,3 % | 19,1–35,1 % | 71,1 % |

El adaptador corrigio 17 preguntas y rompio 7. El autor indica que la ganancia no es concluyente con este numero de preguntas (test exacto de McNemar, p = 0,064). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Por el tamano del modelo base (0,6B) y el adaptador (~0,1 GB), la inferencia en precision completa o media requiere una fraccion de la VRAM de una GPU consumer; el autor no publica cifras.
- GPU recomendadas: no disponible. El entrenamiento se realizo en CPU de portatil en 24 minutos; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna, aunque no se documenta la VRAM exacta necesaria.
- Opciones de despliegue: vLLM (existe una guia en el repositorio del autor), transformers con PEFT (`PeftModel`) y evaluacion en local mediante notebook de Colab.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (resultados correctos en test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UmairLafir/text2sql-qwen3-0.6b (este adaptador) | Adaptador LoRA sobre Qwen3-0.6B | No disponible | 26,3 % | Apache-2.0 | Hugging Face, PEFT |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | 17,5 % | Apache-2.0 | Hugging Face |
| Otros modelos text-to-SQL de 0,6B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado con solo 300 ejemplos; el propio autor lo califica como version temprana.
- Todavia inventa columnas o une tablas de forma incorrecta con frecuencia; hay que revisar cada consulta antes de confiar en ella.
- El SQL generado debe ejecutarse unicamente con acceso de solo lectura.
- Entrenado y evaluado solo con preguntas sinteticas en ingles, bases de datos pequenas y exclusivamente SQLite.
- Algunas respuestas de referencia del dataset gretelai/synthetic_text_to_sql son incorrectas, lo que afecta al entrenamiento y a las puntuaciones.
- La mejora frente al modelo base no es estadisticamente concluyente (p = 0,064) con 114 preguntas.
- Soporte de idiomas limitado a ingles; no se garantiza funcionamiento en otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan garantias de calidad para produccion.
- La longitud de contexto y los requisitos exactos de VRAM no estan disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UmairLafir/text2sql-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Codigo y documentacion: https://github.com/DevoUmair/text2sql-finetune
- Demo en Colab: https://colab.research.google.com/github/DevoUmair/text2sql-finetune/blob/main/notebooks/demo.ipynb
- Guia de servicio con vLLM: https://github.com/DevoUmair/text2sql-finetune/blob/main/docs/vllm.md
- Dataset: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
