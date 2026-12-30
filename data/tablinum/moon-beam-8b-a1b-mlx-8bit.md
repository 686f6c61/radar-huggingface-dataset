# tablinum/Moon-Beam-8B-A1B-MLX-8bit

## Resumen
Moon-Beam 1 · 8B-A1B · MLX 8-bit es una cuantizacion en 8 bits para Apple MLX del modelo base tablinum/Moon-Beam-8B-A1B, publicado por tablinum con licencia MIT. Se trata de un modelo de mezcla de expertos (MoE) de 8.000 millones de parametros totales y aproximadamente 1.000 millones activos por token, con una ventana de contexto de 131.072 tokens, disenado para responder a partir de pasajes recuperados de una biblioteca consultable.

La build MLX ocupa 8,87 GB (el repositorio pesa 8,9 GB) y esta pensada para Macs con Apple silicon, ejecutandose con mlx-lm (version 0.32 o superior). Frente a la build GGUF, es la mas fiel a los pesos completos en BF16 de las dos opciones MLX publicadas.

Su relevancia practica reside en el flujo de recuperacion asociado: con la biblioteca abierta mediante terrabeam, el modelo respondio 601 de 1.000 preguntas de SimpleQA, frente a 30 con la biblioteca cerrada. Tambien pasa de 12,1% a 86,5% en EngramBench y de 10,5% a 28,0% en AA-Omniscience.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mezcla de expertos (MoE), bailing_hybrid, codigo personalizado (custom_code) |
| Parametros totales | 8B (segun nombre del modelo) |
| Parametros activos | aproximadamente 1B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 8 bits (MLX); el repo incorpora pesos safetensors cuantizados |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); existe tambien build GGUF en otro repositorio |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE del tipo bailing_hybrid con codigo personalizado, de 8B parametros totales y aproximadamente 1B activos por token, lo que reduce el coste de inferencia por token respecto a un denso de 8B. La ventana de contexto alcanza los 131.072 tokens. Segun la model card, esta entrenado para responder a partir de pasajes que le entrega una biblioteca consultable, un enfoque de generacion aumentada por recuperacion (RAG) integrado en el propio entrenamiento.

La ficha del repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO: esos datos no estan disponibles. Si se documenta que el modelo soporta un modo de razonamiento (etiquetas think) activado por defecto y desactivable mediante el argumento de plantilla de chat `enable_thinking`. Esta cuantizacion MLX 8-bit reproduce la seleccion del siguiente token del modelo BF16 con un 99,20% de coincidencia en chat, codigo y matematicas, y un 97,40% en WikiText.

## Capacidades
- Generacion de texto conversacional en ingles con ventana de 131.072 tokens.
- Modo de razonamiento (etiquetas think) activado por defecto, desactivable por peticion o por plantilla.
- Tool calling / function calling, segun los tags del repositorio.
- Respuesta basada en pasajes recuperados (RAG): integracion con la biblioteca tablinum-3 y el proxy terrabeam mediante `--library-tool`.
- Memoria a largo plazo en el proxy terrabeam mediante la opcion `--memory long-term`.
- Capacidades de auto-verificacion y enjambre (swarm) mejoradas en la version posterior 1.5, no en esta build.
- Soporte de servidor con API compatible con OpenAI (`mlx_lm.server` en /v1).
- Multilingue: no disponible; la model card solo declara ingles.

## Casos de uso
- Preguntas y respuestas factuales sobre una base documental propia: con terrabeam como proxy y la biblioteca cargada, el modelo consulta los pasajes recuperados antes de responder, lo que segun el autor eleva SimpleQA de 30 a 601 aciertos sobre 1.000 preguntas.
- Asistente local en Mac con Apple silicon: la build ocupa 8,87 GB y se ejecuta con mlx-lm 0.32 o superior, por lo que puede servir en local sin GPU dedicada ni conexion externa.
- Integracion en una aplicacion con API estilo OpenAI: `mlx_lm.server` expone http://127.0.0.1:8000/v1, y el proxy terrabeam puede colocarse delante en el puerto 8090 con nombre de modelo tablinum/Moon-Beam-8B-A1B-MLX-8bit.
- Consulta sobre las tablas internas de la biblioteca (EngramBench): el modelo sube del 12,1% al 86,5% cuando la biblioteca esta abierta, lo que lo hace adecuado para interrogar catalogos y tablas estructuradas.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite introducir contratos, informes o transcripciones extensas en una sola pasada.
- Automatizacion con llamadas a herramientas: los tags tool-calling y la opcion `--library-tool` permiten conectar el modelo a funciones de busqueda o consulta dentro de un flujo multi-paso.
- Razonamiento con control de coste: el modo think se puede desactivar con `--chat-template-args '{"enable_thinking":false}'` o con `chat_template_kwargs` en cada peticion, para turnos donde no se necesita razonamiento extenso.

## Benchmarks y rendimiento

