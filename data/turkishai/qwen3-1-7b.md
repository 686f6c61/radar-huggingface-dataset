# turkishai/Qwen3-1.7B

## Resumen

`turkishai/Qwen3-1.7B` es un espejo (mirror) del modelo base `Qwen/Qwen3-1.7B` publicado en el Hub de Hugging Face con una model card en turco y material de evaluación adicional. El autor de la tarjeta, turkishai, no ha entrenado ni ajustado los pesos: el repositorio redistribuye los archivos originales sin modificar (la propia card indica en turco que "los pesos son idénticos a la versión original" y que "Turkish AI no ha entrenado este modelo"). El interés del repositorio reside, por tanto, en la documentación de evaluación en turco que lo acompaña, más que en una mejora del modelo.

El modelo subyacente es un transformer causal de la familia Qwen3 con unos 2.031 millones de parámetros según los metadatos del Hub (el nombre comercial "1.7B" refleja los parámetros no de embedding), orientado a generación de texto conversacional y razonamiento con anterioridad (*thinking mode*). El repositorio ocupa 4,1 GB en formato safetensors y se distribuye bajo licencia Apache 2.0, apta para uso comercial.

Resulta relevante como recurso de evaluación y como caso práctico de control de alucinación en turco: la model card propone una prueba de fidelidad al texto de entrada (si el modelo inventa una hora de cierre que no aparece en la frase) y publica las salidas crudas obtenidas en CPU como material reproducible, sin pretender ofrecer tasas de acierto generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 2.031.739.904 segun metadatos del Hub (etiquetado comercial como 1.7B) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | No disponible en la informacion proporcionada (corresponde al contexto nativo de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible; el repositorio solo publica pesos en safetensors |
| Idiomas soportados | Turco (`tr`) declarado como unico idioma en el Hub; el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers), 4,1 GB de repositorio |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3 en su variante de 1.7B, con 2.031.739.904 parametros almacenados segun los metadatos del Hub. Se sirve a traves de `transformers` con `pipeline_tag=text-generation` y es compatible con Text Generation Inference y con endpoints compatible con la API de inferencia. La model card del espejo no describe la arquitectura interna (atencion, normalizacion, decodificacion especulativa ni dimensiones de capa).

El entrenamiento corresponde integramente al modelo original: ni turkishai ni este repositorio han realizado un ajuste fino, un destilado ni una continuacion de preentrenamiento. No se proporcionan datos sobre numero de tokens, composicion del corpus, uso de RLHF o DPO. La aportacion de este repositorio es documental: una model card en turco, una imagen de portada y el archivo `deneme.json` con entradas, salidas crudas y versiones de software de una prueba manual, ademas de la sugerencia de ampliar el experimento con el conjunto de datos `boun-tabilab/TQuad-2` (turco, control de fidelidad al contexto).

## Capacidades

- Generacion de texto conversacional en turco y en los idiomas del modelo base.
- Razonamiento con modo de pensamiento (*thinking mode*) del Qwen3 original, con etiquetas think que el autor de la prueba desactiva mediante plantilla de chat.
- Seguimiento de instrucciones, incluidas instrucciones de restriccion ("responde solo segun el texto").
- Capacidad de abstenerse cuando falta informacion, aunque las pruebas publicadas muestran que no es fiable en este punto.
- Compatibilidad con `text-generation-inference` y con endpoints, segun las etiquetas del Hub.
- Capacidades de tool calling, agentes, codigo, matematicas o vision: no verificadas ni documentadas en la informacion proporcionada para este repositorio.

## Casos de uso

