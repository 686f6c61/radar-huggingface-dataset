# tablinum/Moon-Beam-8B-A1B-MLX

## Resumen

Moon-Beam 1 · 8B-A1B · MLX mixed-bit es una cuantizacion en formato MLX del modelo tablinum/Moon-Beam-8B-A1B, una mezcla de expertos (MoE) de 8.000 millones de parametros totales y aproximadamente 1.000 millones activos por token, desarrollada por tablinum y orientada a Macs con Apple silicon. La arquitectura declarada en las etiquetas es `bailing_hybrid`, con ventana de contexto de 131.072 tokens y soporte de modo de razonamiento (etiquetas think) y de tool calling.

El modelo esta entrenado especificamente para responder a partir de pasajes recuperados de una biblioteca consultable que se inyecta en cada peticion mediante la herramienta `terrabeam`. Segun la model card, con la biblioteca abierta respondio 601 de 1.000 preguntas de SimpleQA, frente a 30 con la biblioteca cerrada, lo que ilustra que su rendimiento depende criticamente del pipeline de recuperacion y no solo de los pesos.

La relevancia de esta ficha concreta reside en el empaquetado: un unico fichero de 4,92 GB (repo de 4,9 GB) que almacena los expertos en 4 bits y el resto de capas en 8 bits, con licencia MIT y libreria `mlx`. Es la variante indicada para desarrolladores que ya trabajan con el ecosistema MLX en Apple silicon; para el resto de plataformas el autor remite a la build GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (etiqueta `bailing_hybrid`), transformer con mezcla de expertos |
| Parametros totales | 8B (8.000 millones, segun nomenclatura del autor) |
| Parametros activos | ~1B por token (nomenclatura A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Mixed-bit: expertos en 4 bits, resto de capas en 8 bits (repo etiquetado `4-bit`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors para MLX, fichero unico de 4,92 GB (repo de 4,9 GB) |
| Modelo base | tablinum/Moon-Beam-8B-A1B |
| Libreria de inferencia | mlx-lm >= 0.32 |
| Repo creado / actualizado | 2026-11-05 / 2026-12-30 |
| Descargas / likes | 140 / 0 |

## Arquitectura y entrenamiento

La model card identifica el modelo como una mezcla de expertos con 8B de parametros totales y unos 1B activos por token, con una ventana de contexto de 131.072 tokens. La etiqueta de arquitectura `bailing_hybrid` sugiere una topologia hibrida, aunque la informacion disponible no detalla la composicion exacta de capas, el numero de expertos, el mecanismo de enrutamiento ni la dimension de atencion. El modelo esta entrenado para "responder a partir de pasajes que le entrega una biblioteca consultable", es decir, con un contrato de uso orientado a generacion aumentada por recuperacion (RAG) y no a conocimiento parametrico puro.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras fases de alineamiento. El autor mantiene un dataset asociado, `tablinum/tablinum-3`, que contiene la biblioteca y scripts de evaluacion, con una biblioteca por defecto de 6,6 GB y un pack opcional de Wikipedia en ingles de 33,6 GB.

Respecto a la cuantizacion, la build MLX es mixta: expertos en 4 bits, resto en 8 bits. El autor publica una comparativa de fidelidad frente al modelo BF16 completo en cuanto a coincidencia del siguiente token: MLX 8-bit alcanza 99,20 % en chat/codigo/matematicas y 97,40 % en WikiText; Q8_0, 99,18 % y 97,20 %; Q6_K, 98,92 % y 96,74 %; Q4_K_M, 97,65 % y 92,74 %; y esta build MLX mixed-bit, 96,75 % y 90,92 %. Es decir, esta variante es la menos fiel de las cinco comparadas en WikiText, un dato relevante para tareas sensibles a la perplejidad.

## Capacidades

- Generacion de texto conversacional en ingles con ventana de 131.072 tokens.
- Modo de razonamiento activado por defecto (etiquetas think en la plantilla de chat), desactivable por peticion o por lanzamiento.
- Tool calling y function calling, con uso explicito de la herramienta de biblioteca (`--library-tool` en el proxy terrabeam).
- Flujos de agentes y razonamiento multi-paso, segun las etiquetas `tool-calling`, `moe` y `thinking` del repo.
- Respuesta aumentada por recuperacion: el modelo espera pasajes inyectados por un sistema externo y esta ajustado para citar y responder a partir de ellos.
- Memoria de largo plazo mediante la opcion `--memory long-term` del proxy terrabeam.
- Inferencia nativa en Apple silicon via MLX, con servidor compatible OpenAI en `http://127.0.0.1:8000/v1`.
- No se declaran capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Asistente documental en local sobre Mac Apple silicon: desplegando `mlx_lm.server` detras del proxy `terrabeam` con la biblioteca por defecto de 6,6 GB, el modelo responde preguntas sobre el corpus indexado con citas a pasajes, aprovechando los 131.072 tokens de contexto para sostener los fragmentos recuperados.
- Preguntas factuales con trazabilidad: el salto de 30 a 601 aciertos en 1.000 preguntas de SimpleQA con la biblioteca abierta lo hace adecuado para tareas donde la respuesta debe estar anclada a una fuente recuperable y no al conocimiento parametrico.
- Consulta de tablas internas de negocio: con la evaluacion EngramBench (503 preguntas sobre las tablas de la propia biblioteca), que sube de 12,1 % a 86,5 % con recuperacion, el modelo encaja en escenarios de preguntas sobre catalogos, inventarios o registros estructurados expuestos como biblioteca.
- Agentes con acceso a herramientas: el soporte de tool calling permite encadenar la busqueda en biblioteca con otras funciones dentro de un bucle de agente; el proxy admite mantener el razonamiento (`--keep-reasoning`) para encadenar pasos.
- Integracion como backend compatible OpenAI: cualquier aplicacion escrita contra la API de OpenAI puede apuntar a `http://127.0.0.1:8090/v1` con el nombre de modelo `tablinum/Moon-Beam-8B-A1B-MLX`, evitando reescribir clientes.
- Uso local con requisitos de soberania de datos: al ejecutarse integramente en el Mac del usuario, el corpus y las consultas no salen del equipo, algo relevante para documentacion interna o datos personales.
- Evaluacion comparada de cuantizaciones: para investigadores que midan el impacto de la cuantizacion en un MoE hibrido, el autor ofrece curvas de fidelidad frente a BF16 y builds alternativas (Q8_0, Q6_K, Q4_K_M) en el mismo repositorio base.

## Benchmarks y rendimiento

| Evaluacion | Sin biblioteca | Con biblioteca | Notas |
|---|---|---|---|
| SimpleQA (1.000 preguntas, ingles) | 30 aciertos | 601 aciertos | Busqueda sobre Wikipedia en ingles; el pack Wikipedia (33,6 GB) no esta incluido en la biblioteca por defecto |
| EngramBench (503 preguntas sobre tablas de la biblioteca) | 12,1 % | 86,5 % | Preguntas sobre las propias tablas del corpus |
| AA-Omniscience (200 preguntas dificiles) | 10,5 % | 28,0 % | Resultados con razonamiento desactivado publicados en la model card de la build GGUF |

| Fidelidad de decodificacion frente a BF16 | Chat, codigo y matematicas | WikiText |
|---|---|---|
| MLX 8-bit | 99,20 % | 97,40 % |
| Q8_0 | 99,18 % | 97,20 % |
| Q6_K | 98,92 % | 96,74 % |
| Q4_K_M | 97,65 % | 92,74 % |
| MLX mixed-bit (esta build) | 96,75 % | 90,92 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otras baterias estandar para este modelo.

## Requisitos de hardware

- Requiere un Mac con Apple silicon; la libreria `mlx-lm` no ofrece despliegue en CUDA, ROCm ni CPU x86.
- Tamanos de fichero: 4,92 GB para esta build MLX mixed-bit; la build 8-bit MLX y las GGUF (Q8_0, Q6_K, Q4_K_M) tienen tamanos distintos no detallados en la informacion proporcionada.
- La memoria unificada debe cubrir, ademas de los pesos, la cache KV para un contexto de hasta 131.072 tokens y, en uso con recuperacion, la biblioteca por defecto de 6,6 GB (o 33,6 GB si se activa `--pack wiki`). No se especifica el consumo exacto de memoria unificada.
- No se proporcionan datos de VRAM para aceleradores dedicados ni recomendaciones de GPU A100, H100 o RTX 4090, porque el modelo es exclusivo de MLX.
- Opciones de despliegue: `mlx_lm.generate` para inferencia puntual, `mlx_lm.server` como servidor estilo OpenAI, y el proxy `terrabeam` delante para la biblioteca, el tool de busqueda y la memoria de largo plazo.
- Ajustes obligatorios de muestreo segun el autor: temperatura 1,0, top-p 0,95, top-k 20 y `--max-tokens 32768`; sin ellos mlx-lm aplica decodificacion greedy, que puede derivar en bucles de repeticion, y trunca a 100 tokens en `generate` o 512 en `server`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y plataforma | Rendimiento publicado |
|---|---|---|---|---|---|
| Moon-Beam 1 · 8B-A1B · MLX mixed-bit (esta ficha) | 8B totales, ~1B activos | 131.072 tokens | MIT | MLX, safetensors, 4,92 GB, Apple silicon | SimpleQA 601/1000 con biblioteca, 30/1000 sin ella; EngramBench 86,5 % con biblioteca |
| Moon-Beam 1 · 8B-A1B (pesos completos BF16) | 8B totales, ~1B activos | 131.072 tokens | MIT | safetensors BF16 | Referencia de fidelidad; mismo contrato de biblioteca |
| Moon-Beam 1 · 8B-A1B · GGUF (Q8_0, Q6_K, Q4_K_M) | 8B totales, ~1B activos | 131.072 tokens | MIT | GGUF, ejecutable en Mac con llama.cpp | Fidelidad 97,65 %–99,18 % en chat/codigo/matematicas |
| Moon-Beam 1.5 · 8B-A1B (Preview) | 8B totales, ~1B activos | No disponible | No detallada en la informacion proporcionada | MLX y GGUF | Derivado de este checkpoint, con razonamiento un 31 % mas corto y mejoras en `RalphLoop` y en los GGUF `Lite-Beam v3` de 1 bit |

No se dispone en la informacion proporcionada de comparaciones con modelos MoE de terceros de tamano equivalente.

## Limitaciones y advertencias

- El rendimiento depende en gran medida de la recuperacion: la diferencia entre 30 y 601 aciertos en SimpleQA implica que, sin biblioteca correctamente indexada, el conocimiento parametrico del modelo es muy bajo.
- Esta build MLX mixed-bit es la menos fiel al BF16 de las cinco comparadas por el autor (90,92 % de coincidencia en WikiText frente a 97,40 % de MLX 8-bit); para tareas de generacion larga o sensible a la perplejidad conviene evaluar una cuantizacion superior.
- Solo ingles: el campo `language` del repo y el dataset de evaluacion se limitan a `en`.
- Riesgo de alucinacion elevado fuera del regimen de recuperacion, segun los propios resultados de SimpleQA y AA-Omniscience sin biblioteca (10,5 % en las 200 preguntas dificiles).
- La decodificacion greedy provoca bucles de repeticion; es obligatorio fijar temperatura y muestreo, y elevar el limite de tokens por encima de los valores por defecto de mlx-lm.
- El modo de razonamiento esta activado por defecto, lo que incrementa el consumo de tokens y la latencia; debe desactivarse explicitamente con `--chat-template-args '{"enable_thinking":false}'` o `chat_template_kwargs` en la peticion.
- La biblioteca por defecto no incluye Wikipedia en ingles; activarla supone una descarga adicional de 33,6 GB.
- Existe una version 1.5 Preview que el autor recomienda sobre este checkpoint, con razonamiento mas corto y correcciones en las builds GGUF de 1 bit.
- Aunque la licencia es MIT, el uso en produccion queda condicionado a la disponibilidad de Apple silicon como hardware de inferencia.
- El conteo de parametros del repo figura como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Dependencia de herramientas externas para el flujo principal: el proxy `terrabeam` se instala mediante un script `curl | sh` remoto y no forma parte del repositorio del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Resultados de evaluacion: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Version 1.5 Preview (MLX): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- Formatos de la version 1.5: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Biblioteca y scripts de evaluacion: https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluacion de Engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Instalador del proxy terrabeam: https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.sh
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
