# wepiqx/OxCoder-9B-MERNIK-GGUF

## Resumen

OxCoder-9B-MERNIK-GGUF es una colección de cuantizaciones GGUF del modelo OrionLLM/OxCoder-9B, un finetune orientado a programación agéntica construido sobre Qwen3.5-9B con una ventana de contexto de 262.144 tokens. El autor de las cuantizaciones es wepiqx, que aplica un método propio denominado MERNIK ("the one who measures") basado en una asignación de bits guiada por matriz de importancia (imatrix) y una cola de prioridades, evaluando cada build con tres métricas complementarias: perplejidad sobre wikitext-2-raw, divergencia KL frente a la referencia Q8 y rendimiento en tareas puntuadas como HumanEval.

La relevancia de esta ficha es doble. Por un lado, documenta una cuantización que, según la model card, supera al Q6_K estándar en HumanEval pass@1 (90,24 % frente a 84,15 %) con un fichero de menor tamaño (6,83 GB frente a 7,36 GB). Por otro, expone una metodología de evaluación reproducible con parámetros fijos de muestreo y semillas deterministas, algo poco habitual en cuantizaciones de terceros.

El modelo subyacente tiene 8.953.803.264 parámetros y licencia Apache 2.0. El repositorio ocupa 19,0 GB e incluye varios builds con nombres que codifican el método de asignación (6500-Q8, 6500-SMSE, 5100-Q4) y el espacio de nombres MERNIK, que agrupa las variantes experimentales del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B, finetune agéntico de código) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (según model card) |
| Tipos de cuantizacion | GGUF con asignación imatrix y cola de prioridades: builds 6500-Q8, 6500-SMSE y 5100-Q4; referencia Q6_K estándar |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer decoder-only derivado de Qwen3.5-9B, con 8,95 mil millones de parámetros y un contexto declarado de 262.144 tokens. Sobre esa base, OrionLLM aplicó un finetune orientado a programación agéntica, del cual no se detallan en la información disponible ni el volumen de tokens de entrenamiento, ni la composición del dataset, ni si hubo fases de RLHF o DPO.

Lo específico de este repositorio es el proceso de cuantización. MERNIK asigna bits mediante una cola de prioridades guiada por la matriz de importancia (imatrix) del propio modelo, en lugar de aplicar una receta uniforme por tipo de tensor. Cada build se valida con tres columnas en sinergia: perplejidad como canario de degradación, divergencia KL frente a la referencia Q8 como criterio de ranking y tareas puntuadas (HumanEval) como veredicto funcional. Las variantes SMSE y SMAPE parecen corresponder a distintas funciones de error usadas en la asignación, aunque la información disponible no detalla su formulación exacta.

## Capacidades

- Generación de texto y código en inglés, con foco en tareas de programación.
- Razonamiento de múltiples pasos y flujos agénticos heredados del finetune del modelo base.
- Resolución de problemas de código estilo HumanEval (funciones completas a partir de docstring).
- Ventana de contexto de 262.144 tokens, adecuada para repositorios y conversaciones largas.
- Compatibilidad con `llama-server --jinja`, lo que habilita plantillas de chat y presumiblemente tool calling a través del servidor de llama.cpp.
- Etiquetas think: la model card menciona que los modelos "thinkers" reparten la masa del primer token, lo que sugiere soporte de modo de razonamiento explícito en el modelo base.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Autocompletado y generación de código en IDE: el build 6500-Q8 con 90,24 % en HumanEval pass@1 es adecuado para sugerencias de funciones completas con latencia baja en GPU de consumo, gracias a sus 6,83 GB.
- Agentes de refactorización sobre repositorios: la ventana de 262.144 tokens permite cargar varios ficheros y mantener el contexto de dependencias entre módulos en una sola sesión.
- Evaluación de cuantizaciones en pipelines de CI: los parámetros fijos de la model card (temperatura 1.0, top_p 0.95, top_k 20, semillas fijas) permiten reproducir la comparativa entre builds y detectar regresiones.
- Despliegue en estaciones de trabajo sin GPU de datacenter: el build 5100-Q4 ocupa 5,36 GB y mantiene 88,41 % en HumanEval, por lo que cabe en GPUs de 8 GB con margen para contexto moderado.
- Generación de tests unitarios: el modelo puede producir casos de prueba a partir de firmas y docstrings, integrándose en flujos de `llama-server` con plantilla Jinja.
- Asistencia a revisión de código en local: al ser Apache 2.0 y ejecutarse con llama.cpp, puede desplegarse en entornos sin conexión para cumplir requisitos de confidencialidad.
- Prototipado de asistentes de documentación técnica: con contexto largo puede resumir y responder preguntas sobre manuales y APIs extensas en inglés.

