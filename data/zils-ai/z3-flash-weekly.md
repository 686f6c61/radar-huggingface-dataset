# zils-ai/z3-flash-weekly

## Resumen

z3-flash weekly soup, 2026-w52, es una media ponderada de pesos (model soup) publicada por zils-ai a partir de dos modelos entrenados y publicados por mineros de su red: `joamCriff123/zils-flash-f1221a` y `reneeice/q88j0u5eni`. El objetivo es servir como base de minado semanal para la siguiente ronda (`d3-flash-2026-12-21`), no como un release de producto: segun la model card, el entrenamiento de mineros parte de esta mezcla, mientras que el entrenamiento y el servicio a clientes siguen sobre el modelo z3-flash liberado.

Tecnicamente se trata de un merge de pesos de un modelo de la familia Qwen (tag `qwen3_5`), con 8.392.695.024 parametros segun los metadatos del Hub y un repositorio de 33,6 GB en `safetensors`. Se publica con pipeline `feature-extraction` y la etiqueta `decision-model`, lo que sugiere un uso orientado a extraccion de representaciones y decision, aunque la model card no detalla tareas concretas.

Su relevancia es acotada pero concreta: documenta el mecanismo de seleccion semanal de la red de minado de zils-ai (un juez privado sobre un conjunto sellado que elige el cuerpo ganador), fija la temperatura calibrada (1,1220184543019638) y expone hashes verificables del soup y de cada ingrediente, condiciones necesarias para reproducir el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo publicado solo en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (cada ingrediente mantiene su propia licencia permisiva: Apache-2.0, MIT o BSD) |
| Formato de pesos | safetensors (`custom_code`, libreria `transformers`) |

Metadatos adicionales: soup hash `59fdc84a86d735eafde6ad6ec104652894e6f756fd5777e4aa678851d27b1cde`; temperatura 1,1220184543019638; ronda `d3-flash-2026-12-21`; descargas 86; likes 0.

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es un promedio directo de pesos ("plain weight average") de dos cuerpos: `joamCriff123/zils-flash-f1221a` (commit `9324d32`, hash de cuerpo `016175018db4`) y `reneeice/q88j0u5eni` (commit `69b97fb`, hash de cuerpo `8e30018bbb20`). La seleccion de los ingredientes la realizo el juez semanal del validador de zils-ai sobre un conjunto privado sellado, y la temperatura de la mezcla se ajusto tambien sobre ese conjunto sellado y queda registrada en los metadatos.

No hay informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset), ni sobre procesos de RLHF, DPO o similares. Los ingredientes fueron entrenados y publicados por mineros, y el validador exige que cada cuerpo tenga licencia permisiva (Apache-2.0, MIT o BSD). El tag `qwen3_5` apunta a que los pesos derivan de la familia Qwen, aunque no se especifica version, variante ni configuracion de atencion. Tampoco hay detalles sobre innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Extraccion de caracteristicas (pipeline `feature-extraction`): uso principal declarado por los metadatos del repo.
- Modelo de decision: etiqueta `decision-model` en la model card, sin detalle sobre el tipo de decision.
- Generacion de texto y razonamiento: presumibles por la arquitectura de la familia Qwen, pero no documentadas en la model card.
- Tool calling / function calling: no disponible.
- Uso en agentes y razonamiento multietapa: no disponible.
- Capacidades multilingues: no disponible (idiomas no indicados).
- Modos especiales (thinking, vision, audio): no disponible.

## Casos de uso

