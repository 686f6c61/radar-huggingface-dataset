# Xylolabs/Relic-Y2K-20B-Chat-GGUF

## Resumen

Relic-Y2K-20B-Chat-GGUF es la version cuantizada en formato GGUF de Relic-Y2K-20B-Chat, un modelo de lenguaje de 20.000 millones de parametros desarrollado por General Reasoning cuyo corte de conocimiento se situa el 31 de diciembre de 1999. La cuantizacion la publica Xylolabs en cuatro tamanos (Q8_0, Q5_K_M, Q4_K_M e IQ4_NL) generados con imatrix, pensados para su ejecucion con llama.cpp y llama-server. El modelo base es un transformer decoder-only denso de 50 capas con 131.072 tokens de contexto, ventana deslizante de 1.024 tokens en cuatro de cada cinco capas y GQA con 64 cabezas de consulta y 8 de clave-valor.

El interes del modelo no reside en su capacidad bruta, sino en su diseno como modelo "point-in-time": fue preentrenado exclusivamente con texto anterior al 1 de enero de 2000, de modo que sus predicciones y estimaciones cientificas pueden contrastarse contra lo que realmente ocurrio despues. Es el primer modelo abierto de la serie Relic de General Reasoning, orientada a evaluar capacidad de prevision sin esperar decadas.

