# TernaryNet/T-NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

T-NemoChonk-Flash-422B-A24B-Preview-GGUF es una version cuantizada en formato GGUF del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview de Mistral, publicada por TernaryNet el 23 de diciembre de 2026. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 422.395.253.291 parametros totales y 24.000 millones de parametros activos, disenado para tareas de razonamiento, codigo, matematicas y seguimiento de instrucciones con respuestas de hasta 131.072 tokens.

La aportacion principal de esta version es su esquema de cuantizacion ternaria: el 87,3 % de los pesos se almacena en valores ternarios y los expertos enrutados se guardan en formatos empaquetados exactos de tres y nueve niveles. El resultado ocupa 105,2 GB (1,99 bits por peso), un tamano practicamente identico al del archivo IQ1_M de Xylolabs (104,6 GB), pero con una media de 92,9 puntos en seis benchmarks frente a 79,2 de IQ1_M, y a solo 1,1 puntos de la version original de Mistral (94,4). Es relevante porque demuestra que la cuantizacion ternaria de un MoE de 422.000 millones de parametros puede acercarse a la precision del modelo original con la mitad del peso de descarga y sobre dos GPU en lugar de cuatro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) basada en transformer |
| Parametros totales | 422.395.253.291 |
| Parametros activos | 24.000 millones (A24B) |
| Longitud de contexto | Hasta 131.072 tokens de respuesta por peticion |
| Tipos de cuantizacion | Ternaria (~1,99 bits por peso, 87,3 % de pesos ternarios; expertos enrutados en 3 y 9 niveles) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE sparse de Mistral con 422.395 millones de parametros totales y 24.000 millones activos por token, lo que le permite mantener un coste de computo por token comparable al de un modelo denso de 24B mientras escala la capacidad total. Esta version GGUF no es un entrenamiento nuevo: es una recompresion post-entrenamiento de los pesos publicados por Mistral. El 87,3 % de los pesos son ternarios y los expertos enrutados se almacenan en formatos empaquetados exactos de tres niveles y nueve niveles, de modo que su decodificacion no pierde informacion frente al formato empaquetado original. La inferencia se ejecuta mediante un fork propio de llama.cpp, TernaryNet/llama.cpp (release `t-nemochonk-v1.0-ce0c72e`), con kernels especificos para los pesos ternarios.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF, DPO u otros) del modelo original. La model card indica que el repositorio original de Mistral (258,3 GB, expertos enrutados a 4 bits) incluye tambien un codificador de vision y una capa de borrador para decodificacion especulativa, ninguno de los cuales esta presente en este archivo GGUF. La evaluacion se realizo con el modo de razonamiento activado en su nivel alto por defecto, temperatura 1,0 y el resto de muestreadores desactivados (top-p 1,0, top-k 0, min-p 0).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline declarado en el Hub: conversational).
- Razonamiento matematico avanzado en competicion: AIME 2025 con 98,8 % y HMMT febrero 2026 con 96,8 %.
- Razonamiento cientifico general: GPQA Diamond con 90,7 %.
- Generacion y resolucion de codigo: LiveCodeBench v6 con 89,9 %.
- Seguimiento de instrucciones estricto: IFEval (prompt-level strict) con 93,3 %.
- Conocimiento general y multidisciplinar: MMLU-Pro con 88,1 % en un subconjunto fijo de 1.203 preguntas.
- Modo de razonamiento ampliado con respuestas de hasta 131.072 tokens (etiquetas think gestionadas por la plantilla de chat).
- Compatible con endpoints (tag `endpoints_compatible`) y con llama-server.
- Capacidades de vision, audio y decodificacion especulativa: no disponibles en este archivo (existen en los pesos originales de Mistral pero no se han incluido aqui).

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas de nivel competicion (AIME, HMMT) con trazas de razonamiento largas de hasta 131.072 tokens, lo que permite usar su modo de razonamiento intensivo en tutorizacion matematicista o generacion de soluciones paso a paso con verificacion.
- Generacion de codigo en produccion: con 89,9 % en LiveCodeBench v6 y licencia abierta de pesos, puede integrarse en pipelines de revision de codigo o generacion de parches ejecutados sobre llama-server, reduciendo a dos GPU RTX PRO 6000 el coste frente a las cuatro H100 que necesita el modelo original.
- Evaluacion cientifica automatizada: sus 90,7 % en GPQA Diamond lo hacen adecuado para responder preguntas de posgrado en fisica, quimica y biologia en paneles de evaluacion o como modelo de referencia en investigacion academica.
- Agentes y seguimiento de instrucciones: el 93,3 % en IFEval estricto permite usarlo como modelo de orquestacion en flujos donde se exigen formatos de salida precisos (JSON, plantillas, restricciones de longitud) y conversaciones multi-turno.
- Investigacion en tecnicas de cuantizacion: es un caso de estudio reproducible sobre cuantizacion ternaria de MoE a casi 2 bits por peso, con harness, prompts y semillas publicados, util para comparar esquemas de compresion (IQ1_M frente a ternario) en igualdad de condiciones.
- Despliegue on-premise de gran modelo: al pesar 105,2 GB y caber en dos GPU RTX PRO 6000 con 68 tokens/s de decodificacion monostream, permite ofrecer un modelo de 422B en entornos con hardware de servidor NVIDIA Blackwell sin acceso a clusters de H100.
- Procesamiento de contextos largos: las respuestas de hasta 131.072 tokens, con solo un 0,5 % de respuestas inacabadas en GPQA y un 0,4 % en LiveCodeBench, lo habilitan para tareas de analisis de documentos extensos siempre que se gestione el presupuesto de generacion.