## Benchmarks y rendimiento

Datos publicados en la model card. HumanEval con 164 tareas, pass@1, `llama-server --jinja`, temperatura 1.0 / top_p 0.95 / top_k 20 / presence 0.0, max_tokens 2048, semillas fijas. PPL y KLD con `llama-perplexity -ngl 99 -c 1024 -n 64 -b 512 --seed 7` sobre wikitext-2-raw.

| Build | Tamano | PPL | KLD vs Q8 | HumanEval pass@1 |
|---|---:|---:|---:|---:|
| MERNIK-6500-Q8 | 6,83 GB | 7,5125 | 0,0386 | 90,24 % (148/164) |
| MERNIK-6500-SMSE | 6,83 GB | 7,5410 | no disponible | 91,46 % (150/164) |
| MERNIK-5100-Q4 | 5,36 GB | 7,5670 | 0,0505 | 88,41 % (145/164) |
| Q6_K estándar | 7,36 GB | 7,6758 | 0,0116 | 84,15 % (138/164) |

La model card añade un resultado de GPQA en modo reconocimiento (no estándar): 49,5 % para Ox-MSE-6500 y 49,0 % para Ox-SMAPE-5100, por debajo de Neo, lo que el autor atribuye a que los modelos con razonamiento reparten la masa del primer token. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5-8 GB para el build 6500-Q8 (6,83 GB de pesos más caché KV), unos 6 GB para el 5100-Q4 (5,36 GB de pesos) y unos 8 GB para el Q6_K estándar.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o A100/H100 para despliegues con contexto largo. Con 262.144 tokens de contexto, la caché KV crece de forma significativa y puede requerir GPUs de 24 GB o más para ventanas completas.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con cuantizaciones Q4 y contextos moderados; en 12-16 GB con Q8 y contexto amplio.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y cualquier runtime compatible con GGUF. La model card cita `llama-server --jinja` para plantillas de chat.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Formato |
|---|---:|---:|---:|---|---|
| OxCoder-9B-MERNIK-6500-Q8 | 8,95 B | 262.144 | 90,24 % | Apache 2.0 | GGUF |
| OxCoder-9B-MERNIK-6500-SMSE | 8,95 B | 262.144 | 91,46 % | Apache 2.0 | GGUF |
| OxCoder-9B Q6_K estándar | 8,95 B | 262.144 | 84,15 % | Apache 2.0 | GGUF |
| NeoHorse (referencia del autor) | no disponible | no disponible | inferior a Ox en HumanEval según la model card | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base y a la referencia NeoHorse citada por el autor; no se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Riesgo de alucinación en código: HumanEval pass@1 del 90 % implica que aproximadamente 1 de cada 10 funciones generadas no pasa los tests, por lo que se requiere validación automática en producción.
- La evaluación se realizó con temperatura 1.0 y semillas fijas; el rendimiento puede variar con otros parámetros de muestreo.
- El resultado de GPQA en modo reconocimiento es no estándar y el propio autor advierte que no equivale a razonamiento; no debe compararse con cifras oficiales.
- La caché KV para 262.144 tokens es muy costosa en memoria; en la práctica el contexto útil estará limitado por la VRAM disponible.
- Los builds SMSE y SMAPE son experimentales y con menor documentación que los Q8 y Q4.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un finetune de Qwen3.5-9B conviene verificar las condiciones del modelo base original antes de redistribuir.
- El repositorio tiene pocas descargas (195) y likes (5), por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wepiqx/OxCoder-9B-MERNIK-GGUF
- Modelo base: https://huggingface.co/OrionLLM/OxCoder-9B
- Metodología MERNIK: https://huggingface.co/wepiqx/MERNIK
