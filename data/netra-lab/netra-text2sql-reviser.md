# Netra-Lab/Netra-Text2SQL-Reviser

## Resumen

Netra-Text2SQL-Reviser es un conjunto de dos adaptadores LoRA de rango 32 entrenados por Netra Lab sobre Qwen2.5-Coder-3B-Instruct. No es un modelo text-to-SQL general: es un componente especifico del harness Netra Text2SQL que actua como "revisor" cuando las 8 consultas SQL muestreadas por el modelo escritor no coinciden. El adaptador recibe los dos grupos de consultas mas grandes junto con las filas que cada uno devolvio y emite la consulta SQL final.

El proyecto es relevante como ejemplo de entrenamiento guiado por ejecucion: los objetivos de entrenamiento se construyen a partir de las muestras reales discrepantes del escritor, eligiendo como respuesta correcta aquella cuyo resultado coincide con la respuesta gold, en lugar de imitar el texto SQL de referencia. Los corpus de entrenamiento contienen 1.326 prompts (`bird/`) y 4.128 prompts (`bird-spider1/`).

El modelo base Qwen2.5-Coder-3B-Instruct aporta la capacidad de generacion de codigo, y el adaptador solo anade la tarea acotada de seleccionar y reparar entre candidatos SQL. Su utilidad practica esta limitada por el caracter no comercial de la licencia Qwen Research y por las mejoras de ejecucion medidas, que en BIRD estan dentro del ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 32, alpha 64, dropout 0.05) sobre transformer Qwen2.5-Coder-3B-Instruct |
| Parametros totales | No disponible (adaptador de 0,4 GB; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencias de entrenamiento de hasta 7.168 tokens) |
| Tipos de cuantizacion | Entrenado con base 4-bit NF4 (QLoRA); los pesos se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Qwen Research License Agreement, solo uso no comercial |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con supervisado (SFT) sobre el modelo base congelado en 4 bits NF4. La configuracion LoRA usa rango 32, alpha 64 y dropout 0.05 aplicado a todas las proyecciones de atencion y MLP del transformer. La perdida se calcula unicamente sobre el turno del asistente. El entrenamiento dura 2 epocas con tasa de aprendizaje 1e-4, scheduler coseno, batch efectivo 16, secuencias de hasta 7.168 tokens, precision bf16 y semilla 0.

La innovacion principal esta en la construccion de los datos: los prompts de revision se generan a partir de las muestras discrepantes reales del escritor sobre BIRD y Spider 1.0, y la respuesta objetivo es el candidato cuya ejecucion coincide con la respuesta gold. Se distribuyen dos adaptadores: `bird/` (1.326 prompts, entrenado solo con BIRD train) y `bird-spider1/` (4.128 prompts, BIRD train mas Spider 1.0 train). El script que construye el corpus no esta publicado.

## Capacidades

