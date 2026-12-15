# ulanvamos/kumru-mini-tr-autocomplete-gguf

## Resumen

Kumru-Mini & WSP v3 Turkish Autocomplete es una familia de builds GGUF derivados del modelo base vngrs/Kumru-2B-Base (2,38 mil millones de parametros, 18 capas), desarrollada por el usuario ulanvamos y orientada especificamente a autocompletado de siguiente palabra en turco para uso en escritorio. El modelo resuelve el problema de ofrecer prediccion de texto de baja latencia y bajo consumo de VRAM en Windows 10/11 mediante una aplicacion nativa en Rust (tr-autocomplete) que integra morfologia turca de nivel 1 en menos de 1 ms y un sistema de Auto-RAG personal con Bilge-embedding-1B.

La propuesta tecnica combina tres tecnicas: calibracion con matrices de importancia en turco (imatrix), weight-space programming (WSP v3) sobre cabezales MLP y de atencion sin retropropagacion, y poda de capas con destilacion KL para la variante Mini-15L. El resultado son tres ficheros GGUF cuantizados (Q4_K_M, IQ4_XS) que van desde 1,05 GB hasta 1,36 GB en disco y entre 1.189 MiB y 1.501 MiB de VRAM, lo que permite ejecutarlos en GPU consumer como una RTX 4050.

Es relevante ahora porque demuestra que es posible especializar un modelo de 2B para una tarea concreta (autocompletado turco con code-switching TR+EN) mediante tecnicas de compresion y ajuste sin entrenamiento completo, manteniendo o mejorando metricas Top-1 frente al modelo base. La licencia Apache-2.0 facilita su uso comercial e integracion en herramientas de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base vngrs/Kumru-2B-Base), con variantes WSP v3 (18 capas) y Mini-15L (15 capas tras poda) |
| Parametros totales | 2.375.138.304 (2,38B) en los builds WSP v3; 2,03B en el build Mini-15L |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso con llama-server emplea `-c 512`) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS (calibradas con imatrix en turco); los builds Q8_0 y LoRA se distribuyen en otro repositorio |
| Idiomas soportados | tr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de vngrs/Kumru-2B-Base, un transformer decoder-only de 18 capas y 2,38B de parametros. Sobre esa base se aplican dos procedimientos distintos segun el fichero. Los builds WSP v3 emplean weight-space programming sobre cabezales MLP y de atencion, un ajuste en el espacio de pesos sin retropropagacion (zero-backprop) que mejora la prediccion de siguiente token sin reentrenar el modelo completo. Los builds Mini-15L aplican poda de tres capas concretas (L4, L11 y L14), reduciendo el modelo a 15 capas y 2,03B de parametros, seguida de destilacion KL para recuperar capacidad.

Todas las cuantizaciones se calibran con una importance matrix (imatrix) especifica para turco, lo que permite cuantizar a Q4_K_M e IQ4_XS con menor perdida de calidad en la tarea objetivo. La evaluacion se realiza sobre un conjunto de 100 frases turcas no vistas, repartidas en cuatro dominios: chat, correo formal, tecnologia TR+EN y general. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Prediccion de siguiente palabra (next-word prediction) en turco, con evaluacion especifica en cuatro dominios: chat, correo formal, tecnologia TR+EN y general.
- Autocompletado con code-switching turco-ingles en contextos tecnicos (terminos de programacion, siglas y vocabulario tecnico en ingles dentro de frases en turco).
- Integracion con un motor de morfologia turca de nivel 1 en menos de 1 ms dentro de la aplicacion tr-autocomplete, combinando reglas morfologicas con la prediccion neuronal.
- Soporte de Auto-RAG personal mediante Bilge-embedding-1B de TUBITAK BILGEM, segun la model card.
- Despliegue autonomo con llama.cpp / llama-server (endpoints compatibles).
- Capacidad conversacional declarada en los tags del Hub.
- Generacion de texto general en turco e ingles (heredada del modelo base Kumru-2B-Base).
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Autocompletado de escritorio en Windows 10/11: la aplicacion tr-autocomplete (Rust) carga los GGUF y ofrece prediccion de siguiente palabra en cualquier campo de texto del sistema, con latencia baja gracias a los 1,05-1,36 GB de pesos y el motor morfologico de nivel 1 en menos de 1 ms.
- Redaccion de correos formales en turco: la evaluacion del autor incluye 25 frases de correo formal y el modelo WSP v3 alcanza un Top-1 del 50,0% en el conjunto global, lo que lo hace adecuado para sugerencias de siguiente palabra en clientes de correo.
- Asistencia en chats turcos: los builds incorporan un dominio de chat especifico en la evaluacion; el modelo sugiere continuaciones en conversaciones informales en turco con un Top-3 del 69,0% en WSP v3.
- Programacion con comentarios y documentacion en turco: el dominio TR+EN Tech de la evaluacion y el Top-1 del 48% en Mini-15L para ese dominio permiten usarlo en editores de codigo para autocompletar comentarios y textos tecnicos mezclando turco e ingles.
- Despliegue en portatiles con GPU consumer: con 1.189 MiB de VRAM para Mini-15L IQ4_XS y 1.501 MiB para WSP v3 Q4_K_M, cabe en tarjetas como la RTX 4050 y en equipos con 2 GB de VRAM disponible.
- Servicio local de autocompletado via API: `llama-server` expone un endpoint compatible con OpenAI y permite integrar la prediccion en otras aplicaciones (editores, formularios web, herramientas internas) con `-c 512` y descarga completa en GPU (`-ngl 99`).
- Sistema de escritura asistida con memoria personal: la integracion con Auto-RAG (Bilge-embedding-1B) permite personalizar las sugerencias segun el contexto del usuario, segun la model card.

