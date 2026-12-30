# teamsleeping/Inkwell

## Resumen

Inkwell es un modelo compacto de finalizacion narrativa desarrollado por Sleeping AI. Se construye sobre LiquidAI/LFM2.5-350M-Base, un modelo base de 350 millones de parametros, y se obtiene mediante entrenamiento continuado con LoRA seguido de fusion del adaptador en el modelo base. Su proposito es continuar un pasaje inicial con prosa nueva, orientado a borradores y experimentacion creativa, no como asistente conversacional.

El modelo se distribuye en formato MLX, pensado para ejecutarse en Macs con Apple Silicon, y conserva la licencia LFM Open License v1.0 del modelo base. Con 354.483.968 parametros totales y un contexto de entrenamiento de 512 tokens, es una pieza de investigacion pequena y ligera, adecuada para pruebas de generacion literaria en local mas que para cargas de produccion.

Su relevancia actual reside en mostrar un flujo completo de ajuste fino ligero (LoRA rank 8, escala 16, aplicado en los 16 bloques) sobre un modelo base de 350M, con fusion posterior y publicacion en MLX. Es un ejemplo reproducible de adaptacion de dominio para escritura narrativa con recursos minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2, modelo base LiquidAI/LFM2.5-350M-Base); detalles internos no disponibles |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens usados durante el entrenamiento; contexto maximo de inferencia no disponible |
| Tipos de cuantizacion | no disponible (pesos en MLX/safetensors; cuantizaciones publicadas no especificadas) |
| Idiomas soportados | Ingles (en); cobertura fuera de ingles no evaluada |
| Licencia | LFM Open License v1.0 (lfm1.0, "other") |
| Formato de pesos | MLX / safetensors |

## Arquitectura y entrenamiento

Inkwell parte de LiquidAI/LFM2.5-350M-Base, un transformer de 350M de parametros. El ajuste se realizo mediante entrenamiento continuado con LoRA: rango 8, escala 16, aplicado en los 16 bloques del modelo. Tras el entrenamiento, el adaptador se fusiono en el modelo base para producir un unico conjunto de pesos MLX. La ventana de contexto empleada durante el entrenamiento fue de 512 tokens, con 75.412 pasos de optimizacion.

El material de entrenamiento consistio en prosa narrativa publicada por usuarios, en fragmentos de longitud de capitulo. El preprocesado incluyo deduplicacion exacta por capitulo y eliminacion de textos cortos o vacios. Los splits se agruparon por autor cuando estaba disponible, con agrupacion por historia como alternativa. En la evaluacion final sobre el conjunto reservado se reporto loss 3.106 y perplejidad 22.324 en 100 lotes; estas cifras miden prediccion del siguiente token, no calidad de escritura, originalidad ni exactitud factual.

## Capacidades

- Generacion de texto en estilo de finalizacion narrativa: continua un pasaje inicial con prosa nueva.
- Modelo de tipo base/completion: espera el comienzo de una escena o parrafo, no roles de chat ni instrucciones.
- Escritura creativa y borradores de ficcion en ingles.
- No esta ajustado como asistente conversacional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card; rendimiento fuera de ingles no evaluado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Borradores de ficcion en local: el modelo continua un parrafo inicial con prosa nueva; encaja en flujos de escritura exploratoria en un Mac con Apple Silicon mediante mlx-lm.
- Experimentacion academica con LoRA: sirve como caso reproducible de ajuste fino de dominio sobre un base de 350M con adaptador rank 8 y fusion posterior.
- Generacion de variantes de escena: a partir de un mismo inicio se pueden muestrear continuaciones distintas para comparar enfoques narrativos.
- Pruebas de infraestructura MLX: util para validar pipelines de inferencia en Apple Silicon con modelos pequenos y pesos safetensors.
- Evaluacion de tecnicas de deduplicacion y agrupacion de splits: el repositorio documenta un esquema de preparacion de datos por autor e historia que puede replicarse en otros corpus.
- Prototipado de herramientas de escritura asistida: integrable como componente de completion en editores o cuadernos, siempre con revision humana previa a publicacion.
- Investigacion sobre memorizacion y near-duplicates: el propio autor senala que no se ha completado una auditoria, por lo que puede usarse como objeto de estudio de estos riesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion reportados son de modelado de lenguaje sobre el split reservado:

| Metrica | Valor | Condiciones |
|---|---|---|
| Loss | 3.106 | Evaluacion held-out, 100 lotes |
| Perplejidad | 22.324 | Evaluacion held-out, 100 lotes |

Estas cifras miden prediccion del siguiente token y no calidad de escritura, originalidad ni exactitud factual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 354.483.968 parametros y repo de 0,7 GB, el modelo es muy ligero y cabe en memoria unificada de equipos Apple Silicon.
- GPU recomendadas: no disponibles; el formato MLX esta orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no se especifican requisitos para GPU NVIDIA.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate` documentado por el autor). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkwell (teamsleeping) | 354.483.968 | 512 tokens en entrenamiento | Completion narrativa en ingles, MLX | LFM Open License v1.0 | Hugging Face, formato MLX |
| LiquidAI/LFM2.5-350M-Base | 350M | no disponible | Modelo base general | LFM Open License v1.0 | Hugging Face |
| Alternativas de escritura creativa de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos de finalizacion narrativa de tamano comparable no esta disponible en la informacion proporcionada. El referente inmediato es su propio modelo base, del que hereda arquitectura, licencia y pesos redistribuidos.

## Limitaciones y advertencias

- Puede repetir frases y producir continuaciones incoherentes.
- Puede reproducir material similar a su texto de entrenamiento; no se ha completado una auditoria exhaustiva de near-duplicates ni de memorizacion.
- La cobertura de idiomas y el rendimiento fuera del ingles no se han evaluado de forma independiente.
- No esta ajustado como asistente conversacional; usarlo con roles de chat o instrucciones no es el modo previsto.
- Las metricas de loss y perplejidad no miden calidad de escritura, originalidad ni exactitud factual.
- Restricciones de licencia: se aplica la LFM Open License v1.0 del modelo base a los pesos redistribuidos; deben revisarse sus terminos para uso comercial.
- En produccion: revisar los pasajes generados antes de publicarlos y considerar los derechos de los autores de las fuentes de entrenamiento.
- Contexto de entrenamiento limitado a 512 tokens; el contexto maximo de inferencia no esta especificado.

## Enlaces

- Hugging Face: https://huggingface.co/teamsleeping/Inkwell
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Licencia (LFM Open License v1.0): archivo LICENSE en el repositorio del modelo
- Libreria MLX: mlx-lm (instalable con `pip install mlx-lm`)