## Benchmarks y rendimiento

Resultados en porcentaje de acierto, con el mismo harness, prompts y semillas para los tres archivos. Las diferencias frente a IQ1_M y frente al original se calculan emparejando pregunta y muestra; entre parentesis, el error estandar agrupado por pregunta.

| Benchmark | Muestras | T-NemoChonk-Flash | IQ1_M | Diferencia vs IQ1_M | Original | Diferencia vs original |
|---|---|---|---|---|---|---|
| AIME 2025 | 16 | 98,8 | 85,6 | +13,1 (5,1) | 100,0 | 0,0 (ambos 100 %) |
| HMMT febrero 2026 | 16 | 96,8 | 80,5 | +16,3 (4,9) | 100,0 | -3,0 (3,0) |
| GPQA Diamond | 4 | 90,7 | 59,0 | +31,7 (2,9) | 92,9 | -2,5 (1,8) |
| LiveCodeBench v6 | 4 | 89,9 | 81,0 | +8,9 (2,0) | 90,3 | +0,6 (1,7) |
| IFEval (prompt-level strict) | 1 | 93,3 | 91,5 | +1,8 (1,0) | 93,3 | 0,0 (1,0) |
| MMLU-Pro (subconjunto de 1.203) | 1 | 88,1 | 77,3 | +10,8 (1,1) | 89,6 | -1,5 (0,7) |
| Media de los 6 | | 92,9 | 79,2 | +13,8 (1,3) | 94,4 | -1,1 (0,7) |

| Tasa de respuestas inacabadas a 131.072 tokens (%) | AIME 2025 | HMMT | GPQA | LiveCodeBench | IFEval | MMLU-Pro |
|---|---|---|---|---|---|---|
| T-NemoChonk-Flash | 0,0 | 0,0 | 0,5 | 0,4 | 0,0 | 0,0 |
| IQ1_M | 1,5 | 5,3 | 1,4 | 5,9 | 2,0 | 0,4 |

Notas sobre el protocolo: el original de Mistral se evaluo con una sola muestra por pregunta (2.180 respuestas) sobre vLLM y 4 x H100; esta version e IQ1_M se evaluaron sobre llama-server con 2 x RTX PRO 6000 Blackwell Server Edition. Una pregunta de GPQA no se envio a ninguno de los dos GGUF porque su prompt ocupa un token mas con el tokenizador de llama.cpp (150 frente a 149) y el harness rechaza prompts divergentes; sus 4 respuestas cuentan como fallo en ambos. La ventaja media de +13,8 (1,3) frente a IQ1_M tiene un intervalo del 95 % de 11,1 a 16,4. Frente al original, solo la diferencia de MMLU-Pro (-1,5) supera dos errores estandar; la media de diferencias emparejadas (-1,1) tiene un intervalo del 95 % de -2,4 a +0,3.

## Requisitos de hardware

