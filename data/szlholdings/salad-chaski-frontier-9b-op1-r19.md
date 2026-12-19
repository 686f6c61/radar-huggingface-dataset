# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r19

## Resumen

`salad-chaski-frontier-9b-op1-r19` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen3.5-9B`. No es un modelo completo: el repositorio contiene únicamente los pesos del adaptador en formato safetensors (tamano del repo: 0,1 GB), que deben cargarse junto al modelo base mediante `peft.PeftModel`. El pipeline declarado es `text-generation` y la licencia es Apache 2.0.

El adaptador pertenece a la linea interna "salad-chaski-frontier-9b-op1", descrita por el autor como un programa de "abstention-aware frontier" sobre Qwen3.5-9B. La model card lo marca explicitamente como artefacto historico y reemplazado ("superseded") por la ronda `r20-shrink25` de la misma linea, y lo conserva solo por trazabilidad. El autor indica que la verificacion operativa se ejecuto en CPU el 8 de diciembre de 2026 (carga del adaptador y generacion de una muestra), con trazas en el repositorio `SZLHOLDINGS/wave-logs`.

Por su naturaleza de adaptador interno con cero descargas, su relevancia practica es limitada fuera del ecosistema SZL Holdings. Se documenta aqui como ficha tecnica de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only (modelo base Qwen3.5-9B) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en disco; el modelo base tiene 9B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible (el quickstart usa bfloat16 para el modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (PEFT/LoRA) que se aplica sobre `Qwen/Qwen3.5-9B`, un transformer decoder-only de 9.000 millones de parametros. El repositorio no documenta el rango, los modulos objetivo ni la configuracion de entrenamiento del adaptador; la unica referencia tecnica es la carpeta `final/` que contiene los pesos y el tokenizer.

La model card no proporciona datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. El autor describe el programa como "abstention-aware frontier", lo que sugiere un enfasis en comportamiento de absteccion (no responder cuando no se sabe), pero no se detalla la metodologia. Tampoco se documentan innovaciones tecnicas especificas del adaptador.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo base Qwen3.5-9B mas el adaptador.
- La muestra de generacion registrada en la verificacion en CPU comienza con "Thinking Process:", lo que indica que el adaptador preserva o induce un modo de razonamiento con etiquetas think del modelo base.
- Capacidades de codigo, matematicas, tool calling, agentes y multilingueismo: no documentadas de forma especifica para este adaptador; dependen del modelo base Qwen3.5-9B, cuyas capacidades no se detallan en la informacion disponible.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Reproduccion de linajes internos: el adaptador se conserva para trazabilidad de la linea `salad-chaski-frontier-9b-op1`; se usaria para auditar la evolucion de la ronda r19 frente a la r20-shrink25 en evaluaciones internas del estate.
- Verificacion de carga en CPU: el quickstart documentado permite validar en un entorno sin GPU que el adaptador y el tokenizer cargan correctamente con `PeftModel.from_pretrained` y generan texto, util como prueba de humo de infraestructura.
- Investigacion de adaptadores LoRA sobre Qwen3.5-9B: sirve como ejemplo de estructura de repositorio PEFT (subcarpeta `final/`, tokenizer incluido) para quienes construyan adaptadores similares.
- Evaluacion de comportamiento de absteccion: si el programa "abstention-aware" cumple lo que su nombre indica, el adaptador podria usarse en experimentos sobre cuando un modelo debe declinar responder; no hay datos publicados que lo confirmen.
- Base para experimentos de fusion de adaptadores: al ser un LoRA de 0,1 GB sobre un modelo de 9B, puede combinarse o compararse con otros adaptadores de la misma familia en pipelines de investigacion.
- Referencia de gobernanza de artefactos: el repositorio ilustra un esquema de model card con sello de gobernanza, auditoria de secretos y recibos de verificacion, reutilizable como plantilla para documentar modelos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste despreciable (0,1 GB en disco); el requisito dominante es el del modelo base Qwen3.5-9B. En bfloat16, el modelo base requiere aproximadamente 18 GB de VRAM para los pesos, mas memoria para el contexto (no disponible la longitud exacta).
- GPU recomendadas: A100 40 GB, H100 o L40S para inferencia en bfloat16 con contexto largo; RTX 4090 (24 GB) es suficiente para bfloat16 con contexto moderado.
- Consumer GPU: si cabe en RTX 4090 en bfloat16; en GPUs de 12-16 GB seria necesario cuantizar el modelo base (por ejemplo, a 8 o 4 bits), aunque el autor no documenta cuantizaciones probadas con este adaptador.
- Opciones de despliegue: el quickstart documentado usa `transformers` + `peft` en CPU. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; los adaptadores PEFT pueden servirse con vLLM o TGI en teoria, pero no hay verificacion publicada para este repositorio.
- Latencia y throughput: no disponibles. La unica verificacion registrada es una generacion en CPU sin metricas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r19 (este) | Adaptador sobre 9B | No disponible | Sin benchmarks publicados | Apache 2.0 | Publico en HF, 0 descargas, marcado como superseded |
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25 | Adaptador sobre 9B | No disponible | Sin benchmarks publicados en la informacion disponible | No disponible | Publico en HF (incumbente operativo segun la card) |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible | No disponible en la informacion proporcionada | No disponible | Publico en HF |

La comparativa se limita a los artefactos mencionados en la model card; no se dispone de datos de rendimiento de ninguno de ellos.

## Limitaciones y advertencias

- Artefacto historico y reemplazado: la propia model card lo declara "superseded" por la ronda r20-shrink25; no debe usarse como modelo de produccion.
- No es un modelo autonomo: requiere descargar y cargar `Qwen/Qwen3.5-9B` (aproximadamente 18 GB en bfloat16) ademas del adaptador.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia externa de uso ni evaluacion independiente.
- Sin benchmarks, sin datos de entrenamiento y sin documentacion de sesgos; el riesgo de alucinacion y los sesgos heredados del modelo base no estan caracterizados.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Licencia Apache 2.0 declarada, pero la card no aclara si los datos de entrenamiento del adaptador imponen restricciones adicionales.
- La muestra de generacion registrada ("Thinking Process:") es trivial y no demuestra calidad; la verificacion fue solo de carga y generacion en CPU.
- El ecosistema de gobernanza (repositorios `wave-logs`, `commander-bridge`, doctrina "measured truth") es interno de SZLHOLDINGS y no verificable de forma independiente desde la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r19
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de trazas citado en la card: https://huggingface.co/SZLHOLDINGS/wave-logs
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