- Seleccion y reparacion de consultas SQL entre dos grupos de candidatos generados por un modelo escritor.
- Uso de la informacion de ejecucion (filas devueltas por cada candidato) para decidir la consulta final.
- Generacion de codigo SQL sobre esquemas SQLite.
- Integracion con el harness Netra Text2SQL mediante un prompt especifico (`merge_revision_prompt` en `src/writer/ddl_writer.py`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de forma diferencial; hereda las capacidades generales del modelo base Qwen2.5-Coder-3B-Instruct.
- Idiomas: unicamente ingles.

## Casos de uso

- Resolucion de empates en pipelines text-to-SQL: cuando el escritor muestrea 8 consultas y se forman grupos discrepantes, el revisor elige entre los dos grupos mayoritarios usando las filas reales devueltas.
- Evaluacion reproducible en BIRD y Spider: el adaptador `bird-spider1/` mejora la exactitud de ejecucion en Spider 1.0 dev hasta 76,2% con test-suite oficial, frente a 72,0% del adaptador `bird/`.
- Reparacion de consultas SQL sobre bases SQLite: el adaptador aprende a corregir consultas cuyo resultado no coincide con la respuesta gold, en escenarios de esquemas relacionales de dificultad media y alta.
- Integracion en entornos de analisis de datos internos con despliegue vLLM: los adaptadores se sirven junto al escritor y el harness los invoca automaticamente.
- Investigacion sobre entrenamiento guiado por ejecucion: sirve como referencia metodologica para construir objetivos de entrenamiento a partir de salidas reales del modelo en lugar de imitacion directa.
- Prototipado de asistentes de consulta SQL no comerciales: para equipos academicos que necesitan reducir errores de seleccion entre candidatos sin entrenar un modelo propio.

## Benchmarks y rendimiento

Exactitud de ejecucion. El escritor es Qwen2.5-Coder-7B-Instruct-AWQ con 8 muestras a temperatura 0.8; solo cambia el revisor entre filas. Una ejecucion por fila salvo indicacion contraria.

| Benchmark | Sin adaptador (el escritor se revisa a si mismo) | `bird/` | `bird-spider1/` |
|---|---|---|---|
| BIRD dev (1.534) | 54,6% | 56,1%; 54,8% (dos ejecuciones) | 55,0% |
| Spider 1.0 dev (1.034), test-suite oficial | no medido | 72,0% | 76,2% |
| Spider 2.0-Lite, subconjunto SQLite (135), oficial | no medido | 5,9% | no medido |

Consideraciones del autor: en BIRD la ganancia queda dentro del ruido (dispersión de aproximadamente 1,4 puntos entre ejecuciones identicas). En Spider 1.0, entrenar con Spider 1.0 mejora 4,2 puntos respecto a `bird/`. Hay un compromiso: `bird-spider1/` es 1,1 puntos inferior a `bird/` en BIRD y baja a 40,7% frente a 45,5% en las 145 preguntas dificiles de BIRD.

## Requisitos de hardware

- El adaptador ocupa 0,4 GB en disco; el requisito real lo marca el modelo base Qwen2.5-Coder-3B-Instruct.
- En inferencia con base 4-bit, la memoria estimada ronda 2-3 GB de VRAM para el modelo base; con cuantizacion de 8 bits sube a unos 4 GB.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070 y RTX 4090.
- Despliegue recomendado: vLLM sirviendo el adaptador al lado del escritor (`scripts/serve_reviser_sft.sh`), con el harness Netra Text2SQL como cliente.
- Otras opciones como llama.cpp, Ollama o TGI no estan documentadas para estos adaptadores; el harness solo describe el flujo con vLLM.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay alternativas equivalentes publicadas como modelos "reviser" dentro de la informacion disponible. Como referencia, el adaptador se compara contra el propio comportamiento del escritor sin adaptador y contra el otro adaptador del repo.

| Modelo | Parametros | Contexto | BIRD dev | Spider 1.0 dev | Licencia |
|---|---|---|---|---|---|
| Netra-Text2SQL-Reviser (`bird/`) | LoRA sobre 3B | no disponible | 56,1% / 54,8% | 72,0% | Qwen Research |
| Netra-Text2SQL-Reviser (`bird-spider1/`) | LoRA sobre 3B | no disponible | 55,0% | 76,2% | Qwen Research |
| Escritor Qwen2.5-Coder-7B-Instruct-AWQ sin revisor | 7B | no disponible | 54,6% | no medido | Qwen (comercial sujeto a terminos) |

## Limitaciones y advertencias

- Los prompts de entrenamiento contienen exactamente dos grupos candidatos; mostrar tres empeoro las revisiones en las pruebas del autor.
- Tarea muy acotada: no es un modelo text-to-SQL general ni responde a prompts fuera de la distribucion del harness.
- Todas las bases de datos de entrenamiento y evaluacion son SQLite.
- Mejoras en BIRD dentro del ruido estadistico (dispersión de aproximadamente 1,4 puntos entre ejecuciones).
- Licencia Qwen Research: uso no comercial unicamente; el uso comercial requiere licencia de Alibaba Cloud.
- Los datos de entrenamiento provienen de BIRD y Spider 1.0 (CC BY-SA 4.0), lo que impone obligaciones de atribucion y comparticion.
- Idioma limitado a ingles.
- Riesgo de alucinacion de SQL heredado del modelo base; no hay informes especificos de sesgos.
- El script que construye el corpus de entrenamiento no esta publicado, lo que dificulta la replicacion completa.

## Enlaces

- Hugging Face: https://huggingface.co/Netra-Lab/Netra-Text2SQL-Reviser
- Repositorio del harness: https://github.com/netra-ai-lab/Netra-Text2SQL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia: https://huggingface.co/Netra-Lab/Netra-Text2SQL-Reviser/blob/main/LICENSE
- BIRD: https://bird-bench.github.io/
- Spider 1.0: https://yale-lily.github.io/spider