- VRAM estimada para inferencia: 105,2 GB de pesos (1,99 bits por peso) mas cache KV en F16, que debe añadirse segun longitud de contexto y numero de peticiones concurrentes; no se publica la cifra exacta de VRAM total.
- GPU recomendadas: 2 x NVIDIA RTX PRO 6000 Blackwell Server Edition por servidor (configuracion usada y medida en los benchmarks). Como referencia, el modelo original de 258,3 GB se ejecuta en 4 x NVIDIA H100 con vLLM.
- Consumer GPU: no disponible; el peso de 105,2 GB no cabe en una GPU de consumo estandar, y no se documenta su ejecucion en una.
- Opciones de despliegue: llama-server y llama.cpp mediante el fork TernaryNet/llama.cpp (release `t-nemochonk-v1.0-ce0c72e`, commit `6c80e60c2`). No hay soporte documentado para vLLM, TGI ni Ollama.
- Rendimiento medido: 68 tokens/s de decodificacion con una sola peticion (llama-batched-bench, 2 x RTX PRO 6000), frente a 65 tokens/s de IQ1_M. El benchmark uso prompt de 512 tokens, 256 tokens generados, 1/4/16/32 peticiones simultaneas, capas repartidas entre ambas tarjetas, flash attention en modo auto y cache KV en F16; todas las operaciones de computo se ejecutaron en GPU salvo la busqueda de embeddings. El rendimiento con 4, 16 y 32 peticiones concurrentes no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y tamano | Media 6 benchmarks | Contexto de respuesta | Servidor | Hardware de referencia | Licencia |
|---|---|---|---|---|---|---|---|
| T-NemoChonk-Flash-422B | 422,4B totales / 24B activos | GGUF ternario, 105,17 GB (1,99 bits/peso) | 92,9 | 131.072 tokens | llama-server | 2 x RTX PRO 6000 | mistral-5-ecosystem-open-weight-license |
| IQ1_M de Xylolabs | mismo modelo base | GGUF IQ1_M, 104,62 GB | 79,2 | 131.072 tokens | llama-server | 2 x RTX PRO 6000 | misma licencia del base |
| NemoChonk-Flash-422B original (Mistral) | 422,4B totales / 24B activos | safetensors, 258,3 GB, expertos a 4 bits, incluye vision y capa draft | 94,4 | 131.072 tokens | vLLM | 4 x H100 | mistral-5-ecosystem-open-weight-license |

No se han identificado en la informacion disponible otros modelos de la misma categoria (MoE ternario de ~400B) con los que comparar.

## Limitaciones y advertencias

- Licencia: mistral-5-ecosystem-open-weight-license (clasificada como "other" en el Hub); es necesario revisar LICENSE.md antes de cualquier uso comercial, ya que las condiciones no se detallan en la model card.
- Idiomas soportados: no disponibles; la model card no documenta cobertura multilingue, por lo que no debe asumirse.
- Vision y decodificacion especulativa: presentes en los pesos originales de 258,3 GB pero ausentes en este archivo; las aplicaciones multimodales no son posibles con esta version.
- Tokenizacion: llama.cpp produce prompts que pueden diferir en longitud respecto al tokenizador original (caso documentado de una pregunta con 150 frente a 149 tokens), lo que puede afectar a la comparabilidad de resultados y a la reproducibilidad exacta.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks miden exactitud, no veracidad factual en dominio abierto.
- Respuestas largas: entre el 0,4 % y el 0,5 % de las respuestas de GPQA y LiveCodeBench no terminaron a 131.072 tokens y se contabilizan como incorrectas.
- Rendimiento con concurrencia alta (32 peticiones) no detallado en la ficha, lo que complica dimensionar despliegues en produccion.
- Dependencia de un fork no estandar de llama.cpp: los pesos requieren TernaryNet/llama.cpp; su compatibilidad futura con buildsmainstream de llama.cpp o con vLLM no esta garantizada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/TernaryNet/T-NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face
- Fork de llama.cpp usado: TernaryNet/llama.cpp (release `t-nemochonk-v1.0-ce0c72e`, commit `6c80e60c2`)
- Referencia comparativa citada en la model card: archivo IQ1_M de Xylolabs (misma URL del modelo base, archivo IQ1_M)
