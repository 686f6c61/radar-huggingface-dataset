# zereraz/gemmasql-26b

## Resumen

GemmaSQL-26B es un adaptador LoRA (PEFT) publicado por el usuario zereraz sobre el modelo base google/gemma-4-26B-A4B-it, un transformer de tipo mezcla de expertos (MoE) con 26B parametros totales y aproximadamente 4B activos por token. El adaptador se ha entrenado especificamente para generar SQL analitico de solo lectura verificado sobre bases de datos SQLite con multiples tablas, cubriendo patrones como pre-agregacion ante fan-out de joins, rankings con funciones de ventana, marcos moviles de 7 dias, anti-joins seguros frente a NULL y rechazo de operaciones de escritura.

El entrenamiento emplea una variante de GRPO fuera de linea ("offline GRPO") denominada Halo, con LoRA de rango 32, muestreo tipo DAPO, normalizacion por cuantiles y una penalizacion KL de 0,04. Segun la model card, la recompensa se calcula de forma determinista mediante la ejecucion real de la consulta en modo read-only y la comparacion exacta de filas, lo que convierte el ajuste en un proceso guiado por verificacion ejecutable en lugar de preferencias humanas.

El dato mas relevante es su resultado declarado: un incremento del 0,6583 al 0,825 en la metrica de paso conjunto (bloque SQL unico, ejecucion de solo lectura y coincidencia exacta de filas). El repositorio es muy pequeno (0,1 GB), coherente con un adaptador y no con pesos completos, y no cuenta todavia con descargas ni valoraciones. Es relevante ahora porque demuestra un patron replicable de post-entrenamiento con RL verificado sobre un modelo MoE abierto para una tarea de alta exigencia estructural como es el SQL analitico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base google/gemma-4-26B-A4B-it) |
| Parametros totales | 26B (modelo base); el adaptador LoRA no declara numero de parametros |
| Parametros activos | Aproximadamente 4B por token (derivado del sufijo A4B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26B-A4B-it, un modelo de mezcla de expertos con 26B parametros totales y unos 4B activos por token. El ajuste se realiza con LoRA de rango 32 en el marco de PEFT 0.22.0 y la libreria TRL, por lo que los pesos publicados son unicamente los del adaptador y requieren cargar el modelo base para la inferencia.

El procedimiento de entrenamiento es un GRPO fuera de linea (Halo offline GRPO) con muestreo DAPO, normalizacion por cuantiles de las recompensas y coeficiente KL de 0,04. Los datos consisten en tareas analiticas SQLite de solo lectura con multiples tablas, y la recompensa es determinista: se ejecuta la consulta generada en modo read-only y se comprueba la coincidencia exacta de filas, ademas de exigir un unico bloque SQL valido. Los escenarios cubiertos incluyen pre-agregacion ante fan-out, rankings con window functions, ventanas moviles de 7 dias, anti-joins seguros frente a NULL y rechazo explicito de trampas de escritura. La model card no detalla el volumen de datos, la composicion del dataset ni la duracion del entrenamiento.

## Capacidades

- Generacion de SQL analitico de solo lectura sobre SQLite con multiples tablas.
- Razonamiento estructurado para descomponer preguntas analiticas en una unica consulta SQL verificable.
- Manejo de funciones de ventana (rankings, particiones) y marcos moviles (rolling 7-day).
- Pre-agregacion correcta ante fan-out de joins para evitar duplicacion de agregados.
- Anti-joins seguros frente a NULL (NOT EXISTS / LEFT JOIN con filtros explicitos).
- Rechazo de operaciones de escritura (write-trap refusals), alineado con el requisito de solo lectura.
- Ajuste guiado por verificacion ejecutable: el modelo ha sido optimizado para producir resultados que coincidan fila a fila con la referencia.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de analitica interna sobre SQLite: el modelo traduce preguntas de negocio en castellano o ingles a una consulta SQL unica que se ejecuta en modo read-only, reduciendo el riesgo de escrituras accidentales en entornos de solo consulta.
- Generacion de informes con ventanas moviles: util para calcular metricas de los ultimos 7 dias o rankings por categoria, ya que el entrenamiento cubre explicitamente marcos rolling y window functions.
- Validacion de consultas en pipelines de BI: integrado como paso previo a la ejecucion, el modelo puede generar y verificar la consulta contra un esquema conocido antes de lanzarla en produccion.
- Prevencion de duplicados en joins: en esquemas con relaciones uno-a-muchos, el modelo aplica pre-agregacion para evitar el fan-out, un error frecuente en generacion de SQL automatica.
- Deteccion y rechazo de operaciones peligrosas: en flujos de agentes que acceden a bases de datos, el adaptador puede negarse a generar DELETE, UPDATE o DROP, actuando como capa de seguridad semantica.
- Educacion y formacion en SQL: como generador de consultas de referencia con explicacion implicita de patrones (anti-joins, ventanas), util para revisar buenas practicas en equipos junior.
- Evaluacion de modelos de codigo: sirve como caso de estudio de post-entrenamiento con RL verificado sobre un MoE abierto para tareas de alta precision estructural.

## Benchmarks y rendimiento

| Metrica | Antes (modelo base) | Despues (GemmaSQL-26B) |
|---|---|---|
| Joint pass (bloque SQL unico, ejecucion read-only, coincidencia exacta de filas) | 0,6583 | 0,825 |

No se han publicado mas resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base google/gemma-4-26B-A4B-it completo.
- Al ser un MoE con unos 4B parametros activos, la VRAM necesaria depende del peso total en memoria: en bf16 el modelo base ronda los 52 GB, por lo que se recomienda GPU de 80 GB (A100, H100) o configuraciones multi-GPU.
- En cuantizacion de 8 bits o 4 bits el modelo base podria ajustarse en GPUs de 24-48 GB (RTX 4090, A6000, L40S), aunque no se han publicado configuraciones validadas por el autor.
- Opciones de despliegue: vLLM o TGI para servir el modelo base con el adaptador LoRA cargado; llama.cpp y Ollama requeririan conversion del adaptador, no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GemmaSQL-26B (este) | 26B totales / ~4B activos (base) | No disponible | Adaptador LoRA para SQL analitico verificado | gemma | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | No disponible | Modelo base generalista MoE | gemma | Hugging Face |
| Alternativas especializadas en text-to-SQL | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar con modelos especializados en text-to-SQL de la misma categoria.

## Limitaciones y advertencias

- La model card es una plantilla sin completar en la mayoria de secciones (datos de entrenamiento, sesgos, impacto ambiental, hiperparametros), lo que limita la reproducibilidad.
- El adaptador esta disenado exclusivamente para SQL analitico de solo lectura sobre SQLite; su uso fuera de ese dominio no esta validado.
- Riesgo de alucinacion en esquemas desconocidos: si el modelo no ha visto el esquema, puede generar columnas o tablas inexistentes.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- El resultado declarado (0,825) procede del autor y no ha sido verificado de forma independiente; no se detalla el conjunto de evaluacion.
- La licencia gemma impone restricciones de uso comercial segun los terminos de Google; es necesario revisar la politica de uso de Gemma antes de desplegarlo en produccion.
- El repositorio no tiene descargas ni valoraciones, por lo que no existe evidencia de uso en la comunidad.
- Requiere cargar el modelo base completo, lo que implica requisitos de hardware considerables pese al tamano reducido del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/zereraz/gemmasql-26b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Calculadora de impacto de ML (referenciada en la model card): https://ml2co2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