## Benchmarks y rendimiento

Evaluacion sobre 100 frases turcas no vistas (25 chat, 25 correo formal, 25 TR+EN tech, 25 general):

| Modelo | Parametros / capas | Top-1 | Top-3 | Top-5 | MRR | Bad Mass (Top-10) | Guard PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Kumru-2B-Base (baseline) | 2,38B / 18L | 44,0% | 62,0% | 67,0% | 0,524 | 0,030 | 24,00 |
| Kumru-2B + WSP v3 (zero-backprop) | 2,38B / 18L | 50,0% (+6,0) | 69,0% (+7,0) | 75,0% (+8,0) | 0,597 | 0,019 | 25,29 |
| Kumru-Mini-15L (poda + destilacion KL) | 2,03B / 15L | 47,0% (+3,0) | 64,0% (+2,0) | 73,0% (+6,0) | 0,570 | 0,018 | 26,32 |

Datos adicionales de la model card: Mini-15L alcanza un Top-1 del 48% en el dominio Tech; WSP v3 reduce el uso de VRAM un 39% frente a Q8_0 y presenta dequantizacion rapida. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - WSP v3 Q4_K_M (1,36 GB en disco): 1.501 MiB de VRAM.
  - WSP v3 IQ4_XS (1,22 GB en disco): aproximadamente 1.350 MiB de VRAM.
  - Mini-15L IQ4_XS (1,05 GB en disco): 1.189 MiB de VRAM.
- GPU recomendadas: el autor cita la RTX 4050 como referencia; por el rango de VRAM (1,2-1,5 GB) el modelo cabe en practicamente cualquier GPU consumer moderna (RTX 3050, RTX 4060, RTX 4090, etc.) y tambien en GPUs de datacenter como A100 o H100, aunque estas ultimas son sobredimensionadas para esta carga.
- Cabe en GPU consumer: si, con margen amplio; incluso en GPUs con 2 GB de VRAM libre.
- Opciones de despliegue: llama.cpp / llama-server (con `-ngl 99 -c 512`), la aplicacion nativa tr-autocomplete (Rust, Windows 10/11) y, segun los tags del Hub, endpoints compatibles. No se documentan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles de forma numerica; la model card menciona dequantizacion rapida en WSP v3 Q4_K_M y morfologia turca de nivel 1 en menos de 1 ms, pero no publica tokens por segundo ni latencia de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros / capas | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kumru-2B + WSP v3 Q4_K_M (este repo) | 2,38B / 18L | no disponible | Top-1 50,0%, Top-3 69,0% (100 frases turcas) | Apache-2.0 | GGUF en Hugging Face |
| Kumru-Mini-15L IQ4_XS (este repo) | 2,03B / 15L | no disponible | Top-1 47,0%, Top-3 64,0% | Apache-2.0 | GGUF en Hugging Face |
| vngrs/Kumru-2B-Base (modelo base) | 2,38B / 18L | no disponible | Top-1 44,0%, Top-3 62,0% | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de autocompletado turco de codigo abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de autocompletado turco en la informacion proporcionada; la comparativa se limita al modelo base y a las dos variantes derivadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado principalmente en turco e ingles, el rendimiento en otros idiomas sera previsiblemente bajo.
- Riesgo de alucinacion: el modelo esta orientado a prediccion de siguiente palabra, no a generacion factual; las sugerencias pueden ser gramaticalmente plausibles pero semanticamente incorrectas, con un Top-1 del 50,0% en el mejor build.
- Limitaciones de contexto o idioma: solo se declaran turco (tr) e ingles (en); la longitud de contexto no esta documentada y el ejemplo de uso emplea `-c 512`, lo que sugiere ventanas cortas en el caso de uso previsto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base vngrs/Kumru-2B-Base, que no aparece en la informacion proporcionada.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que carece de validacion de la comunidad; los benchmarks son autoinformados por el autor sobre 100 frases y no han sido replicados externamente. La variante Mini-15L tiene peor Guard PPL (26,32 frente a 25,29 de WSP v3), lo que puede traducirse en mayor probabilidad de sugerencias fuera de distribucion.
- La integracion principal (tr-autocomplete) es exclusiva de Windows 10/11 y esta escrita en Rust; el uso en Linux o macOS requeriria emplear llama-server directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ulanvamos/kumru-mini-tr-autocomplete-gguf
- Modelo base: https://huggingface.co/vngrs/Kumru-2B-Base
- Repositorio de builds Q8_0 y LoRA: https://huggingface.co/ulanvamos/kumru-2b-tr-autocomplete-gguf
- Aplicacion de escritorio tr-autocomplete: https://github.com/ulanvamos/tr-autocomplete