- Base de minado semanal: los mineros de la red z3-flash parten de esta mezcla para entrenar el cuerpo de la semana siguiente; el modelo incluye el hash del soup para verificar la descarga mediante `zils-miner weekly-base --pool d3-flash --week 2026-w52`.
- Reproduccion y auditoria del proceso de seleccion: el soup hash, los hashes de cuerpo, los commits de los ingredientes y la temperatura quedan fijados, lo que permite reconstruir y verificar la mezcla de la semana `2026-w52`.
- Experimentacion de weight averaging: sirve como caso real de model soup de dos cuerpos para estudiar como afecta la media simple de pesos a un modelo de ~8,4 B y comparar con el modelo base liberado.
- Extraccion de embeddings en experimentos internos: pese a que no hay documentacion de su calidad como extractor, el pipeline declarado es `feature-extraction`, por lo que puede evaluarse frente al z3-flash liberado en tareas de representacion.
- Punto de partida para ablaciones: al conservarse las dos ramas originales por separado, se pueden hacer comparativas controladas entre cada ingrediente y la mezcla.
- Investigacion sobre privacidad y evaluacion sellada: documenta un flujo en el que el juez evalua sobre un conjunto privado y solo se publica la mezcla resultante y sus hashes, util para disenar sistemas similares de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica; solo documenta el proceso de composicion y la temperatura calibrada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 17 GB solo de pesos (8,39 B de parametros), mas overhead de activaciones y cache KV; el repo ocupa 33,6 GB, coherente con pesos en 16 bits y ficheros auxiliares.
- VRAM con cuantizacion: no hay versiones cuantizadas publicadas; cuantizaciones de terceros a 8 bits quedarian en torno a 8-9 GB y a 4 bits en torno a 5 GB, pero no estan verificadas para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 24 GB o mas para BF16 (RTX 3090/4090, aunque con margen ajustado segun la longitud de contexto real, que no se especifica).
- Consumo en GPU de consumo: en BF16 no cabe comodamente en GPUs de 16 GB; requeriria cuantizacion externa.
- Opciones de despliegue: `transformers` con `custom_code` (el repo usa codigo propio; es necesario `trust_remote_code=True`). No hay GGUF, ni integracion confirmada con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z3-flash weekly soup 2026-w52 (este) | 8,39 B | no disponible | no documentado | Apache-2.0 | HF: zils-ai/z3-flash-weekly (tag semanal) |
| joamCriff123/zils-flash-f1221a (ingrediente) | no disponible | no disponible | no documentado | permisiva (Apache-2.0/MIT/BSD) | HF, commit `9324d32` |
| reneeice/q88j0u5eni (ingrediente) | no disponible | no disponible | no documentado | permisiva (Apache-2.0/MIT/BSD) | HF, commit `69b97fb` |
| Modelo z3-flash liberado | no disponible | no disponible | no disponible | no disponible | es el modelo que se usa en entrenamiento de clientes y servicio, segun la model card |

No se dispone de datos de modelos de terceros comparables publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un release: la model card indica explicitamente que el entrenamiento y el servicio a clientes permanecen sobre el modelo z3-flash liberado; usar esta mezcla en produccion no esta contemplado por el autor.
- Sin evaluacion publicada: no hay benchmarks, ni idiomas declarados, ni longitud de contexto documentada.
- Ficha incompleta por parte del autor: la model card no describe arquitectura interna, datos de entrenamiento ni capacidades; los metadatos solo aportan el tag `qwen3_5`.
- Requiere `custom_code`: cargar el modelo implica ejecutar codigo remoto del repositorio, con el riesgo de seguridad que conlleva.
- Frecuencia de actualizacion semanal: `main` apunta a la ultima semana, por lo que la mezcla cambia de un tag a otro; conviene fijar el tag o el hash para reproducibilidad.
- Licencias en cascada: la licencia es Apache-2.0, pero cada ingrediente mantiene su propia licencia permisiva (Apache-2.0, MIT o BSD); para uso comercial hay que revisar las licencias concretas de los dos repositorios fuente.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible, al no haber documentacion de entrenamiento ni de evaluacion.
- Popularidad muy baja (86 descargas, 0 likes) y fecha de creacion reciente (2026-12-08), sin validacion externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zils-ai/z3-flash-weekly
- Ingrediente 1 (joamCriff123/zils-flash-f1221a, commit 9324d32): https://huggingface.co/joamCriff123/zils-flash-f1221a/tree/9324d32a67af0b2b38b842c7c8b1ce35124c1484
- Ingrediente 2 (reneeice/q88j0u5eni, commit 69b97fb): https://huggingface.co/reneeice/q88j0u5eni/tree/69b97fba7b865d1ee71a5a55cd060f6516d7f8e8
- Herramienta de descarga citada en la model card: `zils-miner weekly-base --pool d3-flash --week 2026-w52` (repositorio no enlazado en la model card)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