| Benchmark | Biblioteca cerrada | Biblioteca abierta | Notas |
|---|---|---|---|
| SimpleQA (1.000 preguntas) | 30 aciertos | 601 aciertos | Busqueda en la biblioteca tablinum-3; con `--pack wiki` se anade Wikipedia (33,6 GB) |
| EngramBench (503 preguntas) | 12,1% | 86,5% | Preguntas sobre las tablas de la propia biblioteca |
| AA-Omniscience (200 preguntas) | 10,5% | 28,0% | Preguntas dificiles |

| Fidelidad frente al BF16 | Coincidencia en chat, codigo y matematicas | Coincidencia en WikiText |
|---|---|---|
| MLX 8-bit (esta build) | 99,20% | 97,40% |
| Q8_0 | 99,18% | 97,20% |
| Q6_K | 98,92% | 96,74% |
| Q4_K_M | 97,65% | 92,74% |
| MLX mixed-bit | 96,75% | 90,92% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware
- Espacio en disco: 8,87 GB de pesos segun la model card; el repositorio pesa 8,9 GB.
- Ademas, la biblioteca por defecto de terrabeam descarga 6,6 GB en el primer arranque; el paquete opcional de Wikipedia ocupa 33,6 GB.
- Equipo: Mac con Apple silicon obligatoriamente, al ser una build MLX; no hay soporte declarado para CUDA ni ROCm en este repositorio.
- VRAM estimada: no disponible de forma explicita; la cifra publicada es el tamano de los pesos (8,87 GB), a la que hay que sumar el espacio de la cache KV para el contexto usado, hasta 131.072 tokens.
- GPU recomendadas: no disponible; la unica plataforma soportada indicada es Apple silicon.
- Despliegue: `mlx_lm.generate` y `mlx_lm.server` con mlx-lm >= 0.32; proxy opcional terrabeam 0.7.5 (instalacion mediante install.sh y arranque con `terrabeam proxy --upstream http://127.0.0.1:8000 --format tablinum --library-tool --keep-reasoning --memory long-term`).
- Ajustes obligatorios de muestreo y longitud: `--temp 1.0 --top-p 0.95 --top-k 20 --max-tokens 32768`. Sin ellos mlx-lm usa decodificacion voraz, que puede entrar en bucles de repeticion, y corta a 100 tokens en generate o 512 en server.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Plataforma |
|---|---|---|---|---|---|
| Moon-Beam-8B-A1B-MLX-8bit | 8B totales, ~1B activos | 131.072 | SimpleQA 601/1.000 con biblioteca, 30 sin ella; EngramBench 86,5%; AA-Omniscience 28,0% | MIT | Apple silicon (MLX) |
| tablinum/Moon-Beam-8B-A1B (pesos completos) | 8B totales, ~1B activos | 131.072 | Referencia BF16 frente a la cual se mide la fidelidad de la cuantizacion | MIT | Multiplataforma |
| Moon-Beam-8B-A1B-GGUF | 8B totales, ~1B activos | 131.072 | Mismas pruebas; Q8_0 Q6_K y Q4_K_M con fidelidad inferior a la build MLX 8-bit | MIT | Mac y otros entornos compatibles con GGUF |
| Moon-Beam 1.5 · 8B-A1B (Preview) MLX 8-bit | 8B totales, ~1B activos | no disponible | Razonamiento un 31% mas corto y mejoras en swarm y RalphLoop | no disponible | Apple silicon (MLX) |

## Limitaciones y advertencias
- Idioma: la model card solo declara ingles como idioma soportado; no hay garantia de calidad en castellano ni en otros idiomas.
- Dependencia de la biblioteca: sin terrabeam ni pasajes recuperados el rendimiento factual cae drasticamente (30 frente a 601 aciertos en SimpleQA).
- Ajustes de inferencia criticos: dejar los valores por defecto (voraz y 100 o 512 tokens) puede provocar bucles de repeticion y respuestas truncadas.
- Plataforma: build limitada a Apple silicon via MLX; si se necesita otro hardware debe usarse la build GGUF o los pesos completos.
- Modo de razonamientoactivado por defecto: consume mas tokens y latencia; conviene desactivarlo en aplicaciones sensibles al coste.
- Codigo personalizado: los repositorios incluyen `custom_code`, por lo que hay que confiar en la implementacion del autor para cargar la arquitectura.
- Licencia MIT: permite uso comercial, pero no se ofrece garantia ni soporte del autor, y los datos de entrenamiento y sesgos no estan documentados.
- Riesgo de alucinacion: aunque orientado a RAG, no hay publicados datos sobre tasas de alucinacion sin recuperacion; AA-Omniscience alcanza solo el 28,0% incluso con la biblioteca abierta.
- Build superada: el propio autor indica que existe Moon-Beam 1.5 como version mas reciente con razonamiento mas corto y correcciones en los cuantizados GGUF Lite-Beam v3.
- Descargas y adopcion bajas (85 descargas, 0 likes en el momento de la consulta): comunidad reducida y poca validacion independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX-8bit
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Resultados graduados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Version 1.5 (preview): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Formatos disponibles: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Biblioteca tablinum-3: https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluacion Engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Releases de terrabeam (0.7.5): https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
