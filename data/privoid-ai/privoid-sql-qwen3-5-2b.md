# Privoid-ai/Privoid-SQL-Qwen3.5-2B

## Resumen

Privoid SQL (Qwen3.5-2B) es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-2B, desarrollado por Privoid-ai, especializado en traduccion de lenguaje natural a SQL (text-to-SQL) para SQLite. El modelo recibe un esquema de base de datos SQLite y una pregunta en lenguaje natural, y devuelve una unica consulta SQL que responde a esa pregunta. El repositorio contiene unicamente los adaptadores LoRA (0,1 GB), no los pesos completos del modelo base.

La relevancia de este modelo radica en su mejora medida sobre el modelo base: en el conjunto de evaluacion Spider dev (exactitud de ejecucion en bases SQLite reales), pasa del 53,5% al 72,0% de respuestas correctas, y las consultas que se ejecutan sin error suben del 82,1% al 93,7%. El modelo esta pensado para uso local o en entornos con requisitos de privacidad, dado que el ajuste se ha realizado sobre una base de 2B parametros que puede ejecutarse en hardware modesto.

El modelo se publica bajo licencia CC BY-SA 4.0 porque los datos de entrenamiento incluyen el dataset Spider, tambien CC BY-SA 4.0. Existe ademas una version en formato GGUF para su uso con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B) con adaptadores LoRA; atencion hibrida con capas de atencion lineal segun el autor |
| Parametros totales | 2B en el modelo base (los adaptadores LoRA se almacenan aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en el repositorio Privoid-ai/Privoid-SQL-Qwen3.5-2B-GGUF (por ejemplo Q8_0); no se listan otras |
| Idiomas soportados | no disponibles (la model card no especifica) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors con adaptadores PEFT/LoRA; GGUF en el repositorio adicional |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA (r=16, alpha=32) aplicado sobre las capas de atencion lineal, atencion y MLP del modelo base Qwen/Qwen3.5-2B (revision 15852e8c). El entrenamiento se ejecuto en una unica NVIDIA L4, con 240 actualizaciones y detenido por limite de tiempo, reduciendo la perdida de 0,589 a 0,152.

El conjunto de entrenamiento se compone de 6918 filas de Spider train (con esquemas y dos filas de ejemplo por tabla) y 3150 de Gretel synthetic text-to-SQL, filtradas para conservar solo las que se ejecutan correctamente en SQLite. El limite de tiempo permitio procesar 240 de los 518 lotes planificados, aproximadamente el 46% del conjunto, en una sola pasada. No se mencionan tecnicas de RLHF, DPO ni innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema y una pregunta en lenguaje natural, una unica consulta por respuesta.
- Interpretacion de esquemas mediante sentencias CREATE TABLE, con soporte opcional de filas de ejemplo en comentarios `/* */`.
- Diseñado para ejecutarse con las etiquetas think desactivadas (`enable_thinking=False`).
- Integracion con llama.cpp mediante `--jinja` y `chat_template_kwargs: {"enable_thinking": false}`.
- Capacidades generales del modelo base Qwen3.5-2B (razonamiento, generacion de texto): no documentadas especificamente en la model card.
- No se documenta soporte de tool calling, agentes, vision ni audio especifico.

## Casos de uso

- Consultas analiticas self-service: permitir a usuarios no tecnicos formular preguntas sobre una base SQLite en lenguaje natural y obtener la consulta SQL equivalente, revisandola antes de ejecutarla con permisos de lectura.
- Generacion de SQL en aplicaciones de business intelligence: el modelo puede traducir preguntas del usuario en consultas que alimentan dashboards, con un esquema de base predefinido en el prompt.
- Automatizacion de informes sobre datos internos: dado que el modelo se puede ejecutar localmente con GGUF y llama.cpp, encaja en entornos donde los datos no deben salir de la infraestructura.
- Asistente de consultas en herramientas de desarrollo: integrado en un IDE o CLI, ayuda a escribir consultas SQLite contra esquemas de proyecto, reduciendo errores de sintaxis.
- Educacion en SQL: permite a estudiantes comparar su consulta con una generada por el modelo a partir del mismo esquema y pregunta.
- Generacion de consultas de prueba para pipelines de evaluacion: usar el modelo para crear un banco de consultas SQLite sobre bases sinteticas y validar motores o herramientas de analisis.
- Prototipos de agentes de datos: como paso intermedio en flujos que traducen lenguaje natural a SQL ejecutable, aunque con validacion humana por las alucinaciones documentadas.

## Benchmarks y rendimiento

Evaluacion en Spider dev (exactitud de ejecucion, decodificacion greedy, thinking desactivado, sobre bases SQLite reales no usadas en entrenamiento). No es directamente comparable con el leaderboard oficial de Spider.

| Modelo | Resultados correctos | Consulta ejecutada sin error |
|---|---|---|
| Qwen3.5-2B | 53,5% (553/1034) | 82,1% |
| Privoid SQL (Qwen3.5-2B) | 72,0% (744/1034) | 93,7% |

Segun la model card, el ajuste corrigio 254 preguntas que el modelo base fallaba y rompio 63 que acertaba. Los resultados por pregunta estan en `benchmark/results.json` del repositorio.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 2B parametros; con cuantizacion GGUF (por ejemplo Q8_0) el uso de memoria es de unos pocos GB, aunque el autor no especifica cifras. Con pesos en fp16 serian necesarios aproximadamente 4-5 GB de VRAM.
- GPU recomendadas: el modelo se ajusto en una NVIDIA L4; para inferencia deberia ser viable en GPUs consumer con 6-8 GB de VRAM o superiores (por ejemplo RTX 3060, RTX 4070, RTX 4090).
- Cabe en GPU consumer: si, segun el tamano del modelo base y la cuantizacion; no hay mediciones oficiales publicadas.
- Opciones de despliegue: llama.cpp / llama-server con `--jinja` y el fichero GGUF del repositorio Privoid-ai/Privoid-SQL-Qwen3.5-2B-GGUF; tambien es posible cargar el modelo base Qwen3.5-2B con los adaptadores PEFT en Python. No se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos publicados que comparen este modelo con otras alternativas text-to-SQL de la misma categoria en la informacion disponible. La unica comparacion es contra su modelo base Qwen3.5-2B en Spider dev.

| Modelo | Parametros | Contexto | Spider dev (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Privoid SQL (Qwen3.5-2B) | 2B + LoRA | no disponible | 72,0% | CC BY-SA 4.0 | Hugging Face (PEFT y GGUF) |
| Qwen/Qwen3.5-2B | 2B | no disponible | 53,5% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo SQLite y una unica consulta por respuesta; no se ha probado en otros dialectos SQL ni con esquemas muy grandes.
- Puede devolver consultas que se ejecutan correctamente pero responden a una pregunta ligeramente distinta: es necesario revisar los resultados y ejecutar el SQL generado con acceso de lectura a la base de datos.
- Riesgo de alucinacion en nombres de columnas o tablas del esquema.
- Licencia CC BY-SA 4.0 (derivada de Spider): implica obligaciones de compartir igual para obras derivadas; revisar compatibilidad para uso comercial cerrado.
- No se especifican los idiomas soportados; la evaluacion es en ingles (Spider), por lo que el rendimiento en castellano no esta documentado.
- El entrenamiento solo cubrio aproximadamente el 46% del conjunto de entrenamiento previsto, en una pasada, y se detuvo por limite de tiempo.
- El check de evaluacion es mas simple que el test-suite oficial de Spider, asi que las cifras no son comparables al leaderboard.
- No hay datos de longitud de contexto, latencia ni throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-SQL-Qwen3.5-2B
- Version GGUF: https://huggingface.co/Privoid-ai/Privoid-SQL-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Spider: https://yale-lily.github.io/spider
- Bases de datos Spider (re-host): https://huggingface.co/datasets/HAL-9001/spider-databases
- Dataset sintetico text-to-SQL: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
