# thesimonharms/mclass

## Resumen

mclass es un clasificador de preferencias de programación desarrollado por el usuario thesimonharms. Su función es leer texto del usuario, mensajes de un harness de agente y fragmentos de código (hunks de diff), extraer candidatos de preferencia sin inventar frases y asignar etiquetas tipadas con un porcentaje de confianza. El modelo se construye sobre el encoder sentence-transformers/all-MiniLM-L6-v2, al que se aplica un ajuste LoRA y dos cabezas de clasificación (kind y category).

El modelo resuelve un problema acotado pero relevante en sistemas de agentes de código: distinguir si una instrucción del usuario es una preferencia duradera (por ejemplo, "I want bun") o una instrucción de sesión, de tarea o una corrección puntual. Esa distinción permite que un harness de agente persista preferencias de forma selectiva en lugar de almacenar cualquier mensaje.

Técnicamente es un modelo pequeño (encoder MiniLM con LoRA rank 8 en las dos últimas capas), con salida en dos cabezas y exportación ONNX. El repositorio ocupa 0,4 GB e incluye pesos safetensors, el grafo ONNX, las cabezas en PyTorch y un fichero de configuración con etiquetas y temperatura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer MiniLM (sentence-transformers/all-MiniLM-L6-v2) con LoRA rank 8 en las dos últimas capas y dos cabezas de clasificación |
| Parametros totales | no disponible (el modelo base MiniLM-L6-v2 tiene aproximadamente 22,7 M de parámetros; el valor exacto tras LoRA y cabezas no se indica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el fichero `mclass.json` define `max length`, pero el valor no se publica en la model card) |
| Tipos de cuantizacion | no disponible (se distribuye una exportación ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (encoder), PyTorch (`heads.pt`), ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

mclass es un pipeline de dos etapas: un extractor que copia texto candidato del usuario o de una plantilla de diff, y un encoder que clasifica ese candidato. El encoder es all-MiniLM-L6-v2 con pooling de media (mean pooling), ajustado mediante LoRA de rango 8 sobre las dos últimas capas. Sobre la representación resultante se aplican dos cabezas: una cabeza `kind` con cuatro clases (`durable`, `session`, `task`, `correction`) y una cabeza `category` con diez clases (`cli`, `language`, `architecture`, `testing`, `style`, `tooling`, `naming`, `git`, `docs`, `other`).

La confianza se obtiene como P(durable) tras aplicar temperature scaling, y la etiqueta `preference` es verdadera solo cuando `kind` es `durable`. La model card indica que el encoder no inventa frases de preferencia: el extractor se limita a copiar candidatos. En las notas de entrenamiento se menciona que el backward completo del encoder puede producir NaN en gfx1151, y que existe una configuración solo de cabezas (`--lora-r 0 --unfreeze-last 0`). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de texto en dos ejes: tipo (`durable`, `session`, `task`, `correction`) y categoría (`cli`, `language`, `architecture`, `testing`, `style`, `tooling`, `naming`, `git`, `docs`, `other`).
- Extracción de candidatos de preferencia a partir de texto de usuario, mensajes de harness y hunks de código, sin generar texto nuevo.
- Salida con puntuación de confianza calibrada mediante temperature scaling (P(durable)).
- Procesamiento de entradas estructuradas con los campos `user`, `harness` y `code`.
- Servicio HTTP con endpoint `POST /v1/classify`.
- Ejecución mediante CLI (`mclass classify`) y exportación ONNX para despliegue.
- Capacidad multilingüe limitada al inglés (`en`).
- No dispone de generación de texto, razonamiento multi-paso, tool calling, visión ni audio.

## Casos de uso

- Persistencia selectiva de preferencias en agentes de código: el modelo permite decidir si un mensaje del usuario debe guardarse como preferencia duradera (`durable`) o descartarse tras la sesión, evitando que el harness almacene instrucciones efímeras.
- Enrutado de instrucciones en un harness de agente: clasificar cada mensaje en `session`, `task` o `correction` permite aplicar políticas distintas (por ejemplo, priorizar correcciones sobre tareas en curso).
- Categorización de preferencias para configuración automática: al etiquetar una preferencia como `cli`, `testing` o `style`, el sistema puede aplicarla al fichero de configuración correspondiente sin intervención manual.
- Análisis de diffs y revisiones de código: el campo `code` acepta hunks de diff, de modo que el modelo puede asociar comentarios del usuario a categorías como `naming` o `architecture` durante una revisión.
- Filtrado de ruido en pipelines de feedback: antes de registrar feedback de desarrolladores, el clasificador descarta mensajes que no contienen preferencias accionables, reduciendo el volumen almacenado.
- Servicio interno de clasificación vía HTTP: el endpoint `POST /v1/classify` permite integrar el modelo en herramientas internas (IDE, bots de revisión) con una latencia baja al tratarse de un encoder MiniLM.
- Evaluación de calidad de instrucciones en datasets: clasificar grandes volúmenes de mensajes para medir la proporción de preferencias duraderas frente a instrucciones de sesión.

## Benchmarks y rendimiento

La model card publica las puntuaciones de la última ejecución con LoRA (mean pool, adaptadores en las dos últimas capas):

| Slice | Metrica | Encoder | Same-data Bayes |
|---|---|---|---|
| test | kind acc | 1.000 | — |
| test | durable F1 | 1.000 | — |
| user-text | durable F1 | 1.000 | 0.920 |
| gold (n=65) | kind acc | 0.985 | — |
| gold | preference acc | 1.000 | — |
| ood (n=40) | kind acc | 1.000 | — |
| ood | preference acc | 1.000 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un encoder MiniLM-L6-v2 (aproximadamente 22,7 M de parámetros) más dos cabezas pequeñas, la inferencia cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX o PyTorch es suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: el repositorio incluye un servidor HTTP propio (`mclass serve --port 8091`), ejecución CLI (`mclass classify`) y exportación ONNX (`model.onnx`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. mclass es un clasificador especializado de preferencias de programación construido sobre all-MiniLM-L6-v2; no se dispone de datos de alternativas de la misma categoría para comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mclass | no disponible (base MiniLM-L6-v2) | no disponible | ver tabla de benchmarks | MIT | Hugging Face y git.simonharms.com |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta inglés (`en`); el texto en otros idiomas puede degradar la clasificación.
- La longitud máxima de entrada no se publica en la model card, aunque se menciona que existe un parámetro `max length` en `mclass.json`.
- Las puntuaciones de evaluación provienen de conjuntos pequeños (gold n=65, ood n=40), por lo que la generalización a dominios muy distintos no está garantizada.
- El extractor copia texto candidato y no genera frases de preferencia; si el candidato extraído es ambiguo, la clasificación puede ser incorrecta.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto), pero la asignación de etiquetas y la confianza calibrada pueden ser erróneas en entradas fuera de distribución.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base all-MiniLM-L6-v2 tiene su propia licencia (Apache 2.0 según su model card; no se detalla en la información proporcionada).
- El entrenamiento con backward completo del encoder puede producir NaN en gfx1151; para reproducir el entrenamiento conviene usar la configuración solo de cabezas o LoRA.
- No se han publicado datos sobre sesgos, latencia en producción ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/thesimonharms/mclass
- Repositorio de código: https://git.simonharms.com/thesimonharms/mclass
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