Esta ficha se centra en los archivos GGUF de Xylolabs, que permiten desplegar el modelo en hardware de consumo y de servidor con cuantizaciones de 11,8 a 21,6 GB y divergencia KL frente a BF16 entre 0,0005 y 0,0110. La licencia es Apache-2.0, igual que el modelo original, lo que facilita el uso comercial y la modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, con atencion hibrida: capas globales cada quinta capa y ventana deslizante de 1.024 tokens en el resto |
| Parametros totales | 20.356.438.400 (20B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (32K en el archivo IQ4_NL segun la guia de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_NL (imatrix); llama.cpp usa tipos vecinos Q5_0 en Q4_K_M y Q5_1 en Q5_K_M porque las capas miden 4.480 valores |
| Idiomas soportados | Ingles (tag del Hub: en); la evaluacion de fidelidad usa tambien texto en coreano y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; los pesos originales del modelo base estan en bfloat16 |

Datos adicionales de la model card del modelo base:

| Parametro | Valor |
|---|---|
| Capas | 50 |
| Atencion | 64 cabezas de consulta, 8 de clave-valor (GQA), dimension de cabeza 128, RMSNorm en q/k |
| RoPE base | 1.000.000 en capas globales, 10.000 en capas de ventana deslizante |
| Vocabulario | 131.072 tokens |
| Precision original | bfloat16 |
| Corte de conocimiento | 31 de diciembre de 1999 |
| Tamano del repo GGUF | 64,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 50 capas y 20B parametros, sin mezcla de expertos. La innovacion arquitectonica principal es la atencion hibrida: cada quinta capa atiende de forma global y las cuatro restantes usan una ventana deslizante de 1.024 tokens con base RoPE de 10.000, mientras que las globales emplean base 1.000.000. Esta combinacion permite extender el contexto hasta 131.072 tokens con un coste de KV cache contenido. Las capas miden 4.480 valores de ancho, lo que obliga a llama.cpp a usar tipos K-quant vecinos (Q5_0 en Q4_K_M, Q5_1 en Q5_K_M) para respetar los multiplos de 256 que exigen esos formatos.

El entrenamiento de Relic-Y2K se hizo desde cero en tres fases. La pre-ensena utilizo un billon de tokens de texto filtrado escrito antes del ano 2000 (libros de dominio publico, primeras webs, documentos gubernamentales, literatura cientifica y codigo fuente), sobremuestreando el material mas reciente para enfatizar el conocimiento y el lenguaje de los anos 90. La mid-training empleo 28,2 mil millones de tokens, de los cuales 6,2 mil millones corresponden a trazas agenticas (modelos modernos resolviendo tareas matematicas y de programacion anteriores a 2000 en sandboxes configurados como en 1999) filtradas para eliminar anacronismos, junto con 7,6 mil millones de replay de la pre-ensena y el resto corpus de alta calidad con extension de contexto a 131K. La post-ensena aplico aprendizaje por refuerzo en 74 entornos, incluidas matematicas y codigo con filtro por ano portado a Perl 5.005, C y Pascal, y tareas agenticas sobre un archivo de datos historicos.

## Capacidades

- Generacion de texto conversacional en ingles con un rol de asistente ("ChatY2K") y fecha del sistema fijada al 31 de diciembre de 1999.
- Modo de razonamiento explicito antes de responder: el modelo piensa dentro de etiquetas think antes de emitir la respuesta final.
- Conocimiento historico profundo del siglo XX: algoritmos, literatura cientifica, tecnologia, economia y cultura hasta 1999.
- Razonamiento matematico y cientifico limitado al conocimiento previo a 2000, entrenado con problemas filtrados por fecha.
- Generacion de codigo en lenguajes y practicas anteriores a 2000, con evaluacion especifica en Perl 5.005, C y Pascal.
- Tareas agenticas y de multiples pasos, reforzadas en la fase de RL sobre trazas agenticas filtradas por anacronismos.
- Capacidad de prevision y estimacion verificable: sus predicciones sobre el futuro de 2000 pueden contrastarse con hechos conocidos.
- Ventana de contexto larga (hasta 131.072 tokens en los archivos Q5_K_M y Q8_0).
- Soporte multilingue residual: el tag del Hub declara solo ingles, pero la evaluacion de cuantizacion incluye texto en coreano.

## Casos de uso

- Evaluacion de prevision retrospectiva: pedir al modelo que estime eventos, cifras o desarrollos tecnologicos a partir de 2000 y comparar su respuesta con la realidad documentada, una forma de validar calibracion sin esperar decadas.
- Investigacion sobre sesgos temporales: analizar como un modelo entrenado solo con corpus del siglo XX representa la tecnologia, la economia o la geopolitica, y comparar esas representaciones con las de modelos contemporaneos.
- Simulacion de asistente historico: integrar el modelo en una interfaz con la fecha fijada a 1999 para recrear conversaciones con el conocimiento y el vocabulario de la epoca en educacion o divulgacion.
- Generacion de codigo historico: resolver problemas de programacion con las restricciones de lenguajes y practicas de los anos 90 (Perl 5.005, C, Pascal), util para reconstruir entornos legacy o ensenar historia de la computacion.
- Benchmarking de cuantizaciones: el repo proporciona divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2 y en texto mantenido fuera de entrenamiento, util como caso de estudio de cuantizacion con imatrix.
- Despliegue local de bajo coste: con llama-server y una GPU de 16 GB (IQ4_NL) o de 24 GB (Q5_K_M) se puede servir un modelo de 20B en contexto local sin infraestructura de nube.
- Investigacion en agentica: usar el modelo como entorno controlado para probar agentes en escenarios con conocimiento acotado, aprovechando las trazas agenticas usadas en el mid-training.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en WikiText-2, chat en el formato del modelo y texto mantenido fuera de entrenamiento (coreano y codigo), con llama.cpp sobre una NVIDIA H200 y todas las capas en GPU.

| Cuantizacion | Tamano | Divergencia KL media | Acuerdo top-1 |
|---|---:|---:|---:|
| Xylolabs Q8_0 | 21,64 GB | 0,0005 | 98,83% |
| Xylolabs Q5_K_M | 16,16 GB | 0,0023 | 97,65% |
| Xylolabs Q4_K_M | 14,98 GB | 0,0689 | 96,33% |
| Xylolabs IQ4_NL | 11,79 GB | 0,0110 | 94,64% |

Nota: la model card publica 0,0069 como KL media de Q4_K_M; el valor de la tabla reproduce el dato tal como aparece en el repositorio.

## Requisitos de hardware

- VRAM para inferencia segun la guia del autor, incluyendo KV cache y 1 GB de buffers: 16 GB con IQ4_NL (11,8 GB, 32K de contexto); 24 GB con Q5_K_M (16,2 GB, 128K); 32 GB o mas con Q8_0 (21,6 GB, 128K).
- GPU de servidor: la model card se entreno con H200; en general convienen A100/H100 para servir con contexto largo y batching, aunque no se publican cifras de latencia o throughput para esas GPU.
- GPU de consumo: si cabe en GPUs de 16 GB con IQ4_NL y en GPUs de 24 GB (por ejemplo RTX 4090/3090) con Q5_K_M; el contexto de 32K en IQ4_NL permite ejecucion en 16 GB.
- Despliegue: llama.cpp y llama-server (requiere llama.cpp b13433 o posterior); el modelo se descarga directamente con `-hf`, como en `llama-server -hf Xylolabs/Relic-Y2K-20B-Chat-GGUF:Q4_K_M -c 8192`. El repo tambien indica compatibilidad con endpoints (tag endpoints_compatible) y dispone de guia en el Model Zoo de Xylolabs.
- Latencia y throughput: no se publican; los unicos datos de rendimiento son las metricas de fidelidad medida con llama.cpp sobre H200.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo original ni de sus archivos GGUF frente a modelos de tamano comparable, de modo que la comparativa se limita a atributos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Computo de entrenamiento |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-GGUF | 20B densos | 131.072 (32K en IQ4_NL) | Apache-2.0 | GGUF | 1T tokens pre-2000 + 28,2B mid-training + RL en 74 entornos |
| Relic-Y2K-20B-Chat (base) | 20B densos | 131.072 | Apache-2.0 | bfloat16 | El mismo; referido como BF16 en las metricas de fidelidad |
| Modelos generalistas de 20B (varios autores) | ~20B | Variable | Variada | GGUF, safetensors | No disponible |
| Modelos de conocimiento acotado por fecha (varios autores) | Variable | Variable | Variada | Variable | No disponible |

## Limitaciones y advertencias

- Corte de conocimiento fijo: el modelo no conoce nada posterior al 1 de enero de 2000 y cabe esperar respuestas erroneas o alucinadas sobre eventos, tecnologias y personas del siglo XXI o sobre la propia epoca actual.
- Sesgos del corpus: entrenar solo con texto previo a 2000 introduce sesgos de idioma, cultura, genero y geografia propios de las fuentes de esa epoca, ademas de un vocabulario y estilo desactualizados.
- Riesgo de alucinacion: presente en modelos de 20B densos y agravado por la falta de verificacion factual en la linea temporal posterior a 1999.
- Contexto efectivo: aunque el modelo soporta 131.072 tokens, la guia del autor limita IQ4_NL a 32K por presupuesto de VRAM; hay que confirmar la calidad en ventanas muy largas.
- Anacronismos en las tareas agenticas: las trazas de entrenamiento se filtraron para eliminar conocimiento posterior a 2000, pero el proceso no es perfecto y pueden aparecer referencias fuera de epoca.
- Compatibilidad de llama.cpp: requiere b13433 o posterior; versiones anteriores pueden fallar al cargar los archivos.
- Cuantizacion peculiar: por el ancho de capa de 4.480 valores, Q4_K_M y Q5_K_M incluyen tensores Q5_0 y Q5_1 respectivamente, lo que hace que los tamanos sean mayores que lo que sugiere el nombre.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo NOTICE del repo por condiciones de atribucion.
- Idioma: el tag oficial declara solo ingles; el soporte de otros idiomas no esta garantizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF
- Modelo base BF16: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/relic-y2k-20b-chat-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Anuncio de la serie Relic: https://gr.inc/releases/relic
- Demo ChatY2K: https://chaty2k.com
- API de General Reasoning: https://platform.gr.inc
- Web del desarrollador: https://gr.inc
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/NOTICE
