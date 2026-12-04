# Netra-Lab/Netra-Text2SQL-Reviser

## Resumen

Netra-Text2SQL-Reviser es un conjunto de dos adaptadores LoRA (rango 32) entrenados sobre Qwen2.5-Coder-3B-Instruct por Netra-Lab. No es un modelo text-to-SQL general: es un componente especializado dentro del harness Netra-Text2SQL que actúa como revisor. Cuando las 8 consultas SQL muestreadas por el escritor (writer) no coinciden entre sí, el revisor recibe los dos grupos mayoritarios de consultas junto con las filas que cada uno devolvió y escribe la consulta final.

El modelo resuelve un problema concreto de los pipelines text-to-SQL multi-muestra: la agregación de candidatos divergentes. En lugar de imitar SQL gold, el adaptador aprende a seleccionar y reparar la consulta cuyo resultado de ejecución coincide con la respuesta correcta, lo que lo convierte en un mecanismo de verificación por ejecución más que en un generador de SQL desde cero.

Es relevante por su enfoque metodológico (targets derivados de ejecución real sobre BIRD y Spider 1.0) y por su tamaño reducido: el adaptador ocupa 0,4 GB y se sirve con vLLM junto al writer. No obstante, las ganancias medidas son modestas y, en BIRD, caen dentro del ruido entre ejecuciones. La licencia es Qwen Research, solo para uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 64) sobre transformer decoder Qwen2.5-Coder-3B-Instruct |
| Parametros totales | 3B en el modelo base; adaptadores LoRA de rango 32 (tamano de repo 0,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 7.168 tokens en entrenamiento; contexto nativo del base Qwen2.5-Coder-3B-Instruct no especificado en la informacion disponible |
| Tipos de cuantizacion | base entrenado en 4-bit NF4 (QLoRA); pesos del adaptador en safetensors (bf16 en entrenamiento) |
| Idiomas soportados | en |
| Licencia | Qwen Research License Agreement (solo uso no comercial; uso comercial requiere licencia de Alibaba Cloud) |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json + tokenizer.json + chat_template.jinja |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-3B-Instruct mediante QLoRA con cuantizacion 4-bit NF4 del base, LoRA de rango 32, alpha 64 y dropout 0,05 sobre todas las proyecciones de atencion y MLP. El entrenamiento es supervisado (SFT) con la perdida calculada solo en el turno del asistente, 2 epocas, learning rate 1e-4 con schedule coseno, batch efectivo 16, secuencias de hasta 7.168 tokens, bf16 y semilla 0.

La innovacion clave esta en la construccion de los targets: los prompts de revision se generan a partir de las muestras reales discordantes del writer sobre preguntas de entrenamiento de BIRD (y Spider 1.0), y el objetivo es el candidato cuyo resultado de ejecucion coincide con la respuesta gold. Asi el adaptador aprende a elegir y reparar en lugar de copiar SQL. Los corpus de entrenamiento contienen 1.326 prompts (variante `bird/`) y 4.128 prompts (variante `bird-spider1/`). El constructor del corpus no esta publicado todavia.

## Capacidades

- Seleccion y reparacion de consultas SQL entre dos grupos candidatos divergentes, con acceso a las filas devueltas por cada grupo.
- Razonamiento sobre resultados de ejecucion para decidir que consulta produce la respuesta correcta.
- Generacion de la consulta SQL final en dialecto SQLite.
- Integracion como componente de revision dentro de un pipeline multi-agente (writer + reviser).
- No soporta tool calling ni function calling de forma nativa.
- No es un modelo de agentes ni de razonamiento multi-paso general.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Revision en pipelines text-to-SQL multi-muestra: cuando el writer genera 8 consultas y estas divergen, el revisor recibe los dos grupos mayoritarios con sus resultados y emite la consulta final. Es su caso de uso principal y el unico para el que fue entrenado.
- Desambiguacion por ejecucion en entornos BIRD: util para bases de datos con esquemas complejos donde varias consultas sintacticamente validas devuelven resultados distintos; el revisor prioriza la que produce filas coherentes con la pregunta.
- Mejora de exactitud en benchmarks Spider 1.0: con la variante `bird-spider1/` alcanza 76,2% en el test-suite oficial, adecuado para evaluaciones academicas sobre bases estilo Spider.
- Componente de verificacion en produccion de analitica conversacional: se puede servir con vLLM junto al writer y llamarlo desde el harness para reducir consultas erroneas antes de ejecutar en la base de datos.
- Investigacion sobre agregacion de candidatos: sirve como baseline reproducible para estudiar estrategias de seleccion por ejecucion frente a imitacion de SQL gold.
- Prototipado de asistentes SQL internos no comerciales: al ser de licencia research, encaja en entornos de I+D y validacion de concepto sin explotacion comercial.
- Reparacion de consultas en bases SQLite con esquemas documentados: el adaptador corrige errores de columnas o joins cuando dispone de los resultados de ejecucion de los candidatos.

## Benchmarks y rendimiento

Exactitud de ejecucion. El writer es Qwen2.5-Coder-7B-Instruct-AWQ en stock, muestreando 8 consultas a temperatura 0,8; solo cambia el revisor entre filas. Una ejecucion por fila salvo que se indique lo contrario.

| Benchmark | Sin adaptador (writer se autorrevisa) | `bird/` | `bird-spider1/` |
|---|---|---|---|
| BIRD dev (1.534) | 54,6% | 56,1% / 54,8% (dos ejecuciones) | 55,0% |
| Spider 1.0 dev (1.034), test-suite oficial | no medido | 72,0% | 76,2% |
| Spider 2.0-Lite, subconjunto SQLite (135), oficial | no medido | 5,9% | no medido |

Observaciones del autor: en BIRD la ganancia sobre no usar adaptador esta dentro del ruido (dos ejecuciones identicas con `bird/` dieron 56,1% y 54,8%, con una dispersion de ~1,4 puntos, mayor que la ganancia de 0,2-1,5 puntos). En Spider 1.0, entrenar con Spider 1.0 importa: `bird-spider1/` supera a `bird/` en 4,2 puntos en el test-suite oficial. Existe un trade-off: `bird-spider1/` queda 1,1 puntos por debajo de `bird/` en BIRD y baja en las 145 preguntas dificiles de BIRD (40,7% frente a 45,5%).

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,4 GB; el modelo base Qwen2.5-Coder-3B-Instruct en bf16 requiere ~6-7 GB, en 4-bit ~2-3 GB. El despliegue recomendado es servir el adaptador junto al writer (Qwen2.5-Coder-7B-Instruct-AWQ) con vLLM.
- GPU recomendadas: cualquier GPU con al menos 16 GB para writer + reviser en cuantizacion; A100 o H100 para evaluacion a escala; RTX 4090 suficiente para el par writer-reviser en AWQ.
- Cabe en GPU de consumo: si, el adaptador solo o el base 3B cuantizado caben en RTX 3060 12 GB o superiores; el par completo con writer 7B AWQ requiere ~12-16 GB.
- Opciones de despliegue: vLLM (recomendado por el autor, via `scripts/serve_reviser_sft.sh`), PEFT con transformers para cargar el adaptador, llama.cpp/Ollama no documentados para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Netra-Text2SQL-Reviser (`bird/`) | 3B base + LoRA r32 | 7.168 en entrenamiento | Revision de candidatos SQL por ejecucion | Qwen Research (no comercial) | Hugging Face |
| Netra-Text2SQL-Reviser (`bird-spider1/`) | 3B base + LoRA r32 | 7.168 en entrenamiento | Revision con entrenamiento mixto BIRD+Spider | Qwen Research (no comercial) | Hugging Face |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | no disponible | Generacion text-to-SQL general | Apache-2.0 (modelo base) | Hugging Face |
| Qwen2.5-Coder-7B-Instruct-AWQ (writer del harness) | 7B | no disponible | Generacion de SQL multi-muestra | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros revisores text-to-SQL especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite prompts con exactamente dos grupos candidatos; mostrar tres empeoro las revisiones en las pruebas del autor.
- Tarea muy estrecha: elige y repara entre consultas candidatas; no es un modelo text-to-SQL general.
- Todas las bases de datos de entrenamiento y evaluacion son SQLite; el rendimiento en otros dialectos no esta medido.
- Los prompts fuera del formato esperado (`merge_revision_prompt` en `src/writer/ddl_writer.py`) quedan fuera de distribucion.
- En BIRD la mejora sobre no usar adaptador esta dentro del ruido entre ejecuciones (~1,4 puntos de dispersion).
- Licencia Qwen Research: solo uso no comercial; cualquier explotacion comercial requiere licencia de Alibaba Cloud.
- Riesgo de alucinacion en la generacion de la consulta final si los resultados de ejecucion de los candidatos son ambiguos o vacios; no se documentan tasas.
- Idioma limitado al ingles en prompts y preguntas.
- Sesgos conocidos: no documentados en la informacion disponible.
- El constructor del corpus de entrenamiento no esta publicado, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Netra-Lab/Netra-Text2SQL-Reviser
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio del harness: https://github.com/netra-ai-lab/Netra-Text2SQL
- Licencia: https://huggingface.co/Netra-Lab/Netra-Text2SQL-Reviser/blob/main/LICENSE
- BIRD benchmark: https://bird-bench.github.io/
- Spider 1.0: https://yale-lily.github.io/spider
