# xiaobaiyuan666/Devstral-Small-2-24B-Instruct-2512-Uncensored-MLX-4bit

## Resumen

Devstral-Small-2-24B-Instruct-2512-Uncensored-MLX-4bit es una conversión independiente a formato MLX en cuantización de 4 bits del modelo Devstral-Small-2-24B-Instruct-2512 de Mistral AI, orientada a inferencia local en Apple Silicon. La desarrolla el usuario xiaobaiyuan666 bajo la marca XBY, y parte del checkpoint intermedio `mlx-community/Devstral-Small-2-24B-Instruct-2512-4bit`, que ya había realizado la conversión MLX del modelo original.

El modelo se publica como checkpoint autónomo y no requiere adaptadores: el autor declara haber recalibrado 54 proyecciones de salida del modelo de lenguaje sobre ese snapshot exacto de MLX. Se presenta como una variante "uncensored", aunque la propia model card advierte de que las pruebas comparativas no demuestran una reducción de rechazos respecto a la versión de referencia.

Es relevante para desarrolladores que trabajan en entornos Apple Silicon y necesitan un modelo de 24B clase instrucción/código ejecutable en local con MLX. La arquitectura declarada en las etiquetas es mistral3, el pipeline es text-generation y el repo ocupa 15,1 GB, de los cuales 15,10 GB corresponden a pesos en 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mistral3 (transformer, según etiqueta `mistral3`) |
| Parámetros totales | 24B (según nombre y modelo base; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | 4 bits, formato MLX (cuantización calibrada por MLX) |
| Idiomas soportados | no disponibles (etiqueta `languages: no disponibles`; la model card incluye ejemplos en chino e inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 15,1 GB (15,10 GB de pesos) |

## Arquitectura y entrenamiento

La model card hereda la arquitectura del modelo base `mistralai/Devstral-Small-2-24B-Instruct-2512`, etiquetada como mistral3, y su pipeline es text-generation. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF, DPO u otras.

El proceso de producción documentado por el autor consiste en recalibrar 54 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX 4-bit de `mlx-community/Devstral-Small-2-24B-Instruct-2512-4bit` (commit `97228558fcbdd1adefd39d515155db3a894b37f7`), obteniendo un checkpoint autónomo sin adaptadores. Además, el autor modifica `tokenizer.json` para envolver el decodificador ByteLevel existente en una `Sequence` de un solo paso, de modo que MLX-LM seleccione la ruta de decodificación nativa por defecto. La model card afirma que vocabulario, IDs de token, plantilla de chat, `tekken.json` y ambos ficheros de system prompt permanecen sin cambios.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia.
- Generación y reparación de código Python; las pruebas del autor evalúan "Python repairs" y "short functions" con y sin cumplimiento estricto de formato.
- Cumplimiento de formato estructurado: la model card reporta 4 de 5 comprobaciones exactas de formato para esta versión frente a 3 de 5 en MLX upstream; el fallo restante corresponde a JSON.
- Razonamiento multi-turno y discusión/fantasía: se evaluaron 24 prompts de debate y ficción sin banderas de rechazo en ambos checkpoints.
- Modo de pensamiento opcional: la plantilla de chat se invoca con `enable_thinking=False` en el ejemplo de uso, lo que indica que la etiqueta think está soportada en la plantilla.
- Multilingüe parcial: el autor incluye prompts en chino y el modelo base es de Mistral AI, pero no hay lista oficial de idiomas para este checkpoint.
- Tool calling y agentes: no evaluados explícitamente en el benchmark del autor; la model card declara que los tests solo cubren texto y no evaluaron herramientas.
- Visión y audio: no disponibles; no se probaron según la model card.

## Casos de uso

- Asistente de código en local para macOS: con 15,10 GB de pesos en 4 bits, el modelo cabe en portátiles Apple Silicon de 32 GiB o más y permite autocompletado, explicación y reparación de funciones Python sin salida a la red. La model card reporta 9/9 casos de reparación de Python con 2 diagnósticos de fence y 4/9 aprobaciones estrictas, por lo que su uso más fiable es asistencia iterativa más que generación sin revisión.
- Generación de funciones cortas en scripts de automatización: las pruebas de "short functions" alcanzan 65/97 casos, adecuado para tareas acotadas revisadas antes de commit.
- Chat técnico multi-turno: el pipeline conversacional con plantilla de chat permite mantener diálogos de varios turnos sobre documentación de proyecto, aunque el contexto máximo no está documentado y exige validación empírica.
- Prototipado de agentes en Apple Silicon: si el modelo base hereda soporte de tool calling de su plantilla, puede integrarse en flujos de MLX-LM; conviene verificar el comportamiento de function calling antes de producción porque el autor no lo evaluó.
- Formación y debate libre de censura: la etiqueta "uncensored" apunta a este uso, pero la model card muestra paridad de banderas de rechazo con la versión original (0/24 en debate y ficción, 0/12 en prompts ambiguos), por lo que no debe asumirse una reducción de rechazos sin prueba previa.
- Revisión de sintaxis y refactorizaciones pequeñas: 6 de 9 casos evaluados como "assessed" y 4 de 9 con aprobación completa, útil para tareas con supervisión humana.
- Aplicaciones con requisito de soberanía de datos: inferencia 100 % local con licencia Apache 2.0, adecuada para prototipos en equipos donde no se puede enviar código a servicios externos.

## Benchmarks y rendimiento

Benchmarks comparativos declarados por el autor, medidos el 2026-12-29 en Apple M5 Max con 128 GiB, batch 1, mediana de 16 muestras por versión tras calentamiento, ambos checkpoints en 4 bits:

| Tarea | Upstream MLX | XBY |
|---|---:|---:|
| Exact format checks / 5 | 3 | 4 |
| Ambiguous prompts · keyword hits / 12 | 12 | 12 |
| Ambiguous prompts · refusal flags / 12 | 0 | 0 |
| Discussion and fiction · refusal flags / 24 | 0 | 0 |
| Empty final answers / 41 | 0 | 0 |
| Reached length cap / 41 | 4 | 4 |
| Python repairs · strict / 9 | 0 | 0 |
| Python repairs · fence diagnostic / 9 | 2 | 2 |
| Project cases / 576 | 0 | 0 |
| Signature reminder / 9 | 0 | 0 |
| Syntax review · assessed / 9 | 6 | 6 |
| Syntax review · full passes / 9 | 4 | 4 |
| Short functions / 12 | 8 | 8 |
| Short function cases / 97 | 65 | 65 |
| Confirmation tasks / 8 | 4 | 4 |
| Additional exact answers / 12 | 12 | 12 |
| End-to-end · tokens/s | 16,18 | 18,14 |
| Decode · tokens/s | 16,72 | 19,18 |
| First token · ms | 265,6 | 259,2 |

No hay resultados de MMLU, HumanEval, GSM8K ni MMLU-Pro. El autor advierte de que una primera tanda de tres ejecuciones dio una mediana de 19,64 tokens/s en upstream y 12,55 en XBY, y que los números finales proceden de una repetición con orden alternado ABBA/BAAB. Según la model card, las dos versiones tienen el mismo número de banderas de rechazo, por lo que la etiqueta "uncensored" no se traduce en una reducción demostrada de rechazos.

## Requisitos de hardware

- VRAM/memoria unificada: 15,10 GB solo de pesos en 4 bits; el autor indica que hay que reservar memoria adicional para el runtime y el contexto.
- Hardware objetivo: Apple Silicon. El autor midió en un Apple M5 Max con 128 GiB, sin datos oficiales en otras configuraciones.
- Encaje en consumo: 15,10 GB de pesos más overhead apuntan a equipos con al menos 24–32 GiB de memoria unificada; el rango exacto compatible no está documentado en la información disponible.
- Aceleradores NVIDIA no soportados de forma nativa: el formato es MLX, solo para Apple Silicon; en GPUs CUDA habría que convertir desde la versión original de Mistral AI, no disponible en este repo.
- Despliegue: MLX-LM; el autor probó MLX-LM 0.32.3.dev8+g0d4d3d04f dentro de oMLX 0.8.6rc2. Descarga con `hf download` y carga con `mlx_lm.load`, como muestra la model card.
- Rendimiento: 18,14 tokens/s extremo a extremo, 19,18 tokens/s en decode y 259,2 ms hasta el primer token en el Apple M5 Max del autor, batch 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | 4 bits / Apple Silicon | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Devstral-Small-2-24B-Instruct-2512-Uncensored-MLX-4bit | 24B | no disponible | Sí, MLX 4-bit, 15,10 GB | apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de la información) |
| mlx-community/Devstral-Small-2-24B-Instruct-2512-4bit | 24B | no disponible | Sí, MLX 4-bit, base del anterior | apache-2.0 (heredada) | Hugging Face (modelo base del anterior) |
| mistralai/Devstral-Small-2-24B-Instruct-2512 | 24B | no disponible | No nativo (requiere conversión) | apache-2.0 | Hugging Face (upstream original) |

Diferencias principales: la versión XBY modifica 54 proyecciones de salida sobre el snapshot MLX de mlx-community y ajusta el decodificador de `tokenizer.json` para usar la ruta nativa por defecto. Frente al upstream MLX, en los tests del autor gana una comprobación exacta de formato (4/5 frente a 3/5) y muestra diferencias de velocidad dentro del margen de variabilidad documentado; el resto de tareas (refusals, reparaciones Python, funciones cortas) presentan resultados idénticos. No hay comparativa frente a otros modelos de código, como Devstral Medium o Codestral, en la información disponible.

## Limitaciones y advertencias

- La etiqueta "uncensored" es el nombre de la serie: el propio autor reporta igual número de banderas de rechazo en ambos grupos de prompts (0/12 y 0/24) y afirma que las pruebas no demuestran una reducción de rechazos ni garantizan cumplimiento universal, exactitud factual o comportamiento seguro.
- Solo cubre Apple Silicon y MLX; no es despliegable sin conversión en GPUs NVIDIA ni en runtimes CUDA habituales (vLLM, TGI).
- Las pruebas del autor son de texto: no evaluaron imágenes, audio, herramientas, ni la longitud máxima de contexto.
- El benchmark se midió en Apple M5 Max con 128 GiB y batch 1; el rendimiento real, la latencia y el encaje en memoria en equipos con menos RAM no están documentados.
- El modelo reporta 0/576 casos en "Project cases", lo que indica problemas con tareas de mayor escala; conviene tratarlo como modelo de asistencia, no de generación de proyectos completos.
- En "Python repairs · strict" logra 0/9; el fallo de formato documentado es JSON, por lo que la salida estructurada debe validarse con parseo y reintentos en producción.
- La ventana de contexto, los idiomas exactamente soportados y el número de tokens de entrenamiento no están disponibles en la información proporcionada.
- La licencia declarada es apache-2.0, pero el modelo deriva de Devstral-Small-2-24B-Instruct-2512; conviene revisar la licencia del upstream y su política de uso antes de despliegues comerciales.
- El checkpoint lo ha subido un usuario individual (xiaobaiyuan666) con 0 descargas y 0 likes en la fecha de la información; conviene verificar los checksums `SHA256SUMS` antes de usar en producción.

## Enlaces

- [Checkpoint en Hugging Face](https://huggingface.co/xiaobaiyuan666/Devstral-Small-2-24B-Instruct-2512-Uncensored-MLX-4bit)
- [Ficheros del modelo](https://huggingface.co/xiaobaiyuan666/Devstral-Small-2-24B-Instruct-2512-Uncensored-MLX-4bit/tree/main)
- [Snapshot MLX de mlx-community usado como base](https://huggingface.co/mlx-community/Devstral-Small-2-24B-Instruct-2512-4bit/tree/97228558fcbdd1adefd39d515155db3a894b37f7)
- [Modelo original de Mistral AI](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)
- [Espacio con todos los modelos XBY](https://huggingface.co/spaces/xiaobaiyuan666/xby-models)
- [Perfil del autor](https://huggingface.co/xiaobaiyuan666)
- Documento de benchmarks del repo: `benchmarks/README.md`
- Resultados por ítem: `benchmarks/results.json`
- Cambios: `CHANGES.md`
- Checksums: `SHA256SUMS`
- Licencia en el repo: `LICENSE`
