# Terexitarius2/more-gptoss-deliberate-v2

## Resumen

`more-gptoss-deliberate-v2` es un ajuste fino de tipo SFT/RL sobre la familia `gpt-oss` de OpenAI, desarrollado por el usuario Terexitarius2 para la competicion White Circle Halo (pista ft-gpt-oss). El modelo parte de `unsloth/gpt-oss-20b-BF16` y encadena varias etapas de post-entrenamiento hasta llegar a un checkpoint-256 especializado en una tarea concreta: asignacion de capacidad vital con restricciones de suelo ("floor-constrained life-capacity allocation").

La propuesta tecnica es inusual y muy especifica: el modelo verbaliza su aritmetica de asignacion en el canal de analisis del formato harmony, verificando el coste-beneficio antes de invocar herramientas y comprobando explicitamente los margenes frente al suelo ("final against floor - margin +0.031") antes de comprometer una respuesta. Incluye ramas de revision internas que detectan candidatos fallidos y los corrigen.

Con 20.914.757.184 parametros totales (aproximadamente 20,9 mil millones) y un repositorio de 41,9 GB en safetensors, es un modelo de escala 20B con licencia Apache 2.0. Su relevancia es limitada fuera del ambito de la competicion: no es un modelo generalista, sino un artefacto de investigacion sobre alineamiento y deliberacion explicita, con muy poca traccion en el Hub (31 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `gpt-oss` (familia OpenAI gpt-oss); detalles internos no disponibles |
| Parametros totales | 20.914.757.184 (aproximadamente 20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor recomienda servir con vLLM 0.32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `gpt-oss-20b` en precision BF16 (via `unsloth/gpt-oss-20b-BF16`). La linea de evolucion declarada por el autor es: `unsloth/gpt-oss-20b-BF16` -> `more-life-capacity v28` -> `GRPO internalize-v3 checkpoint-100` -> `deliberate-v2 continuation (checkpoint-256)`. Es decir, hubo al menos una etapa de RL con GRPO seguida de una continuacion SFT sobre trazas de deliberacion con margenes explicitos.

El entrenamiento se centra en una unica tarea: asignacion de capacidad vital con restricciones de suelo. Los datos de entrenamiento son publicos en `Terexitarius2/more-allocation-data` (`life_capacity_deliberate_v2_sft.jsonl.gz`). La innovacion tecnica destacable es el uso del canal de analisis del formato harmony de gpt-oss para emitir razonamiento verificable a maquina: el modelo realiza multiplicaciones exactas de operandos, proyecta margenes frente al suelo y emite ramas de revision en cabeza que corrigen candidatos que fallan. El autor reporta una precision de signo del 98,2% en las proyecciones de suelo en una sonda de consistencia.

## Capacidades

- Generacion de texto con razonamiento explicito en el canal de analisis del formato harmony.
- Deliberacion verificable a maquina: multiplicaciones exactas de operandos y comprobaciones de margen frente a un suelo numerico.
- Ramas de revision internas que detectan y corrigen candidatos fallidos antes de comprometer la respuesta.
- Soporte de tool calling en el formato harmony de gpt-oss (el autor menciona encadenamiento de herramientas con reenvio del analisis entre turnos, `HALO_FORWARD_REASONING`).
- Especializacion en asignacion de capacidad vital con restricciones de suelo (tarea de la competicion).
- Capacidades generales de codigo, matematicas, vision o multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de alineamiento y deliberacion: el modelo sirve como caso de estudio de como el post-entrenamiento con GRPO y SFT sobre trazas explicitas puede producir razonamiento aritmetico verificable en el canal de analisis, util para investigacion en interpretabilidad y verificabilidad.
- Investigacion sobre asignacion de recursos con restricciones: la tarea de asignacion de capacidad vital con suelos numericos es directamente aplicable a problemas de reparto de presupuesto o capacidad con minimos obligatorios, donde el modelo verbaliza y comprueba cada margen.
- Benchmark de competicion: el modelo esta disenado para la evaluacion White Circle Halo (semillas 101-106, n=144 por lado, decodificacion greedy), por lo que su uso principal es reproducir y comparar resultados en ese banco.
- Servido en produccion de investigacion: con vLLM 0.32 y los parsers harmony de gpt-oss, puede desplegarse a temperatura 0.0 con max_tokens 1024 para obtener respuestas deterministas y auditables en tareas de asignacion.
- Generacion de trazas de entrenamiento: las salidas del modelo (razonamiento con margenes explicitos) pueden reutilizarse como datos SFT para destilar el comportamiento de deliberacion en modelos mas pequenos.
- Pruebas de tool calling encadenado: el modelo puede integrarse en pipelines que requieran invocar herramientas tras verificar el coste-beneficio en el canal de analisis, con reenvio del razonamiento entre turnos.

## Benchmarks y rendimiento

El autor reporta un unico resultado en la evaluacion White Circle Halo (ft-gpt-oss), semillas 101-106, n=144 emparejados por lado, decodificacion greedy:

| Metrica | more-gptoss-deliberate-v2 | v28 baseline | Diferencia |
|---|---|---|---|
| Objetivo medio | 0.8170 | 0.7684 | +0.0486 (se 0.0245, t=1.99) |
| Deliberacion verificable a maquina | 100% de episodios | no disponible | no disponible |
| Precision de signo en proyecciones de suelo | 98.2% | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20,9B parametros en BF16 el peso ronda los 41,9 GB, por lo que en BF16 se requiere al menos una GPU de 48 GB (A6000, L40S) o 80 GB (A100, H100). En cuantizacion de 8 bits cabria en torno a 21-24 GB y en 4 bits en torno a 12-14 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) solo con cuantizacion de 8 bits o inferior.
- Cabe en consumer GPU: si, en RTX 4090 o similar con cuantizacion de 8 bits o 4 bits, siempre que se genere o consiga una cuantizacion (no publicada).
- Opciones de despliegue: vLLM 0.32 con los parsers harmony de gpt-oss (recomendacion del autor); llama.cpp, Ollama o TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles. El autor fija temperatura 0.0 (greedy) y max_tokens 1024 para la evaluacion, lo que sugiere respuestas de hasta 1024 tokens por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| more-gptoss-deliberate-v2 | 20,9B | no disponible | objetivo 0.8170 en White Circle Halo | Apache 2.0 | Hugging Face (31 descargas) |
| gpt-oss-20b (base) | 20B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| more-gptoss-grpo-internalize-v3 (checkpoint-100) | no disponible | no disponible | no disponible | no disponible | Hugging Face (linea del autor) |
| more-life-capacity v28 (baseline) | no disponible | no disponible | objetivo 0.7684 en White Circle Halo | no disponible | Hugging Face (linea del autor) |

La comparativa se limita a la propia linea de evolucion del autor, ya que no hay datos de modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para una unica tarea (asignacion de capacidad vital con restricciones de suelo) y su rendimiento fuera de ese dominio no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; aunque el autor reporta 100% de deliberacion verificable a maquina en los episodios evaluados, esto se refiere a la exactitud aritmetica de las trazas, no a la correccion de la respuesta final.
- Limitaciones de contexto e idioma: no disponibles; el modelo card no especifica ventana de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de `gpt-oss-20b` de OpenAI, cuyos terminos de uso deben verificarse antes de un despliegue comercial.
- Caveat de produccion: el autor exige vLLM 0.32 con parsers harmony y reenvio del analisis entre turnos (`HALO_FORWARD_REASONING`) para reproducir los resultados; sin esa configuracion el comportamiento puede degradarse.
- Traccion minima en el Hub (31 descargas, 0 likes) y fecha de creacion posterior a la ultima actualizacion de datos de referencia; no hay validacion independiente de los resultados reportados.
- El resultado principal (t=1.99, se 0.0245) es estadisticamente marginal y proviene de una unica evaluacion con 144 episodios emparejados por lado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Terexitarius2/more-gptoss-deliberate-v2
- Datos de entrenamiento: https://huggingface.co/Terexitarius2/more-allocation-data
- Checkpoint previo en la linea: https://huggingface.co/Terexitarius2/more-gptoss-grpo-internalize-v3
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Repositorio de gpt-oss de OpenAI: no disponible en la informacion proporcionada
- Paper o blog de la competicion White Circle Halo: no disponible en la informacion proporcionada