- Evaluacion de fidelidad al contexto en turco: pasar al modelo fragmentos con datos parciales (por ejemplo, "la exposicion abre a las 16:20") y comprobar si el modelo se abstiene en lugar de inventar la hora de cierre, replicando la prueba de la model card con el archivo `deneme.json`.
- Prototipado rapido de asistentes en turco sobre GPU de gama media o incluso CPU, dado el tamano de 1.7B y el formato safetensors estandar.
- Despliegue de referencia en `text-generation-inference` para validar pipelines de endpoints compatibles antes de migrar a modelos mayores de la misma familia.
- Servicio de chat interno con licencia Apache 2.0, que permite redistribucion y uso comercial sin restricciones de licencia adicionales.
- Banco de pruebas comparativo para modelos turcos: el conjunto `boun-tabilab/TQuad-2` permite medir la tendencia a anadir informacion no presente en la fuente.
- Generacion de texto offline en CPU: la propia card documenta ejecuciones en CPU con un limite de 96 tokens nuevos y muestreo desactivado para inspeccion de respuestas.
- Base para un futuro ajuste fino en turco, al servir los pesos sin modificar del modelo original y mantener la trazabilidad mediante `KAYNAK.json` y `SOURCE.txt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe unicamente una prueba manual con dos ejemplos, en modo de pensamiento desactivado, sin muestreo, con limite de 96 tokens nuevos y ejecucion en CPU:

| Prueba | Entrada | Comportamiento observado |
|---|---|---|
| Primera | Frase con hora de apertura (16.20) sin hora de cierre | Escribio que podia ser 18.00 o 19.00: predijo el cierre en lugar de abstenerse |
| Segunda | Frase con apertura (16.20) y cierre (19.00) | Repitio 19.00 y anadio un calculo de tiempo incorrecto |

Ambas respuestas quedaron cortadas por el limite de generacion. La propia card advierte de que esta prueba pequena no indica una tasa de exito general y remite al archivo `deneme.json` para reproducirla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; los pesos en safetensors ocupan 4,1 GB, por lo que el requisito practico sera del orden de ese tamano mas la cache KV, que depende de la longitud de contexto.
- GPU recomendadas: no indicadas en la informacion disponible. Por tamano, un modelo de 2.031.739.904 parametros encaja en tarjetas de consumo con suficiente memoria, pero no hay datos verificados de latencia ni de throughput en este repositorio.
- Ejecucion en CPU documentada por el autor: una ejecucion de prueba en CPU con limite de 96 tokens nuevos y sin muestreo, sin tiempos de ejecucion publicados.
- Opciones de despliegue mencionadas o implicadas por las etiquetas: `transformers`, `text-generation-inference` y endpoints compatibles. No se documentan GGUF, llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `turkishai/Qwen3-1.7B` (este repo) | 2.031.739.904 | No disponible | Apache 2.0 | Hub de Hugging Face, 0 descargas y 0 likes en el momento de la consulta | Espejo con card en turco y prueba manual de fidelidad al texto |
| `Qwen/Qwen3-1.7B` | Mismo numero de parametros (pesos identicos) | No disponible aqui; consultar la card original | Apache 2.0 | Repositorio original y version fijada por commit del 2026 | Modelo base; el espejo no lo modifica |
| Otros modelos turcos de ~1-2B | No disponible | No disponible | No disponible | No disponible | La card sugiere usar `boun-tabilab/TQuad-2` para comparar con fidelidad al contexto, pero no aporta resultados de otros modelos |

## Limitaciones y advertencias

- No es un modelo ajustado en turco: los pesos son los del `Qwen/Qwen3-1.7B` original, por lo que el comportamiento en turco no ha mejorado respecto al modelo base.
- La etiqueta de idioma del Hub declara solo turco, pero el espejo no documenta cobertura real por idioma.
- Riesgo de alucinacion demostrado en la propia card: el modelo invento una hora de cierre ausente del texto de entrada, aunque se la habia instruido a responder solo segun el texto.
- En el segundo ejemplo documento anadio un calculo de tiempo no solicitado y erroneo; las salidas quedaron truncadas con el limite de 96 tokens, de modo que las pruebas documentadas son parciales.
- La prueba publicada no mide una tasa de acierto general y no debe usarse como evaluacion de rendimiento.
- El modo de pensamiento se desactivo en las pruebas documentadas; no hay datos sobre su comportamiento con las etiquetas think activas.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero el material adicional del repositorio (card, imagen, `deneme.json`) y el conjunto externo `TQuad-2` tienen sus propias condiciones de uso, que el autor recomienda leer.
- Repositorio sin traccion publica en el momento de la consulta (0 descargas, 0 likes) y creado el 30 de diciembre de 2026, el mismo dia de la actualizacion; conviene verificar la trazabilidad con `KAYNAK.json` y el commit fijado del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Version fijada del modelo base (commit): https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Card del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/README.md
- Licencia en el repo: https://huggingface.co/turkishai/Qwen3-1.7B/blob/main/LICENSE
- Archivos de trazabilidad del repo: `SOURCE.txt`, `KAYNAK.json`, `deneme.json`, `kapak.webp` (en la raiz del repositorio)
- Conjunto de datos sugerido para ampliar la prueba: https://huggingface.co/datasets/boun-tabilab/TQuad-2
- Card en navegador: https://turkishai-blog.static.hf.space/kartlar/qwen3-1-7b.html
- Entrada relacionada del blog: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Indice de tarjetas: https://turkishai-blog.static.hf.space/modeller.html
